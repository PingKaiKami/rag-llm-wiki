---
title: Retrieval-augmented generation (Wikipedia)
url: https://en.wikipedia.org/wiki/Retrieval-augmented_generation
type: 百科條目
read_on: 2026-11-30
---

# Wikipedia：Retrieval-augmented generation（我的閱讀筆記）

## 定義
RAG 讓 LLM 在回答前先從外部資料來源檢索資訊，並把新資訊放進回答。檢索到的文件是補充模型原本的訓練資料，所以模型能用到非公開、特定領域或比較新的資訊（例如公司內部資料）。主要好處：減少重新訓練的需要（省運算和錢），回答可以附來源讓人查證。

## 流程四階段
1. **索引 / 嵌入（indexing）**：把資料轉成嵌入向量，存進向量資料庫。可以是非結構化文字，也可以是半結構化或結構化資料（例如知識圖譜）。
2. **檢索（retrieval）**：收到問題後，檢索器（retriever）選出最相關的文件。
3. **增強（augmentation）**：用 prompt engineering 把檢索結果和原始問題一起放進 LLM 的輸入。也有人叫 prompt stuffing。
4. **生成（generation）**：LLM 根據問題和檢索到的文件產生答案。有些系統會再做 re-ranking。

## 改進方法
- **稠密向量 vs 稀疏向量**：稠密向量表達語意；稀疏向量表達用了哪些詞（大部分維度是 0）。兩者可以混用。大量資料時用近似最近鄰（ANN）搜尋加速。
- **分塊（chunking）**：把文件切小段。方法有固定長度、遞迴（依段落 / 句子切並設上限）、語意分塊。
- **分塊大小取捨**：小塊比較聚焦但可能缺少上下文；大塊保留上下文但會混入無關內容、佔掉輸入長度。相鄰塊重疊一點可以保持連續性。
- **混合搜尋（hybrid search）**：向量搜尋可能漏掉關鍵字（例如專有名詞），所以再加上傳統全文檢索，合併結果。
- 也有從模型端改的做法，例如 Retro 以檢索為前提重新設計模型，但要從頭訓練、成本高。

## 限制
- **RAG 不能完全防止幻覺**，LLM 還是可能在來源周圍編造內容。
- RAG 只是減少、不是完全消除重新訓練的需要。
- LLM 不一定知道自己資訊不足，可能在該說「不知道」時還是回答。
- 可能檢索到正確但有誤導性的來源、斷章取義、或混合新舊資訊（RAG poisoning 類問題）。

## 歷史
「retrieval-augmented generation」這個詞來自 2020 年 Lewis 等人的論文（NeurIPS 2020），之後成為廣泛使用的方法。
