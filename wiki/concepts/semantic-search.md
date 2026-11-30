---
title: 語意搜尋
type: concept
sources: [S01, S02, S03, S04, S05]
summary: 語意搜尋可以改善 RAG 的檢索結果，知識量很大時特別有用；本頁也介紹向量檢索的 top-K 做法、檢索問題與一個論文實例。
---

# 語意搜尋

## 和 RAG 的關係

語意搜尋（semantic search）可以讓 [RAG](rag-overview.md) 的檢索結果變好，知識量很大時特別有用。在這個說法裡，語意搜尋是用來提升檢索品質的方法，和 RAG 本身不是同一件事，兩者可以搭配使用。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 和關鍵字搜尋比較

傳統的關鍵字搜尋（keyword search）在知識密集的任務上，能得到的結果有限。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 它幫忙做什麼

語意搜尋工具會幫忙做知識庫準備，並依相關性排序段落，提升送進大型語言模型（LLM, Large Language Model）的內容品質。檢索在整個流程中的位置請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 取最相似的前 K 個塊

S04 筆記沒有使用「語意搜尋」這個詞；本 wiki 把其中的向量相似檢索放在這裡：基礎版 RAG（Naive RAG）用同一個嵌入模型（embedding model）把問題轉成向量，取最相似的前 K 個塊（top-K）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 檢索可能出什麼問題

基礎版 RAG 的檢索有精確度（precision）和召回率（recall）不夠的問題。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

| 筆記提到的狀況 | 白話說 | 來源 |
|---|---|---|
| 精確度不夠 | 找到不相關的塊 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 召回率不夠 | 漏掉關鍵資訊 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |

針對檢索前後的優化做法，請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 向量檢索的實例：DPR

S03 筆記沒有使用「語意搜尋」這個詞；本 wiki 把其中的稠密段落檢索器（DPR, Dense Passage Retriever）放在這裡，當作向量檢索的實例。它把問題和文件編碼成向量，論文用 FAISS 做向量搜尋。編碼細節請看 [嵌入與向量資料庫](embeddings.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

訓練時文件編碼器固定，只微調問題編碼器；檢索器和生成器一起訓練，不需要人工標註「哪篇文件該被找出來」。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 相關的檢索改進

關於向量搜尋漏掉關鍵字或精確字串時的做法，以及部分系統採用的額外排序步驟，請看 [混合搜尋](hybrid-search.md) 與 [重新排序](reranking.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）
