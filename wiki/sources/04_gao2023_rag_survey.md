---
title: Gao 等人 2023：Retrieval-Augmented Generation for Large Language Models: A Survey
type: source
sources: [S04]
summary: RAG 綜述論文的閱讀筆記，涵蓋三種範式、基礎版 RAG 的問題、RAG 與微調的取捨，以及未驗證的評估摘要。
---

# Gao 等人 2023：RAG 綜述

## 基本資料

這是一篇綜述論文，閱讀筆記日期為 2026-11-30，原文網址是 <https://arxiv.org/abs/2312.10997>。（來源：[S04](04_gao2023_rag_survey.md)）

## 定位

大型語言模型（LLM, Large Language Model）有幻覺（hallucination）、知識過時、推理不透明的問題，檢索增強生成（RAG, Retrieval-Augmented Generation）從外部資料庫檢索資訊來補強生成。詳見 [RAG 是什麼](../concepts/rag-overview.md)。（來源：[S04](04_gao2023_rag_survey.md)）

## 三種範式

作者把 RAG 分成三個階段（範式）：基礎版（Naive RAG）→ 進階版（Advanced RAG）→ 模組化（Modular RAG）。詳見 [RAG 的三種範式](../concepts/rag-paradigms.md)。（來源：[S04](04_gao2023_rag_survey.md)）

- **基礎版**：索引 → 檢索 → 生成，也叫「檢索—閱讀」（Retrieve-Read）。（來源：[S04](04_gao2023_rag_survey.md)）
- **進階版**：在檢索前後加優化，例如改善索引、改寫問題、重新排序（reranking）、壓縮與篩選上下文（context）。（來源：[S04](04_gao2023_rag_survey.md)）
- **模組化**：把流程拆成可替換的模組，也支援多輪檢索與自適應檢索；筆記舉出的名稱包括 RAG-Fusion、Self-RAG、FLARE。（來源：[S04](04_gao2023_rag_survey.md)）

流程各步驟另見 [RAG 運作流程](../concepts/rag-pipeline.md)、[分塊](../concepts/chunking.md)、[嵌入與向量資料庫](../concepts/embeddings.md) 和 [語意搜尋](../concepts/semantic-search.md)。（來源：[S04](04_gao2023_rag_survey.md)）

## 基礎版 RAG 的問題

- **檢索**：精確度（precision）和召回率（recall）不夠，會找到不相關的塊，或漏掉關鍵資訊。（來源：[S04](04_gao2023_rag_survey.md)）
- **生成**：可能產生檢索內容沒有支持的幻覺。（來源：[S04](04_gao2023_rag_survey.md)）
- **增強**：多個來源的資訊重複、零散；單次檢索對複雜問題不夠；模型可能只是照抄檢索內容。（來源：[S04](04_gao2023_rag_survey.md)）

## RAG 與微調

RAG 適合知識常變動的情境，微調（fine-tuning）能深度改變模型的行為和風格，兩者各有代價，也可以一起用。詳見 [RAG 與微調的比較](../concepts/rag-vs-fine-tuning.md)。（來源：[S04](04_gao2023_rag_survey.md)）

文中引用的研究指出：用無監督微調很難讓 LLM 學到新的事實知識，RAG 在舊知識和新知識上都表現較好。（來源：[S04](04_gao2023_rag_survey.md)）

## 評估（未驗證：工具摘要，未對照原文）

**未驗證**：品質面向包括上下文相關性（context relevance）、答案忠實度（faithfulness）、答案相關性（answer relevance）。詳見 [RAG 的評估](../concepts/rag-evaluation.md)。（來源：[S04](04_gao2023_rag_survey.md)）

**未驗證**：能力面向包括抗雜訊、拒答、資訊整合、反事實穩健性；工具有 RAGAS、ARES、TruLens。（來源：[S04](04_gao2023_rag_survey.md)）
