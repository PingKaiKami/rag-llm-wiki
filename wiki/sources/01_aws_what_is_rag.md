---
title: AWS：什麼是 RAG？
type: source
sources: [S01]
summary: AWS 的 RAG 入門說明，涵蓋定義、LLM 已知問題、四個好處、運作四步驟，以及 RAG 與語意搜尋的關係。
---

# AWS：什麼是 RAG？

## 資料資訊

原始網頁是 [What is RAG? (AWS)](https://aws.amazon.com/what-is/retrieval-augmented-generation/)，類型為入門說明網頁，閱讀日期 2026-11-30。本頁整理自改寫過的閱讀筆記，不是原文。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 摘要

- 檢索增強生成（RAG, Retrieval-Augmented Generation）讓大型語言模型（LLM, Large Language Model）在回答前先參考權威的外部知識庫，而且不用重新訓練模型。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- 需要 RAG 的理由包括：LLM 可能給出錯誤、過時或籠統的資訊，可能引用非權威來源、混淆術語，而且知識有截止日期。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- AWS 頁面列出四個好處：成本效益、資訊較新、提升信任、開發者有更多控制權。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- 運作分四步：建立外部資料、檢索相關資訊、擴充提示、更新外部資料。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- 語意搜尋（semantic search）可以改善 RAG 的檢索結果，知識量很大時特別有用。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 影響的概念頁

- [RAG 是什麼](../concepts/rag-overview.md)：定義、為什麼需要 RAG、好處與限制。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- [RAG 運作流程](../concepts/rag-pipeline.md)：四個步驟與特休查詢例子。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- [嵌入與向量資料庫](../concepts/embeddings.md)：嵌入模型、向量、向量資料庫的分工。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- [語意搜尋](../concepts/semantic-search.md)：語意搜尋與 RAG 的關係。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 本次未建立的頁面

分塊、參數記憶、RAG 典範、RAG 與微調比較、RAG 評估、脈絡檢索、混合搜尋、重新排序、LLM Wiki 這幾個主題，本篇筆記沒有可寫的內容，所以這次沒有建頁，也沒有加連結；等有對應來源時再建立。（來源：[S01](../sources/01_aws_what_is_rag.md)）
