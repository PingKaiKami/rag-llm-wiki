# 我看完討論稿的意見

（每份資料的討論稿都看過了。下面「全部」是共通決定，`## Sxx` 是個別意見。）

## 全部
- 頁面照討論稿建議全部開，一頁一個概念（overview、pipeline、embeddings、semantic-search、chunking、parametric-memory、rag-paradigms、rag-vs-fine-tuning、rag-evaluation、contextual-retrieval、hybrid-search、reranking、llm-wiki）。總覽頁檔名統一用 `rag-overview.md`。
- 標「未驗證」的數字只放在來源摘要頁並保留「未驗證」字樣，概念頁只寫結論 / 主張，不寫那些數字。
- 「RAG 不能完全防止幻覺、附來源不代表一定正確」不要放在 rag-overview 開頭，放在後面的「限制」段落就好。
- 頁面裡的例子要用筆記裡有的（特休、ACME 營收、TS-999 錯誤碼、新進員工比喻），不要自己編。
- 混合搜尋、重新排序各自一頁；semantic-search 只留一句話連過去。

## S01
- 「LLM 的已知問題」併在 rag-overview，當作「為什麼需要 RAG」。
- 好處四點照 AWS 完整列，寫明是 AWS 頁面的說法。

## S02
- Retro 只留在來源頁，概念頁不用提（對新手太進階）。
- 歷史（2020 年 Lewis 論文提出這個詞）在 rag-overview 留一兩句。

## S03
- 「100 字」我對過了，是 100 個英文單字（words），raw 筆記已改。
- RAG-Sequence / RAG-Token 放在 rag-pipeline 的一個小節就好。
- 實驗數字只放 Natural Questions 和 Jeopardy 人工評估兩個代表結果（這兩個不是未驗證的）。

## S04
- 三種範式集中在 rag-paradigms 一頁；Self-RAG、FLARE、RAG-Fusion 只提名稱。
- RAG vs 微調強調「依情境取捨，而且兩者可以一起用」。

## S05
- 「20 萬 token 以下可以不用 RAG」寫成 Anthropic 2024 文章的建議，不是通則。
- 失敗率數字（5.7% → 1.9%）放在 contextual-retrieval 頁完整列，rag-evaluation 只連過去。
- 成本 1.02 美元、Claude 3 Haiku 只放來源頁。

## S06
- LLM Wiki 跟 RAG 的比較放在 llm-wiki 頁裡的一節，寫成 Karpathy 的觀點。
- Obsidian、git 等小技巧只留在來源頁。
