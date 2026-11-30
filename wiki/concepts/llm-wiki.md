---
title: LLM Wiki：讓 LLM 維護會累積的知識庫
type: concept
sources: [S01, S02, S05, S06]
summary: Karpathy 提出讓 LLM 持續維護一個互相連結的 markdown wiki；本頁介紹核心想法、與一般 RAG 的比較、三層架構、三種操作，以及 index.md 和 log.md。
---

# LLM Wiki：讓 LLM 維護會累積的知識庫

## 核心想法

LLM Wiki 是 Andrej Karpathy 提出的想法：讓大型語言模型（LLM, Large Language Model）持續建立並維護一個 wiki，也就是一堆互相連結的 markdown 檔，放在使用者和原始資料之間。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

新增資料時，LLM 不只是做索引，而是讀內容、抽重點、更新相關的主題頁，並標出新資料和舊說法的矛盾。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

分工方式是：人負責找資料和問問題，LLM 負責寫和整理。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

作者說這是一份「想法文件」（idea file），只講概念，細節自己跟 LLM 決定。所以不要把本頁內容當成固定規格。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 跟一般 RAG 的比較（Karpathy 的觀點）

下表是 Karpathy 對一般檢索增強生成（RAG, Retrieval-Augmented Generation）和 LLM Wiki 的比較。筆記舉 NotebookLM、ChatGPT 上傳檔案作為一般 RAG 的例子。RAG 本身的介紹請看 [RAG 是什麼](rag-overview.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

| 比較點 | 一般 RAG | LLM Wiki | 來源 |
|---|---|---|---|
| 什麼時候處理知識 | 每次提問才檢索原始文件片段 | 知識「編譯一次、持續更新」 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| 知識會不會累積 | 每次從頭拼湊，不會累積 | 每多一份資料或一個問題，wiki 就更豐富 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| 交叉連結和矛盾 | 筆記描述為每次從頭拼湊 | 事先整理好 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |

這裡的「編譯」可以理解成比喻：先把知識整理成 wiki，之後有新資料再更新。LLM Wiki 回答問題時一樣要先找相關頁面再讀內容，不過讀的是已經整理過、會累積的 wiki 頁。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 三層架構

| 層 | 內容 | 誰能改、怎麼改 | 來源 |
|---|---|---|---|
| 原始資料（raw sources） | 文章、論文等 | 唯讀，LLM 只讀不改 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| wiki | 摘要、概念頁、比較、總覽等 markdown 頁 | 由 LLM 撰寫 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| 規則文件（schema） | 規定 wiki 的結構和三種操作的流程 | 跟著使用者一起慢慢修改 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |

這裡的 schema 指的是一份規則文件，筆記舉的例子是 Claude Code 的 CLAUDE.md。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 三種操作

### 匯入（ingest）

流程是：放入新資料 → LLM 讀 → 跟使用者討論重點 → 寫摘要頁 → 更新索引和相關概念頁 → 在紀錄檔（log）記一筆。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

筆記提到一份資料可能影響 10–15 頁；作者個人喜歡一次匯入一份、全程參與。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

### 查詢（query）

LLM 先找相關頁面，讀完再回答並附引用。答案可以是 markdown、表格、投影片（筆記舉 Marp 為例）等形式。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

好的答案要存回 wiki，變成新頁面。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

### 檢查（lint）

定期檢查以下問題：矛盾、過時說法、沒有頁面連到的孤兒頁、重要概念缺少頁面、缺少交叉連結。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## index.md 和 log.md

| 檔案 | 內容 | 用途 | 來源 |
|---|---|---|---|
| index.md | 所有頁面加一行摘要，依類別分組 | 回答問題時先讀它，再進入頁面 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| log.md | 照時間只追加的 ingest、query、lint 紀錄，每筆用固定開頭 | 追蹤做過的事，方便搜尋 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |

作者說，在中等規模（約 100 份來源、幾百頁）下，靠 index.md 導覽就夠用，不用架基於嵌入（embedding）的 RAG。這個說法有規模前提，嵌入的介紹請看 [嵌入與向量資料庫](embeddings.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## ⚠️ 不同來源的說法

- Karpathy 的觀點：一般 RAG 每次提問才檢索原始文件片段，知識不會累積。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- AWS 頁面：RAG 的外部資料和向量要定期或即時更新，避免資料過時。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- Wikipedia 條目：RAG 流程包含索引（indexing），把資料轉成嵌入向量並存進向量資料庫。（來源：[S02](../sources/02_wikipedia_rag.md)）
- Anthropic 文章：情境式檢索在建索引之前，就先替每個塊加上一小段上下文說明，見 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- 本 wiki 的整理：後三項顯示 RAG 在提問前也可能有準備和更新資料的工作；這和 Karpathy 所說的「知識累積」是否是同一件事，這些筆記沒有直接討論，因此在此並列，不判定是否矛盾。（來源：[S01](../sources/01_aws_what_is_rag.md)）（來源：[S02](../sources/02_wikipedia_rag.md)）（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 接著讀

想對照一般 RAG 的步驟，請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
