# 簡報生成紀錄（v2）

- 主題：RAG 是什麼？
- 時間：20261130_1209

- **[plan_outline]** 產生 14 張大綱
- **[check_outline]** 第 1 次檢查有 1 個問題：第 6 張「準備資料：把文件分塊」的標題關鍵字在指定頁面裡都找不到，可能選錯頁面
- **[plan_outline]** 依回饋重新規劃，14 張
- **[check_outline]** 第 2 次檢查通過
- **[retrieve]** 讀到 12 個頁面
- **[extract_facts]** 抽出 63 個重點（13 張）
- **[check_facts]** 第 1 次檢查通過
- **[write_slides]** 寫出 14 張
- **[check_slides]** 第 1 輪：3 張有問題（規則 0 張）：#4「參數記憶與非參數記憶」[事實] 「建立模型時，檢索器和生成器仍有訓練」在本張所附的 concepts/parametric-memory.md 中找不到根據。該頁只寫換索引即可更新知識、不用重新訓練。這項內容出現在 rag-overview.md 與 rag-pipeline.md，但本張沒有附這兩頁，應補上來源或刪除該句。；#5「RAG 運作流程」[事實] 「Wikipedia 也分四步，但命名不同」與 wiki 說法有出入。rag-pipeline.md 寫的是兩個來源「劃分和命名不同」，投影片漏了「劃分」，容易讓人以為兩者步驟一一對應、只有名稱不同。；#11「RAG 與微調的比較」[事實] 比較表「延遲」列的微調欄寫「相較之下 RAG 較高」，但 rag-vs-fine-tuning.md 的同一格是「筆記沒有說明」。wiki 只寫 RAG 延遲比較高，微調欄應照 wiki 標示。 / [事實] 「和 RAG 相比：微調能深度改變模型行為和風格，但需大量算力和資料」加上了 wiki 沒有的比較關係。wiki 只描述微調本身的能力與需求，RAG 的資源需求及對模型行為的影響都標為「筆記沒有說明」，應拿掉「和 RAG 相比」。
- **[rewrite]** 重寫了第 4, 5, 11 張
- **[check_slides]** 第 2 輪：2 張有問題（規則 0 張）：#8「語意搜尋與 top-K 向量檢索」[事實] 「2020 年 RAG 論文」的年份在本張唯一附的 concepts/semantic-search.md 找不到根據，該頁只寫「S03 筆記」「論文」。其他 wiki 頁（如 concepts/rag-pipeline.md）有寫 2020 年，所以建議把該頁加進本張 sources，或刪掉年份。；#12「RAG 的限制與基礎版的問題」[事實] 「基礎版 RAG 的檢索常見問題」的「常見」在附的頁面沒有根據。concepts/rag-paradigms.md 與 concepts/rag-overview.md 只說基礎版有這些檢索問題，沒有說發生頻率。建議改為「基礎版 RAG 的檢索問題」。
- **[rewrite]** 重寫了第 8, 12 張
- **[check_slides]** 第 3 輪：全部通過
- **[check_html]** 通過
- **[render]** 寫出 slides\index.html
