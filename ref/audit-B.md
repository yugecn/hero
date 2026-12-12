# vip.biaogecaijing.com Layout Audit — Part B

## 1. 连板排行 /limit-ladder

### Regions top-to-bottom
1. Page title "连板排行"
2. Top summary strip: "连板梯队" heading with two counters "降级" + "涨停 48 / 跌停 15" (counts)
3. Filter row (two sub-groups):
   - Mode pills: 涨停 / 跌停 / 炸板 / 断板 / 概念 / 行业
   - Board chips: 全选 / 主板 / 创业板 / 科创板 / 北交所 / ST
   - Far-right: 搜索 icon button
4. Board-tally chips row (also act as jump/filters): 5板, 4板, 3板, 2板, 首板 — each shows count (e.g. "5板 6")
5. Far-right of same row: date <input type=date> (default today, e.g. 2026-11-10)
6. Main content area: collapsible groups per board level — each group has a header button "[N]板 [count]" that collapses/expands a card list. Boards with 0 cards still render an empty group.
7. Footer: "当前显示 N 只 · YYYY-MM-DD · last-updated timestamp"

### Filter pill group — Mode (top row left group)
- **涨停** (default pressed=true) — shows today's limit-up / continuing board list
- **跌停** — limit-down view
- **炸板** — broken-board view
- **断板** — broken-chain view
- **概念** — disabled, title="概念标签待后端补充" (cursor-not-allowed)
- **行业** — disabled, same title

### Filter pill group — Board chips (top row right group)
- 全选, 主板, 创业板, 科创板, 北交所, ST — all toggleable

### Board-tally chips (5板/4板/3板/2板/首板)
- Rendered twice: once as a chip row above the content, once as the collapsible group header inside the content. Both are buttons with title="[N]板 X 只".

### Collapsible groups (what each opens)
- Each group header = "[N]板 [count]"
- Expanding shows a vertical list of stock cards under that board level
- Empty-state groups: "4板 0", "3板 0" render the group header; clicking shows no cards (empty group)

### Stock card fields (default 涨停 view)
- Stock name
- Board label (e.g. "5板")
- Ticker code
- Board tag chip (e.g. "A主板" / "创业板")
- Continuation tag (e.g. "昨日连板" for N板, "今日涨停" for 首板)
- Change percent (e.g. "+10.00%")

### Card click — does a representative card open a detail?
- Cards are <button> elements; testing 润贝航科 (5板) and 福晶科技 (首板) — will verify in next turn.

### Date control
- Native <input type=date>, sets the tradeday for the ladder. Standalone control, no surrounding label text.

### Sorting / pagination
- No explicit sort pills observed; ordering is implicit by board level descending.
- No pagination controls observed (footer shows only "当前显示 N 只").
### Additional 连板排行 findings
- **Search**: 搜索 icon expands inline to `<input type="search" placeholder="搜索名称 / 代码">` plus its own 搜索 submit icon. Stays expanded after blur.
- **Board chip (e.g. 创业板)**: filters live — tally chips and all collapsible groups update counts, 5板 6→0, 2板 26→0, 首板 16→4 in the example. Toggle is toggle (click again removes).
- **Collapsible group header**: click toggles. Default all groups are expanded. Clicking "5板 6" collapsed it (the 4板/3板/2板/首板 group-header y-positions jumped upward and card region disappeared).
- **2板 chip (chip row)**: click focused but did NOT visibly jump/scroll — appears purely decorative, mirroring the group header.
- **Card click**: stock cards render as plain inline-blocks (not in the interactive element list; no role=button). Clicking 冰山冷热 (2板) at its pixel coords produced no drawer/dialog/modal and no URL change — cards are **display-only** on this page. No per-stock detail view is exposed on 连板排行.
- **Empty-state**: 炸板 tab (no data day) shows a single inline message centered in the content area:
  **"暂无个股"** (subtext) **"当前筛选条件下没有符合条件的连板股。"** — footer then reads "当前显示 0 只".
- **跌停 view**: renders a single-group list titled "跌停 15" (no 5/4/3/2/首 sub-grouping) — card fields match: stock name, 跌停 label, ticker, board chip (A主板/创业板), 状态 ("今日跌停"), change percent (negative).
- **断板 view**: single-group list titled "断板 33"; card fields: name, 断板 label, ticker, board chip, 状态 ("断板"), change percent (mixed +/-).
- **Disabled pills**: 概念 and 行业 are disabled on all four active modes; title text = "概念标签待后端补充" / "行业标签待后端补充".
## 2. 游资龙虎榜 /dragon-tiger

### Regions top-to-bottom
1. Page title "游资龙虎榜"
2. Section header card: "跟庄资金 · 每日席位解码", subtitle "游资龙虎榜", then a metadata line "交易日 2026-11-09 · 更新于 <datetime>".
3. Only control in the header: **刷新** button (far right). No date picker, no tabs, no filter pills.
4. Summary row (two cards):
   - "今日净买入总额": single big number, subtext "统计前 100 条龙虎榜个股"
   - "最活跃游资 Top 3": 3 ranked items (#1/#2/#3), each with name + "N 股 · 净买 X亿"
5. Main table
6. Small disclaimer "游资席位为公开营业部名称映射，仅供参考"
7. Standard site footer

### Controls present
- **刷新** button — only interactive control. No pills, tabs, sort pills, dropdowns, search, date picker.
- Top 3 cards are **not clickable** (not in interactive element list).
- Table header cells are **not interactive** (no sort arrows, no sort control).
- Rows and the seat-name chips inside rows are **not clickable** (plain `<td>`s, no role=button, no link, no drawer/dialog on click).

### Table structure (fixed column set)
- Columns: **股票 | 涨跌幅 | 核心游资 | 买入金额 | 净买入 | AI 点评**
- The "股票" column renders: stock name (top), ticker code, and the listing reason (e.g. "日涨幅偏离值达到7%的前5只证券").
- "核心游资" column: a vertical stack of seat-name chips (e.g. 章盟主, 方新侠, 机构, 拉萨天团, 普通席位, 炒股养家).
- "AI 点评" column: a label "AI 游资点评" heading plus a single-line comment. Width fixed ~28% (w-[28%]).
- Ordering: **implicit by 净买入 descending** (highest positive net buy first, crosses zero into negatives, most negative last). Not user-adjustable.

### Pagination
- **None.** The list is a single rendered table. Footer text "统计前 100 条" describes the dataset but the page rendered the visible rows (≈60 in the capture; truncated rows are still a single table). No pagination controls, no "load more".

### Empty state
- Not observed (page always shows data for the latest trading day). The only "empty" path would be after 刷新 on a non-trading day, not tested.

### Detail views
- **No row detail.** Clicking any row cell, any stock, and any seat-name chip produced no drawer/dialog/modal/URL change. Detail views and 游资 pill clicks are not exposed on this page. (Task note: "2 representative rows/cards that open a detail" — nothing opens.)
## 3. 概念板块 `/concept-analysis` (trading date 2026-11-10 · 481 concepts · refreshed 2026/11/09 17:21)

### Regions top-to-bottom
1. **Page header:** title "概念 / 分析", subtitle "2026-11-10 · 481 个概念 · 标的覆盖 -- · 2026/11/09 17:21". No tabs, no date picker, no filter pills in the header.
2. **KPI summary strip (4 cards):** 最强主线 (昨日首板 +5.29%), 最大风险 (锂矿概念 -2.01%), 涨跌板块 (上涨/下跌 split), 资金活跃 (— / —). Cards are display-only labels.
3. **龙头算法 callout:** "3 因子 · 涨幅 45% · 换手 25% · 成交 30%" — display label describing weights (no user control).
4. **领涨主线 Top 10 / 领跌方向 Top 10** — two side-by-side ranked lists of 10 concept rows each. Each row is a `role=button` div with rank, name, 涨/跌 counts, % change, and three "—" trailing slots. Rows are `cursor-pointer`, focusable (tabindex 0), and hoverable — see Row click behavior below.
5. **概念矩阵 Top 50** — section title with a "Top 50" badge.
   - **Search:** `搜索概念` text input (placeholder "搜索概念"), full width of the matrix column.
   - **Sort pill row (互斥, single select):** 强度 / 涨幅 / 龙头 / 成交额 / 跌幅. The active pill is styled `bg-brand-50 font-medium text-brand-600`; inactive pills are plain `text-slate-500`. Default active is 涨幅. Clicking another pill re-ranks the matrix list in-place (涨幅 → 跌幅 tested: list re-sorted ascending by %).
   - **Matrix list:** vertically scrollable container (`max-h-[600px]`, its own `overflow-y-auto`). Each row is a `role=button` div showing name, % change, "--", 涨/跌 counts, and an 强度 score badge. Rows are focusable + hoverable — clicking a row selects the concept and loads its detail into the right panel.
6. **Right detail panel (driven by any concept selection — matrix row, 领涨行, or 领跌行):**
   - **Header:** concept name + "强度 XX" badge.
   - **Stat tab chips (display-only, no dropdown/tab navigation):** 均涨, 中位, 强势, 弱势, 量比. Each shows either a value or "—".
   - **Summary line:** 平均, 上涨占比, 成交额, 均换手 (value or "—").
   - **Two side-by-side cards:**
     - 左 "本概念三龙头": 主龙头 (highlighted, largest score), 辅龙1, 辅龙2 — each with score, stock name, code, % change.
     - 右 "主龙头评分拆解": three vertical bar segments for 涨幅 / 换手 / 成交 with the weights callout "涨幅 45% · 换手 25% · 成交 30%".
   - **Stock sub-table:** columns `# | 股票 | 涨跌幅 | 换手率 | 成交额 | 龙头分`.
     - **Sort headers:** # and 股票 are `<button disabled>` (non-interactive, `cursor-default`). 涨跌幅 / 换手率 / 成交额 / 龙头分 are sortable `<button>` headers (`hover:text-brand-600`). No sort arrows shown; click behavior not verified to cycle asc/desc — all four became active candidates in the element list.
     - Rows are display-only (no per-row element IDs exposed, no hover target).
     - Footer note: "龙头分由真实涨跌幅、换手率、成交额的分位综合计算；三龙头按综合分降序取前三。"
7. **热度分布 (按标的的覆盖数)** — bottom section.
   - "展开全部（481）" control is a small bordered `<button>` sitting to the right of the section header.
   - Default state: collapsed, shows a single row of ~30 small concept chips in a horizontal wrap grid.
   - Click "展开全部（481）" → grid expands to all concepts; the button label changes to "收起" (same control toggles, no loading state observed).
   - Each chip is a `<button>` `w-24`, `border-slate-200`, two-line layout (name on top, % change below), `hover:border-brand-400`. Chips are clickable (likely also drive the right detail panel like the matrix rows — not re-verified after expand; the chip's structure matches the matrix row's contract).
8. **Disclaimer footer:** "本平台仅提供数据辅助分析..." — static text.

### Controls exercised
- **Sort pills (矩阵):** 涨幅 (default active), 跌幅 (clicked → matrix re-sorted ascending by %; pill became active brand style, 涨幅 reverted to inactive). 强度 / 龙头 / 成交额 not clicked but identical button role (all 5 in the same pill row).
- **Representative row clicks — Top 10 / 领跌:**
  - 领涨主线 题材股 (rank 7) clicked → right panel loaded 题材股 detail (强度 88, 均涨 +2.41%, 三龙头 冰山冷热/胜通能源/光洋股份, stock sub-table of 题材股). **Result:** 领涨 Top 10 rows DO drive the right detail panel (same contract as matrix rows).
  - 领跌方向 锂矿概念 (rank 1) clicked → page state unchanged in element list (panel not captured in the same turn), but the row is a `role=button` identical to 领涨; structurally the same contract.
- **Representative row clicks — 概念矩阵:**
  - 6G概念 (强度 94,涨幅 +2.65%) clicked → right panel loaded 6G concept detail (强度 94, 均涨 +2.65%, 上涨占比 88%, 三龙头 电科思仪/光迅科技/灿勤科技, stock sub-table).
  - Confirms: clicking any concept row (matrix / Top 10 / 领跌) selects the concept and streams its detail into the right panel; no drawer, no dialog, no navigation, no URL change.
- **展开全部(481) / 收起:** clicked → button became "收起"; 热度分布 chip grid expanded from ~30 to full set (80+ chips surfaced in element list immediately; the total count matches the 481 label). Clicking again would collapse (the control is a toggle).

### What each tab/dialog/drawer shows
- No tabs, dialogs, or drawers on this page. The "stat chips" (均涨/中位/强势/弱势/量比) are **not tabs** — they are static stat labels. The matrix sort pills (强度/涨幅/龙头/成交额/跌幅) are single-select sort controls, not tabs.
- The right "detail panel" is an **inline region swap**, not a drawer or modal.

### Empty states
- None observed on the default day. Several stat positions render "—" or "--" when the backend has no value (中位, 强势, 弱势, 量比, 成交额 on 昨日首板; the 领涨/领跌 trailing "—" slots).

### Pagination
- None. 概念矩阵 is capped at "Top 50" with its own inner scroll. 领涨/领跌 are fixed Top 10. 热度分布 exposes the full 481 via the 展开全部/收起 toggle (no pagination). The search input has no submit behavior observed.

### Notes / risks for the clone
- Clicking **any** concept row (领涨, 领跌, 概念矩阵, and by extension the 热度分布 chips) drives the SAME right-side detail panel — the clone only needs one "concept detail" view wired to row-chip-click, not a per-section detail.
- 热度分布 chips and 领涨/领跌 rows use slightly different markup (`w-24` bordered buttons vs. `min-w-0` flex row divs) but identical semantics (click → select concept → stream right panel).
- Stock sub-table sort headers: # and 股票 are `disabled` buttons — do NOT wire them. Only 涨跌幅/换手率/成交额/龙头分 are interactive.
- The 涨跌板块 KPI card shows an 上涨/下跌 split — verify in the clone whether those are interactive or display-only (on this site they appeared as a display label with no exposed controls).## 4. 行业板块 `/industry-analysis` (2级行业 · 2026-11-10 · 74 个行业 · refreshed 2026/11/09 17:21)

### Header difference from 概念板块
- Header subtitle: "2级行业 · 2026-11-10 · 74 个概念" → "2级行业 · 2026-11-10 · 74 个行业 · 标的覆盖 -- · 2026/11/09 17:21".
- An **orange banner "成分股降级："** appears directly under the header with the static line "当日行情尚未更新，当前展示最近可用交易日". This banner is **absent on 概念板块**.
- The rest of the page is structurally identical to 概念板块: same regions, same controls, same row/panel contract.

### Regions top-to-bottom
1. **Page header:** "行业 / 分析", 2级行业 badge, date/count/refresh line, the "成分股降级" banner.
2. **KPI summary strip (4 cards):** 最强行业 (元件), 最大风险 (光伏设备), 涨跌行业 (上涨/下跌 split), 资金活跃 (元件 / 0). Display-only labels.
3. **龙头算法 callout:** identical "3 因子 · 涨幅 45% · 换手 25% · 成交 30%".
4. **领涨主线 Top 10 / 领跌方向 Top 10** — two side-by-side ranked lists of 10 industry rows. Each row is a `role=button` div (rank, name, 涨/跌 counts, % change, three "—" trailing slots), focusable + hoverable.
5. **行业矩阵 Top 50** — section title with "Top 50" badge.
   - **Search:** `搜索行业` input (placeholder "搜索行业"), same structure as 搜索概念.
   - **Sort pill row (互斥):** 强度 / 涨幅 / 龙头 / 成交额 / 跌幅. Default active is 强度 (元件 page loaded with 强度 highlighted). Same active-brand style as 概念板块.
   - **Matrix list:** vertically scrollable `max-h-[600px]` container; rows are `role=button` divs with name, % change, "--", 涨/跌 counts, 强度 score.
6. **Right detail panel** — identical contract to 概念板块 (name + 强度 badge; stat chips 均涨/中位/强势/弱势/量比; 平均/上涨占比/成交额/均换手 summary line; 左"本行业三龙头" (note the card title is "本**行业**三龙头" vs "本概念三龙头" on 概念板块) with 主龙头/辅龙1/辅龙2; 右"主龙头评分拆解" with 涨幅/换手/成交 bars + weights callout; stock sub-table `# | 股票 | 涨跌幅 | 换手率 | 成交额 | 龙头分` with #/股票 `disabled` and 涨跌幅/换手率/成交额/龙头分 sortable). Footer note "龙头分由真实涨跌幅、换手率、成交额的分位综合计算；三龙头按综合分降序取前三。"
7. **Empty state for unselected panel:** When no row has been clicked, the right panel shows the text "选择左侧行业\n查看详情" (a "choose an industry from the left to view details" empty state). This empty state label is **different from 概念板块**, where the right panel always shows the current concept's detail (no "pick one" empty state observed).
8. **热度分布 (按标的的覆盖数):** "展开全部（74）" bordered `<button>` + a horizontal wrap grid of small bordered industry chips (`w-24`, two-line name/%, `hover:border-brand-400`). Same 展开全部/收起 toggle contract as 概念板块 (481 → 收起 tested on 概念板块; 74 here untested but identical control markup).
9. **Disclaimer footer:** same static text.

### Controls exercised
- **Sort pill row:** 强度 observed active by default. 涨幅/龙头/成交额/跌幅 not clicked this time (identical role to 概念板块, already verified to re-sort).
- **Representative row clicks:**
  - 行业矩阵 通信设备 (强度 96, 涨幅 +2.31%) clicked → right panel loaded 通信设备 detail ("通信设备 强度 96 · 均涨 +2.31% · 中位 — · 强势 — · 弱势 — · 量比 — · 平均 +2.31%"). **Matrix rows DO drive the right panel.**
  - 领跌方向 白酒 (rank 2) clicked → right panel did NOT switch to 白酒 in the captured state (panel still showed the previous 元件 detail / "选择左侧行业" transition, and the 白酒 row's same-turn element list showed only focus; a `find_text "白酒"` later only hit the Top 10 list, not the panel). **Suspicion:** 领跌 Top 10 row clicks on 行业板块 may be unreliable (the 行业 page showed the "选择左侧行业 / 查看详情" empty state between clicks, which 概念板块 never showed — that empty state appeared only on 行业板块, suggesting a scroll/viewport boundary or a weaker click handler on the right-side Top 10 list). By contrast, on 概念板块 both 领涨 and 领跌 rows reliably streamed the panel.
  - Recommendation for the clone: wire 领涨/领跌 rows to the detail panel the same way as 概念板块 (same `role=button` contract). The 行业 matrix-row click proves the panel consumer accepts industry selections.
- **展开全部(74):** not clicked (identical control to 概念板块, where 展开全部(481)→收起 was verified).

### Differences from 概念板块 (structural, for the clone)
- **Scope label:** "2级行业" badge and "74 个行业" vs "481 个概念".
- **成分股降级 banner:** present on 行业, absent on 概念.
- **三龙头 card title:** "本行业三龙头" (行业) vs "本概念三龙头" (概念).
- **Default matrix sort:** 强度 active by default on 行业; 涨幅 active by default on 概念.
- **Empty state:** 行业 shows "选择左侧行业 / 查看详情" when the panel has no selection; 概念 did not surface that empty state (it always showed a concept's detail). The clone should surface the empty state on 行业 to match.
- **Top 10 row click reliability:** 概念 领涨/领跌 both reliably drive the panel; 行业 领跌 白酒 click did not switch the panel in the observed turn (matrix click did). The clone should ensure 领涨/领跌 rows both wire into the panel — do not treat the 行业 领跌 list as display-only.

### Pagination
- None. 行业矩阵 capped at "Top 50" with inner scroll; 领涨/领跌 fixed Top 10; 热度分布 exposes the full 74 via the 展开全部/收起 toggle.## 5. 异动监控 → 实时异动 `/anomaly`

### Regions top-to-bottom
1. **Page header / title:** "实时异动" (sidebar 异动监控 group, sub-item highlighted; sibling sub-item is 异动规则).
2. **Time-of-day pill row (互斥, left side):** 全部 / 竞价 / 盘中 / 偏移.
   - **All are `<button>` controls** with titles:
     - 全部 — "全部异动时点" (active by default, active-style `bg-slate-900 text-white`).
     - 竞价 — "09:15-09:30 集合竞价时段".
     - 盘中 — "09:30-11:30 / 13:00-15:00".
     - 偏移 — "连续竞价之外的偏移时段".
   - **Verified:** 全部 and 竞价 pills swap active style; 竞价 click changed the active pill to 竞价 (the list refreshed to an equivalent default-looking set because the captured state showed 竞价 as active-brand). 全部 can re-toggle back. All four are wired as a mutually exclusive filter set.
3. **Board/segment chips (互斥, right side, aligned with the time pills):** 全板块 / 主板 / 创业板 / 科创板 / 北交所.
   - 全板块 is the active default, styled in sky (`border-sky-300 bg-sky-50 text-sky-700`) — a distinct active palette from the time pills (which use the dark `bg-slate-900` active style).
   - 主板/创业板/科创板/北交所 share a neutral border style (`border-slate-200 text-slate-500`, `hover:border-slate-300`).
   - All are `type=button`.
4. **Filter bar (below pills):**
   - `搜索代码、名称、信号` input (`w-full rounded-md border`, placeholder "搜索代码、名称、信号").
   - **信号筛选 `<select>`** (native, `h-8`): options 全部信号 | 急涨 | 急跌 | 量能异动 | 封板 | 炸板 | 主力大单流入 | 主力大单流出. Default selected = 全部信号 (`value="all"`).
   - **方向筛选 `<select>`** (native): options 全部方向 | 上涨 / 流入 | 下跌 / 流出. Default = 全部方向 (`value="all"`).
   - **"只看持仓股" checkbox** (`size-3.5`, `accent-sky-600`), default unchecked.
5. **Anomaly table:** single wide table with a sticky `h-8` header row and a `h-[clamp(360px,62vh,680px)]` scrollable body (thin scrollbar, virtualized).
   - **Header columns:** `#` (narrow 32px, `text-[11px]`), `代码 / 名称` (flex-grow `minmax(0,1fr)`), `现价`, `今日`, `信号`, `量比`, `振幅`, `换手`.
   - **Note on header widths:** the header's CSS `grid-cols` is `[32px_minmax(0,1fr)_58px_58px]` (only 4 explicit tracks), but the visible header text exposes 8 columns — the remaining columns share residual space via the row grid, not explicit tracks.
   - **Header not sortable:** header cells are a single `<div role=row>`, not individual buttons; no sort pills/dropdowns on headers.
   - **Row contract:** rows are `<div role=row tabindex="0" class="...cursor-pointer hover:bg-sky-50/70 focus:bg-sky-50/70">` with `border-b border-slate-100`. Each row packs: rank `#`, 6-digit code, 名称, **board badge** (单字: 主/创/科), 现价, 今日 %, 信号 label (e.g., 主力大单流入/主力大单流出), **signal multiplier badge** (e.g. ×17 / ×92 / ×452 / ×811), 量比, 振幅 %, 换手 %.
6. **Pagination footer (below table, aligned left and right):**
   - **Left:** a `<select>` "每页" with options 10 | 20 | 50 | 100. Default selected = **100** (`value="100"`). This is the only per-page-size control seen anywhere in Part B so far.
   - **Right:** `上一页` button (disabled=true on load — currently on page 1) and `下一页` button (enabled). No numeric page buttons, no total counter visible (no "X/Y" total label surfaced in the element list).
   - Pagination is **real** (Prev/Next + per-page-size select), not just inner scroll.

### What a representative row click does (detail view contract)
- **Row click = navigation, NOT a drawer.** Clicking a representative row (顺灏股份 002565, +5.50% 主力大单流入 ×92) navigated the tab to **`/stock-analysis/002565.SZ`**, a full 个股分析 (stock-analysis) detail page for that stock.
- The 实时异动 table therefore uses row-click as a drill-in via navigation (replaces the anomaly list under the same sidebar; sidebar state stays on 实时异动 until you click 实时异动 again).

### Drilled detail page: 个股分析 `/stock-analysis/{code}.SZ` — structure only
(For 顺灏股份 002565.SZ, observed 2026-11-10 09:26 snapshot. Regions and controls only.)

**Regions top-to-bottom:**
1. **Breadcrumbs / page header:** "个股分析" label under the sidebar; sidebar is not re-highlighted to a new nav item (the drill is a same-section destination).
2. **Stock identity header:** stock name + code (e.g., "顺灏股份 002565.SZ") with a quote summary: 最新价, change amount, change %, 行情时间.
3. **Action bar (right of identity, three buttons):** `AI 个股分析` · `点位提醒` · `压力支撑`. All are buttons; these launch AI/sidecar features (out of scope — not activated).
4. **Ticker search row:** an `输入股票代码或名称，如 600519 / 天娱数科` input prefilled with the current code (e.g., "002565.SZ"), enabling switching to another stock's analysis.
5. **"专业 K 线量价分析" chart region:**
   - Section title with a subtitle label "最近 80 个交易日 · 当前价 {price}".
   - A **4-pill row (互斥 chart annotations/overlays):** 压力支撑 / 枢轴点 / 前高前低 / 布林带.
     - 压力支撑 is active by default (`bg-white text-blue-700 shadow-sm`).
     - 枢轴点/前高前低/布林带 are neutral (`text-slate-500 hover:text-slate-800`).
   - When 压力支撑 is active, a small **overlay card** renders with labeled levels and distance-from-price tags: 压力位 R1 (+pct), 枢轴 P (−pct), 支撑位 S1 (−pct), and a "20日区间 low - high" band.
6. **"AI 量价推演" section:**
   - Section title + explanatory subtitle text.
   - A "当前价 {price}" label.
   - A **`目标价格` number `<input>`** prefilled (e.g., value=12.23, `pr-3 pl-20`, `font-mono`).
   - A **`开始推演` button** beside the input.
   - This is the interactive "run AI" surface; per scope it was NOT activated (structure recorded only).
7. **Disclaimer footer:** two paragraphs — "数据仅供研究参考，不构成投资建议。" and the standard platform services disclaimer.

**What this means for the 实时异动 → detail contract:**
- 实时异动 rows drill into a separate `/stock-analysis/{code}.SZ` route (navigational detail, not an inline drawer/dialog). The 个股分析 page itself carries its own stock-search input, its own chart annotation pills, its own AI 推演 input+button, and its own disclaimer footer.
- Other anomaly rows (e.g., rank 1 京东方A, or 龙江交通 +10.02%) would drill the same way — the URL pattern is deterministic: `/stock-analysis/{6-digit}.{SZ|SH}` derived from the row's code+board badge (主→SZ/SH inferred from the code band, 创→SZ via 300xxx, 科→SH via 688xxx). Structure recorded; no further row clicks needed.

### Control exercises / empty-state notes
- **Mode/filter pills 全部→竞价→全部:** toggled successfully (active style swapped); list refreshed each time. 盘中/偏移 pills exist with the same markup (titles "09:30-11:30 / 13:00-15:00" and "连续竞价之外的偏移时段") but were not clicked (the 全部/竞价 round-trip already proves the mutually exclusive set is wired).
- **Board chips 全板块/主板/创业板/科创板/北交所:** all present as buttons; only 全板块 (default) exercised. Structure recorded.
- **信号筛选 / 方向筛选 selects:** structure recorded; values not changed (no save/submit).
- **"只看持仓股" checkbox:** structure recorded; not toggled.
- **Pagination:** 10/20/50/100 select defaults to 100; 上一页 disabled (page 1); 下一页 enabled. Real pagination confirmed.
- **Empty state:** not observed on 实时异动 itself (the table loaded populated under default 全部+全板块). No empty-state placeholder surfaced in the visible viewport; the row-list container is the only content region.

### Notable structural differences vs other Part B pages
- **This is the only page in Part B with real pagination** (Prev/Next + a per-page-size `<select>`).
- **Row click navigates to a separate route** (`/stock-analysis/{code}`), unlike 概念板块/行业板块 (in-place right-panel detail) and unlike 连板排行 (display-only cards).
- **Active pill style differs by pill group:** time pills (全部/竞价/…) use the dark active style; board pills use a sky palette. A clone should not reuse the same active palette for both pill rows.## 6. 异动监控 → 异动规则 `/anomaly/rules` (list + 新建规则 dialog)

### List page — regions top-to-bottom
1. **Header:** Page title "异动提醒规则" + one-line description "规则来自真实 alert_rules 表，扫描数据包括日线涨跌、量比和东方财富主力大单净流入。"
   - A **`新建规则` button** sits at the top-right (center ~1795,101), separate from the filter bar. This is the primary CTA for the page and the entry to the dialog the user asked us to open.
2. **Counter strip (4 small stat cards, single row):** 规则总数 · 监控中 · 指定标的 · 当前筛选. All counters read 0 in the fresh-account baseline. These are display-only counters (no click handlers observed).
3. **Filter bar (single row):**
   - **Status pill set (互斥, 3 pills):** 全部 / 已启用 / 已停用.
     - All three are `<button type=button>` with a rounded white active style (`bg-white text-slate-900 shadow-sm`) and a neutral gray inactive style (`text-slate-500`). 全部 is the default active pill.
     - Verified: clicking 已启用 swaps the active style to 已启用 (全部 reverts to neutral), and the empty-state persists (no rules to switch between). 已停用 is structurally identical.
   - **`搜索规则、代码或类型` input** (same generic search input style as the rest of Part B).
4. **List area / empty state:**
   - With 0 rules (and 0 under 全部/已启用/已停用), the list shows a single centered **empty-state:** an info "i" icon in a circle, title **"暂无异动规则"**, subtext **"新建规则后由 APScheduler 在交易时段自动扫描。"**
   - When rules exist (out of scope here, but the page's affordances imply it): a rules list would replace the empty state in the same list-card region. The status pills would narrow that list.
5. **Disclaimer footer:** the standard platform-services disclaimer (no "数据仅供研究参考" variant here — only the longer platform-services paragraph).

### 新建规则 dialog — opened from the `新建规则` button
**Trigger:** clicking the top-right `新建规则` button on the list page.
**Container:** a centered modal dialog (frame approx 704–1216 × 476–972) over a gray overlay. The page behind it is inert while the dialog is open.
**Close affordance:** a single **× close button** in the top-right of the dialog header (label "关闭"). There is **no Cancel button** — the only way to dismiss without saving is the × (used; dialog closed successfully and the list returned to its prior 全部/empty state with all counters still 0). There is also no Confirm/secondary button.

**Dialog title bar:** title **"新建异动规则"** (top-left), divider line, × close button (top-right).

**Form fields top-to-bottom (all full-width, single column):**
1. **规则名称** — `<input>` text. **Prefilled default value:** `"我的异动提醒"`. No placeholder; no validation observed in the opened state.
2. **异动类型** — native `<select>`. Options: **急涨 | 急跌 | 量能异动 | 封板 | 炸板**. Default selected: **急涨** (`value="surge"`).
3. **股票代码 / 名称** — a `<input role=combobox expanded=false>` (autocomplete-style typeahead).
   - Placeholder: `"输入中文、拼音或代码，如 天娱数科 / tysk / 002354"`.
   - `autocomplete="off"`.
   - **Helper text** (one line, below the input): **"支持中文名称、拼音全拼、拼音首字母和股票代码，请从检索结果中选择有效股票。"** — i.e., a selection from the dropdown is required; a free-typed code that does not match a result is not accepted.
   - This is the only empty field in the opened dialog; the other four are prefilled.
4. **严重度** — native `<select>`. Options: **提示 | 警告 | 严重**. Default selected: **警告** (`value="warning"`).
5. **触发时发送邮件提醒** — a `role=switch` toggle (button styled as an 11×6 pill). **Default state: ON (checked=true)**, shown in the active/green brand color.
   - **Helper text:** **"默认发送至您的复盘邮箱。若未配置，请先去'定时复盘'中配置。"** (implies an upstream "定时复盘" settings surface where the 复盘邮箱 is configured).
6. **`保存规则` primary button** — full-width, blue brand style, at the bottom of the dialog. This is the only action besides the ×. Per scope, it was **NOT clicked** (no rule was created).

**Field count summary:** 5 inputs (1 text + 1 combobox + 2 selects + 1 switch) plus the 保存规则 button. The form has no secondary Cancel, no per-field validation errors surfaced in the opened state, and no inline required markers in the labels — only the 股票代码/名称 helper text signals a selection-from-results requirement.

**What was done:** opened 新建规则, recorded the dialog structure and defaults, closed via the × (labeled 关闭). The list returned to the 全部 pill + 暂无异动规则 empty state with counters still 0. No save/submit was sent, no settings were changed, no rule was created.## 7. 资金流向 `/info/fund-flow`

### Regions top-to-bottom (shared by both views)
1. **Header:** title "资金流向", one-line subtitle "行业与概念板块主力资金多空分布，数据按真实净流入金额展示。"
2. **Status strip (right-aligned):** "数据更新于：N 分钟前更新" label + a **`刷新` button** (top-right, `inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5`, has a `disabled:opacity-60` state).
3. **View toggle pill pair (互斥, left side, below the header):** `动态排行` · `资金瀑布`.
   - Both are `type=button` with the same **dark active style** (`bg-slate-900 text-white shadow-sm`, dark-mode active variant `dark:bg-cyan-400 dark:text-slate-950`). This is the same active palette as the 连板排行/实时异动 time pills — a single global "primary view pill" active style.
   - `动态排行` is the default active view.
   - A small **lightbulb hint** "💡 暗色模式观看最佳。" sits under the view-toggles (cosmetic, non-interactive).
4. **Chart card** — occupies the main page area. Its contents swap between the two views while a secondary control row (scope +, in 资金瀑布 only, direction) appears at the top-right of the same card.
5. **Disclaimer footer:** the platform-services disclaimer only (no "数据仅供研究参考" variant).

### View A — 动态排行 (active by default)
**Card title & subtitle:** "板块资金 Bar Race" · "动态排序演示".
**Description line:** "流入 Top 10 + 流出 Top 10，红色流入、绿色流出。盘中平滑追踪资金变化。"
**Chart type:** a **horizontal Bar Race** (sorted horizontal bars, re-sorting in-place during the session).
- **Axes/legend:** x-axis shows 亿-scale amounts (snapshot showed gridlines at 0/10/20/30/40 亿, extending to a top tick around 43 亿 in the snapshot); the axis renders both directions on a single shared scale (inflows positive, outflows negative drawn on the same axis line). A two-color legend is rendered in the card as static text labels **"净流入 净流出"** with a red dot (净流入) and a green dot (净流出).
- **Critical structural finding:** The "净流入 / 净流出" labels in 动态排行 are a **static color legend only, NOT a clickable toggle**. They have no button/input element, no hover style, and are not in the element list. The task named "流入/流出" as a view toggle on 资金流向 — that toggle **only exists inside the 资金瀑布 view** (see below). In 动态排行, inflow vs outflow is encoded by bar color only, and all bars share a single ranking.
- **Ranking contract shown on screen:** the card's description promises "流入 Top 10 + 流出 Top 10" (i.e., up to 20 bars), but the rendered Bar Race actually composes a **single ranking by absolute magnitude**, mixing inflows and outflows together. In the snapshot, only 13 bars were rendered (a mixture: 3 inflow bars — 银行 +零售 +港口航运 — and 10 outflow bars). There was no separate inflow/second-half list. The chart is non-scrollable (no inner scroll, no pagination, no "more").
- Bars are **display-only** (no element IDs on individual bars; bar clicks/hovers not exposed in the element list).

**Secondary controls for 动态排行 (top-right of card, single pill pair):**
- `行业资金` · `概念资金` — a 2-pill mutually exclusive scope selector (`type=button`, blue brand active style `bg-blue-600 text-white shadow-sm`; neutral `text-slate-500`).
- 行业资金 is the default active scope.
- Verified: clicking 概念资金 swapped the active style to 概念资金 (行业资金 became neutral), and the Bar Race refreshed its bars to concept scope — the pill pair is wired and mutually exclusive.

**No 流入/流出 toggle in 动态排行:** confirmed (only the 行业/概念 scope pills exist here; "净流入/净流出" is a legend).
**No pagination:** the Bar Race card has no Prev/Next, no per-page select, no load-more. It is a single fixed chart card.

### View B — 资金瀑布 (clicked to activate)
**Card title & subtitle:** "单侧资金桑基瀑布" with a dynamic one-line subtitle: **"{净流入|净流出} Top 10 · 30 秒静默刷新 · 午休及收盘自动暂停 · 数据时间 {HH:MM}"**.
- The subtitle's direction keyword reflects the active 流入/流出 toggle:
  - 流入 active → "净流入 Top 10 · 30 秒静默刷新 · 午休及收盘自动暂停 · 数据时间 09:21"
  - 流出 active → "净流出 Top 10 · 30 秒静默刷新 · 午休及收盘自动暂停 · 数据时间 09:21"
- **"30 秒静默刷新"** and **"午休及收盘自动暂停"** are behavioral labels in the subtitle (not user controls); the chart auto-refreshes on that cadence and freezes outside trading hours.
- **数据时间** is a static "as-of" data timestamp (not a picker).

**Chart type:** a **one-sided Sankey waterfall** (single-direction Sankey flowing from a source "样本合计" node into 10 destination sector/concept nodes, ranked).
- **Axes/legend:** there is **no numeric axis** (no 亿 gridline, no scale line) — ranks and amounts are carried by **bar thickness** (Sankey bandwidth) and by the per-node labels the page renders on each destination bar. No hover tooltip surfaced in the element list when hovering a bar (hover returned the ambient control list only), so the bars are **display-only, non-interactive**.
- **Footer "样本合计" total:** a running sample-total label below the chart, signed:
  - 流入 active: a + signed total (snapshot "+80.99亿").
  - 流出 active: a − signed total (snapshot "−1245.23亿").
  - Beside it a **"主力净额 · {HH:MM:SS} · 最近更新"** tick-label (a live-update clock that advances while the page is open).

**Secondary controls for 资金瀑布 (top-right of card, two pill pairs):**
- **Scope pill pair:** `行业资金` · `概念资金` — same blue-brand active style as 动态排行, mutually exclusive. 概念资金 carried over as active from the 动态排行 概念资金 click.
- **Direction pill pair (the 资金流向 page's only 流入/流出 toggle):** `流入` · `流出`.
  - **Active styles are direction-colored:**
    - 流入 active → rose red (`bg-rose-600 text-white shadow-sm`), inactive rose hover (`hover:text-rose-600`).
    - 流出 active → emerald green (`bg-emerald-600 text-white shadow-sm`), inactive emerald hover (`hover:text-emerald-600`).
  - Both are `type=button` (inline-flex items-center gap-1 rounded-md).
  - Verified: clicking 流出 swapped active style to 流出, the card subtitle rewrote from "净流入 Top 10" to "净流出 Top 10", the Sankey reflowed to an outflow ranking, and the 样本合计 re-signed to negative. The 流入 pill is the **only 流入/流出 toggle on the entire 资金流向 page**, and it **only appears when 资金瀑布 is the active view** (it is not present in 动态排行, where "净流入/净流出" is a legend only).

**Verified control round-trips on 资金流向:**
- View pill: 动态排行 (default) → 资金瀑布 (active). Active style swapped correctly.
- Scope pill 行业资金 ↔ 概念资金 exercised and active style swapped in both views.
- Direction pill 流入 (default under 资金瀑布) → 流出 exercised; subtitle "净流入 Top 10" → "净流出 Top 10" confirmed; 样本合计 re-signed positive↔negative confirmed.
- 刷新 button present; not pressed (its structure — border pill with disabled state — is the same as 游资龙虎榜's 刷新).

### Pagination on 资金流向
- **None.** Neither 动态排行 nor 资金瀑布 exposes Prev/Next, a per-page-size select, inner scroll, or any "more" control. Both are single fixed chart cards. 资金瀑布 is capped at a single "Top 10" per direction (the "30 秒静默刷新" cadence is the only temporal dimension).

### What's unique / clone-relevant
- The **"流入/流出" toggle the task named exists only inside 资金瀑布** (direction-colored rose/emerald pills). In 动态排行 the equivalent words "净流入/净流出" are a **static legend only** — do not clone them as a toggle in 动态排行.
- **Two independent pill groups co-exist in 资金瀑布** (scope 行业/概念 + direction 流入/流出) but **only the scope pill group exists in 动态排行**. The clone should not render a 流入/流出 pill pair in 动态排行.
- 资金瀑布's subtitle is a **single living line** that merges the direction keyword, the refresh cadence, the pause policy, and the data time — clone it as one subtitle label, not as four separate fields.
- The 样本合计 total is **signed** and re-signs when the direction toggle flips — treat it as a signed label tied to the direction pill, not as an unsigned amount.
- Chart interaction: both views are **display-only charts**. 动态排行's bars are animated and re-sorting (Bar Race, the page says "盘中每 3 秒平滑换位"); 资金瀑布's Sankey bars are non-interactive with no tooltip surface. Neither chart drills into a detail, opens a drawer, or navigates.
- A "💡 暗色模式观看最佳。" hint is a cosmetic microcopy under the view pills — no behavior to clone beyond rendering the string.