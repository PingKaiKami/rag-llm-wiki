---
title: Karpathy：LLM Wiki（idea file gist）
type: source
sources: [S06]
summary: Andrej Karpathy 的想法文件筆記，涵蓋 LLM Wiki 的核心想法、與一般 RAG 的差別、三層架構、三種操作、index.md 與 log.md，以及小技巧。
---

# Karpathy：LLM Wiki（idea file gist）

- 原始網址：<https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f>（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- 類型：想法文件（gist）；閱讀日期：2026-11-30。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- 建立於 2026-04-04。作者 Andrej Karpathy 說這是一份「idea file」，只講概念，細節自己跟 LLM 決定。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 核心想法

讓大型語言模型（LLM, Large Language Model）持續建立並維護一個 wiki（一堆互相連結的 markdown 檔），放在使用者和原始資料之間。新增資料時，LLM 不只是做索引，而是讀內容、抽重點、更新相關的主題頁，並標出新資料和舊說法的矛盾。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

wiki 是會累積的東西，會越來越完整。人負責找資料、問問題；LLM 負責寫和整理。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 跟 RAG 的差別

- 一般檢索增強生成（RAG, Retrieval-Augmented Generation），筆記舉 NotebookLM、ChatGPT 上傳檔案為例：每次問問題才去檢索原始文件片段，每次都從頭拼湊，知識不會累積。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- LLM Wiki：知識「編譯一次、持續更新」，交叉連結和矛盾都已經整理好，每多一份資料或一個問題，wiki 就更豐富。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 三層架構

1. **原始資料（raw sources）**：文章、論文等，唯讀，LLM 只讀不改。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
2. **wiki**：LLM 寫的 markdown 頁，包括摘要、概念頁、比較、總覽。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
3. **規則文件（schema）**：例如 Claude Code 的 CLAUDE.md，規定 wiki 的結構和 ingest / query / lint 的流程，會跟著使用者一起慢慢修改。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 三種操作

- **匯入（ingest）**：放入新資料 → LLM 讀 → 跟使用者討論重點 → 寫摘要頁 → 更新索引和相關概念頁 → 在 log 記一筆。一份資料可能影響 10–15 頁。作者喜歡一次匯入一份、全程參與。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- **查詢（query）**：LLM 先找相關頁、讀完再回答並附引用。答案可以是 markdown、表格、投影片（Marp）等。好的答案要存回 wiki 變成新頁面。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- **檢查（lint）**：定期檢查矛盾、過時說法、沒人連到的孤兒頁、缺少頁面的重要概念、缺少的交叉連結。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## index.md 和 log.md

- **index.md**：列出所有頁面加一行摘要，依類別分組。回答問題時先讀 index 再進頁面。作者說在中等規模（約 100 份來源、幾百頁）這樣就夠用，不用架基於嵌入（embedding）的 RAG。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- **log.md**：照時間只追加的紀錄（ingest、query、lint），每筆用固定開頭，方便用文字搜尋工具 grep 找。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 小技巧

- 用 Obsidian 看關係圖（graph view）。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- wiki 本身就是 git 儲存庫（repo），有版本紀錄。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- 人類放棄維護 wiki 通常是因為維護太累，但 LLM 一次更新十幾個檔案幾乎沒成本。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 影響的概念頁

- [LLM Wiki：讓 LLM 維護會累積的知識庫](../concepts/llm-wiki.md)（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- [RAG 是什麼](../concepts/rag-overview.md)（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- [RAG 運作流程](../concepts/rag-pipeline.md)（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- [嵌入與向量資料庫](../concepts/embeddings.md)（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
