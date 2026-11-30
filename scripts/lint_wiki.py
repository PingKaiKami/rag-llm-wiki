"""Wiki 的 lint 檢查（不用 LLM，純程式檢查）。

檢查項目：
1. frontmatter 有沒有 title / type / sources / summary
2. sources 裡的 S 編號在 raw/ 找不找得到
3. 頁面裡的 markdown 連結有沒有壞掉
4. 概念頁每一段都要有（來源：...）
5. 孤兒頁：沒有任何其他頁連到它（index 不算）
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = os.path.join(ROOT, "wiki")


def read_frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm, text[m.end():]


def raw_ids():
    # raw/01_xxx.md -> S01
    return {"S" + os.path.basename(p)[:2] for p in glob.glob(os.path.join(ROOT, "raw", "*.md"))}


def wiki_pages():
    return sorted(glob.glob(os.path.join(WIKI, "sources", "*.md")) +
                  glob.glob(os.path.join(WIKI, "concepts", "*.md")))


def lint_page(path, ids):
    errors = []
    name = os.path.relpath(path, WIKI).replace("\\", "/")
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    fm, body = read_frontmatter(text)
    if fm is None:
        return [f"{name}: 沒有 frontmatter"]
    for key in ["title", "type", "sources", "summary"]:
        if not fm.get(key):
            errors.append(f"{name}: frontmatter 缺少 {key}")
    for sid in re.findall(r"S\d\d", fm.get("sources", "")):
        if sid not in ids:
            errors.append(f"{name}: sources 裡的 {sid} 在 raw/ 找不到")

    # 連結檢查
    for link in re.findall(r"\]\(([^)#\s]+\.md)\)", body):
        target = os.path.normpath(os.path.join(os.path.dirname(path), link))
        if not os.path.exists(target):
            errors.append(f"{name}: 連結壞掉 -> {link}")

    # 概念頁：每一段都要附來源
    if fm.get("type") == "concept":
        for block in re.split(r"\n\s*\n", body):
            b = block.strip()
            if not b or b.startswith("#") or len(b) < 40:
                continue
            if "來源" not in b:   # 表格、列表整塊算一段，至少要有一個來源
                errors.append(f"{name}: 這段沒有附來源 -> {b[:30]}...")
    return errors


def lint_all():
    ids = raw_ids()
    errors = []
    pages = wiki_pages()
    for p in pages:
        errors += lint_page(p, ids)

    # 孤兒頁：概念頁至少要被一個別的頁面連到
    inbound = {os.path.normpath(p): 0 for p in pages}
    for p in pages:
        body = open(p, encoding="utf-8").read()
        for link in re.findall(r"\]\(([^)#\s]+\.md)\)", body):
            t = os.path.normpath(os.path.join(os.path.dirname(p), link))
            if t in inbound and t != os.path.normpath(p):
                inbound[t] += 1
    for p, n in inbound.items():
        if n == 0 and os.sep + "concepts" + os.sep in p:
            errors.append(f"{os.path.relpath(p, WIKI).replace(os.sep, '/')}: 孤兒頁（沒有其他頁面連到它）")
    return errors


if __name__ == "__main__":
    errs = lint_all()
    for e in errs:
        print("  ✗", e)
    print(f"lint 完成：{len(errs)} 個問題")
    sys.exit(1 if errs else 0)
