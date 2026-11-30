---
title: RAG 是什麼
type: concept
sources: [S01, S02, S03, S04, S05, S06]
summary: RAG 讓大型語言模型回答前先參考外部資料；本頁說明為什麼需要它、好處、研究起點、適用情況、限制與名稱由來，並簡述 Karpathy 對知識累積的觀點。
---

# RAG 是什麼

## 定義

檢索增強生成（RAG, Retrieval-Augmented Generation）是讓大型語言模型（LLM, Large Language Model）在回答之前，先去參考一個權威的外部知識庫，藉此接入特定領域或公司內部的知識，而且**不用重新訓練模型**。（來源：[S01](../sources/01_aws_what_is_rag.md)）

AWS 頁面的說法是，這是一種成本較低、讓 LLM 輸出保持相關、準確、有用的方法。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Wikipedia 條目的描述是：LLM 在回答前先從外部資料來源檢索（retrieve）資訊，並把新資訊放進回答。檢索到的文件用來補充模型原本的訓練資料，所以模型能用到非公開、特定領域或比較新的資訊，例如公司內部資料。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 為什麼需要 RAG

LLM 有以下已知問題：（來源：[S01](../sources/01_aws_what_is_rag.md)）

1. 沒有答案時，仍可能給出錯誤資訊。（來源：[S01](../sources/01_aws_what_is_rag.md)）
2. 使用者需要具體、最新的答案時，可能給出過時或籠統的資訊。（來源：[S01](../sources/01_aws_what_is_rag.md)）
3. 回答可能來自非權威來源。（來源：[S01](../sources/01_aws_what_is_rag.md)）
4. 不同的訓練來源把同一個詞用在不同東西上，造成術語混淆。（來源：[S01](../sources/01_aws_what_is_rag.md)）

另外，LLM 的訓練資料是靜態的，所以它的知識有截止日期。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Gao 等人 2023 年的綜述則點出三個問題：幻覺（hallucination）、知識過時、推理不透明；RAG 從外部資料庫檢索資訊來補強生成。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

### 比喻：過度熱心的新進員工

LLM 像一個「過度熱心的新進員工」：不去了解最新狀況，但每個問題都很有自信地回答，這會傷害使用者的信任。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 研究起點：2020 年的論文

筆記中標為「第一篇 RAG 論文」的是 Lewis 等人的研究（NeurIPS 2020）。它指出預訓練語言模型（pre-trained language model）把知識存在參數裡，很難擴充或修改知識、說不出答案從哪來，也可能產生幻覺（hallucination）。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

論文的想法是把模型參數裡的知識，和模型外部的文件索引結合起來，用在需要大量知識的任務。這兩種知識的分別請看 [參數記憶與非參數記憶](parametric-memory.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

### 代表性實驗結果

在開放領域問答的 Natural Questions 上，EM 分數是 RAG-Sequence 44.5、RAG-Token 44.1，高於單純使用稠密段落檢索器（DPR, Dense Passage Retriever）的 41.5；筆記沒有說明 EM 的定義。兩種 RAG 版本的差別請看 [RAG 運作流程](rag-pipeline.md)。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

在 Jeopardy 題目生成的人工評估中，認為 RAG 比 BART 更符合事實的比例是 42.7%，認為 BART 比較符合事實的是 7.1%。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 好處（AWS 頁面的說法）

以下四點是 AWS 頁面列出的好處，筆記沒有附上數據。（來源：[S01](../sources/01_aws_what_is_rag.md)）

1. **成本效益**：重新訓練基礎模型（foundation model）很貴，用 RAG 引入新資料比較便宜。（來源：[S01](../sources/01_aws_what_is_rag.md)）
2. **資訊較新**：可以接上最新的研究、統計、新聞，甚至即時來源。（來源：[S01](../sources/01_aws_what_is_rag.md)）
3. **提升信任**：可以附上來源或引用，使用者能自己去查原文。（來源：[S01](../sources/01_aws_what_is_rag.md)）
4. **開發者有更多控制權**：可以更換資訊來源、依權限限制敏感資料，並在模型引用錯來源時除錯。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 好處（Wikipedia 條目的說法）

主要好處是減少重新訓練的需要（省運算和錢），而且回答可以附來源讓人查證。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 換索引更新知識（論文的主張）

Lewis 等人主張：只要換一個新的文件索引，就能更新模型的世界知識，不用重新訓練，這稱為熱替換（hot-swapping）；純參數模型（BART、T5）則要重新訓練。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

## 什麼時候不一定需要 RAG（Anthropic 2024 年文章的建議）

Anthropic 在 2024-09-19 發布的文章建議：知識庫小於 20 萬個詞元（token），約 500 頁時，可以直接把整個知識庫放進提示（prompt），也就是交給模型的輸入內容，不用 RAG。這是該文章的建議，不是通則。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

文章提到這種做法可以搭配提示快取（prompt caching）來降低延遲和成本；具體降幅記在 [來源摘要頁](../sources/05_anthropic_contextual_retrieval.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

## 知識會不會累積（Karpathy 的觀點）

Karpathy 認為，一般 RAG 是每次提問才去檢索原始文件片段，每次都從頭拼湊，知識不會累積。他提出的另一種做法是讓 LLM 持續維護一個會累積的 wiki，詳細比較請看 [LLM Wiki](llm-wiki.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）

## 三種範式與微調比較

綜述把 RAG 分成基礎版（Naive RAG）、進階版（Advanced RAG）、模組化（Modular RAG）三種範式，請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

RAG 和微調（fine-tuning）要依情境取捨，而且兩者可以一起用，請看 [RAG 與微調的比較](rag-vs-fine-tuning.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## ⚠️ 不同來源的說法

- AWS 頁面：RAG 接入外部知識時**不用重新訓練模型**。（來源：[S01](../sources/01_aws_what_is_rag.md)）
- Wikipedia 條目：RAG 是**減少**重新訓練的需要，並沒有完全消除。（來源：[S02](../sources/02_wikipedia_rag.md)）
- Lewis 等人的論文：**換文件索引來更新知識**時不用重新訓練。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 同一篇論文在建立模型時，檢索器和生成器有一起做端到端訓練（end-to-end training），所以上一點不能理解成整個方法完全沒有訓練。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- 關於知識累積：Karpathy 認為一般 RAG 的知識不會累積。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
- AWS 頁面則提到 RAG 的外部資料和向量要定期或即時更新。兩份筆記沒有直接討論彼此，更新資料是否算是知識累積，本 wiki 不下判定。（來源：[S01](../sources/01_aws_what_is_rag.md)）

## 限制

AWS 頁面提到，開發者可以在模型引用錯來源時除錯。由這句話可以推得：引用仍然可能出錯，所以「附了來源」不代表答案一定正確。這是本 wiki 的推論，不是原筆記直接寫出的結論。（來源：[S01](../sources/01_aws_what_is_rag.md)）

Wikipedia 條目列出以下限制：（來源：[S02](../sources/02_wikipedia_rag.md)）

1. **不能完全防止幻覺（hallucination）**：LLM 還是可能在來源周圍編造內容。（來源：[S02](../sources/02_wikipedia_rag.md)）
2. **仍可能需要重新訓練**：RAG 只是減少、不是完全消除這個需要。（來源：[S02](../sources/02_wikipedia_rag.md)）
3. **不一定知道自己資訊不足**：LLM 可能在該說「不知道」時還是回答。（來源：[S02](../sources/02_wikipedia_rag.md)）
4. **檢索內容可能帶來問題**：可能檢索到正確但有誤導性的來源、斷章取義，或混合新舊資訊（筆記稱這是 RAG poisoning 類問題）。（來源：[S02](../sources/02_wikipedia_rag.md)）

S03 筆記另外記下以下限制：（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

- **外部資料本身可能有問題**：論文使用的 Wikipedia 不保證完全正確或沒有偏見。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）
- **檢索崩潰（未驗證，摘要內容）**：有些任務會出現不管問什麼都找到同一篇的情況。（來源：[S03](../sources/03_lewis2020_rag_paper.md)）

S04 筆記提到以下限制：（來源：[S04](../sources/04_gao2023_rag_survey.md)）

- **延遲比較高**：這是綜述在比較 RAG 與微調時提到的 RAG 缺點。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **基礎版 RAG 仍有檢索與生成問題**：例如漏掉關鍵資訊，或生成檢索內容沒有支持的幻覺；完整整理請看 [RAG 的三種範式](rag-paradigms.md)。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 歷史

「retrieval-augmented generation」這個詞來自 2020 年 Lewis 等人的論文（發表於 NeurIPS 2020），之後成為廣泛使用的方法。（來源：[S02](../sources/02_wikipedia_rag.md)）

## 接著讀

想知道 RAG 實際怎麼運作，請看 [RAG 運作流程](rag-pipeline.md)；想了解怎麼改善檢索結果，請看 [語意搜尋](semantic-search.md)。（來源：[S01](../sources/01_aws_what_is_rag.md)）

其他改善方法請看 [分塊](chunking.md)、[混合搜尋](hybrid-search.md)。（來源：[S02](../sources/02_wikipedia_rag.md)）

想了解如何替分塊補上下文，以及檢索後如何再篩選，請看 [情境式檢索](contextual-retrieval.md) 與 [重新排序](reranking.md)。（來源：[S05](../sources/05_anthropic_contextual_retrieval.md)）

想知道可以從哪些面向評估 RAG，請看 [RAG 的評估](rag-evaluation.md)（其中來自 S04 的面向與工具未驗證：工具摘要，未對照原文）。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

想認識另一種整理知識的方式，請看 [LLM Wiki](llm-wiki.md)。（來源：[S06](../sources/06_karpathy_llm_wiki.md)）
