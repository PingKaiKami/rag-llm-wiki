---
title: 嵌入與向量資料庫
type: concept
sources: [S01, S02, S03, S04, S05, S06]
summary: 嵌入模型把資料轉成數值向量，向量資料庫負責存放；本頁也介紹稠密向量、稀疏向量、近似最近鄰搜尋、情境式嵌入、論文中的向量編碼與搜尋實例，以及 Karpathy 對何時不必架嵌入檢索的看法。
---

# 嵌入與向量資料庫

## 三個名詞怎麼分

- **嵌入模型（embedding model）**：負責把資料轉成數值向量。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- **向量（vector）**：資料轉換後得到的數值表示。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- **向量資料庫（vector database）**：負責存放這些向量。（來源：[S01](../sources/01_aws_what_is_rag.md)）

在 RAG 流程中，嵌入模型用在把資料轉成向量；大型語言模型（LLM, Large Language Model）則是接收加入了檢索資料的輸入，兩者的角色不同。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 哪些資料可以建索引

索引（indexing）是把資料轉成嵌入向量並存進向量資料庫。資料可以是非結構化文字，也可以是半結構化或結構化資料，例如知識圖譜（knowledge graph）。（來源：[S02](../sources/02_wikipedia_rag.md)）

在基礎版 RAG（Naive RAG）中，文件要先清理、切塊，再轉成向量存進向量資料庫。切塊方法請看 [分塊](chunking.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 情境式嵌入

情境式嵌入（Contextual Embeddings）是先在塊前面加一小段上下文說明，再對加了說明的塊做向量嵌入（embedding）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

例如只寫「公司營收比上一季成長 3%」的塊，會先補上它來自 ACME 公司 2023 Q2 文件等資訊，再做嵌入。完整例子與成效請看 [情境式檢索](contextual-retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 稠密向量與稀疏向量

- **稠密向量（dense vector）**：表達語意。（來源：[S02](../sources/02_wikipedia_rag.md)）
- **稀疏向量（sparse vector）**：表達用了哪些詞，大部分維度（dimension）是 0。（來源：[S02](../sources/02_wikipedia_rag.md)）

兩種向量可以混用。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 在檢索時怎麼用

使用者的問題也會轉成向量，再跟向量資料庫比對，找出相關內容。相關性是用向量數學算出來的；這份來源沒有說明具體算法。（來源：[S01](../sources/01_aws_what_is_rag.md)）

例如員工問「我有幾天特休？」，系統會取回特休政策文件和他的請假紀錄。（來源：[S01](../sources/01_aws_what_is_rag.md)）

基礎版 RAG 用**同一個嵌入模型**把問題轉成向量（和處理文件塊的是同一個），再取最相似的前 K 個塊（top-K）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

資料量很大時，可以用近似最近鄰（ANN, Approximate Nearest Neighbor）搜尋來加速；筆記沒有說明它的運作方式。（來源：[S02](../sources/02_wikipedia_rag.md)）

向量搜尋可能漏掉關鍵字，改進做法請看 [混合搜尋](hybrid-search.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 什麼時候不一定要架嵌入檢索（Karpathy 的看法）

Karpathy 在 LLM Wiki 的做法中，用 index.md（列出所有頁面加一行摘要的目錄）導覽：回答問題時先讀目錄，再進入頁面。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

作者說在**中等規模（約 100 份來源、幾百頁）**下，這樣就夠用，不用架基於嵌入的 RAG。這是作者針對這個規模的說法，不能解讀成任何規模都不需要嵌入。完整做法請看 [LLM Wiki](llm-wiki.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 實例：2020 年論文的編碼與搜尋

Lewis 等人的 RAG 論文使用稠密段落檢索器（DPR, Dense Passage Retriever），問題和文件都用 BERT-base 編碼成向量。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

向量搜尋使用 FAISS；筆記只說明它的這個用途，沒有把它稱為向量資料庫。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## ⚠️ 不同來源的說法

- Gao 等人的綜述描述基礎版 RAG 時說，問題用同一個嵌入模型轉成向量。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- Lewis 等人的論文中，檢索器有問題和文件兩個編碼的部分，訓練時文件編碼器固定，只微調問題編碼器。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 兩份筆記都沒有說明這兩種描述之間的關係，本 wiki 在此並列，不判定是否矛盾。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 資料要保持更新

文件和它們的向量要定期或即時更新，避免資料過時。完整步驟請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S01](../sources/01_aws_what_is_rag.md)）
