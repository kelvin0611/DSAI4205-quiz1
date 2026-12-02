# DSAI4205 Final 溫習包 — STATUS

> 新對話開工時：先讀呢個檔，跟「下一步」繼續。每完成一個 html 就更新。
> 每個 html 都要跟 Quiz 2 溫習包嘅做法（出題分析、practice paper 答案、由零講起嘅筆記 + SVG、
> MCQ／fill-in／計算 drill／短答、廣東話解釋 + 英文術語、常見疑問、答案實際跑過核對、
> 單一自包含 HTML、手機／iPad 唔溢出、深色模式）。

## 考試資料
- 形式：2 小時，closed book，100 分（Exam Review 錄音 2026-11-29 更新）
  - Section A：10 題 MCQ
  - Section B：4 條長題，全部 problem solving，唔考解釋題；公式印喺卷尾；DataFrame 約 20%
- 範圍：L1–L8（Exam Review.pdf）；Kelvin 確認跟 Exam Review，Week 11–12 嘅 Recommendation／NoSQL 唔考
- 最重要參考：lecture/pdf/DSAI4205_Exam_Revision_Questions_202627.pdf（同 2026s2 真卷幾乎一樣）
- 2023s2、2024s1/s2、2025s2 係舊科 COMP4434，只有 PageRank 同 MapReduce pseudocode 有參考價值
- 考試日期：2026-12-05
- 老師講：MCQ 10–15 題；長題全部係 problem solving（計數、畫圖、寫 code，同 Quiz 2 Q1 嗰類），唔考背書
- Exam Review p.2 嘅「MC／長題」表喺 PDF 係空白；Kelvin 之後知道就再更新

## 檔案分組（Kelvin 已確認 2026-11-22）
| 檔案 | 內容 | 狀態 |
|---|---|---|
| final/index.html | 總覽：一分鐘重點、出題分析（手機卡片表）、預測、Revision Qs 全答（PageRank 改 LaTeX + 計法表）、跨課模擬卷、LaTeX formula 表 | ✅ 新格式更新 2026-11-22 |
| final/P1-L1-L2.html | **2026-11-23**：加 Netflix 4V practice（#netflix）。原有內容 + 新增：一分鐘重點、divide & conquer 圖、HDFS block/replication 圖、Dask chunk sum 圖、MapReduce 三色流程圖 | ✅ 新格式更新 2026-11-22 |
| final/P2-L3-L4.html | 原有內容 + 新增：一分鐘重點、lazy evaluation 圖、map vs flatMap、reduceByKey vs groupByKey 圖、DataFrame + UDF 資料流 + 步驟；**2026-11-23 第一批**：#ops2 mapValues／flatMapValues／countByKey／countByValue（H4）、#top2 top-2 URL 三種寫法（H5）、5 MCQ、2 FAQ | ✅ 2026-11-23 |
| final/P3-L5-L6.html | 原有內容 + 新增：一分鐘重點、BPE 流程圖、TF-IDF LaTeX 公式 + 流程、Levenshtein DP 三鄰居圖 + LaTeX、embedding 重點；**2026-11-23 第一批**：Levenshtein 兩擺法並排 + 判斷方法（H1）、BPE segmenter（H2）、新 section 四「RDD 手計 TF-IDF」（H3），section 編號順延到十一 | ✅ 2026-11-23 |
| final/P4-L7.html | **2026-11-23 第一批**：7b complete algorithm、8 MapReduce 改 slide Links.txt、新 section 六 T7 RDD PageRank（fill-in + 收斂），MCQ／短答／FAQ 順延做七–九。PageRank：**新版樣板（2026-11-22 重寫）**：8 個概念卡（一句講完／點解／圖解／例子／易錯）、10+ 幅 SVG 圖同流程圖、LaTeX 公式、2025s1 Q3 逐步表格答案、RDD pipeline 圖、4 drill、20 MCQ、FAQ | ✅ 新格式完成（Kelvin 已確認格式） |
| final/P5-L8.html | **2026-12-01 加 68 張 slide 截圖**；**2026-11-23 第一批**：centrality 兩大類卡、eigenvector slide 例子、betweenness 兩個 slide 例子、5 MCQ、2 FAQ。Graph：**新格式（2026-11-22 重寫）**：答題流程圖、6 張筆記概念卡 + 5 張 centrality 概念卡、12 幅 SVG（degree、density、diameter 路徑、CC highlight、BFS 流程、closeness、betweenness diamond、認圖示意）、LaTeX、2026s2 Q5 + 2025s1 Q2c 全答、4 drill、18 MCQ | ✅ 新格式完成 |
| final/mock2.html | （2026-11-23 只係重新 build，令 inline LaTeX render）第二套長題模擬卷：PageRank 3 條（基本、dead end、spider trap + RDD fill-in）、MapReduce 3 條（combinatorial pair + fill-in、filter+count、inverted index 帶次數）、Graph 3 條（基本量度、centrality、有向圖）、marking scheme、FAQ；全部數字 numpy/networkx 核對 | ✅ 完成 2026-11-22 |

## 點樣改／加頁
- 原始內容喺 final/_src/parts/*.html，模板同 CSS/JS 喺 final/_src/build.py
- 改完 parts 之後：`cd final/_src && python3 build.py <檔名>.html`，輸出喺 _src/out/，再 copy 去 final/
- 圖表答案用 Python（numpy、networkx）核對；pyspark 裝唔到，用 Python 模擬 RDD 邏輯

## 下一步
- **2026-12-01 進行中：全站加 slide 截圖（Kelvin 要求「全面都截圖」）**
  - **進度（session 1，2026-12-01）**：✅ **P4 完成**（53 張：L7 p.3–50 除咗封面 p.1、agenda p.2、section 封面 p.13／29／42、Any questions p.51；+ RQ p.7、PP25s1 p.5／6／7／10、PP26s2 p.5、ASM2 p.1／2）。build ✅、check_shots ALL OK ✅、390px 冇 overflow／冇 KaTeX error ✅、已 copy 去 final/。
    ER p.102–114 同 L7 slide 內容重複，P4 冇放（用 L7 版）。
  - **進度（session 2，2026-12-01）**：✅ **P5 完成**（68 張：L8 p.3–65 除咗封面 p.1、agenda p.2、section 封面 p.18／27、Any questions p.66；+ PP25s1 p.5、PP26s2 p.7、RQ p.8、ASM2 p.3–6）。build ✅、check_shots ALL OK ✅、390px 冇 overflow／冇 KaTeX error ✅、已 copy 去 final/。
    p.28–30、32（centrality 引言）插喺 #types 概念卡之前；slide 筆誤記低咗：p.3 右邊例子其實係 directed、p.42 harmonic 實際 2.58（slide 寫 2.5）。
    container 驗證方法：device 寫過嘅檔 stage 唔到 → container `git clone` repo（HEAD 同 device 一樣），喺 container 跑 ins_shots + build，md5 同 device out/ 一樣先做 overflow390。
  - **進度（session 3，2026-12-02）**：✅ **P2 完成**（159 張：L3 63 張〔p.3–67，除咗 cover p.1、agenda p.2、section 封面 p.23／45、Any questions p.68〕、L4 75 張〔p.6–83，除咗 cover、agenda、p.3–5（同 L3 p.8–10 重複）、section 封面 p.32／48／69、Any questions p.84〕、T3S 6、T4S 5、Quiz 2 p.2–4（MCQ）＋ p.7–9（Q1）、PQ2 p.1–3、PP25s1 p.3）。build／check_shots／390px ✅，已 copy。
    頁面分配：PP25s1 p.2 Q1a、PP26s2 p.2 Palantir → P1；PP25s1 p.4、p.8，PP26s2 p.6，Quiz 2 p.5–6、p.9（Q2），PQ2 p.4–7 → P3；PP25s1 p.1、PP26s2 p.1、p.3–4（mutual friends）、RQ p.1–6 → index（答案喺 index #rq）。PP25s1 p.9 係空白答題頁，唔放。
  - ✅ **P1 完成**（98 張：L1 p.3–41〔除 cover、agenda、Any questions p.42〕、L2 p.3–58〔除 cover、agenda、section 封面 p.20／39／45、Any questions p.59〕、Quiz 1 p.1–4（MCQ，放 #mcq）、PP26s2 p.2（#case）、PP25s1 p.2（#past））。另外 Quiz 1 p.5（Section B Q1）放 P2 #short、p.6–7（Section B Q2 平均分）放 P2 #dffill（工具檔 notes_P2b／map_P2b）。P2 而家 162 張。
  - ✅ **P3 完成**（142 張：L5 p.3–63〔除 cover、agenda、section 封面 p.12、Any questions p.64〕、L6 p.3–71〔除 cover、agenda、Any questions p.72〕、T5S p.2–5、PQ2 p.4–7（放喺 Practice Quiz 2 原題前）、PP25s1 p.4、p.8、PP26s2 p.6、Quiz 2 p.5–6（MCQ））。
  - ✅ **index 完成**（13 張：ER p.2 考試範圍、兩份真卷封面、RQ p.1–8、PP26s2 p.3–4 mutual friends）。ER 其餘頁同 lecture slides 重複，唔放。
  - ✅ **mock2 完成**（15 張：每條題目下面放對應 lecture slide —— L7 power iteration／Google matrix／dead end／spider trap、L3 MR pseudocode／inverted index、L8 diameter／CC／closeness／betweenness／directed distance、PP26s2 p.3）。
  - **全站截圖完成（2026-12-02）**：P1 98、P2 162、P3 142、P4 53、P5 68、index 13、mock2 15，共 551 張；check_shots ALL OK；7 頁 390px 冇溢出、冇 KaTeX／JS error。final/img 約 44 MB。
    新記低嘅 slide 筆誤（只寫喺截圖解釋，未入 index #typos）：L3 p.48 註解「1 to 10」其實 0–9；L3 p.51「1 vs 6 output」；L3 p.53 subtract 文字 {1,2} vs 輸出 [1,1,2]；L4 p.6 twitter 嘅 category 寫錯；L4 p.28 Kennth；L4 p.45 king_Fish；L2 p.47 pares_dates；L6 p.30 中間 dot product 照抄 0.1024（實際 0.1856）；L6 p.41 104.1 對唔上表；L6 p.62 loss 用 log₁₀。Quiz 2 Q10 BPE (m,o)／(o,p) 打和 9 次。
  - 下一步：等 Kelvin 睇；要 push 先 commit（img 好多，留意 repo 大細）。
  - 工具（_src/shots/）：notes_<頁>.txt（每張：`KEY|頁|標題` + 2–4 行 point）、map_<頁>.json（[錨點文字, concept/after/before, [[KEY,頁],…]]，concept = 插喺嗰張概念卡 `</div>` 之前）、
    `python3 shots/ins_shots.py parts/<頁> shots/notes_<頁>.txt shots/map_<頁>.json` 插入；`python3 shots/overflow390.py <頁>` 喺有 playwright + /opt/npm-tools katex 嘅 container 跑（out/ 要先 build）。
  - 注意：device_stage_files 唔肯 stage device 新寫嘅檔（話 hardlinked）；睇圖要直接 stage slides_jpg 原檔，喺 container 用 PIL 砌 montage（2 張一幅）再睇。build 都喺 container 做（stage build.py、q1/q2.html、q*mcq.json）。
  準備（之前已完成）：
  - 所有 PDF 已轉 JPG（約 75 KB 一張）：../revision/_audit/slides_jpg/<KEY>/p<頁>.jpg
    KEY：ER（Exam Review）、RQ（Revision Qs）、L0–L8、PP25s1、PP26s2（past paper）、ASM2、Q1、Q1S、Q2、Q2S、PQ2、PQ2S、T3S、T4S、T5S
  - HTML 寫法（每張圖一個，一律收起，唔可以有 open）：
    <details class="shot"><summary>L7 slide 24：<slide 標題></summary><figure><img src="img/L7/p24.jpg" loading="lazy" alt="L7 slide 24">
    <ul><li>呢張 slide 講咩（一句）</li><li>圖入面要睇嘅位（箭咀、符號、公式、表格）</li><li>考試點用（定義／比較／易錯）</li></ul></figure></details>
  - build.py 會自動將用到嘅圖由 slides_jpg copy 去 final/img/ 同 _src/out/img/（只 copy 用到嘅）
  - 檢查：cd final/_src && python3 check_shots.py（冇 open、每張 2–4 點、路徑存在、同頁唔重複、全部 img 喺 details.shot 入面）
  - 規則：每張圖要真係睇過先寫；只寫圖上有嘅內容；同一頁同一張 slide 唔重複；**其他內容一律唔郁**（只係插入 details.shot）
  - 次序：P4 → P5 → P2 → P1 → P3 → index → mock2；每頁做完 build、check_shots、Playwright 390px，copy 去 final/，更新呢度
- **2026-11-29 新資料**：老師 Exam Review 錄音分析喺 ../revision/_audit/TRANSCRIPT_ANALYSIS.md（原文 exam_review_transcript.txt）。
  考試 = 10 MCQ + 4 長題；DataFrame 佔 20%；PageRank 可能係 Assignment 2 變化題；MapReduce 考一階段 join 變化題；BPE、4V case study、PageRank code、Dask code 唔考長題。
  要按 TRANSCRIPT_ANALYSIS.md 最尾「溫習包要改」更新溫習包（**✅ 完成 2026-11-29**）。
  - ✅ P4 #a2（Asm2 Q1 全答 + V1 dead end + V2 spider trap β=0.85 + Q2 簡短答案「今次唔考 code」）、#code #t7 加「今次唔考長題」、+3 MCQ
  - ✅ P1 #join（一階段 reduce-side join：ER Phase 1 流程圖、J1 Orders⨝Customers、J2 Visits⨝UrlInfo，emit pseudocode + mapper／shuffle／reducer 表 + RDD 兩種寫法 + emit 易錯框）；#case、Dask 5 張卡加降級標籤
  - ✅ P2：點考表加 DataFrame 20%、link 去 P1 #join；PageRank code 行加標籤
  - ✅ P3 #sgcbow（skip-gram／CBOW 用邊個 embedding 概念卡 + SVG，唔考公式）；BPE 兩張卡 + 點考表加「今次唔考長題」；+2 MCQ
  - ✅ P5 #a2（Asm2 Q3、Q4、Q5 全答 + V3、V4 變化題）、#fill（填表題 F1、F2）
  - ✅ index：考試格式改「Section A 10 MCQ + Section B 4 長題」、DataFrame 20%、公式印卷尾；新增「Exam Review 錄音：老師親口講嘅重點」表；預測表重寫（加「今次唔考長題」級別）+ Section B 四條預測 + 溫習次序；BPE／Big Data Vs 行加標籤
  - build.py 加 .t-skip 標籤樣式（灰色「今次唔考長題」／「只考 MCQ」）
  - 檢查：Playwright 390px + 本機 KaTeX，6 頁冇橫向溢出、冇 .katex-display 溢出、冇 KaTeX error、冇 JS error；所有新數字 numpy／networkx／Fractions 核對
  - 下一步：等 Kelvin 溫習時嘅問題補 FAQ／drill；Revision Qs 答案下星期出，出咗對返 index #rq
- **第二批完成（2026-11-23）**：中優先其餘項目 + slide 筆誤統一入易錯框（每頁易錯框 + index #typos 一覽）；低優先唔做。之後：等 Kelvin 溫習時嘅問題補 FAQ／drill。
  - ✅ index：#typos 筆誤一覽；7 頁全部 rebuild（build.py KaTeX √ 修正生效），mock2 拆咗一條太闊嘅公式
  - ✅ P5 第二批 2026-11-23（degree distribution、MSN／PPI + 真實網絡共通點、harmonic 例子、edge betweenness、diameter 特殊圖、Ax = λx + strongly connected、centrality 對比、Krackhardt kite + limitations）
  - ✅ P4 第二批 2026-11-23（PageRank score 圖 C 34.3、toy example、3-cycle + uniqueness、8 GB／10N 數字、r = βMr + (1−β)/N 推導、A–D 收斂 1/3、2/9）
  - ✅ P3 第二批 2026-11-23（stemmer vs lemmatizer + Porter m、POS filter、one-hot、vector space cosine、Jaccard bit vector、相似度 RDD 寫法表、T06 = CBOW + shape）；build.py 修 KaTeX √ 顯示
  - ✅ P2 第二批 2026-11-23（Redis vs RDD、ratings.csv 3 job + DAG、T3 細 operator 輸出、palindrome + inverted index 逐步、word count DataFrame、速度圖、Catalyst 前後、zipWithIndex、sub-query + window 輸出、T4 hills）
  - ✅ P1 第二批 2026-11-23（四層 components、三條路、task graph low/high-level、lazy 證據、dask.delayed + threads 公式、T2 chunk 實驗、rechunk、Dask DataFrame dtype／dask.compute／persist／map_partitions）
- 第一批（2026-11-23 完成，Kelvin 已確認）：H1–H12 + 中優先 #17（Netflix 4V，P1）。第二批（其餘中優先 + slide 筆誤統一入「易錯」框）等 Kelvin 確認第一批先做；低優先唔做。清單狀態喺 ../revision/_audit/AUDIT.md 尾。
  - ✅ P3（H1、H2、H3）2026-11-23
  - ✅ P1（#17 Netflix 4V practice question，#netflix）2026-11-23
  - 下一步：Kelvin 睇完第一批（P1 #netflix、P2 #ops2 #top2、P3 #lev #bpe-seg #tfidfrdd、P4 #complete #mr #t7、P5 #types #eig + betweenness 例子）確認冇問題，就做第二批（AUDIT.md「中優先」其餘 + 📝 slide 筆誤統一入易錯框）。
  - ✅ P5（H10 #eig 老師 5-node eigenvector 例子、H11 betweenness path／bow-tie、H12 #types 兩大類）2026-11-23
  - ✅ P4（H6 #complete、H7 新 section 六 #t7、H8 #mr Links.txt（順手更正舊圖 C → A 嘅錯）、H9 β 字眼；index 一分鐘重點同步改）2026-11-23
  - ✅ P2（H4 operator 表 #ops2 + cross-link 去 P3、H5 top-2 三種寫法 #top2）2026-11-23
  - build.py 修正：inline LaTeX \\( \\) 之前因為 JS 跳脫錯咗，一直冇 render，仲令普通括號被當成數學；已修好（所有頁要重新 build）。
  - 檢查：除咗截圖，仲用一段 Playwright script 搵 `.katex-display` scrollWidth > clientWidth（手機要橫 scroll 嘅公式），有就拆開
- 截圖：container 用 Playwright（node）+ 本機 KaTeX（/opt/npm-tools/node_modules/katex）攔截 CDN，可以睇到 LaTeX render 效果。
- **進行中：完整補讀（2026-11-23 Kelvin 要求）**。之前 session 冇讀晒 lecture：L1–L4 冇讀（靠 Quiz 1/2 溫習包）、L5–L6 只睇標題、Exam Review 只讀前半、slides 嘅圖大部分冇睇、tutorial 冇讀。
  計劃同進度喺 ../revision/_audit/AUDIT.md；文字已抽好喺 ../revision/_audit/*.txt。
  做法：一份份讀（文字 + 圖片頁 contact sheet），每讀完一份即刻將發現寫入 AUDIT.md，全部讀完先改溫習包。可能要分 2–3 個 session。
  **2026-11-23 session 1 進度**：Exam Review、L1–L6 讀晒（文字 + 圖），發現 51 點寫咗入 AUDIT.md。下一個 session 由 L7 圖開始，再 L8 圖、L0、tutorials。睇 AUDIT.md 尾「下一個 session 由呢度繼續」。
  **2026-11-23 session 2 進度**：L7（51 頁全部）、L8（66 頁全部）、L0、T1–T5 solution PDF 讀晒，發現加到第 95 點。**淨低 6 個 notebook（nb_Tutorial_2–7）**，session 3 做；之後整理「要補嘅清單」俾 Kelvin 確認先改。
  **2026-11-23 session 3 進度**：6 個 notebook（T2–T7）讀晒，發現加到第 133 點。**完整補讀完成**。「要補嘅清單」（12 項高優先 + 中／低優先）喺 AUDIT.md 尾，**等 Kelvin 確認先改溫習包**；仲有 3 個問題要佢答（Levenshtein 擺法、低優先做唔做、TF-IDF drill 放邊頁）。
- Kelvin 要求：筆記要詳細（佢從未讀過 notes）、唔好資訊堆埋一齊、多圖同流程圖、數學用 LaTeX、淺色版（Quiz 2 配色）
- Kelvin 已確認新格式（2026-11-22）。6 頁全部已更新（P4、P5 完全重寫；index、P1–P3 加概念卡、圖、LaTeX、手機卡片表）
- 所有字多嘅表（≥3 欄、平均每格 >14 字）會由 JS 自動喺手機變卡片；唔想變就加 class="nostack"
- LaTeX 經 KaTeX CDN 喺瀏覽器 render（container 預覽唔到，要 Kelvin 喺手機確認）
- mock2.html 已完成（nav 有「模擬卷 2」，index 第四部分尾有連結）
- 下一步：等 Kelvin 溫習時嘅問題，補 FAQ／drill；如果知道老師邊課考 MC 邊課考長題，更新 index 預測表
- 新格式：每個概念一張 .concept 卡，用 .lab 標籤分「一句講完／點解／圖解／例子／易錯」；每 section 開頭 .key「一分鐘重點」；
  文字多嘅表加 class="stack"（手機變卡片）；公式用 $$...$$ 同 \( \)（KaTeX CDN）；步驟用 ol.steps
- 5 個 P 頁同 index 全部完成；等 Kelvin push 上 GitHub Pages（https://kelvin0611.github.io/DSAI4205-quiz1/final/）
- 之後按 Kelvin 溫習時嘅問題補 FAQ／drill；如果老師講咗邊課考 MC 邊課考長題，更新 index 預測表

## 內容來源備註
- P1、P2、P3 部分筆記、MCQ、填充直接由 Quiz 1（_src/q1.html）同 Quiz 2（_src/q2.html）溫習包抽出（build.py 嘅 {{SEC}}、{{BLK}}、{{MCQ}}、{{CONCEPT}}、{{Q2EXAM}} placeholder）
- 新寫內容：index 全部、P4、P5 全部，同 P1–P3 嘅期考專用部分

## Kelvin 唔熟／想補嘅位
- Levenshtein：row/column 擺法同 insert/delete 方向 → 2026-11-23 P3 已加兩擺法並排（老師 slides：target 放 row、↑ = insert；Quiz 2 真卷：source 放 row、↑ = delete）
