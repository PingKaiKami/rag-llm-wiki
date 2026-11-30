# RAG LLM Wiki → 教學 HTML 簡報

生成式 AI HW10。主題：**RAG（檢索增強生成）**。

先照 Karpathy 的 LLM Wiki 想法，用「先討論、後生成」把 6 份資料 ingest 成一個 wiki，
再寫一個有檢查迴圈的流程（graph），讓 LLM **只用 wiki 的內容**做出「RAG 是什麼？」的教學簡報。

- 📊 簡報：<https://pingkaikami.github.io/rag-llm-wiki/slides/>（← → 換頁、N 看講者備註，測驗可以點）
- 📚 Wiki 目錄：[wiki/index.md](wiki/index.md)
- 🧾 執行紀錄：[runs/](runs/)

LLM 是用 Claude Code 的 headless 模式（`claude -p`，我的 Pro 方案），沒有用 API key。

---

## 1. LLM Wiki

### 資料夾

```
raw/            6 份資料的閱讀筆記（唯讀，LLM 不能改）
discussions/    ingest 第一步「討論」的輸出 + 我看完寫的意見 notes.md
wiki/
  index.md      目錄（程式從每頁 frontmatter 產生）
  log.md        ingest 紀錄（只往下加）
  sources/      每份資料一頁摘要（6 頁）
  concepts/     概念頁（13 頁），一個概念會被多份資料一起更新
CLAUDE.md       schema：給 LLM 的規則，每次呼叫都放進 system prompt
scripts/        ingest.py、lint_wiki.py、make_slides.py、render.py、llm.py
slides/         產生出來的簡報
runs/           每次簡報流程的紀錄（log.md + 中間的 json）
```

### Ingest 的 6 份資料

| 編號 | 資料 | 類型 | 為什麼選 |
|---|---|---|---|
| S01 | [AWS：What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/) | 入門網頁 | 新手版定義、「過度熱心新員工」比喻 |
| S02 | [Wikipedia：Retrieval-augmented generation](https://en.wikipedia.org/wiki/Retrieval-augmented_generation) | 百科 | 流程四階段、分塊、限制 |
| S03 | [Lewis et al. 2020（RAG 原始論文）](https://arxiv.org/abs/2005.11401) | 論文 | RAG 的由來、參數 / 非參數記憶 |
| S04 | [Gao et al. 2023（RAG 綜述）](https://arxiv.org/abs/2312.10997) | 綜述論文 | Naive / Advanced / Modular、RAG vs 微調 |
| S05 | [Anthropic：Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) | 技術部落格 | 進階做法、有具體數據 |
| S06 | [Karpathy：LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) | 想法文件 | 本作業的方法本身，也能拿來跟 RAG 比較 |

raw/ 裡放的是我讀完寫的**改寫筆記**（不是原文），工具只讀到摘要、沒對到原文的地方有標「未驗證」。

### 先討論、後生成

```mermaid
flowchart LR
  A[raw 筆記] --> B[discuss<br>LLM 寫討論稿：重點/新手卡點/<br>建議頁面/想問我的問題]
  B --> C{我看討論稿<br>寫 notes.md}
  C --> D[generate<br>寫來源頁 + 更新概念頁]
  D --> E[build_index<br>程式產生 index.md]
  E --> F{lint<br>壞連結/沒附來源/孤兒頁}
  F -- 有問題 --> G[fix<br>把錯誤丟回 LLM] --> E
  F -- 通過 --> H[寫 log.md]
  H -- 下一份資料 --> D
```

- **討論**（`python scripts/ingest.py discuss`）：每份資料先產生 `discussions/xx.md`，包含重點、新手可能卡住的地方、跟前面資料的關係、建議開哪些頁、想問我的問題。後面的資料會看到前面規劃好的頁面，避免開出名字很像的重複頁。
- **我回答**：討論稿裡問了 30 幾個問題，我把重要的決定寫進 [discussions/notes.md](discussions/notes.md)，例如：
  - 概念頁照建議全部開（一頁一個概念）
  - 標「未驗證」的數字只能放來源頁，概念頁不能用
  - 「RAG 不能防止幻覺」放在限制段，不要放開頭
  - Retro 太進階，概念頁不寫
- **生成**（`python scripts/ingest.py generate`）：照討論稿 + 我的意見寫頁面。已經存在的概念頁會把舊內容一起給 LLM，要求「增補、不要刪別的來源寫的東西」，不同來源說法不一樣時要寫「⚠️ 不同來源的說法」。
- **lint**（`python scripts/lint_wiki.py`）：純程式檢查，不過就把錯誤丟回 LLM 修，最多 2 輪。

結果：13 個概念頁 + 6 個來源頁，lint 0 個問題。

---

## 2. 簡報的 graph（`scripts/make_slides.py`）

### v2（現在用的）

```mermaid
flowchart TD
  T([主題：RAG 是什麼？]) --> P[plan_outline<br>讀 index.md，排 10~14 張大綱，<br>每張指定要用哪些 wiki 頁]
  P --> CO{check_outline<br>程式：張數、有沒有測驗/總結、<br>頁面存不存在、標題關鍵字有沒有在頁面裡}
  CO -- 不過，帶著問題重排<br>最多 2 次 --> P
  CO -- 通過 --> R[retrieve<br>把指定的 wiki 頁讀進來]
  R --> EF[extract_facts<br>每張抽 2~5 個重點：<br>白話重點 / wiki 原句 / 限定條件 scope / 頁面]
  EF --> CF{check_facts<br>程式：原句真的在那一頁嗎？<br>有沒有寫 scope？}
  CF -- 不過，只重抽那張<br>最多 2 次 --> EF
  CF -- 通過 --> W[write_slides<br>只用檢查過的重點寫投影片，<br>scope 不能刪]
  W --> CS{check_slides<br>規則：來源、≤5點、≤70字、<br>數字要在來源頁出現過、測驗答案<br>+ LLM 事實檢查}
  CS -- 不過，只重寫有問題的那幾張<br>最多 2 次 --> RW[rewrite] --> CS
  CS -- 通過 --> H[render<br>轉成單檔 HTML]
  H --> CH{check_html<br>張數對不對、每張有沒有來源}
  CH --> OUT([slides/index.html])
```

### 哪些步驟會重複？哪裡要檢查或重新生成？

| 節點 | 會不會重複 | 檢查方式 | 不過的時候 |
|---|---|---|---|
| plan_outline | 會（最多 3 次） | check_outline，程式檢查 | 把問題清單丟回去重排整份大綱 |
| extract_facts | 會（最多 3 次） | check_facts，程式比對原句 | **只重抽有問題的那幾張** |
| write_slides → rewrite | rewrite 會重複（最多 2 次） | 規則檢查 + LLM 事實檢查 | **只重寫有問題的那幾張**，其他張不動 |
| render | 不重複 | check_html | 只記錄 |

### 為什麼這樣設計

1. **能用程式檢查的就不用 LLM 檢查。** 原句比對、數字有沒有出現在來源頁、bullet 數量這些用程式查，結果穩定又不花額度；LLM 只負責「意思有沒有被改掉」這種程式查不到的。
2. **只重做壞掉的部分。** 一次重寫整份簡報，常常把原本對的改壞，所以 rewrite 只拿有問題的那幾張。
3. **每個迴圈都有次數上限。** 用完就把剩下的問題寫進紀錄給人看，不會無限重試燒額度。
4. **每一步都留紀錄。** `runs/時間_版本/` 裡有 log.md 和每一步的 json，出錯可以回頭看是哪一步的問題。

---

## 3. 實際執行紀錄

完整紀錄在 [runs/](runs/)，每個資料夾裡的 `log.md` 是逐步紀錄，`index.html` 是那次產生的簡報。

| 執行 | check_outline | check_facts | check_slides | 第 1 輪有問題的張數 | 問題類型 |
|---|---|---|---|---|---|
| [v1](runs/20261130_1158_v1/log.md) | （沒有這步） | （沒有這步） | 3 輪才過 | 2 張 → 第 2 輪變 3 張 | 刪掉限定條件 4 個、BM25 歸類錯 1 個、rewrite 改成 6 點 1 個 |
| [v2 第 1 次](runs/20261130_1203_v2/log.md) | 3 次都不過（**我的檢查有 bug**） | 1 次過 | 2 輪過 | 1 張 | 把 wiki 自己的解讀寫成 Anthropic 的說法 |
| [v2 第 2 次（最終版）](runs/20261130_1209_v2/log.md) | 第 2 次過 | 1 次過 | 3 輪過 | 3 張 → 第 2 輪 2 張 | 寫了附的頁面以外的內容 3 個、多加「常見」1 個、限定條件 1 個 |

v1 的例子（[log](runs/20261130_1158_v1/log.md)）：

- wiki 寫「**基礎版 RAG** 的問題：單次檢索對**複雜問題**不夠」→ 投影片寫成「單次檢索不夠」，變成所有 RAG 都這樣。
- wiki 寫「**和微調相比**，RAG 延遲較高」→ 總結頁寫成「延遲也較高」，少了比較對象。
- 第 1 輪重寫第 11 張後，它變成 6 點（新的錯）；第 2 輪 LLM 檢查又抓到第 1 輪沒抓到的 #5、#9。

### Ingest 的紀錄

- discuss 第一次跑的時候 prompt 沒給檔名，LLM 每份都在問「raw 檔名是什麼」，還把來源頁列成概念頁（[留在 runs/discuss_v0_bad/](runs/discuss_v0_bad/)）。修 prompt 後重跑就正常了。
- generate 6 份資料，每份寫完都跑 lint，6 次都第一次就通過，修正迴圈沒有被觸發。

---

## 4. 反思

**哪一個節點最常出錯？**
`write_slides`。三次執行 check_slides 抓到的問題全部都是 write_slides 造成的。原因是它要把很長的 wiki 頁壓成每點 60 字以內，壓縮的時候 LLM 最先丟掉的就是「只針對基礎版」「和微調相比」這種限定條件，句子讀起來很順，但意思變成了通則。另外 LLM 事實檢查本身也不穩定，同一張投影片第 1 輪沒抓到、第 2 輪才抓到。

**把檢查往前移到哪一步？**
原本（v1）只在投影片寫完之後才檢查。v2 在 `retrieve` 和 `write_slides` 中間加了 `extract_facts → check_facts`：寫之前先把每張要講的重點抽出來，每個重點都要附 **wiki 原句**和**限定條件 scope**，然後用程式比對原句是不是真的在那一頁。write_slides 改成只能用這些重點，而且 scope 不能刪。這樣「內容從哪來」在寫之前就確定了，不用等寫完再請 LLM 猜。

**有沒有因此修改 workflow / graph？為什麼？**
有，改了三個地方：

1. 加 `extract_facts` / `check_facts` 兩個節點（上面說的）。
2. `rewrite` 的 prompt 補上「最多 5 點、限定條件不能刪」，因為 v1 的 rewrite 修好一個錯又做出新的錯。
3. `check_outline` 其實是我一開始就猜「大綱會出錯」而先寫的，結果 v1 大綱根本沒錯；v2 第 1 次跑反而是**檢查本身有 bug**：中文標題沒有空格，「混合搜尋與重新排序」整串被當成一個關鍵字，當然找不到，害它白白重排兩次。修成先用「與、和、的、及」切開。這讓我學到檢查也要先測過，不然會變成新的錯誤來源。

**誠實的結果：** v2 之後「刪掉限定條件」的錯從 4 個降到 0~1 個，原句比對兩次都一次通過。但最終版 check_slides 還是跑了 3 輪，因為出現新的錯誤類型：write_slides 會寫「附的頁面以外」的東西（例如第 8 張寫了 2020 年，但它附的 semantic-search 頁沒寫年份）。只跑了 3 次，LLM 每次輸出也不一樣，不能說 v2 一定比較少輪。下一步想做的是：投影片的 sources 直接由程式從重點的 page 欄位產生，不讓 LLM 自己填，再加一個「每個 bullet 都要對得到某個重點」的程式檢查。

---

## 怎麼重跑

```bash
cd scripts
python ingest.py discuss          # 產生討論稿
#（看 discussions/，把意見寫進 discussions/notes.md）
python ingest.py generate         # 生成 wiki + lint
python lint_wiki.py               # 單獨跑 lint
python make_slides.py "RAG 是什麼？"        # v2
python make_slides.py "RAG 是什麼？" --v1   # v1 對照
```

需要 Python 3.11 和 Claude Code（找不到時用 `CLAUDE_BIN` 環境變數指定 claude.exe 路徑）。
