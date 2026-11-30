---
title: 分塊
type: concept
sources: [S02, S03, S04, S05]
summary: 分塊是把文件切成小段，本頁整理常見切法、大小取捨、重疊、索引優化、切塊後丟失上下文的問題，以及一個論文實例。
---

# 分塊

## 什麼是分塊

分塊（chunking）是把文件切成小段。它是改進 [RAG](rag-overview.md) 的方法之一。（來源：[S02](../sources/02_wikipedia_rag.md)）

在基礎版 RAG（Naive RAG）中，切塊是索引（indexing）階段的一步，這個階段包括清理文件、切塊、轉向量、存進向量資料庫。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 常見切法

- **固定長度分塊（fixed-length chunking）**：依固定的長度切。（來源：[S02](../sources/02_wikipedia_rag.md)）
- **遞迴分塊（recursive chunking）**：依段落或句子切，並設定長度上限。（來源：[S02](../sources/02_wikipedia_rag.md)）
- **語意分塊（semantic chunking）**：筆記只列出名稱，沒有說明切法。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 大小怎麼取捨

| 分塊大小 | 優點 | 缺點 | 來源 |
|---|---|---|---|
| 小塊 | 比較聚焦 | 可能缺少上下文 | （來源：[S02](../sources/02_wikipedia_rag.md)） |
| 大塊 | 保留上下文 | 會混入無關內容、佔掉輸入長度 | （來源：[S02](../sources/02_wikipedia_rag.md)） |

## 切塊後丟失上下文

Anthropic 的文章提到，RAG 切出的小塊通常在幾百個詞元（token）以內，單一塊可能少了關鍵資訊。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

例子：問「ACME 公司 2023 Q2 營收成長多少？」，找到的塊只寫「公司營收比上一季成長 3%」，這句沒有說是哪家公司、哪一季，所以很難被正確找到或使用。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

文章的解法是在建索引前，先替每個塊加一小段說明，請看 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 重疊

讓相鄰的塊重疊一點，可以保持內容的連續性。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 索引優化

進階版 RAG（Advanced RAG）在檢索前（pre-retrieval）改善索引，筆記列出以下做法，但沒有進一步說明各自的運作方式。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

- **滑動視窗（sliding window）**（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **細粒度切分（fine-grained segmentation）**（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **加上元資料（metadata）**（來源：[S04](../sources/04_gao2023_rag_survey.md)）

這些做法在整套流程中的位置請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 實例：2020 年論文的切法

Lewis 等人的 RAG 論文把 2018 年 12 月的 Wikipedia 切成每段 100 個英文單字（words）的段落，共約 2100 萬份。這是該論文的設定，筆記沒有說它是通用的建議大小。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 接著讀

切好的資料如何轉成向量並存放，請看 [嵌入與向量資料庫](embeddings.md)；整體步驟請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）
