---
title: RAG 運作流程
type: concept
sources: [S01, S02, S03, S04, S05, S06]
summary: 比較不同來源對 RAG 流程步驟的劃分，說明基礎版的三階段、檢索前後優化、情境式檢索等新增步驟的位置，以 2020 年論文說明檢索器與生成器的銜接、訓練方式和兩種版本，並對照 LLM Wiki 整理知識的時機。
---

# RAG 運作流程

[RAG](rag-overview.md) 的運作可以分成四步：建立外部資料、檢索相關資訊、擴充提示、更新外部資料。這是 AWS 頁面的分法。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## ⚠️ 不同來源的說法

兩個來源都能整理成四步，但劃分和命名不同。（來源：[S01](../sources/01_aws_what_is_rag.md)）（來源：[S02](../sources/02_wikipedia_rag.md)）

- AWS 頁面：建立外部資料 → 檢索相關資訊 → 擴充提示 → 更新外部資料。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- Wikipedia 條目：索引（indexing）→ 檢索（retrieval）→ 增強（augmentation）→ 生成（generation）。（來源：[S02](../sources/02_wikipedia_rag.md)）
- Gao 等人的綜述：基礎版 RAG（Naive RAG）分成索引 → 檢索 → 生成三階段，把問題和文件塊組成提示的動作寫在生成階段。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

重新排序（reranking）放在哪個位置，寫法也不同。（來源：[S02](../sources/02_wikipedia_rag.md)）（來源：[S04](../sources/04_gao2023_rag_survey.md)）（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

- Wikipedia 條目的筆記：把重新排序列在生成階段。（來源：[S02](../sources/02_wikipedia_rag.md)）
- Gao 等人的綜述：把重新排序列為進階版 RAG（Advanced RAG）的檢索後（post-retrieval）優化。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- Anthropic 文章：先檢索很多塊，打分篩選後才把留下的塊交給大型語言模型；筆記沒有替它標示屬於哪個階段。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

關於重新訓練，AWS 頁面說整個做法不需要重新訓練模型。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Wikipedia 條目則說 RAG 只是減少、不是完全消除重新訓練的需要。（來源：[S02](../sources/02_wikipedia_rag.md)）

2020 年 Lewis 等人的論文中，檢索器和生成器有一起訓練；論文所說的「不用重新訓練」，指的是換文件索引來更新知識的時候。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

關於提問前做了多少整理，Karpathy 認為一般 RAG 每次提問才檢索原始文件片段、每次從頭拼湊，知識不會累積。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

其他筆記則記載了提問前的工作：建立索引（來源：[S02](../sources/02_wikipedia_rag.md)），以及在建索引之前替每個塊加上下文說明。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） 這些筆記沒有直接討論彼此，本 wiki 在此並列，不判定是否矛盾。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

以下各步驟先依 AWS 頁面的順序排列，再補上 Wikipedia 條目的內容。（來源：[S01](../sources/01_aws_what_is_rag.md)）（來源：[S02](../sources/02_wikipedia_rag.md)）

## 步驟 1：建立外部資料

外部資料的來源可以是應用程式介面（API, Application Programming Interface）、資料庫或文件庫。系統用嵌入模型（embedding model）把資料轉成數值向量（vector），再存進向量資料庫（vector database）。三者的分工請看 [嵌入與向量資料庫](embeddings.md)。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Wikipedia 條目把這個階段稱為索引（indexing）或嵌入：把資料轉成嵌入向量，存進向量資料庫。資料可以是非結構化文字，也可以是半結構化或結構化資料，例如知識圖譜（knowledge graph）。（來源：[S02](../sources/02_wikipedia_rag.md)）

把文件切成小段的做法稱為分塊，請看 [分塊](chunking.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 步驟 2：檢索相關資訊

使用者的問題也會轉成向量，拿去跟向量資料庫比對，找出相關內容。相關性是用向量數學算出來的；這份來源沒有說明具體算法。（來源：[S01](../sources/01_aws_what_is_rag.md)）

例子：員工問「我有幾天特休？」，系統會取回特休政策文件和這位員工的請假紀錄。（來源：[S01](../sources/01_aws_what_is_rag.md)）

收到問題後，由檢索器（retriever）選出最相關的文件。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 步驟 3：擴充提示（增強）

擴充提示（augment the prompt）是把檢索到的資料加進使用者的輸入，一起交給大型語言模型（LLM, Large Language Model）。提示（prompt）在這裡指交給模型的輸入內容；這一步會用到提示工程（prompt engineering）。（來源：[S01](../sources/01_aws_what_is_rag.md)）

整個做法不需要重新訓練模型，而是讓模型在回答前參考外部資料。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Wikipedia 條目稱這個階段為增強（augmentation）：用提示工程把檢索結果和原始問題一起放進 LLM 的輸入，也有人叫它提示填塞（prompt stuffing）。白話說，就是把找到的資料和問題一起交給模型。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 生成

在生成（generation）階段，LLM 根據問題和檢索到的文件產生答案。有些系統會再做 [重新排序](reranking.md)（re-ranking）。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 步驟 4：更新外部資料

文件和它們的向量要定期或即時更新，避免資料過時。這一步更新的是外部資料，不是重新訓練模型。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 基礎版 RAG 的三階段

基礎版 RAG 是最基本的流程，也叫「檢索—閱讀」（Retrieve-Read）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

| 階段 | 做什麼 | 來源 |
|---|---|---|
| 索引 | 清理文件、切塊、轉向量、存進向量資料庫 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 檢索 | 用同一個嵌入模型把問題轉向量，取最相似的前 K 個塊（top-K） | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 生成 | 把問題和塊組成提示，交給 LLM | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |

## 在檢索前後加優化

進階版 RAG 在檢索前（pre-retrieval）改善索引、改寫問題，在檢索後（post-retrieval）做重新排序、壓縮與篩選上下文（context）。各項做法與模組化版本請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 實例：Anthropic 文章加入的步驟

下表整理 Anthropic 文章提到的做法分別用在哪個時間點。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

| 時間點 | 做什麼 | 來源 |
|---|---|---|
| 建索引之前 | 替每個塊加一小段上下文說明，見 [情境式檢索](contextual-retrieval.md) | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 建索引 | 對加了上下文的塊做向量嵌入，並建 BM25 關鍵字索引 | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 查詢時：合併結果 | BM25 和向量各取前幾名，用排名融合（rank fusion）合併、去重，見 [混合搜尋](hybrid-search.md) | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |
| 查詢時：重新排序 | 先檢索很多塊（top 150），打分後只留 top 20 給 LLM，見 [重新排序](reranking.md) | （來源：[S05](../sources/05_anthropic_contextual_retrieval.md)） |

文章建議取前 20 個塊（top-20）比 top-10、top-5 好，同時要依自己的領域調整，自己跑評估（evals）。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 實例：2020 年論文的做法

### 檢索器和生成器怎麼銜接

| 部分 | 論文的做法 | 來源 |
|---|---|---|
| 外部文件索引 | 2018 年 12 月的 Wikipedia，切成段落 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |
| 檢索器（Retriever）：編碼 | 稠密段落檢索器（DPR, Dense Passage Retriever），用 BERT-base 把問題和文件編碼成向量 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |
| 檢索器：搜尋 | 用 FAISS 做向量搜尋 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |
| 生成器（Generator） | BART-large（約 4 億參數），把問題和檢索到的段落接在一起再生成答案 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |

### 訓練方式

檢索器和生成器一起做端到端訓練（end-to-end training），不需要人工標註「哪篇文件該被找出來」。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

檢索器有兩個編碼的部分：訓練時**文件編碼器固定**，**只微調問題編碼器**。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

### RAG-Sequence 和 RAG-Token

兩種版本的差別在於答案可以怎麼參考檢索到的文件；詞元（token）在這裡是指模型輸出的單位。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

| 版本 | 怎麼參考文件 | 來源 |
|---|---|---|
| RAG-Sequence | 整個答案用同一份檢索到的文件 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |
| RAG-Token | 每個輸出的詞元可以參考不同的文件 | （來源：[S03](../sources/03_lewis2020_rag_paper.md)） |

## 對照：整理知識的時機（Karpathy 的觀點）

下表對照一般 RAG 和 LLM Wiki 在什麼時候處理知識，完整說明請看 [LLM Wiki](llm-wiki.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

| 做法 | 整理知識的時機 | 來源 |
|---|---|---|
| 一般 RAG | 每次提問才檢索原始文件片段 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
| LLM Wiki | 匯入（ingest）新資料時就讀內容、更新相關頁面並標出矛盾 | （來源：[S06](../sources/06_karpathy_llm_wiki.md)） |
