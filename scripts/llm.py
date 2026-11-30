"""呼叫 LLM 的小工具。

我沒有 API key，所以直接用 Claude Code 的 headless 模式（claude -p），
用的是我自己 Pro 方案的額度。把 prompt 從 stdin 丟進去，拿回純文字。
"""
import glob
import json
import os
import re
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = open(os.path.join(ROOT, "CLAUDE.md"), encoding="utf-8").read()


def find_claude():
    # PATH 裡沒有 claude，所以去 VS Code 擴充套件裡找
    if os.environ.get("CLAUDE_BIN"):
        return os.environ["CLAUDE_BIN"]
    hits = glob.glob(os.path.expanduser(
        "~/.vscode/extensions/anthropic.claude-code-*/resources/native-binary/claude.exe"))
    if not hits:
        raise RuntimeError("找不到 claude.exe，請設定 CLAUDE_BIN")
    return sorted(hits)[-1]


def ask(prompt, model="sonnet"):
    """送一次 prompt，回傳模型的文字回答。"""
    cmd = [find_claude(), "-p", "--model", model, "--output-format", "text",
           "--tools", "", "--no-session-persistence",
           "--system-prompt", "你是幫忙維護 RAG 學習 wiki 的助教。請嚴格遵守以下規則：\n\n" + SCHEMA]
    # 在暫存資料夾執行，避免它讀到別的 CLAUDE.md
    r = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                       encoding="utf-8", cwd=tempfile.gettempdir(), timeout=600)
    if r.returncode != 0:
        raise RuntimeError("claude 呼叫失敗：" + r.stderr[-500:])
    return r.stdout.strip()


def ask_json(prompt, model="sonnet"):
    """要求模型回 JSON。解析失敗就把錯誤丟回去再問一次（最多 2 次）。"""
    text = ask(prompt, model)
    for attempt in range(2):
        try:
            return parse_json(text)
        except ValueError as e:
            print(f"  [ask_json] JSON 解析失敗（第 {attempt + 1} 次）：{e}")
            text = ask(prompt + "\n\n你上一次的輸出不是合法 JSON，錯誤是：" + str(e)
                       + "\n請只輸出一個 ```json 區塊。", model)
    return parse_json(text)


def parse_json(text):
    m = re.search(r"```json\s*(.*?)```", text, re.S)
    raw = m.group(1) if m else text
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(str(e))
