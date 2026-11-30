---
title: Wikipedia：Retrieval-augmented generation
type: source
sources: [S02]
summary: 百科條目的閱讀筆記，涵蓋 RAG 的定義、四階段流程、檢索與分塊的改進方法、限制與名稱由來。
---

# Wikipedia：Retrieval-augmented generation

- 原始標題：Retrieval-augmented generation (Wikipedia)（來源：[S02](../sources/02_wikipedia_rag.md)）
- 網址：https://en.wikipedia.org/wiki/Retrieval-augmented_generation （來源：[S02](../sources/02_wikipedia_rag.md)）
- 類型：百科條目；閱讀日期：2026-11-30（來源：[S02](../sources/02_wikipedia_rag.md)）

## 定義與好處

檢索增強生成（RAG, Retrieval-Augmented Generation）讓大型語言模型（LLM, Large Language Model）在回答前先從外部資料來源檢索資訊，補充原本的訓練資料，因此能用到非公開、特定領域或較新的資訊。主要好處是減少重新訓練的需要（省運算和錢），回答也可以附來源讓人查證。（來源：[S02](../sources/02_wikipedia_rag.md)）

相關概念頁：[RAG 是什麼](../concepts/rag-overview.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 流程四階段

流程分成索引（indexing）、檢索（retrieval）、增強（augmentation）、生成（generation）四個階段；筆記在生成階段提到，有些系統會再做重新排序（re-ranking）。（來源：[S02](../sources/02_wikipedia_rag.md)）

相關概念頁：[RAG 運作流程](../concepts/rag-pipeline.md)、[重新排序](../concepts/reranking.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 改進方法

筆記提到稠密向量（dense vector）與稀疏向量（sparse vector）、近似最近鄰（ANN, Approximate Nearest Neighbor）搜尋、分塊（chunking），以及混合搜尋（hybrid search）。（來源：[S02](../sources/02_wikipedia_rag.md)）

相關概念頁：[嵌入與向量資料庫](../concepts/embeddings.md)、[分塊](../concepts/chunking.md)、[混合搜尋](../concepts/hybrid-search.md)、[語意搜尋](../concepts/semantic-search.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

### 模型端的做法：Retro

除了上述方法，也有從模型端改的做法，例如 Retro 以檢索為前提重新設計模型，但要從頭訓練、成本高。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 限制

- RAG 不能完全防止幻覺（hallucination），LLM 還是可能在來源周圍編造內容。（來源：[S02](../sources/02_wikipedia_rag.md)）
- RAG 只是減少、不是完全消除重新訓練的需要。（來源：[S02](../sources/02_wikipedia_rag.md)）
- LLM 不一定知道自己資訊不足，可能在該說「不知道」時還是回答。（來源：[S02](../sources/02_wikipedia_rag.md)）
- 可能檢索到正確但有誤導性的來源、斷章取義，或混合新舊資訊（RAG poisoning 類問題）。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 歷史

「retrieval-augmented generation」這個詞來自 2020 年 Lewis 等人的論文（NeurIPS 2020），之後成為廣泛使用的方法。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 本次未建立的頁面

這份筆記沒有可寫進 parametric-memory、rag-paradigms、rag-vs-fine-tuning、rag-evaluation、contextual-retrieval、llm-wiki 這幾頁的內容，所以本次沒有建立它們，等有相關來源再開。（來源：[S02](../sources/02_wikipedia_rag.md)）
