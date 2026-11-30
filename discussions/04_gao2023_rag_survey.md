# 討論稿：S04 04_gao2023_rag_survey.md

## 重點
- RAG 從外部資料庫檢索資訊來補強生成，針對大型語言模型（Large Language Model, LLM）的幻覺（hallucination）、知識過時與推理不透明問題。
- 作者把 RAG 分成三種範式：基礎版（Naive RAG）、進階版（Advanced RAG，在檢索前後加優化，例如改寫問題、重新排序、壓縮上下文）、模組化（Modular RAG，流程拆成可替換模組，支援多輪與自適應檢索）。
- Naive RAG 的流程是索引、檢索、生成；問題包括檢索精確度與召回率不足、生成內容可能沒有檢索資料支持、多來源資訊重複零散、單次檢索不足以處理複雜問題，以及模型可能只照抄檢索內容。
- RAG 與微調（Fine-tuning）各有取捨：RAG 方便更新知識、較可解釋，但延遲較高；微調較靜態、需要大量算力和資料，但能深度改變模型行為和風格。兩者可以一起用。
- 評估分成品質（上下文相關性、答案忠實度、答案相關性）與能力（抗雜訊、拒答、資訊整合、反事實穩健性）兩面，工具有 RAGAS、ARES、TruLens。筆記註明這段是工具摘要、沒對到原文，寫進 wiki 時要標示未驗證。

## 新手可能卡住的地方
- 三種範式容易被當成三套互不相干的系統。筆記的脈絡是：Advanced RAG 在基本流程的檢索前後加優化，Modular RAG 再把流程拆成可替換的模組。
- 精確度（precision）和召回率（recall）容易混淆。筆記對應的兩種狀況是「找到不相關的塊」和「漏掉關鍵資訊」。
- 「問題和文件塊要用同一個嵌入模型（embedding model）轉向量」是容易被忽略的細節。
- 用了 RAG 不代表不會幻覺，筆記指出生成時仍可能出現檢索內容沒有支持的說法。
- 重新排序（reranking）、查詢改寫與擴展（query rewriting / expansion）、滑動視窗（sliding window）、元資料（metadata）、top-K 等術語很密集，第一次出現要附中英文。解釋只能寫到筆記有提供的程度。
- Self-RAG、FLARE、RAG-Fusion 只是被舉例的名稱，筆記對它們的說明很少，不宜自行補充細節。
- 「無監督微調很難讓 LLM 學到新事實知識」是這篇綜述引用的其他研究，而且限定在無監督微調，不能擴大成「微調都學不到新知識」。

## 跟現有 wiki 的關係
補充：rag-overview 可加入 RAG 要解決的問題與三種範式；rag-pipeline 可加入索引、檢索、生成三階段（又稱 Retrieve-Read）和檢索前後的優化；chunking 可加入滑動視窗、細粒度切分、metadata；embeddings 可加入向量資料庫與同一嵌入模型的要求；semantic-search 可加入 top-K 相似檢索及其限制。範式比較、RAG 與微調、評估這三個主題在已規劃頁面中沒有專屬位置。可能矛盾：這次討論只看到 S04 和頁面清單，沒看到前幾份來源的內容，所以無法判定是否矛盾。生成時建議比對流程的階段切法、RAG 優缺點（特別是幻覺、可解釋性、延遲）以及微調與知識更新的說法；若有出入，用「⚠️ 不同來源的說法」並列。

## 建議的頁面
- `rag-overview.md`（update）RAG 是什麼：補上 RAG 要解決的三個問題，並簡短連到三種範式與微調比較。
- `rag-pipeline.md`（update）RAG 運作流程：補上 Naive RAG 的索引、檢索、生成步驟，作為理解其他範式的基礎。
- `chunking.md`（update）分塊：補上索引階段的切塊，以及滑動視窗、細粒度切分、加 metadata 等索引優化。
- `embeddings.md`（update）嵌入與向量資料庫：補上文件塊轉向量後存入向量資料庫，問題也用同一個嵌入模型轉向量。
- `semantic-search.md`（update）語意搜尋：補上取最相似的 top-K 塊，以及精確度和召回率的問題。
- `rag-paradigms.md`（create）RAG 的三種範式：這是本篇綜述的主軸，集中說明 Naive RAG 的問題、Advanced RAG 的檢索前後優化（含重新排序）和 Modular RAG 的模組。
- `rag-vs-fine-tuning.md`（create）RAG 與微調的比較：比較內容自成一個概念，之後的新來源也可能一起更新。
- `rag-evaluation.md`（create）RAG 的評估：品質指標、能力面向和工具是獨立主題，整段需標示「未驗證：工具摘要，未對照原文」。

## 想問我的問題
- 三種範式要集中在一頁（目前建議），還是把 Advanced RAG 的重新排序、查詢改寫等檢索優化另外開一頁詳細整理？
- 評估那段還沒對過原文：要現在開頁並標示未驗證，還是等你核對原文後再收進 wiki？
- RAG 與微調的比較，你想強調「依情境取捨」，還是「兩者可以一起用」？
- Self-RAG、FLARE、RAG-Fusion 目前只打算提名稱和筆記裡的一句說明。你之後要補讀相關資料再擴充嗎？
- parametric-memory.md 這次暫不更新，因為筆記沒有直接談參數記憶。你是否同意不要把它和微調的內容硬連在一起？

<!-- plan
[{"file": "rag-overview.md", "title": "RAG 是什麼", "action": "update", "why": "補上 RAG 要解決的三個問題，並簡短連到三種範式與微調比較。"}, {"file": "rag-pipeline.md", "title": "RAG 運作流程", "action": "update", "why": "補上 Naive RAG 的索引、檢索、生成步驟，作為理解其他範式的基礎。"}, {"file": "chunking.md", "title": "分塊", "action": "update", "why": "補上索引階段的切塊，以及滑動視窗、細粒度切分、加 metadata 等索引優化。"}, {"file": "embeddings.md", "title": "嵌入與向量資料庫", "action": "update", "why": "補上文件塊轉向量後存入向量資料庫，問題也用同一個嵌入模型轉向量。"}, {"file": "semantic-search.md", "title": "語意搜尋", "action": "update", "why": "補上取最相似的 top-K 塊，以及精確度和召回率的問題。"}, {"file": "rag-paradigms.md", "title": "RAG 的三種範式", "action": "create", "why": "這是本篇綜述的主軸，集中說明 Naive RAG 的問題、Advanced RAG 的檢索前後優化（含重新排序）和 Modular RAG 的模組。"}, {"file": "rag-vs-fine-tuning.md", "title": "RAG 與微調的比較", "action": "create", "why": "比較內容自成一個概念，之後的新來源也可能一起更新。"}, {"file": "rag-evaluation.md", "title": "RAG 的評估", "action": "create", "why": "品質指標、能力面向和工具是獨立主題，整段需標示「未驗證：工具摘要，未對照原文」。"}]
-->
