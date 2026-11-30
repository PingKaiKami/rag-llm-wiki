# 討論稿：S04 04_gao2023_rag_survey.md

## 重點
- LLM 有幻覺、知識過時、推理不透明的問題，檢索增強生成（Retrieval-Augmented Generation, RAG）從外部資料庫檢索資訊來補強生成。
- 作者把 RAG 分成三種範式：基礎型（Naive RAG）是「索引 → 檢索 → 生成」；進階型（Advanced RAG）在檢索前後加優化，例如改寫問題、重新排序（reranking）、壓縮上下文；模組化（Modular RAG）把流程拆成可替換的模組，並支援多輪檢索與自適應檢索。
- Naive RAG 的問題分三類：檢索可能找錯或漏掉資訊；生成可能出現檢索內容不支持的幻覺；增強階段有資訊重複零散、單次檢索不足、模型照抄內容等問題。
- RAG 適合知識常變動的情境，較可解釋，但延遲較高；微調（Fine-tuning）較靜態、需要大量算力和資料，但能深度改變模型行為和風格。兩者可以一起用。
- 評估面向包括上下文相關性、答案忠實度、答案相關性，以及抗雜訊、拒答等能力，工具有 RAGAS、ARES、TruLens。這段在筆記中標明是工具摘要、沒對到原文，寫入 wiki 時要標「未驗證」。

## 新手可能卡住的地方
- 三種範式名稱相近，新手可能以為是三個互不相干的系統。筆記的描述是：Advanced 在檢索前後加優化，Modular 把流程拆成可替換的模組。
- 「索引、檢索、生成」中的索引（indexing）包含清理文件、切塊、轉向量、存進向量資料庫，不只是建目錄。
- 問題和文件塊要用同一個嵌入模型（embedding model）轉成向量；top-K 是指取最相似的 K 個塊。
- 「增強」階段的問題容易和檢索、生成的問題混淆，需要清楚分開說明。
- 召回率、精確度、幻覺、延遲、重新排序、查詢改寫與擴展（query rewriting / expansion）等術語需要在第一次出現時解釋。筆記沒有提供定義的部分，不能自行補充事實或例子。
- RAG-Fusion、Self-RAG、FLARE 只有簡短描述。筆記只說 Self-RAG、FLARE 這類自適應檢索會先判斷要不要檢索，不宜展開細節。
- 「RAG 在舊知識和新知識上都表現較好」是文中引用的研究，比較脈絡是無監督微調，不能寫成「RAG 一定比微調好」。

## 跟現有 wiki 的關係
補充：(1) what-is-rag.md 可加入 RAG 要解決的問題；(2) rag-pipeline.md 可加入 Naive RAG 三步驟、檢索前後優化和已知問題；(3) chunking.md 可加入切塊在索引中的位置、滑動視窗、細粒度切分與 metadata；(4) embeddings.md、semantic-search.md 可加入同一嵌入模型與 top-K 相似度檢索。可能矛盾：這次沒有看到既有頁面或 S01～S03 的內容，目前無法確認。生成時需比對：其他來源是否把 RAG 描述成固定的單一流程（本篇分三種範式，且有多輪與自適應檢索）；對 RAG 與微調的優缺點是否說法不同；S03 對原始 RAG 做法的描述是否和本篇的 Naive RAG 一致。若有差異，兩邊都保留，加上「⚠️ 不同來源的說法」。

## 建議的頁面
- `04_gao_2023_rag_survey.md`（create）來源摘要：Gao 等人 2023 年的 RAG 綜述：S04 的來源摘要頁，放在 wiki/sources/。依規則檔名要和 raw 檔相同，目前是暫定名稱（沿用底線格式），需要你確認。
- `what-is-rag.md`（update）什麼是 RAG（檢索增強生成）：補充 RAG 針對的幻覺、知識過時、推理不透明問題。
- `rag-pipeline.md`（update）RAG 流程：補充索引、檢索、生成流程，檢索前後優化（含重新排序），以及 Naive RAG 的問題。
- `chunking.md`（update）分塊：補充索引階段的切塊，以及滑動視窗、細粒度切分、加 metadata 等索引改善方式。
- `embeddings.md`（update）嵌入與向量：補充文件塊與問題用同一個嵌入模型轉向量，文件向量存進向量資料庫。
- `semantic-search.md`（update）語意搜尋：補充取最相似的 top-K 塊及檢索品質問題。筆記沒有直接使用「語意搜尋」一詞，寫的時候只描述向量相似度檢索。
- `rag-paradigms.md`（create）RAG 的三種範式：建議新增。三種範式是本篇主軸，獨立成頁可避免 rag-pipeline.md 過長。
- `rag-vs-fine-tuning.md`（create）RAG 與微調的比較：建議新增。筆記有完整的適用情境、優缺點與併用說明，主題獨立。
- `rag-evaluation.md`（create）RAG 的評估：建議新增。評估面向、能力與工具是獨立主題，但整段需標「未驗證（工具摘要，尚未對到原文）」。

## 想問我的問題
- S04 的 raw 檔名是什麼？是否為 04_gao_2023_rag_survey.md？
- 要新增 rag-paradigms.md，還是把三種範式併入 rag-pipeline.md？
- RAG 與微調的比較要獨立成頁，還是放進 what-is-rag.md 的一節？
- 評估段落尚未對到原文，要現在建立 rag-evaluation.md 並標「未驗證」，還是等你查證後再建？
- 重新排序（reranking）先放在 rag-pipeline.md 可以嗎？還是要獨立開頁？
- 清單中的既有概念頁如果還只是規劃、尚未生成，執行時是否把 update 改為 create？
- 規劃清單沒有列出 S01 的來源頁（例如 01_aws_what_is_rag.md），它是否已經建立？

<!-- plan
[{"file": "04_gao_2023_rag_survey.md", "title": "來源摘要：Gao 等人 2023 年的 RAG 綜述", "action": "create", "why": "S04 的來源摘要頁，放在 wiki/sources/。依規則檔名要和 raw 檔相同，目前是暫定名稱（沿用底線格式），需要你確認。"}, {"file": "what-is-rag.md", "title": "什麼是 RAG（檢索增強生成）", "action": "update", "why": "補充 RAG 針對的幻覺、知識過時、推理不透明問題。"}, {"file": "rag-pipeline.md", "title": "RAG 流程", "action": "update", "why": "補充索引、檢索、生成流程，檢索前後優化（含重新排序），以及 Naive RAG 的問題。"}, {"file": "chunking.md", "title": "分塊", "action": "update", "why": "補充索引階段的切塊，以及滑動視窗、細粒度切分、加 metadata 等索引改善方式。"}, {"file": "embeddings.md", "title": "嵌入與向量", "action": "update", "why": "補充文件塊與問題用同一個嵌入模型轉向量，文件向量存進向量資料庫。"}, {"file": "semantic-search.md", "title": "語意搜尋", "action": "update", "why": "補充取最相似的 top-K 塊及檢索品質問題。筆記沒有直接使用「語意搜尋」一詞，寫的時候只描述向量相似度檢索。"}, {"file": "rag-paradigms.md", "title": "RAG 的三種範式", "action": "create", "why": "建議新增。三種範式是本篇主軸，獨立成頁可避免 rag-pipeline.md 過長。"}, {"file": "rag-vs-fine-tuning.md", "title": "RAG 與微調的比較", "action": "create", "why": "建議新增。筆記有完整的適用情境、優缺點與併用說明，主題獨立。"}, {"file": "rag-evaluation.md", "title": "RAG 的評估", "action": "create", "why": "建議新增。評估面向、能力與工具是獨立主題，但整段需標「未驗證（工具摘要，尚未對到原文）」。"}]
-->
