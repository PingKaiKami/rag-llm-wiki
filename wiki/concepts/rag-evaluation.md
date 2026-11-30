---
title: RAG 的評估
type: concept
sources: [S04, S05]
summary: 整理 RAG 評估的品質面向、能力面向與工具名稱（這三部分未驗證：工具摘要，未對照原文），以及檢索失敗率的定義和依自己領域做評估的建議。
---

# RAG 的評估

## 注意：本頁部分內容未驗證

**未驗證：工具摘要，未對照原文。** 本頁「品質面向」「能力面向」「工具」三節來自 S04 筆記中尚未對照原文的段落，主題是如何評估 [RAG](rag-overview.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 品質面向（未驗證）

筆記列出以下名稱，沒有說明定義或算法。（未驗證：工具摘要，未對照原文）（來源：[S04](../sources/04_gao2023_rag_survey.md)）

- **上下文相關性（context relevance）**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **答案忠實度（faithfulness）**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **答案相關性（answer relevance）**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 能力面向（未驗證）

- **抗雜訊**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **拒答**：資料裡沒有答案時要說不知道。（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **資訊整合**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **反事實穩健性**（未驗證）（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 工具（未驗證）

筆記列出的評估工具有 RAGAS、ARES、TruLens。（未驗證：工具摘要，未對照原文）（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 檢索失敗率

Anthropic 的文章用**檢索失敗率**比較不同做法，定義是前 20 個檢索結果（top-20）裡找不到相關內容的比例。它看的是檢索階段，不是模型最後答錯的比例。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

各做法的比較數字請看 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 依自己的領域做評估

文章建議要依自己的領域調整做法，並自己跑評估（evals）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 接著讀

各種 RAG 做法請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
