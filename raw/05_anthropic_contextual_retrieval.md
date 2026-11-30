---
title: Introducing Contextual Retrieval (Anthropic, 2024)
url: https://www.anthropic.com/news/contextual-retrieval
type: 技術部落格
read_on: 2026-11-30
---

# Anthropic：Contextual Retrieval（我的閱讀筆記）

發布日期 2024-09-19。

## 一般 RAG 切塊後會丟失上下文
RAG 會把知識庫切成小塊（通常幾百個 token 以內），轉成向量存起來，查詢時取最相近的塊。問題是單一塊可能少了關鍵資訊。
例子：問「ACME 公司 2023 Q2 營收成長多少？」，找到的塊只寫「公司營收比上一季成長 3%」——這句沒有說是哪家公司、哪一季，所以很難被正確找到或使用。

## Contextual Retrieval 的做法
在每個塊做嵌入、建 BM25 索引**之前**，先在塊前面加一小段說明（這塊在整份文件的哪裡、在講什麼）。上例會變成「這塊來自 ACME 公司 2023 Q2 的 SEC 文件，上一季營收 3.14 億美元；公司營收比上一季成長 3%」。
這段上下文是用 Claude 3 Haiku 自動產生的，通常 50–100 token。
- Contextual Embeddings：對加了上下文的塊做向量嵌入。
- Contextual BM25：對加了上下文的塊建 BM25 關鍵字索引。

## BM25 + 向量
- BM25 是根據「字詞精確比對」的排序方法（建立在 TF-IDF 上）。
- 向量擅長語意，但可能漏掉精確字串。例：查「Error code TS-999」，向量搜尋可能只找到一般錯誤碼的說明，BM25 可以直接命中。
- 做法：BM25 和向量各取前幾名，用 rank fusion 合併、去重，取 top-K 放進 prompt。

## Reranking（重新排序）
先檢索很多塊（文中取 top 150），再用 reranker 模型幫每塊打相關性分數，只留 top 20 給 LLM。會多一點延遲。

## 成效（失敗率 = top-20 裡找不到相關內容的比例）
- 基準：5.7%
- Contextual Embeddings：3.7%（降低 35%）
- Contextual Embeddings + Contextual BM25：2.9%（降低 49%）
- 再加 reranking：1.9%（降低 67%）

## 什麼時候不需要 RAG
知識庫小於 **20 萬 token（約 500 頁）**時，可以直接把整個知識庫放進 prompt，不用 RAG。搭配 prompt caching，延遲可降 2 倍以上、成本最多降 90%。

## 成本
用 prompt caching 一次產生所有上下文，大約每百萬文件 token 1.02 美元。

## 其他建議
取 top-20 比 top-10、top-5 好；要依自己的領域調整，自己跑評估（evals）。
