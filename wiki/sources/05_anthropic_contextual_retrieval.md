---
title: Anthropic 2024：Introducing Contextual Retrieval
type: source
sources: [S05]
summary: Anthropic 技術部落格的閱讀筆記，涵蓋切塊丟失上下文的問題、情境式檢索、BM25 加向量、重新排序、檢索失敗率、不需要 RAG 的情況與成本。
---

# Anthropic 2024：Introducing Contextual Retrieval

## 基本資料

這是 Anthropic 的技術部落格文章，發布日期 2024-09-19，閱讀日期 2026-11-30，網址是 <https://www.anthropic.com/news/contextual-retrieval>。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 要解決的問題

RAG（檢索增強生成, Retrieval-Augmented Generation）會把知識庫切成小塊（通常幾百個詞元（token）以內），轉成向量（vector）存起來，查詢時取最相近的塊；問題是單一塊可能少了關鍵資訊。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

例子：問「ACME 公司 2023 Q2 營收成長多少？」，找到的塊只寫「公司營收比上一季成長 3%」，這句沒有說是哪家公司、哪一季，所以很難被正確找到或使用。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 情境式檢索的做法

情境式檢索（Contextual Retrieval）在每個塊做嵌入（embedding）、建 BM25 索引**之前**，先在塊前面加一小段說明，交代這塊在整份文件的哪裡、在講什麼。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

上面的例子會變成「這塊來自 ACME 公司 2023 Q2 的 SEC 文件，上一季營收 3.14 億美元；公司營收比上一季成長 3%」。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

這段上下文是用 Claude 3 Haiku 自動產生的，通常 50–100 token。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

- **情境式嵌入（Contextual Embeddings）**：對加了上下文的塊做向量嵌入。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- **情境式 BM25（Contextual BM25）**：對加了上下文的塊建 BM25 關鍵字索引。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## BM25 加向量

BM25 是根據「字詞精確比對」的排序方法，建立在 TF-IDF 上；筆記沒有進一步說明 TF-IDF。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

向量擅長語意，但可能漏掉精確字串。例如查「Error code TS-999」，向量搜尋可能只找到一般錯誤碼的說明，BM25 可以直接命中。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

做法是 BM25 和向量各取前幾名，用排名融合（rank fusion）合併、去重，取前 K 個（top-K）放進提示（prompt）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 重新排序

重新排序（reranking）是先檢索很多塊（文中取 top 150），再用重新排序模型（reranker）幫每塊打相關性分數，只留 top 20 給大型語言模型（LLM, Large Language Model）；代價是會多一點延遲。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 成效

這裡的失敗率是指 top-20 裡找不到相關內容的比例。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

| 做法 | 失敗率 | 筆記記的降幅 | 來源 |
|---|---|---|---|
| 基準 | 5.7% | — | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 情境式嵌入 | 3.7% | 降低 35% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 情境式嵌入＋情境式 BM25 | 2.9% | 降低 49% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 再加重新排序 | 1.9% | 降低 67% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |

## 什麼時候不需要 RAG

文章指出，知識庫小於 **20 萬 token（約 500 頁）**時，可以直接把整個知識庫放進提示，不用 RAG。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

搭配提示快取（prompt caching），延遲可降 2 倍以上、成本最多降 90%。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 產生上下文的成本

用提示快取一次產生所有上下文，大約每百萬文件 token 1.02 美元。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 其他建議

取 top-20 比 top-10、top-5 好；要依自己的領域調整，自己跑評估（evals）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 影響的概念頁

- [情境式檢索](../concepts/contextual-retrieval.md)：核心做法與成效。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [混合搜尋](../concepts/hybrid-search.md)：BM25 加向量與排名融合。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [重新排序](../concepts/reranking.md)：做法與延遲代價。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [分塊](../concepts/chunking.md)：切塊後丟失上下文。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [RAG 運作流程](../concepts/rag-pipeline.md)：新增步驟在流程中的位置。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [嵌入與向量資料庫](../concepts/embeddings.md)：情境式嵌入。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [語意搜尋](../concepts/semantic-search.md)：向量搜尋可能漏掉精確字串。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [RAG 的評估](../concepts/rag-evaluation.md)：檢索失敗率與自行評估的建議。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
- [RAG 是什麼](../concepts/rag-overview.md)：什麼時候不一定需要 RAG。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
