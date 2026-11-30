---
title: RAG 的三種範式
type: concept
sources: [S02, S04]
summary: 說明基礎版、進階版、模組化三種 RAG 範式，以及基礎版的問題和檢索前後的優化。
---

# RAG 的三種範式

## 三種範式的關係

Gao 等人的綜述把 [RAG](rag-overview.md) 分成基礎版（Naive RAG）→ 進階版（Advanced RAG）→ 模組化（Modular RAG）三個階段，也稱為範式。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

| 範式 | 重點 | 來源 |
|---|---|---|
| 基礎版 | 最基本的流程：索引 → 檢索 → 生成 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 進階版 | 在檢索的前後加優化 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 模組化 | 把流程拆成可替換的模組 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |

## 基礎版 RAG

基礎版也叫「檢索—閱讀」（Retrieve-Read）。它先清理文件、切塊、轉成向量並存進向量資料庫（vector database）；接著用同一個嵌入模型（embedding model）把問題轉成向量，取最相似的前 K 個塊（top-K）；最後把問題和這些塊組成提示（prompt），交給大型語言模型（LLM, Large Language Model）生成。各步驟請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 基礎版的問題

| 面向 | 問題 | 來源 |
|---|---|---|
| 檢索 | 精確度（precision）和召回率（recall）不夠，會找到不相關的塊，或漏掉關鍵資訊 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 生成 | 可能產生檢索內容沒有支持的幻覺（hallucination） | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 增強 | 多個來源的資訊重複、零散 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 增強 | 單次檢索對複雜問題不夠 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 增強 | 模型可能只是照抄檢索內容 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |

## 進階版 RAG

### 檢索前的優化

檢索前（pre-retrieval）的一類做法是改善索引，包括滑動視窗（sliding window）、細粒度切分、加上元資料（metadata）。相關內容請看 [分塊](chunking.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

另一類做法是改寫問題，包括查詢改寫（query rewriting）與查詢擴展（query expansion）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

### 檢索後的優化

檢索後（post-retrieval）可以做 [重新排序](reranking.md)（reranking），把最相關的內容放在提示的重要位置。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

另外也可以壓縮與篩選上下文（context），避免塞太多內容。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 模組化 RAG

模組化 RAG 把流程拆成可替換的模組，筆記舉出的例子有搜尋（Search）、記憶（Memory）、負責選資料來源的路由（Routing），以及 RAG-Fusion。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

它也支援多輪檢索和自適應檢索（adaptive retrieval），後者的例子有 Self-RAG、FLARE。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## ⚠️ 不同來源的說法

- Gao 等人的綜述：重新排序屬於進階版 RAG 的檢索後優化。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- Wikipedia 條目的筆記：把重新排序列在生成階段，並說有些系統會做這一步。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 接著讀

想知道怎麼評估 RAG 系統，請看 [RAG 的評估](rag-evaluation.md)（內容未驗證：工具摘要，未對照原文）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
