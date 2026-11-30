"""用 wiki 當知識庫，產生教學 HTML 簡報。

流程（graph，v2）：
  plan_outline → check_outline → retrieve → extract_facts → check_facts → write_slides → check_slides → render → check_html
       ↑            |失敗                        ↑              |失敗                       ↑            |失敗
       └────────────┘(最多 2 次)                 └──────────────┘ 只重抽有問題的那張(最多2次) └────────────┘ 只重寫有問題的投影片(最多 2 次)

v1（第一版）沒有 check_outline / extract_facts / check_facts，write_slides 直接讀整頁 wiki。
v1 實際跑完發現最常出錯的是 write_slides：壓成短句時會把「限定條件」刪掉，
所以 v2 把檢查往前移：寫投影片前先抽出「重點 + wiki 原句 + 限定條件」，用程式確認原句真的在 wiki 裡。

用法：python scripts/make_slides.py "RAG 是什麼？" [--v1]
"""
import datetime
import json
import os
import re
import sys

from llm import ask_json
from lint_wiki import read_frontmatter
from render import render_html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")
MAX_RETRY = 2


class RunLog:
    """把每個節點做了什麼記下來，最後存成 runs/xxx/log.md 當作檢查紀錄。"""

    def __init__(self, topic, version):
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M")
        self.dir = os.path.join(ROOT, "runs", f"{stamp}_{version}")
        os.makedirs(self.dir, exist_ok=True)
        self.lines = [f"# 簡報生成紀錄（{version}）", "", f"- 主題：{topic}", f"- 時間：{stamp}", ""]

    def node(self, name, msg):
        line = f"- **[{name}]** {msg}"
        print(line)
        self.lines.append(line)

    def save_json(self, name, data):
        with open(os.path.join(self.dir, name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def close(self):
        with open(os.path.join(self.dir, "log.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")


def read(path):
    return open(path, encoding="utf-8").read().replace("\r\n", "\n")


def page_text(rel):
    p = os.path.join(WIKI, rel)
    return read(p) if os.path.exists(p) else None


# ---------------- 節點 1：plan_outline（查 wiki 目錄、排教學順序） ----------------
OUTLINE_PROMPT = """我要做一份教學簡報，主題是「{topic}」，聽眾是完全沒學過 RAG 的大學生。
下面是 wiki 的目錄（index.md），請只用目錄裡有的頁面規劃簡報。

<index>
{index}
</index>
{feedback}
請規劃 10~14 張投影片，順序要從「為什麼需要」→「是什麼」→「怎麼運作」→「進階」→「限制」→「小測驗」→「總結」。
用 JSON 回答：
```json
{{"slides": [{{"title": "投影片標題", "kind": "cover/content/example/compare/quiz/summary",
  "goal": "這張要讓聽眾學會什麼", "pages": ["concepts/xxx.md"]}}]}}
```
pages 要寫 index 裡的相對路徑（例如 concepts/xxx.md 或 sources/xxx.md），封面可以不填。
"""


def plan_outline(topic, feedback=""):
    index = read(os.path.join(WIKI, "index.md"))
    fb = f"\n上一次的大綱沒有通過檢查，問題如下，請修正：\n{feedback}\n" if feedback else ""
    return ask_json(OUTLINE_PROMPT.format(topic=topic, index=index, feedback=fb))["slides"]


# ---------------- 節點 2：check_outline（v2 才加的，提早檢查） ----------------
NEED_KINDS = ["quiz", "summary"]


def check_outline(outline):
    problems = []
    if not 10 <= len(outline) <= 14:
        problems.append(f"投影片數量是 {len(outline)}，要 10~14 張")
    kinds = [s.get("kind") for s in outline]
    for k in NEED_KINDS:
        if k not in kinds:
            problems.append(f"缺少 kind={k} 的投影片")
    for i, s in enumerate(outline):
        if s.get("kind") == "cover":
            continue
        if not s.get("pages"):
            problems.append(f"第 {i + 1} 張「{s['title']}」沒有指定 wiki 頁面")
        for p in s.get("pages", []):
            if page_text(p) is None:
                problems.append(f"第 {i + 1} 張「{s['title']}」用的頁面 {p} 不存在")
    # 這張要教的東西，對應頁面裡真的要有提到（用標題的關鍵字粗略比對）
    for i, s in enumerate(outline):
        texts = "".join(page_text(p) or "" for p in s.get("pages", []))
        if s.get("kind") in ("cover", "quiz", "summary") or not texts:
            continue
        # 中文標題沒有空格，要先用「與、和、的、及」切開，不然整串會被當成一個詞（v2 第一次跑的誤判）
        words = re.findall(r"[A-Za-z][A-Za-z\-]{2,}|[一-鿿]{2,}",
                           re.sub(r"[與和的及]", " ", s["title"]))
        if words and not any(w.lower() in texts.lower() for w in words):
            problems.append(f"第 {i + 1} 張「{s['title']}」的標題關鍵字在指定頁面裡都找不到，可能選錯頁面")
    return problems


# ---------------- 節點 3：retrieve（把頁面內容抓出來） ----------------
def retrieve(outline):
    pages = {}
    for s in outline:
        for p in s.get("pages", []):
            t = page_text(p)
            if t is not None:
                pages[p] = t
    return pages


# ---------------- 節點 3.5：extract_facts + check_facts（v2 新增，把檢查往前移） ----------------
FACTS_PROMPT = """在寫投影片之前，先幫每一張投影片從 wiki 抽出要講的重點。

## 大綱（只處理下面列出的 index）
{outline}

## wiki 頁面內容
{pages}
{feedback}
## 規則
- 每張 2~5 個重點。封面不用抽。小測驗和總結也要抽（題目和回顧要根據這些重點出）。
- quote 要從 wiki 頁面「逐字複製」一句原文（20~80 字，不要包含（來源：...）），程式會檢查它是否真的存在。
- scope 寫這個重點的「適用範圍或限定條件」，例如「只針對基礎版 RAG」「是和微調相比」「是 Anthropic 文章的建議」；真的沒有才寫「無」。
- page 寫 quote 出自哪一頁。

用 JSON 回答：
```json
{{"slides": [{{"index": 1, "facts": [{{"text": "白話重點", "quote": "wiki 原句", "scope": "限定條件或 無", "page": "concepts/xxx.md"}}]}}]}}
```
"""


def clean(t):
    """比對原句用：去掉 markdown 符號、連結、來源標記、空白。"""
    t = re.sub(r"（來源：.*?）", "", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[*`>#\s]", "", t)
    return t


def extract_facts(outline, pages, indexes, feedback=""):
    ptxt = "\n\n".join(f"### {p}\n{t}" for p, t in pages.items())
    items = [dict(index=i, **outline[i]) for i in indexes]
    fb = f"\n## 上一次有問題的地方，請修正\n{feedback}\n" if feedback else ""
    res = ask_json(FACTS_PROMPT.format(outline=json.dumps(items, ensure_ascii=False, indent=1),
                                       pages=ptxt, feedback=fb))
    return {r["index"]: r["facts"] for r in res["slides"]}


def check_facts(facts, pages):
    """程式檢查：quote 一定要真的出現在它說的那一頁；要有 scope 欄位。"""
    bad = {}
    for i, fs in facts.items():
        probs = []
        if not fs:
            probs.append("沒有抽出任何重點")
        for f in fs:
            page = pages.get(f.get("page", ""))
            if page is None:
                probs.append(f"頁面 {f.get('page')} 不在查到的頁面裡")
            elif clean(f.get("quote", "")) not in clean(page):
                probs.append(f"原句在 {f['page']} 找不到：「{f.get('quote', '')[:30]}」")
            if not f.get("scope"):
                probs.append(f"重點「{f.get('text', '')[:20]}」沒有寫 scope")
        if probs:
            bad[i] = probs
    return bad


# ---------------- 節點 4：write_slides ----------------
WRITE_PROMPT = """請依照大綱寫出每一張投影片的內容。只能使用下面給的資訊，不能自己加數字或例子。

## 大綱
{outline}

## {material_title}
{pages}

## 規則
{scope_rule}
- 每張 bullets 最多 5 點，每點 60 字以內，口語、好懂。
- 英文術語第一次出現寫「中文（English）」。
- sources 寫這張用到的 wiki 頁面路徑（要是上面有給的頁面）。
- kind=example 可以加 example 欄位（一段生活化的例子，必須來自 wiki）。
- kind=compare 可以加 table 欄位（二維陣列，第一列是表頭）。
- kind=quiz 要有 quiz 欄位：[{{"q": "題目", "options": ["A", "B", "C"], "answer": 正確選項的索引, "why": "解釋"}}]，2~3 題。
- note 是講者備註（給我上台講的時候看）。

用 JSON 回答：
```json
{{"slides": [{{"title": "", "kind": "", "bullets": [], "example": "", "table": [], "quiz": [], "sources": [], "note": ""}}]}}
```
"""


def write_slides(outline, pages, facts=None):
    if facts is None:   # v1：直接給整頁 wiki
        material, title, rule = "\n\n".join(f"### {p}\n{t}" for p, t in pages.items()), "wiki 頁面內容", ""
    else:               # v2：只給檢查過的重點
        material = json.dumps({f"第 {i} 張": fs for i, fs in sorted(facts.items())}, ensure_ascii=False, indent=1)
        title = "每張投影片已經檢查過的重點（text 是重點，scope 是限定條件，page 是來源頁）"
        rule = "- scope 不是「無」的重點，寫進投影片時一定要保留那個限定條件，不可以寫成通則。\n"
    return ask_json(WRITE_PROMPT.format(outline=json.dumps(outline, ensure_ascii=False, indent=1),
                                        material_title=title, pages=material, scope_rule=rule))["slides"]


# ---------------- 節點 5：check_slides（程式檢查 + LLM 事實檢查） ----------------
def slide_text(s):
    parts = [s.get("title", ""), s.get("example", "")] + s.get("bullets", [])
    for row in s.get("table", []) or []:
        parts += [str(c) for c in row]
    for q in s.get("quiz", []) or []:
        parts += [q.get("q", ""), q.get("why", "")] + q.get("options", [])
    return "\n".join(parts)


def rule_check(s, pages):
    problems = []
    if s.get("kind") != "cover":
        if not s.get("sources"):
            problems.append("沒有附來源")
        for p in s.get("sources", []):
            if p not in pages:
                problems.append(f"來源 {p} 不在這次查到的頁面裡")
    if len(s.get("bullets", [])) > 5:
        problems.append(f"bullets 有 {len(s['bullets'])} 點，超過 5 點")
    for b in s.get("bullets", []):
        if len(b) > 70:
            problems.append(f"這點太長（{len(b)} 字）：{b[:20]}...")
    # 數字一定要在來源頁裡出現過（最容易被 LLM 編出來的就是數字）
    src = "".join(pages.get(p, "") for p in s.get("sources", []))
    for num in set(re.findall(r"\d+(?:\.\d+)?%?", slide_text(s))):
        if len(num.rstrip("%")) >= 2 and num not in src:
            problems.append(f"數字 {num} 在來源頁裡找不到")
    if s.get("kind") == "quiz":
        for q in s.get("quiz", []):
            if not 0 <= q.get("answer", -1) < len(q.get("options", [])):
                problems.append(f"測驗題答案索引錯誤：{q.get('q', '')[:20]}")
    return problems


FACT_PROMPT = """你是嚴格的助教，請檢查下面每一張投影片的內容是不是都能在它附的 wiki 頁面裡找到根據。
只挑「wiki 沒有寫」或「跟 wiki 說法不同」的地方，用字不同但意思一樣不算錯。

## 投影片
{slides}

## wiki 頁面
{pages}

用 JSON 回答，每張都要列：
```json
{{"results": [{{"index": 0, "ok": true, "problems": []}}]}}
```
"""


def fact_check(slides, pages):
    ptxt = "\n\n".join(f"### {p}\n{t}" for p, t in pages.items())
    items = [{"index": i, "title": s["title"], "text": slide_text(s), "sources": s.get("sources", [])}
             for i, s in enumerate(slides)]
    res = ask_json(FACT_PROMPT.format(slides=json.dumps(items, ensure_ascii=False, indent=1), pages=ptxt))
    return {r["index"]: r.get("problems", []) for r in res["results"] if not r.get("ok", True)}


REWRITE_PROMPT = """下面幾張投影片沒有通過檢查，請只修正這幾張（只能用 wiki 的內容）。
修正時也要遵守：bullets 最多 5 點、每點 60 字以內、限定條件（例如「基礎版 RAG」「和微調相比」）不能刪掉。

## 有問題的投影片與問題
{bad}

## wiki 頁面
{pages}

用 JSON 回答，index 跟原本一樣：
```json
{{"slides": [{{"index": 0, "slide": {{"title": "", "kind": "", "bullets": [], "example": "", "table": [], "quiz": [], "sources": [], "note": ""}}}}]}}
```
"""


def rewrite(slides, bad, pages):
    ptxt = "\n\n".join(f"### {p}\n{t}" for p, t in pages.items())
    info = [{"index": i, "slide": slides[i], "problems": probs} for i, probs in bad.items()]
    res = ask_json(REWRITE_PROMPT.format(bad=json.dumps(info, ensure_ascii=False, indent=1), pages=ptxt))
    for r in res["slides"]:
        slides[r["index"]] = r["slide"]
    return slides


# ---------------- 節點 7：check_html ----------------
def check_html(html, slides):
    problems = []
    n = html.count('<section class="slide')
    if n != len(slides):
        problems.append(f"HTML 裡有 {n} 張投影片，應該是 {len(slides)} 張")
    if html.count('class="src"') < sum(1 for s in slides if s.get("kind") != "cover"):
        problems.append("有投影片沒有顯示來源")
    return problems


# ---------------- 主流程 ----------------
def main():
    topic = sys.argv[1] if len(sys.argv) > 1 else "RAG 是什麼？"
    v1 = "--v1" in sys.argv
    log = RunLog(topic, "v1" if v1 else "v2")

    # 1~2. 大綱 + （v2）提早檢查
    outline = plan_outline(topic)
    log.node("plan_outline", f"產生 {len(outline)} 張大綱")
    if not v1:
        for attempt in range(MAX_RETRY + 1):
            probs = check_outline(outline)
            if not probs:
                log.node("check_outline", f"第 {attempt + 1} 次檢查通過")
                break
            log.node("check_outline", f"第 {attempt + 1} 次檢查有 {len(probs)} 個問題：" + "；".join(probs))
            if attempt == MAX_RETRY:
                log.node("check_outline", "重試次數用完，帶著問題繼續（會在 check_slides 再抓）")
                break
            outline = plan_outline(topic, "\n".join(probs))
            log.node("plan_outline", f"依回饋重新規劃，{len(outline)} 張")
    log.save_json("outline.json", outline)

    # 3. 查 wiki
    pages = retrieve(outline)
    missing = sorted({p for s in outline for p in s.get("pages", [])} - set(pages))
    log.node("retrieve", f"讀到 {len(pages)} 個頁面" + (f"，找不到：{missing}" if missing else ""))

    # 3.5（v2）先抽重點並檢查原句，有問題的那張重抽
    facts = None
    if not v1:
        todo = [i for i, s in enumerate(outline) if s.get("kind") != "cover"]
        facts = extract_facts(outline, pages, todo)
        log.node("extract_facts", f"抽出 {sum(len(f) for f in facts.values())} 個重點（{len(facts)} 張）")
        for attempt in range(MAX_RETRY + 1):
            bad = check_facts(facts, pages)
            missing_idx = [i for i in todo if i not in facts]
            for i in missing_idx:
                bad[i] = ["這張沒有抽重點"]
            if not bad:
                log.node("check_facts", f"第 {attempt + 1} 次檢查通過")
                break
            detail = "；".join(f"#{i + 1} " + " / ".join(p) for i, p in bad.items())
            log.node("check_facts", f"第 {attempt + 1} 次：{len(bad)} 張有問題：{detail}")
            if attempt == MAX_RETRY:
                log.node("check_facts", "重試次數用完，有問題的重點直接刪掉")
                for i in bad:
                    facts[i] = [f for f in facts.get(i, []) if pages.get(f.get("page", "")) and
                                clean(f.get("quote", "")) in clean(pages[f["page"]])]
                break
            facts.update(extract_facts(outline, pages, list(bad), detail))
            log.node("extract_facts", f"重抽第 {', '.join(str(i + 1) for i in bad)} 張")
        log.save_json("facts.json", facts)

    # 4. 寫投影片
    slides = write_slides(outline, pages, facts)
    log.node("write_slides", f"寫出 {len(slides)} 張")
    log.save_json("slides_draft.json", slides)

    # 5. 檢查 → 只重寫有問題的
    for rnd in range(MAX_RETRY + 1):
        bad = {}
        for i, s in enumerate(slides):
            p = rule_check(s, pages)
            if p:
                bad[i] = p
        rule_n = len(bad)
        for i, p in fact_check(slides, pages).items():
            bad.setdefault(i, []).extend(f"[事實] {x}" for x in p)
        if not bad:
            log.node("check_slides", f"第 {rnd + 1} 輪：全部通過")
            break
        detail = "；".join(f"#{i + 1}「{slides[i]['title']}」{' / '.join(p)}" for i, p in bad.items())
        log.node("check_slides", f"第 {rnd + 1} 輪：{len(bad)} 張有問題（規則 {rule_n} 張）：{detail}")
        if rnd == MAX_RETRY:
            log.node("check_slides", "重試次數用完，剩下的問題記在紀錄裡，需要人工看")
            break
        slides = rewrite(slides, bad, pages)
        log.node("rewrite", f"重寫了第 {', '.join(str(i + 1) for i in bad)} 張")
    log.save_json("slides_final.json", slides)

    # 6~7. 輸出 HTML + 檢查
    html = render_html(topic, slides)
    probs = check_html(html, slides)
    log.node("check_html", "通過" if not probs else "；".join(probs))
    out = os.path.join(ROOT, "slides", "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    log.node("render", f"寫出 {os.path.relpath(out, ROOT)}")
    log.close()
    print("紀錄：", os.path.relpath(log.dir, ROOT))


if __name__ == "__main__":
    main()
