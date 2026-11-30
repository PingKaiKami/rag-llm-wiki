---
title: 重新排序
type: concept
sources: [S02, S04, S05]
summary: 重新排序是 RAG 系統額外做的排序處理；本頁介紹先多取、再用模型打分篩選的做法、延遲代價，以及各來源對它位置的不同寫法。
---

# 重新排序

## 基本概念

重新排序（re-ranking，也寫作 reranking）是有些 [RAG](rag-overview.md) 系統會額外做的處理，S02 筆記把它列在生成（generation）階段底下。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 做法

Anthropic 文章的做法如下。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

1. 先檢索很多塊，文中取前 150 個（top 150）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
2. 用重新排序模型（reranker）幫每個塊打相關性分數。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
3. 只留前 20 個（top 20）給大型語言模型（LLM, Large Language Model）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 效果與代價

文章中，在情境式嵌入與情境式 BM25 之上再加重新排序，檢索失敗率進一步下降；完整數字請看 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

代價是會多一點延遲。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 和排名融合的差別

排名融合（rank fusion）是把 BM25 與向量搜尋的結果合併、去重；重新排序是用模型替每個塊打分數。排名融合請看 [混合搜尋](hybrid-search.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## ⚠️ 不同來源的說法

- Wikipedia 條目的筆記：把重新排序列在生成階段。（來源：[S02](../sources/02_wikipedia_rag.md)）
- Gao 等人的綜述：把重新排序列為進階版 RAG（Advanced RAG）的檢索後（post-retrieval）優化。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- Anthropic 文章：描述為先檢索很多塊，打分篩選後才把留下的塊交給 LLM；筆記沒有替它標示屬於哪個階段。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 還不清楚的事

S05 筆記沒有說明重新排序模型內部怎麼計算分數。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 接著讀

整個流程的說明請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）
