---
title: 情境式檢索
type: concept
sources: [S05]
summary: 情境式檢索在建嵌入和 BM25 索引之前，先替每個塊加上一小段說明；本頁整理問題、做法與檢索失敗率的比較。
---

# 情境式檢索

## 要解決的問題

[RAG](rag-overview.md) 會把知識庫切成小塊，轉成向量（vector）存起來，查詢時取最相近的塊；問題是單一塊可能丟失上下文，少了關鍵資訊。切塊方法請看 [分塊](chunking.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

例子：問「ACME 公司 2023 Q2 營收成長多少？」，找到的塊只寫「公司營收比上一季成長 3%」，這句沒有說是哪家公司、哪一季，所以很難被正確找到或使用。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 做法

情境式檢索（Contextual Retrieval）是在建索引**之前**，先在每個塊前面加一小段說明，交代這塊在整份文件的哪裡、在講什麼。這段說明是自動產生的，通常 50–100 個詞元（token）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

上面的例子加上說明後，會變成「這塊來自 ACME 公司 2023 Q2 的 SEC 文件，上一季營收 3.14 億美元；公司營收比上一季成長 3%」。這是示範做法的例子，不是下面的成效比較數字。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 兩個組成部分

| 名稱 | 做什麼 | 來源 |
|---|---|---|
| 情境式嵌入（Contextual Embeddings） | 對加了上下文的塊做向量嵌入（embedding） | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 情境式 BM25（Contextual BM25） | 對加了上下文的塊建 BM25 關鍵字索引 | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |

BM25 是根據字詞精確比對的排序方法；它怎麼和向量搜尋搭配，請看 [混合搜尋](hybrid-search.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 成效比較

這裡的**檢索失敗率**是指前 20 個檢索結果（top-20）裡找不到相關內容的比例。它衡量的是檢索階段，不是大型語言模型（LLM, Large Language Model）最後答錯的比例。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

| 做法 | 檢索失敗率 | 降幅 | 來源 |
|---|---|---|---|
| 基準 | 5.7% | — | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 情境式嵌入 | 3.7% | 降低 35% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 情境式嵌入＋情境式 BM25 | 2.9% | 降低 49% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 再加 [重新排序](reranking.md)（reranking） | 1.9% | 降低 67% | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |

怎麼讀這張表：對照數字可以看出，降幅是各做法相對於基準 5.7% 的比例，不是少了幾十個百分點，三個降幅也不能相加。這是本 wiki 依表中數字所做的解讀。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

筆記沒有記錄這些數字所用的實驗資料集與測試條件；文章也建議要依自己的領域調整，自己跑評估，請看 [RAG 的評估](rag-evaluation.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 不要搞混時間點

加上下文發生在建索引之前；重新排序則是先檢索出很多塊之後，才替這些塊打分數。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 接著讀

這些步驟在整個流程中的位置請看 [RAG 運作流程](rag-pipeline.md)；情境式嵌入請看 [嵌入與向量資料庫](embeddings.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
