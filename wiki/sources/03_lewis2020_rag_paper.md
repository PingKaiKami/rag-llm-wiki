---
title: Lewis 等人 2020：Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
type: source
sources: [S03]
summary: 筆記標為第一篇 RAG 論文，結合參數記憶與外部文件索引，涵蓋架構、兩種版本、主要結果、換索引更新知識的主張與限制。
---

# Lewis 等人 2020：第一篇 RAG 論文

## 基本資料

- 論文名稱：Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 作者：Patrick Lewis 等 12 人（Facebook AI Research、UCL、NYU）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 類型：論文，發表於 NeurIPS 2020。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 網址：https://arxiv.org/abs/2005.11401 ，閱讀日期 2026-11-30。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 要解決的問題

預訓練語言模型（pre-trained language model）把知識存在模型參數裡，稱為參數記憶（parametric memory）。它的問題是很難擴充或修改知識、說不出答案從哪來、可能產生幻覺（hallucination）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

論文提出把參數記憶和非參數記憶（non-parametric memory，即外部文件索引）結合，用在需要大量知識的知識密集任務（knowledge-intensive tasks）。詳見 [參數記憶與非參數記憶](../concepts/parametric-memory.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 架構

- **非參數記憶**：2018 年 12 月的 Wikipedia，切成每段 100 個英文單字（words）的段落，共約 2100 萬份。相關頁面：[分塊](../concepts/chunking.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **檢索器（Retriever）**：使用稠密段落檢索器（DPR, Dense Passage Retriever），問題和文件都用 BERT-base 編碼成向量，並用 FAISS 做向量搜尋。相關頁面：[嵌入與向量資料庫](../concepts/embeddings.md)、[語意搜尋](../concepts/semantic-search.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **生成器（Generator）**：使用 BART-large（約 4 億參數），把問題和檢索到的段落接在一起再生成答案。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **訓練方式**：檢索器和生成器一起做端到端訓練（end-to-end training），不需要人工標註「哪篇文件該被找出來」；訓練時文件編碼器固定，只微調問題編碼器。相關頁面：[RAG 運作流程](../concepts/rag-pipeline.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 兩種版本

- **RAG-Sequence**：整個答案用同一份檢索到的文件。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **RAG-Token**：每個輸出的詞元（token）可以參考不同的文件。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 主要結果

- 開放領域問答（open-domain question answering）：Natural Questions 的 EM 分數約 44（RAG-Sequence 44.5、RAG-Token 44.1），比單純 DPR 的 41.5 高；筆記沒有說明 EM 的定義。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 論文說在三個開放領域問答任務上達到當時最佳。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- Jeopardy 題目生成的人工評估：認為 RAG 比 BART 更符合事實的比例是 42.7%，認為 BART 比較符合事實的只有 7.1%。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- RAG 生成的內容比 BART 更多樣。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 換索引就能更新知識

論文主張：只要替換非參數記憶（換一個新的文件索引），也就是熱替換（hot-swapping），就能更新模型的世界知識，不用重新訓練；純參數模型（BART、T5）則要重新訓練。相關頁面：[RAG 是什麼](../concepts/rag-overview.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

**未驗證**（工具摘要，筆記沒有對到原文）：用 2016 和 2018 兩個 Wikipedia 索引問「誰是某職位的人」，索引年份對的時候準確率約 70% / 68%，年份錯配時掉到 12% / 4%。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 限制

- Wikipedia 本身不保證完全正確或沒有偏見。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **未驗證**（摘要內容）：有些任務會出現檢索崩潰，也就是不管問什麼都找到同一篇。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 本次 ingest 的範圍

這份筆記沒有 rag-paradigms、rag-vs-fine-tuning、rag-evaluation、contextual-retrieval、llm-wiki 這幾個主題的內容，所以本次沒有建立這些頁面；[混合搜尋](../concepts/hybrid-search.md) 與 [重新排序](../concepts/reranking.md) 也沒有可新增的內容，維持原樣。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
