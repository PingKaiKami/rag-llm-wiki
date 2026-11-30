---
title: Retrieval-Augmented Generation for Large Language Models: A Survey (Gao et al., 2023)
url: https://arxiv.org/abs/2312.10997
type: 綜述論文
read_on: 2026-11-30
---

# Gao et al. 2023 — RAG 綜述（我的閱讀筆記）

## 定位
LLM 有幻覺、知識過時、推理不透明的問題，RAG 從外部資料庫檢索資訊來補強生成。作者把 RAG 分成 **Naive RAG → Advanced RAG → Modular RAG** 三個階段（範式）。

## 三種範式
1. **Naive RAG**：最基本的流程 = 索引（清理文件、切塊、轉向量、存進向量資料庫）→ 檢索（用同一個嵌入模型把問題轉向量，取最相似的 top-K 塊）→ 生成（問題 + 塊組成 prompt 給 LLM）。也叫 "Retrieve-Read"。
2. **Advanced RAG**：在檢索的前後加優化。
   - 檢索前（pre-retrieval）：改善索引（滑動視窗、細粒度切分、加 metadata）；改寫問題（query rewriting / expansion）。
   - 檢索後（post-retrieval）：**重新排序（reranking）**，把最相關內容放在 prompt 的重要位置；壓縮與篩選上下文，避免塞太多。
3. **Modular RAG**：把流程拆成可替換的模組，例如 Search、Memory、Routing（選資料來源）、RAG-Fusion（多個問題版本 + 重排）；也支援多輪檢索、自適應檢索（例如 Self-RAG、FLARE 會先判斷要不要檢索）。

## Naive RAG 的問題
- 檢索：精確度和召回率不夠，會找到不相關的塊，或漏掉關鍵資訊。
- 生成：可能產生檢索內容沒有支持的幻覺。
- 增強：多個來源的資訊重複、零散；單次檢索對複雜問題不夠；模型可能只是照抄檢索內容。

## RAG vs 微調（Fine-tuning）
- RAG 適合知識常變動的情境，可以即時更新知識，比較可解釋（能看到用了哪些資料）；缺點是延遲比較高。
- 微調比較靜態，知識更新要重新訓練，但能深度改變模型的行為和風格；需要大量算力和資料。
- 文中引用的研究：用無監督微調很難讓 LLM 學到新的事實知識，RAG 在舊知識和新知識上都表現較好。
- 兩者不是互斥，可以一起用。

## 評估（工具摘要，我沒對到原文）
- 品質：上下文相關性（context relevance）、答案忠實度（faithfulness）、答案相關性（answer relevance）。
- 能力：抗雜訊、拒答（資料裡沒有答案時要說不知道）、資訊整合、反事實穩健性。
- 工具：RAGAS、ARES、TruLens。
