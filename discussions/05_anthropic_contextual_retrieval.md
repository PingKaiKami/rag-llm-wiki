# 討論稿：S05 05_anthropic_contextual_retrieval.md

## 重點
- 一般 RAG 把知識庫切成小塊後，單一塊可能丟失上下文。例如「公司營收比上一季成長 3%」沒說是哪家公司、哪一季，所以很難被正確找到或使用。
- 情境式檢索（Contextual Retrieval）在做嵌入（embedding）和建 BM25 索引之前，先在每個塊前面加一小段說明（通常 50–100 token，文中用 Claude 3 Haiku 自動產生），包含情境式嵌入（Contextual Embeddings）與情境式 BM25（Contextual BM25）兩部分。
- BM25（根據字詞精確比對的排序方法）可以補向量搜尋的不足，例如「Error code TS-999」這類精確字串。兩邊各取前幾名，用排名融合（rank fusion）合併、去重，再取 top-K 放進提示詞（prompt）。
- 檢索失敗率（top-20 裡找不到相關內容的比例）從基準 5.7% 降到：情境式嵌入 3.7%（降低 35%）、再加情境式 BM25 2.9%（降低 49%）、再加重新排序（reranking，先取 top 150、留 top 20）1.9%（降低 67%），但重新排序會多一點延遲。
- 文中指出知識庫小於 20 萬 token（約 500 頁）時，可以不用 RAG，直接整個放進提示詞；搭配提示快取（prompt caching），延遲可降 2 倍以上、成本最多降 90%。

## 新手可能卡住的地方
- 「降低 35%、49%、67%」是相對於基準失敗率 5.7% 的降幅，不是減少 35 個百分點。三個數字都跟同一個基準比，不能相加。
- 這裡的「失敗率」專指檢索階段 top-20 找不到相關內容的比例，不是 LLM 最後答錯的比例。
- 加上下文發生在建索引之前，重新排序發生在查詢檢索之後，新手容易把兩者的時間點混在一起。
- 情境式檢索不是取代向量搜尋或 BM25，而是先改寫要被索引的塊，兩種搜尋都能套用。
- 排名融合和重新排序是不同步驟：前者合併 BM25 與向量的結果並去重，後者用重新排序模型（reranker）替每塊打相關性分數。
- TF-IDF、排名融合、提示快取、token 等詞在筆記裡沒有詳細解釋。依照規則不能自行補充，頁面上可能只能簡短帶過。
- 例子中加上的說明（ACME 公司、2023 Q2、上一季營收 3.14 億美元）是用來示範做法的例子，閱讀時要跟上面的成效實驗數字分開。
- 「每百萬文件 token 約 1.02 美元」是使用提示快取來產生上下文的成本，不是整個 RAG 系統的總成本；「成本最多降 90%」講的則是長提示詞搭配快取的情境。

## 跟現有 wiki 的關係
補充：chunking.md（切塊會丟失上下文，以及加說明的解法）、rag-pipeline.md（建索引前多一步加上下文，檢索時可加排名融合與重新排序）、embeddings.md（情境式嵌入）、semantic-search.md（向量搜尋擅長語意，但可能漏掉精確字串）、rag-evaluation.md（檢索失敗率的定義與成效比較、建議依自己的領域跑評估）、rag-overview.md（什麼時候不需要 RAG）。可能矛盾：目前 wiki 頁面還沒生成，我也沒看到前幾份筆記的內容，無法確認是否衝突。需要留意的是，如果其他來源把 RAG 流程描述成只用向量搜尋，或沒有提到適用條件，應視情況判斷是補充還是不同說法；真的矛盾時，加「⚠️ 不同來源的說法」並列兩邊。rag-paradigms.md 與 rag-vs-fine-tuning.md 暫不更新，因為 S05 筆記沒有提到 RAG 範式分類或微調（fine-tuning）。

## 建議的頁面
- `contextual-retrieval.md`（create）情境式檢索：這是 S05 的核心概念，包含問題、做法、兩個組成部分、成效與產生成本，已規劃頁面沒有專門涵蓋它。
- `hybrid-search.md`（create）混合搜尋：BM25 加向量：BM25、精確字串比對、排名融合是獨立概念，放在語意搜尋頁裡容易讓新手混淆。「混合搜尋」是我為頁面取的標題，筆記原文寫的是「BM25 + 向量」。
- `reranking.md`（create）重新排序：重新排序是檢索後的獨立步驟，有自己的做法（top 150 取 top 20）、效果與延遲取捨。
- `chunking.md`（update）分塊：補充切塊後丟失上下文的問題與例子，並連到情境式檢索。
- `rag-pipeline.md`（update）RAG 運作流程：標出加上下文、建 BM25 索引、排名融合、重新排序在流程中的位置，並補充取 top-20 比 top-10、top-5 好的建議。
- `embeddings.md`（update）嵌入與向量資料庫：補充情境式嵌入：先加上下文再做向量嵌入。
- `semantic-search.md`（update）語意搜尋：補充向量搜尋可能漏掉精確字串的限制，並連到混合搜尋。
- `rag-evaluation.md`（update）RAG 的評估：加入檢索失敗率的定義、各做法的數字，以及要依自己領域跑評估（evals）的建議。
- `rag-overview.md`（update）RAG 是什麼：加入適用條件：知識庫小於 20 萬 token 時可以直接放進提示詞，不一定需要 RAG。

## 想問我的問題
- BM25 加向量與重新排序，你想各開一頁（目前的規劃），還是併進 contextual-retrieval.md 或 rag-pipeline.md，讓頁面少一點？
- 「20 萬 token 以下不需要 RAG」要在 rag-overview.md 強調到什麼程度？我建議寫明這是 Anthropic 在 2024-09-19 文章中的說法，不當成通則。
- 成效數字要集中放在 rag-evaluation.md、其他頁只放連結，還是 contextual-retrieval.md 也完整列出？筆記沒有記錄實驗資料集與測試條件，要不要在頁面上註明這一點？
- 成本資訊（每百萬文件 token 約 1.02 美元、提示快取的延遲與成本降幅）和使用的模型 Claude 3 Haiku，需要寫進概念頁，還是只留在來源摘要頁？
- 讀完這份資料後，你有沒有自己的心得或疑問想在生成前補充？例如重新排序的效果提升與額外延遲之間，你想強調哪一邊？

<!-- plan
[{"file": "contextual-retrieval.md", "title": "情境式檢索", "action": "create", "why": "這是 S05 的核心概念，包含問題、做法、兩個組成部分、成效與產生成本，已規劃頁面沒有專門涵蓋它。"}, {"file": "hybrid-search.md", "title": "混合搜尋：BM25 加向量", "action": "create", "why": "BM25、精確字串比對、排名融合是獨立概念，放在語意搜尋頁裡容易讓新手混淆。「混合搜尋」是我為頁面取的標題，筆記原文寫的是「BM25 + 向量」。"}, {"file": "reranking.md", "title": "重新排序", "action": "create", "why": "重新排序是檢索後的獨立步驟，有自己的做法（top 150 取 top 20）、效果與延遲取捨。"}, {"file": "chunking.md", "title": "分塊", "action": "update", "why": "補充切塊後丟失上下文的問題與例子，並連到情境式檢索。"}, {"file": "rag-pipeline.md", "title": "RAG 運作流程", "action": "update", "why": "標出加上下文、建 BM25 索引、排名融合、重新排序在流程中的位置，並補充取 top-20 比 top-10、top-5 好的建議。"}, {"file": "embeddings.md", "title": "嵌入與向量資料庫", "action": "update", "why": "補充情境式嵌入：先加上下文再做向量嵌入。"}, {"file": "semantic-search.md", "title": "語意搜尋", "action": "update", "why": "補充向量搜尋可能漏掉精確字串的限制，並連到混合搜尋。"}, {"file": "rag-evaluation.md", "title": "RAG 的評估", "action": "update", "why": "加入檢索失敗率的定義、各做法的數字，以及要依自己領域跑評估（evals）的建議。"}, {"file": "rag-overview.md", "title": "RAG 是什麼", "action": "update", "why": "加入適用條件：知識庫小於 20 萬 token 時可以直接放進提示詞，不一定需要 RAG。"}]
-->
