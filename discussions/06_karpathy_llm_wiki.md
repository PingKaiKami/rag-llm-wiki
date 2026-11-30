# 討論稿：S06 06_karpathy_llm_wiki.md

## 重點
- 核心想法：讓 LLM 持續建立並維護一個由互相連結的 markdown 檔組成的 wiki，放在使用者和原始資料之間。新增資料時，LLM 會讀內容、抽重點、更新相關主題頁，並標出新舊說法的矛盾。人負責找資料和問問題，LLM 負責寫和整理。
- 和一般 RAG（檢索增強生成, Retrieval-Augmented Generation）的差別：筆記描述一般 RAG 是每次提問才檢索原始文件片段、知識不會累積；LLM Wiki 則是「編譯一次、持續更新」，交叉連結和矛盾事先整理好。
- 三層架構：唯讀的原始資料（raw sources）、LLM 撰寫的 wiki、規定結構與流程的規則文件（schema，例如 Claude Code 的 CLAUDE.md），其中 schema 會跟著使用者一起慢慢修改。
- 三種操作：匯入（ingest，包含和使用者討論重點、更新多個頁面、記 log）、查詢（query，附引用回答，好的答案存回 wiki）、檢查（lint，找矛盾、過時說法、孤兒頁、缺少的概念頁與交叉連結）。
- index.md（頁面目錄加一行摘要）和 log.md（只追加的時間紀錄）負責導覽與追蹤。作者表示在中等規模（約 100 份來源、幾百頁）下，先讀 index 再進頁面就夠用，不用架設基於嵌入（embedding）的 RAG。

## 新手可能卡住的地方
- 容易以為 LLM Wiki 是在訓練或微調模型。依筆記描述，累積下來的是一堆 markdown 檔。撰寫時可提醒讀者區分，但不要加入筆記沒有的技術細節。
- 「編譯一次、持續更新」是比喻，不是寫程式時的編譯。意思是先把知識整理成 wiki，之後有新資料再更新。
- 查詢時仍然要先找相關頁面再讀內容，新手可能分不清這和 RAG 的檢索差在哪裡。依筆記，重點差別在讀的是已整理、會累積的 wiki 頁，而不是每次從原始文件片段重新拼湊。
- 「不用架 embedding 的 RAG」有前提：中等規模（約 100 份來源、幾百頁），而且是作者的說法。不能讀成任何規模都不需要嵌入或向量資料庫。
- 三層裡的 schema 在這裡指給 LLM 看的規則文件，容易和資料庫的 schema 混淆。
- 「孤兒頁」是指沒有任何頁面連到它的頁面。另外 Marp、Obsidian 的 graph view、grep、git 等工具名詞，沒學過的人可能不認得，而筆記只有簡短提到。
- 這份資料是想法文件（idea file），作者說只講概念、細節自己跟 LLM 決定，不應當成固定規格或經過實驗驗證的方法。

## 跟現有 wiki 的關係
補充：S06 提供了一種和一般 RAG 對照的知識整理方式，可新開 llm-wiki.md 集中說明三層架構、三種操作、index.md 和 log.md，並在 rag-overview.md、rag-pipeline.md 加上簡短對照與連結。可能的張力：embeddings.md、semantic-search.md 等頁面規劃介紹以嵌入做檢索，S06 則說中等規模下靠 index.md 就夠用。這比較像適用情境不同，不一定是矛盾，建議寫明規模前提和作者歸屬。另外，S06 對一般 RAG「知識不會累積」的描述是 Karpathy 的觀點，若和其他來源的說法有出入，要用「⚠️ 不同來源的說法」並列。我在這次討論中沒有看到其他來源的內容，所以是否真有矛盾，要到生成時比對才能確認。筆記沒有說 LLM Wiki 屬於哪一種 RAG 範式，也沒有拿它和微調比較，因此不建議更新 rag-paradigms.md 或 rag-vs-fine-tuning.md。

## 建議的頁面
- `llm-wiki.md`（create）LLM Wiki：讓 LLM 維護會累積的知識庫：S06 的主題，現有規劃頁面沒有適合的位置。集中放核心想法、三層架構、ingest / query / lint、index.md 與 log.md，以及和一般 RAG 的對照。
- `rag-overview.md`（update）RAG 是什麼：補一小段 Karpathy 的觀點：一般 RAG 每次提問才檢索、知識不累積，並連到 llm-wiki.md。
- `rag-pipeline.md`（update）RAG 運作流程：對照整理知識的時機：一般 RAG 在提問時檢索原始片段；LLM Wiki 在匯入新資料時就先整理和更新頁面。
- `embeddings.md`（update）嵌入與向量資料庫：補充適用情境：作者認為中等規模（約 100 份來源、幾百頁）用 index.md 導覽就夠，不必架設基於嵌入的 RAG。

## 想問我的問題
- LLM Wiki 和一般 RAG 的比較，你想放在 LLM Wiki 概念頁裡的一節就好（我目前的建議），還是獨立開一頁比較？
- 你想強調哪個角度：「知識會累積」的優點，還是「三層架構加三種操作」的實作方法？
- 「一般 RAG 知識不會累積」要明確寫成 Karpathy 的觀點（我建議這樣），你同意嗎？你自己對這個說法有沒有保留意見想補充？筆記裡沒有提到 LLM Wiki 的缺點或限制，若有你自己的看法，要先寫進筆記才能放進 wiki。
- 這個學習 wiki 本身就參考了 LLM Wiki 的想法。要不要拿它當例子對照說明？這部分來自規則文件而不是 S06 筆記，若要寫進頁面，需要先補進 raw 筆記作為來源。
- Obsidian、git、Marp 等小技巧要寫進概念頁，還是只留在來源摘要頁？
- 「一份資料可能影響 10–15 頁」和「作者喜歡一次 ingest 一份、全程參與」這類作者個人經驗，要不要放進概念頁？

<!-- plan
[{"file": "llm-wiki.md", "title": "LLM Wiki：讓 LLM 維護會累積的知識庫", "action": "create", "why": "S06 的主題，現有規劃頁面沒有適合的位置。集中放核心想法、三層架構、ingest / query / lint、index.md 與 log.md，以及和一般 RAG 的對照。"}, {"file": "rag-overview.md", "title": "RAG 是什麼", "action": "update", "why": "補一小段 Karpathy 的觀點：一般 RAG 每次提問才檢索、知識不累積，並連到 llm-wiki.md。"}, {"file": "rag-pipeline.md", "title": "RAG 運作流程", "action": "update", "why": "對照整理知識的時機：一般 RAG 在提問時檢索原始片段；LLM Wiki 在匯入新資料時就先整理和更新頁面。"}, {"file": "embeddings.md", "title": "嵌入與向量資料庫", "action": "update", "why": "補充適用情境：作者認為中等規模（約 100 份來源、幾百頁）用 index.md 導覽就夠，不必架設基於嵌入的 RAG。"}]
-->
