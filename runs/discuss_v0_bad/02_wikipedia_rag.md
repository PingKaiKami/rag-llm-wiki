# 討論稿：S02 02_wikipedia_rag.md

## 重點
- 定義與好處：檢索增強生成（Retrieval-Augmented Generation, RAG）讓大型語言模型（Large Language Model, LLM）回答前先從外部資料檢索資訊，因此能用到非公開、特定領域或較新的資訊。主要好處是減少重新訓練的需要（省運算和錢），回答也可以附來源供查證。
- 流程分四階段：索引（indexing，把資料轉成嵌入向量並存進向量資料庫）→ 檢索（retrieval，選出最相關的文件）→ 增強（augmentation，把檢索結果和問題一起放進 LLM 輸入）→ 生成（generation，產生答案）。
- 分塊（chunking）有固定長度、遞迴、語意分塊等方法。小塊較聚焦但可能缺上下文，大塊保留上下文但會混入無關內容、佔掉輸入長度，相鄰塊重疊一點可保持連續性。
- 檢索可以改進：稠密向量（dense vector）表達語意，稀疏向量（sparse vector）表達用了哪些詞，兩者可混用。向量搜尋可能漏掉專有名詞等關鍵字，混合搜尋（hybrid search）會再加上全文檢索並合併結果。
- 限制：RAG 不能完全防止幻覺（hallucination），也沒有完全消除重新訓練的需要。LLM 可能在資訊不足時仍然回答，也可能取得有誤導性的來源、斷章取義或混合新舊資訊。

## 新手可能卡住的地方
- 容易以為「有附來源、有檢索」就代表答案一定正確。筆記明確指出 LLM 仍可能在來源周圍編造內容。
- 索引階段通常可理解為事前準備，檢索、增強、生成則在收到問題後進行。新手可能以為每次提問都要重新索引。筆記只明寫檢索是在收到問題時進行，「索引是事前準備」這個說法要等你確認才能寫進頁面。
- 「增強」不是重新訓練模型，而是把檢索結果和原始問題一起放進輸入，也有人叫提示填塞（prompt stuffing）。提示工程（prompt engineering）一詞在筆記中沒有解釋。
- 稠密向量和稀疏向量很抽象。筆記只說前者表達語意、後者表達用詞且大部分維度是 0，新手可能還不懂「向量」和「維度」。
- 語意分塊（分塊方法）和語意搜尋（檢索方式）名稱相近，容易混淆。
- 重新排序（re-ranking）放在生成階段只提了一句，沒有說明做什麼、在哪一步做，不宜自行補充。
- 近似最近鄰（Approximate Nearest Neighbor, ANN）、Retro、知識圖譜（knowledge graph）、RAG 投毒（RAG poisoning）都只簡短帶過。其中筆記寫的是「RAG poisoning 類問題」，不要擴寫成完整定義。

## 跟現有 wiki 的關係
補充：what-is-rag.md 可加入定義、好處、限制與名稱由來（2020 年 Lewis 等人的論文，NeurIPS 2020）。rag-pipeline.md 可加入四階段、分塊在流程中的相關說明與模型端改法的對照。embeddings.md 可加入嵌入向量、稠密與稀疏向量、向量資料庫。semantic-search.md 可加入 ANN、向量搜尋的弱點與混合搜尋。分塊內容份量足夠，建議獨立成 chunking.md（規則中也以它作為概念頁例子）。可能矛盾：這次沒有提供 S01 或既有頁面內容，無法判斷是否衝突。生成時建議核對四點：流程分幾個階段、各階段名稱；「減少重新訓練」是否被寫成「完全不需要」；對幻覺的說法是否被寫成「可完全避免」；索引的資料型態與儲存方式。若有不同，依規則用「⚠️ 不同來源的說法」並列。S02 筆記中沒有標示「未驗證」的內容。

## 建議的頁面
- `02_wikipedia_rag.md`（create）來源摘要：Wikipedia 的檢索增強生成條目：放在 wiki/sources/ 的 S02 摘要頁。檔名是暫定的，依規則必須跟 raw 檔名相同，需要你確認。
- `what-is-rag.md`（update）什麼是 RAG（檢索增強生成）：沿用已規劃頁面，加入定義、好處、限制與歷史。若此頁尚未建立，改為 create。
- `rag-pipeline.md`（update）RAG 流程：沿用已規劃頁面，加入索引、檢索、增強、生成四階段，並提及 re-ranking 與模型端改法 Retro。若尚未建立，改為 create。
- `embeddings.md`（update）嵌入與向量：沿用已規劃頁面，加入嵌入向量、向量資料庫、稠密與稀疏向量。若尚未建立，改為 create。
- `semantic-search.md`（update）語意搜尋：沿用已規劃頁面，加入稠密向量與語意的關係、ANN、關鍵字遺漏問題與混合搜尋。若尚未建立，改為 create。
- `chunking.md`（create）分塊：已規劃清單中沒有對應頁面。分塊方法、大小取捨與重疊是獨立概念，之後的來源也可能一起更新。

## 想問我的問題
- S02 的 raw 檔名是什麼？來源摘要頁要用相同檔名，引用連結也會依此設定。
- 四個已規劃頁面和 S01 摘要頁目前建立了嗎？能否提供內容，讓我檢查矛盾並確認是 create 還是 update？
- 同意新增 chunking.md 嗎？
- 混合搜尋要先併在 semantic-search.md（我的建議），還是另開 hybrid-search.md？
- 限制（幻覺、資訊不足仍回答、誤導性來源）要先放在 what-is-rag.md（我的建議），還是另開一頁 RAG 限制？
- 歷史與 Retro 要寫進概念頁，還是只留在 S02 摘要頁？
- re-ranking、提示工程等筆記沒解釋的術語，你要在 raw 補充筆記（由你修改），還是頁面中只提名稱？
- 「索引是事前準備」這個幫助新手理解的說法，筆記沒有明寫。你的來源有支持嗎？沒有的話我就不寫。

<!-- plan
[{"file": "02_wikipedia_rag.md", "title": "來源摘要：Wikipedia 的檢索增強生成條目", "action": "create", "why": "放在 wiki/sources/ 的 S02 摘要頁。檔名是暫定的，依規則必須跟 raw 檔名相同，需要你確認。"}, {"file": "what-is-rag.md", "title": "什麼是 RAG（檢索增強生成）", "action": "update", "why": "沿用已規劃頁面，加入定義、好處、限制與歷史。若此頁尚未建立，改為 create。"}, {"file": "rag-pipeline.md", "title": "RAG 流程", "action": "update", "why": "沿用已規劃頁面，加入索引、檢索、增強、生成四階段，並提及 re-ranking 與模型端改法 Retro。若尚未建立，改為 create。"}, {"file": "embeddings.md", "title": "嵌入與向量", "action": "update", "why": "沿用已規劃頁面，加入嵌入向量、向量資料庫、稠密與稀疏向量。若尚未建立，改為 create。"}, {"file": "semantic-search.md", "title": "語意搜尋", "action": "update", "why": "沿用已規劃頁面，加入稠密向量與語意的關係、ANN、關鍵字遺漏問題與混合搜尋。若尚未建立，改為 create。"}, {"file": "chunking.md", "title": "分塊", "action": "create", "why": "已規劃清單中沒有對應頁面。分塊方法、大小取捨與重疊是獨立概念，之後的來源也可能一起更新。"}]
-->
