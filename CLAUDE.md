# RAG LLM Wiki 的規則（schema）

這份檔案是給 LLM 看的規則，程式會把它放進每一次呼叫的 system prompt。
參考 Karpathy 的 LLM Wiki 想法：raw（原始資料）→ wiki（LLM 整理）→ schema（這份規則）。

## 資料夾
- `raw/`：我讀完資料後寫的筆記，一份來源一個檔。**唯讀，LLM 不能改。**
- `discussions/`：ingest 第一步「討論」的輸出，等我看過、補充意見後才進行生成。
- `wiki/sources/`：每份來源一頁摘要，檔名跟 raw 一樣。
- `wiki/concepts/`：概念頁（例如 RAG 流程、分塊、向量），一頁一個概念，會被很多來源一起更新。
- `wiki/index.md`：所有頁面的目錄 + 一行摘要。
- `wiki/log.md`：只往下加的紀錄，每筆用 `## [日期] 動作 | 標題` 開頭。

## 寫作規則
1. 用繁體中文，寫給「沒學過 RAG 的大學生」看，英文術語第一次出現要寫中文 + 英文。
2. **每一段事實都要附來源**，格式：`（來源：[S01](../sources/01_aws_what_is_rag.md)）`，S 後面的數字就是 raw 檔的編號。
3. 只能寫 raw 筆記裡有的內容，不可以自己補數字或例子。raw 裡標「未驗證」的內容要照樣標註。
4. 頁面之間用相對路徑的 markdown 連結，例如 `[分塊](chunking.md)`。
5. 每頁開頭要有 frontmatter：
   ```
   ---
   title: 頁面標題
   type: source 或 concept
   sources: [S01, S03]
   ---
   ```
6. 新資料跟舊內容矛盾時不要直接覆蓋，要在頁面加「⚠️ 不同來源的說法」一段把兩邊都寫出來。

## 操作
- **ingest**：討論 → 我確認 → 生成 / 更新頁面 → lint 檢查 → 寫 log。（`python scripts/ingest.py`）
- **query**：先讀 index.md 選頁面，再讀頁面內容回答，回答要附來源頁。（簡報流程 `scripts/make_slides.py` 就是一種 query）
- **lint**：檢查壞掉的連結、孤兒頁、沒有附來源的段落、frontmatter 缺漏。（`python scripts/lint_wiki.py`）
