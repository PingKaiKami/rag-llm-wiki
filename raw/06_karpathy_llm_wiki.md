---
title: LLM Wiki (Andrej Karpathy, idea file gist)
url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
type: 想法文件（gist）
read_on: 2026-11-30
---

# Karpathy：LLM Wiki（我的閱讀筆記）

建立於 2026-04-04，作者說這是一份「idea file」，只講概念，細節自己跟 LLM 決定。

## 核心想法
讓 LLM 持續建立並維護一個 wiki（一堆互相連結的 markdown 檔），放在「你」和「原始資料」之間。新增資料時，LLM 不只是做索引，而是讀內容、抽重點、更新相關的主題頁，標出新資料和舊說法的矛盾。wiki 會越來越完整，是會累積的東西。人負責找資料、問問題；LLM 負責寫和整理。

## 跟 RAG 的差別
- 一般 RAG（像 NotebookLM、ChatGPT 上傳檔案）：每次問問題才去檢索原始文件片段，每次都從頭拼湊，知識不會累積。
- LLM Wiki：知識「**編譯一次、持續更新**」，交叉連結和矛盾都已經整理好，每多一份資料或一個問題，wiki 就更豐富。

## 三層
1. **raw sources（原始資料）**：文章、論文等，唯讀，LLM 只讀不改。
2. **wiki**：LLM 寫的 markdown 頁（摘要、概念頁、比較、總覽）。
3. **schema**：一份規則文件（例如 Claude Code 的 CLAUDE.md），規定 wiki 的結構和 ingest / query / lint 的流程，會跟著使用者一起慢慢修改。

## 三種操作
- **Ingest**：放入新資料 → LLM 讀 → **跟使用者討論重點** → 寫摘要頁 → 更新索引和相關概念頁 → 在 log 記一筆。一份資料可能影響 10–15 頁。作者喜歡一次 ingest 一份、全程參與。
- **Query**：LLM 先找相關頁、讀完再回答並附引用。答案可以是 markdown、表格、投影片（Marp）等。好的答案要存回 wiki 變成新頁面。
- **Lint**：定期檢查矛盾、過時說法、沒人連到的孤兒頁、缺少頁面的重要概念、缺少的交叉連結。

## index.md 和 log.md
- index.md：列出所有頁面 + 一行摘要，依類別分組。回答問題時先讀 index 再進頁面。作者說在中等規模（約 100 份來源、幾百頁）這樣就夠用，不用架 embedding 的 RAG。
- log.md：照時間只追加的紀錄（ingest、query、lint），每筆用固定開頭，方便用 grep 找。

## 小技巧
用 Obsidian 看 graph view；wiki 本身就是 git repo，有版本紀錄；人類放棄維護 wiki 通常是因為維護太累，但 LLM 一次更新十幾個檔案幾乎沒成本。
