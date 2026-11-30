"""Ingest：把 raw/ 的資料放進 wiki。採用「先討論、後生成」。

用法：
  python scripts/ingest.py discuss            # 第 1 步：每份 raw 先產生討論稿 discussions/xx.md
  （我看過討論稿，把意見寫在 discussions/notes.md）
  python scripts/ingest.py generate           # 第 2 步：照討論稿 + 我的意見生成 wiki 頁面
"""
import datetime
import glob
import json
import os
import re
import sys

from llm import ask, ask_json
from lint_wiki import lint_all, read_frontmatter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")


def read(path):
    return open(path, encoding="utf-8").read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text.strip() + "\n")


def log(action, title, detail=""):
    """wiki/log.md 只往下加，格式照 CLAUDE.md。"""
    today = datetime.date.today().isoformat()
    path = os.path.join(WIKI, "log.md")
    old = read(path) if os.path.exists(path) else "# Wiki 紀錄\n"
    write(path, old.rstrip() + f"\n\n## [{today}] {action} | {title}\n{detail}")


def raw_files():
    return sorted(glob.glob(os.path.join(ROOT, "raw", "*.md")))


# ---------------- 第 1 步：討論 ----------------
DISCUSS_PROMPT = """我要把一份新資料 ingest 進 RAG wiki。請先「討論」，先不要寫 wiki 頁面。

現在是「討論階段」，wiki 頁面都還沒生成。下面是前面幾份資料討論時已經規劃好的概念頁
（能沿用就沿用，不要取很像的新名字）：
{planned}

新資料：{sid}，檔名 raw/{name}。它的來源摘要頁會自動建立在 wiki/sources/{name}，
所以下面的 pages 只要列「概念頁」（wiki/concepts/ 底下），不要列來源頁。
<raw>
{raw}
</raw>

請用 JSON 回答（放在 ```json 區塊），格式：
{{
  "key_points": ["這份資料最重要的 3~5 個重點"],
  "beginner_traps": ["新手讀這份資料可能會卡住的地方"],
  "relation": "跟已規劃頁面的關係：哪裡是補充、哪裡可能矛盾",
  "pages": [{{"file": "英文小寫-連字號.md", "title": "中文標題", "action": "create 或 update", "why": "為什麼"}}],
  "questions": ["想問我的內容決定（例如要不要另外開一頁、哪個說法要強調），不要問檔名或頁面是否存在"]
}}
"""


def discuss():
    planned = {}   # file -> title，讓後面的討論看到前面規劃的頁面
    for path in raw_files():
        sid = "S" + os.path.basename(path)[:2]
        print(f"[discuss] {sid} {os.path.basename(path)}")
        plist = "\n".join(f"- {f}：{t}" for f, t in planned.items()) or "（還沒有）"
        d = ask_json(DISCUSS_PROMPT.format(planned=plist, sid=sid, name=os.path.basename(path),
                                           raw=read(path)))
        for p in d["pages"]:
            planned.setdefault(p["file"], p["title"])

        md = [f"# 討論稿：{sid} {os.path.basename(path)}", "", "## 重點"]
        md += [f"- {x}" for x in d["key_points"]]
        md += ["", "## 新手可能卡住的地方"] + [f"- {x}" for x in d["beginner_traps"]]
        md += ["", "## 跟現有 wiki 的關係", d["relation"], "", "## 建議的頁面"]
        md += [f"- `{p['file']}`（{p['action']}）{p['title']}：{p['why']}" for p in d["pages"]]
        md += ["", "## 想問我的問題"] + [f"- {x}" for x in d["questions"]]
        md += ["", "<!-- plan", json.dumps(d["pages"], ensure_ascii=False), "-->"]
        write(os.path.join(ROOT, "discussions", os.path.basename(path)), "\n".join(md))
    print("討論稿寫好了，請看 discussions/，把意見寫進 discussions/notes.md 再跑 generate")


# ---------------- 第 2 步：生成 ----------------
GENERATE_PROMPT = """請根據討論結果，把資料 {sid} 寫進 wiki。

## 討論稿
{discussion}

## 我（使用者）看完討論稿的意見，一定要照做
{note}

## 原始資料 {sid}（只能用這裡的內容）
<raw>
{raw}
</raw>

## 目前 wiki 的頁面清單
{index}

## 這次要更新的既有頁面內容（請在原本內容上增補，不要刪掉其他來源寫的東西）
{existing}

## 輸出格式
每個檔案用一行 `=== FILE: 路徑 ===` 開頭，接著是完整檔案內容。路徑只能是：
- wiki/sources/{srcname}（這份資料的摘要頁，type: source）
- wiki/concepts/xxx.md（概念頁，type: concept）
frontmatter 一定要有 title、type、sources、summary（一句話摘要）。
來源頁要連到它影響的概念頁；概念頁每一段都要附（來源：[Sxx](../sources/檔名.md)）。
不要輸出其他說明文字。
"""

FIX_PROMPT = """剛剛寫的 wiki 頁面沒有通過 lint 檢查，問題如下：
{errors}

以下是這些頁面目前的內容：
{pages}

請修正問題，用一樣的 `=== FILE: 路徑 ===` 格式輸出修好的完整檔案。不要改其他內容。
"""


def parse_files(text):
    """把 LLM 輸出依 === FILE: xxx === 切成多個檔案。只接受 wiki/sources 和 wiki/concepts。"""
    files = {}
    parts = re.split(r"^=== FILE: (.+?) ===\s*$", text, flags=re.M)
    for i in range(1, len(parts), 2):
        rel = parts[i].strip().replace("\\", "/")
        body = parts[i + 1].strip()
        body = re.sub(r"^```(markdown|md)?\n|\n```$", "", body)   # 有時候會多包一層 ```
        if re.fullmatch(r"wiki/(sources|concepts)/[\w\-]+\.md", rel):
            files[rel] = body
        else:
            print("  ! 忽略不合法的路徑:", rel)
    return files


def build_index():
    """index.md 用程式產生，讀每頁的 frontmatter（比讓 LLM 寫更不會漏）。"""
    lines = ["# RAG LLM Wiki 目錄", "", "主題：RAG（檢索增強生成）入門。每頁一行摘要。", ""]
    for kind, title in [("concepts", "概念頁"), ("sources", "來源頁")]:
        lines += [f"## {title}", ""]
        for p in sorted(glob.glob(os.path.join(WIKI, kind, "*.md"))):
            fm, _ = read_frontmatter(read(p).replace("\r\n", "\n"))
            fm = fm or {}
            lines.append(f"- [{fm.get('title', os.path.basename(p))}]({kind}/{os.path.basename(p)})"
                         f"：{fm.get('summary', '')}（{fm.get('sources', '').strip('[]')}）")
        lines.append("")
    write(os.path.join(WIKI, "index.md"), "\n".join(lines))


def generate():
    notes_path = os.path.join(ROOT, "discussions", "notes.md")
    notes = read(notes_path) if os.path.exists(notes_path) else ""
    for path in raw_files():
        name = os.path.basename(path)
        sid = "S" + name[:2]
        dpath = os.path.join(ROOT, "discussions", name)
        discussion = read(dpath)
        plan = json.loads(re.search(r"<!-- plan\n(.*?)\n-->", discussion, re.S).group(1))
        # 從 notes.md 找這份資料的意見（## S01 這種標題底下）
        m = re.search(rf"## {sid}\b(.*?)(?=\n## S|\Z)", notes, re.S)
        note = (m.group(1).strip() if m else "") or "沒有特別意見，照討論稿做。"
        general = re.search(r"## 全部\b(.*?)(?=\n## S|\Z)", notes, re.S)
        if general:
            note = general.group(1).strip() + "\n" + note

        existing = []
        for p in plan:
            fp = os.path.join(WIKI, "concepts", p["file"])
            if os.path.exists(fp):
                existing.append(f"=== FILE: wiki/concepts/{p['file']} ===\n{read(fp)}")
        build_index()
        print(f"[generate] {sid} {name}（要更新的既有頁 {len(existing)} 個）")
        out = ask(GENERATE_PROMPT.format(sid=sid, discussion=discussion, note=note, raw=read(path),
                                         index=read(os.path.join(WIKI, "index.md")),
                                         existing="\n\n".join(existing) or "（都是新頁面）",
                                         srcname=name))
        files = parse_files(out)
        for rel, body in files.items():
            write(os.path.join(ROOT, rel), body)
        build_index()

        # lint 不過就請 LLM 修，最多 2 輪
        for rnd in range(2):
            errs = [e for e in lint_all() if any(e.startswith(r[5:]) for r in files)]
            if not errs:
                break
            print(f"  lint 第 {rnd + 1} 輪有 {len(errs)} 個問題，請 LLM 修正")
            for e in errs:
                print("   ✗", e)
            pages = "\n\n".join(f"=== FILE: {r} ===\n{read(os.path.join(ROOT, r))}" for r in files)
            fixed = parse_files(ask(FIX_PROMPT.format(errors="\n".join(errs), pages=pages)))
            for rel, body in fixed.items():
                write(os.path.join(ROOT, rel), body)
            build_index()
        else:
            errs = [e for e in lint_all() if any(e.startswith(r[5:]) for r in files)]
        log("ingest", f"{sid} {name}",
            "寫入/更新：" + "、".join(files) + (f"\n剩下 lint 問題 {len(errs)} 個" if errs else "\nlint 通過"))


if __name__ == "__main__":
    {"discuss": discuss, "generate": generate}[sys.argv[1]]()
