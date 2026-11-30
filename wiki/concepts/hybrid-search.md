---
title: 混合搜尋
type: concept
sources: [S02, S05]
summary: 混合搜尋在向量搜尋之外加上關鍵字類的檢索並合併結果；本頁介紹傳統全文檢索，以及 BM25 加向量與排名融合的做法。
---

# 混合搜尋

## 要解決的問題

向量搜尋（vector search）可能漏掉關鍵字，例如專有名詞。（來源：[S02](../sources/02_wikipedia_rag.md)）

Anthropic 的文章也指出，向量擅長語意，但可能漏掉精確字串。例如查「Error code TS-999」，向量搜尋可能只找到一般錯誤碼的說明，BM25 可以直接命中。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 做法

混合搜尋（hybrid search）是在向量搜尋之外，再加上傳統全文檢索（full-text search），然後合併兩邊的結果。S02 筆記沒有說明合併的方式。（來源：[S02](../sources/02_wikipedia_rag.md)）

## BM25 加向量

BM25 是根據「字詞精確比對」的排序方法，建立在 TF-IDF 上；筆記沒有進一步說明 TF-IDF。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

Anthropic 文章的做法分成以下步驟。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

1. BM25 和向量搜尋各取前幾名。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
2. 用排名融合（rank fusion）把兩邊結果合併、去掉重複。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
3. 取前 K 個（top-K）放進提示（prompt），也就是交給模型的輸入內容。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

筆記沒有說明排名融合的計算方式。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 搭配情境式 BM25

BM25 索引也可以建在加了上下文說明的塊上，稱為情境式 BM25（Contextual BM25），請看 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 不要搞混

S02 筆記另外提到稠密向量與稀疏向量可以混用，但沒有說稀疏向量就等於傳統全文檢索。兩種向量的介紹請看 [嵌入與向量資料庫](embeddings.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

排名融合是合併 BM25 與向量搜尋的結果；[重新排序](reranking.md) 則是用模型替每個塊打相關性分數，兩者是不同的步驟。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 接著讀

檢索在整個流程中的位置請看 [RAG 運作流程](rag-pipeline.md)；其他檢索相關內容請看 [語意搜尋](semantic-search.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）
