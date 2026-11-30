---
title: Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020)
url: https://arxiv.org/abs/2005.11401
type: 論文（NeurIPS 2020）
read_on: 2026-11-30
---

# Lewis et al. 2020 — 第一篇 RAG 論文（我的閱讀筆記）

作者：Patrick Lewis 等 12 人（Facebook AI Research、UCL、NYU）。NeurIPS 2020。

## 要解決的問題
預訓練語言模型把知識存在參數裡（**參數記憶 parametric memory**），問題是：很難擴充或修改、說不出答案從哪來、可能產生幻覺。論文提出把參數記憶和**非參數記憶（non-parametric memory，外部文件索引）**結合，用在需要大量知識的任務（knowledge-intensive tasks）。

## 架構
- 非參數記憶：2018 年 12 月的 Wikipedia，切成每段 100 個英文單字（words）的段落，共約 2100 萬份。
- 檢索器（Retriever）：DPR（Dense Passage Retriever），問題和文件都用 BERT-base 編碼成向量。訓練時文件編碼器固定，只微調問題編碼器。用 FAISS 做向量搜尋。
- 生成器（Generator）：BART-large（約 4 億參數），把問題和檢索到的段落接在一起再生成答案。
- 檢索器和生成器一起端到端訓練，不需要人工標註「哪篇文件該被找出來」。

## 兩種版本
- **RAG-Sequence**：整個答案用同一份檢索到的文件。
- **RAG-Token**：每個輸出的 token 可以參考不同的文件。

## 主要結果
- 開放領域問答：Natural Questions EM 約 44（RAG-Sequence 44.5、RAG-Token 44.1），比單純 DPR 的 41.5 高；論文說在三個開放領域 QA 任務上達到當時最佳。
- Jeopardy 題目生成的人工評估：認為 RAG 比 BART 更符合事實的比例 42.7%，認為 BART 比較符合事實的只有 7.1%。
- RAG 生成的內容比 BART 更多樣。

## 換索引就能更新知識（hot-swapping）
論文主張：只要**替換非參數記憶（換一個新的文件索引）**，就能更新模型的世界知識，不用重新訓練；純參數模型（BART、T5）則要重新訓練。
（下面數字是工具摘要，我沒有對到原文）用 2016 和 2018 兩個 Wikipedia 索引問「誰是某職位的人」，索引年份對的時候準確率約 70% / 68%，年份錯配時掉到 12% / 4%。

## 限制
- Wikipedia 本身不保證完全正確或沒有偏見。
- 有些任務會出現檢索崩潰（不管問什麼都找到同一篇），這部分是摘要內容，未驗證。
