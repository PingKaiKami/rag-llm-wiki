# RAG LLM Wiki 目錄

主題：RAG（檢索增強生成）入門。每頁一行摘要。

## 概念頁

- [分塊](concepts/chunking.md)：分塊是把文件切成小段，本頁整理常見切法、大小取捨、重疊、索引優化、切塊後丟失上下文的問題，以及一個論文實例。（S02, S03, S04, S05）
- [情境式檢索](concepts/contextual-retrieval.md)：情境式檢索在建嵌入和 BM25 索引之前，先替每個塊加上一小段說明；本頁整理問題、做法與檢索失敗率的比較。（S05）
- [嵌入與向量資料庫](concepts/embeddings.md)：嵌入模型把資料轉成數值向量，向量資料庫負責存放；本頁也介紹稠密向量、稀疏向量、近似最近鄰搜尋、情境式嵌入、論文中的向量編碼與搜尋實例，以及 Karpathy 對何時不必架嵌入檢索的看法。（S01, S02, S03, S04, S05, S06）
- [混合搜尋](concepts/hybrid-search.md)：混合搜尋在向量搜尋之外加上關鍵字類的檢索並合併結果；本頁介紹傳統全文檢索，以及 BM25 加向量與排名融合的做法。（S02, S05）
- [LLM Wiki：讓 LLM 維護會累積的知識庫](concepts/llm-wiki.md)：Karpathy 提出讓 LLM 持續維護一個互相連結的 markdown wiki；本頁介紹核心想法、與一般 RAG 的比較、三層架構、三種操作，以及 index.md 和 log.md。（S01, S02, S05, S06）
- [參數記憶與非參數記憶](concepts/parametric-memory.md)：參數記憶是存在模型參數裡的知識，非參數記憶是外部文件索引；RAG 論文把兩者結合，並主張換索引就能更新知識。（S03）
- [RAG 的評估](concepts/rag-evaluation.md)：整理 RAG 評估的品質面向、能力面向與工具名稱（這三部分未驗證：工具摘要，未對照原文），以及檢索失敗率的定義和依自己領域做評估的建議。（S04, S05）
- [RAG 是什麼](concepts/rag-overview.md)：RAG 讓大型語言模型回答前先參考外部資料；本頁說明為什麼需要它、好處、研究起點、適用情況、限制與名稱由來，並簡述 Karpathy 對知識累積的觀點。（S01, S02, S03, S04, S05, S06）
- [RAG 的三種範式](concepts/rag-paradigms.md)：說明基礎版、進階版、模組化三種 RAG 範式，以及基礎版的問題和檢索前後的優化。（S02, S04）
- [RAG 運作流程](concepts/rag-pipeline.md)：比較不同來源對 RAG 流程步驟的劃分，說明基礎版的三階段、檢索前後優化、情境式檢索等新增步驟的位置，以 2020 年論文說明檢索器與生成器的銜接、訓練方式和兩種版本，並對照 LLM Wiki 整理知識的時機。（S01, S02, S03, S04, S05, S06）
- [RAG 與微調的比較](concepts/rag-vs-fine-tuning.md)：RAG 與微調要依情境取捨，而且兩者可以一起用；本頁比較知識更新、可解釋性、延遲、資源需求與對模型行為的影響。（S04）
- [重新排序](concepts/reranking.md)：重新排序是 RAG 系統額外做的排序處理；本頁介紹先多取、再用模型打分篩選的做法、延遲代價，以及各來源對它位置的不同寫法。（S02, S04, S05）
- [語意搜尋](concepts/semantic-search.md)：語意搜尋可以改善 RAG 的檢索結果，知識量很大時特別有用；本頁也介紹向量檢索的 top-K 做法、檢索問題與一個論文實例。（S01, S02, S03, S04, S05）

## 來源頁

- [AWS：什麼是 RAG？](sources/01_aws_what_is_rag.md)：AWS 的 RAG 入門說明，涵蓋定義、LLM 已知問題、四個好處、運作四步驟，以及 RAG 與語意搜尋的關係。（S01）
- [Wikipedia：Retrieval-augmented generation](sources/02_wikipedia_rag.md)：百科條目的閱讀筆記，涵蓋 RAG 的定義、四階段流程、檢索與分塊的改進方法、限制與名稱由來。（S02）
- [Lewis 等人 2020：Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](sources/03_lewis2020_rag_paper.md)：筆記標為第一篇 RAG 論文，結合參數記憶與外部文件索引，涵蓋架構、兩種版本、主要結果、換索引更新知識的主張與限制。（S03）
- [Gao 等人 2023：Retrieval-Augmented Generation for Large Language Models: A Survey](sources/04_gao2023_rag_survey.md)：RAG 綜述論文的閱讀筆記，涵蓋三種範式、基礎版 RAG 的問題、RAG 與微調的取捨，以及未驗證的評估摘要。（S04）
- [Anthropic 2024：Introducing Contextual Retrieval](sources/05_anthropic_contextual_retrieval.md)：Anthropic 技術部落格的閱讀筆記，涵蓋切塊丟失上下文的問題、情境式檢索、BM25 加向量、重新排序、檢索失敗率、不需要 RAG 的情況與成本。（S05）
- [Karpathy：LLM Wiki（idea file gist）](sources/06_karpathy_llm_wiki.md)：Andrej Karpathy 的想法文件筆記，涵蓋 LLM Wiki 的核心想法、與一般 RAG 的差別、三層架構、三種操作、index.md 與 log.md，以及小技巧。（S06）
