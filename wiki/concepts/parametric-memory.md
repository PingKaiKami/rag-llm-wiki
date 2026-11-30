---
title: 參數記憶與非參數記憶
type: concept
sources: [S03]
summary: 參數記憶是存在模型參數裡的知識，非參數記憶是外部文件索引；RAG 論文把兩者結合，並主張換索引就能更新知識。
---

# 參數記憶與非參數記憶

## 兩個名詞怎麼分

| 名稱 | 白話說法 | 來源 |
|---|---|---|
| 參數記憶（parametric memory） | 存在模型參數裡的知識 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |
| 非參數記憶（non-parametric memory） | 放在模型外部的文件索引 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |

## 只靠參數記憶的問題

預訓練語言模型（pre-trained language model）把知識存在參數裡，很難擴充或修改知識、說不出答案從哪來，也可能產生幻覺（hallucination）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 把兩種記憶結合

Lewis 等人在 2020 年的 [RAG](rag-overview.md) 論文提出把兩種記憶結合，用在需要大量知識的知識密集任務（knowledge-intensive tasks）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

論文的非參數記憶是 2018 年 12 月的 Wikipedia 段落索引；生成答案的部分是 BART-large（約 4 億參數），它會把問題和檢索到的段落接在一起再生成答案。完整架構請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 換索引更新知識

論文主張：只要替換非參數記憶，也就是換一個新的文件索引，就能更新模型的世界知識，不用重新訓練。這稱為熱替換（hot-swapping）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

相對地，論文指出純參數模型（BART、T5）要更新知識則需要重新訓練。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 限制

論文使用的 Wikipedia 本身不保證完全正確或沒有偏見。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
