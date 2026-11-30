---
title: RAG 與微調的比較
type: concept
sources: [S04]
summary: RAG 與微調要依情境取捨，而且兩者可以一起用；本頁比較知識更新、可解釋性、延遲、資源需求與對模型行為的影響。
---

# RAG 與微調的比較

## 先講結論

[RAG](rag-overview.md) 和微調（fine-tuning）要依情境取捨；兩者不是互斥，可以一起用。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 比較表

| 比較項目 | RAG | 微調 | 來源 |
|---|---|---|---|
| 知識更新 | 可以即時更新知識 | 比較靜態，更新知識要重新訓練 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 可解釋性 | 比較可解釋，能看到用了哪些資料 | 筆記沒有說明 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 延遲 | 比較高 | 筆記沒有說明 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 算力和資料 | 筆記沒有說明 | 需要大量算力和資料 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |
| 模型行為和風格 | 筆記沒有說明 | 能深度改變 | （來源：[S04](../sources/04_gao2023_rag_survey.md)） |

## 依情境取捨

- **知識常變動**：RAG 適合這種情境。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **想深度改變模型的行為和風格**：這是微調能做到的事，代價是需要大量算力和資料。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
- **在意回應延遲**：要考慮 RAG 延遲比較高的缺點。（來源：[S04](../sources/04_gao2023_rag_survey.md)）

## 關於學習新知識的研究

綜述引用的研究指出：用**無監督微調（unsupervised fine-tuning）**很難讓大型語言模型（LLM, Large Language Model）學到新的事實知識，而 RAG 在舊知識和新知識上都表現較好。這個說法限定在無監督微調，不能擴大解讀成所有微調方式。（來源：[S04](../sources/04_gao2023_rag_survey.md)）
