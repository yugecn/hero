# vip.biaogecaijing.com Signed-in Layout Audit — Part A

Signed in as yuge@duck.com (学员).

## Global chrome (present on every page)

### Left sidebar (rail) — order top-to-bottom
- 进入菜单 (link, href="/")
- 打开 Milo Agent (button — navigates to /stock-analysis; AI badge)
- 总台 (link, /dashboard)
- AI 持仓管家 (link, /watchlist)
- 选股 (link, /strategy)
- 连板排行 (link, /limit-ladder)
- 游资龙虎榜 (link, /dragon-tiger)
- 概念板块 (link, /concept-analysis)
- 行业板块 (link, /industry-analysis)
- 异动监控 (expandable button, expanded=true; children: 实时异动 /anomaly, 异动规则 /anomaly/rules)
- 每日复盘 (link, /review)
- 投资学堂 (expandable button, expanded=true; children: 股票基础知识 /academy/basics, 金融书单 /academy/books)
- 全网情报 (expandable button, expanded=true; children: 每日快讯 /info/news-flash, 全网热搜 /info/hot-search)
- 资金流向 (link, /info/fund-flow)
- 并购重组 (link, /merger-restructuring)
- 意见反馈 (button, no children shown at this level)
- 个人中心 (link, /profile)

Sidebar top also exposes: 折叠侧边栏 collapse button.

### Top bar (right side)
- 切换到深色主题 (toggle, pressed=false)
- 在线 pill — display-only counter (e.g. 1,338), NOT interactive
- 服务正常 pill — display-only status with green dot, NOT interactive
- **No element labeled 公告 exists in the top bar, sidebar, or root text.** There is a scrolling activity ticker between "进入菜单" and "在线" showing e.g. "[刚刚] market2271@163.com 正在运行 MACD 金叉策略...", but it is a live activity feed, not labeled 公告.
- User avatar button ("Y yuge") haspopup=menu, opens a dropdown containing:
  - Header info shown inside the dropdown: 当前账号：yuge@duck.com, avatar "yuge", role tag "学员", email "yuge@duck.com"
  - 个人中心 (menuitem, links to /profile)
  - 退出登录 (menuitem button, rose-colored)

---

## 1. 进入菜单 (/)

Regions top-to-bottom:
1. Shared sidebar + top bar (above)
2. Main content region — welcome screen
3. Footer disclaimer

Main content region:
- Inline activity ticker above the status pills (text shown, e.g. "[刚刚] market2271@163.com 正在运行 MACD 金叉策略...")
- Heading: "💡 欢迎使用系统，点击左侧菜单进入 Milo Agent 或使用下方输入框"
- Card "Milo Agent" (AI 助手)
  - Subtitle: "系统使用、功能说明与客观行情解读"
  - Three quick-question buttons (pill style): "怎么配置邮箱？", "游资龙虎榜怎么用？", "Milo 能帮我做什么？"
  - Text input row:
    - Input placeholder "问问 Milo：系统怎么用，或者让我解释一个功能…" (maxlength 1000)
    - Submit button "发送给 Milo Agent" — disabled until input has text
  - Disclaimer note: "Milo Agent 仅提供数据参考，不构成投资建议"
- Footer: "本平台仅提供数据辅助分析，不提供保本理财及代客操盘服务，投资决策需由您独立作出。"

Controls/buttons:
- Quick-question pills (3) — each opens a Milo Agent Q&A context (not clicked in structure-only audit)
- Input + 发送给 Milo Agent (submit disabled in empty state)

Empty/loading states:
- The 发送给 Milo Agent submit is disabled when the question input is empty.

---

## 2. Milo Agent panel

Note: the sidebar "打开 Milo Agent" button is a **button** (not a link) and it navigates to `/stock-analysis` (title 个股分析). It does not open a side drawer. The "Milo Agent 午间研判" card on this page IS the Milo Agent chat surface. It was opened and observed without typing or sending anything.

Regions top-to-bottom on /stock-analysis (the page Milo Agent opens):
1. Shared sidebar + top bar
2. Search card — "个股分析 / AI QUANT TERMINAL"
3. 🔥 今日市场焦点 card
4. Milo Agent 午间研判 card (the chat surface)
5. 最近浏览 card
6. Footer disclaimer

Search card:
- Title "个股分析", badge "AI QUANT TERMINAL"
- Subtitle: "输入股票代码或名称，快速进入 K 线、量价推演、AI 深度诊断与点位提醒。"
- Controls:
  - Search input placeholder "股票代码或名称，如 300033.SZ"
  - Button "AI 个股分析" — disabled until a stock is selected
  - Button "点位提醒" — disabled until a stock is selected
- Hint: "输入后按 Enter 直接进入分析；也可先选择匹配结果，再使用右侧功能。"

今日市场焦点 card:
- Title "🔥 今日市场焦点", subtitle "热门资金与高关注标的，点击即可进入深度分析。"
- Content: 6 pill slots showing **loading skeleton placeholders** at the time of capture (no stock names loaded). Structure = a row of clickable hot-stock pills.

Milo Agent 午间研判 card:
- Header with Milo Agent avatar + title "Milo Agent 午间研判"
- Orange tip: "Milo Agent 午间研判：专为预测下午趋势设计，防止乱操作，每日限用 3 次。"
- Controls:
  - Input placeholder "请先在上方搜索并选择股票" (maxlength 500)
  - Submit button "发送 Milo Agent 午间研判" (size-10 icon submit)
- State: submit button state follows the input (observed enabled here; the tip states a 3-per-day cap, not surfaced as a counter in the UI).

最近浏览 card:
- Title "最近浏览", counter badge "0 / 10"
- Empty state: dashed-border card reading "暂无浏览记录，搜索并进入详情后会自动加入这里。"

Empty/loading states:
- 今日市场焦点 shows skeleton placeholders when hot stocks are loading.
- 最近浏览 shows the dashed empty state when there are no recent visits.
- AI 个股分析 and 点位提醒 buttons are disabled (faded) until a stock is chosen in the search.---

## 3. 总台 (/dashboard)

Page header: title "行情看板", badge "数据更新中" (updates in progress).
Top-right of the 行情看板 header shows a date chip "📅 2026-11-10" and a read-only label "数据更新于：2026/11/09 17:20".
- **The date chip is NOT a date picker** — clicking it does nothing and it is not in the interactive list.
- **No 刷新 (refresh) button is rendered** on this page (the earlier "数据拉取失败" text was an inconsistent transient; the stable state is the "数据更新中" badge).

### Regions top-to-bottom

1. **Index cards row** (6 cards, each with a sparkline chart + value + change, and sub-fields Open/High/Low)
   - Cards: 上证指数, 深证成指, 创业板指, 沪深300, 中证500, 科创50

2. **外围市场 (Overseas markets) section**
   - Top-right small text "指数 · 原油 · 贵金属" — these are **static category labels, not clickable tabs** (clicking 原油 produced no reaction and they carry no element IDs).
   - Content is one combined panel showing both indices and commodities simultaneously:
     - Indices row items (each a value+change pill): 道琼斯工业指数, 纳斯达克综合指数, 标普500, 日经225, 韩国综合, LME铜
     - Commodities row items: 伦敦金, 布伦特原油, COMEX白银, 天然气

3. **Four analysis cards row**
   - 涨跌分布 — currently shows empty state "暂无涨跌分布数据" (would render a distribution chart when data is present)
   - 情绪雷达 — radar chart; shows a composite score (综合情绪) with tags (e.g. 温和, 封板率)
   - 趋势强度 — stat panel labeled "已计算"; fields: 站上MA5 %, MA20 %, MA60 %; 60日新高 / 新低 / 高低比
   - 涨停梯队 — summary counters (涨停 / 炸板) + ladder breakdown by board (e.g. 5板, 2板);
     - Has an expand arrow in the card's top-right: interactive link **查看完整连板梯队** (size-7 icon link, href=/limit-ladder) — this is the dashboard's representative "expand a card" control; it links out to the 连板排行 page rather than expanding inline.
     - Footer hint: "首板及完整梯队请进入连板梯队页"

4. **Stat strip** (4 tiles, read-only counters)
   - 个股涨 / 平 / 跌
   - 涨停 / 跌停
   - 最高连板
   - 成交额
   - Observed: some tiles show blank placeholder "—" when data isn't loaded.

5. **Heat panels** (2 cards, each with TOP 5 领涨 and 领跌 lists + a "查看更多" link)
   - 概念热度 — 查看更多 link → /concept-analysis
   - 行业热度 — 查看更多 link → /industry-analysis
   - Each list row is clickable and links to /stock-analysis/<code> for the stock.

6. **Ranking cards** (4 cards, each a TOP 8 list)
   - 涨幅榜 — observed empty when no data
   - 跌幅榜 — populated; each row is a link to /stock-analysis/<code>
   - 成交额榜 — observed empty
   - 活跃换手 — observed empty

7. **Footer** disclaimer

### Controls/links inside 总台 main content
- 查看完整连板梯队 (icon link on 涨停梯队 card, href /limit-ladder) — the representative "card expand" control.
- 查看更多 (概念热度 → /concept-analysis; 行业热度 → /industry-analysis).
- Every stock row in heat/ranking lists is an `<a>` to /stock-analysis/<code>.
- **No tabs, no toggles, no dropdowns, no date pickers** inside the dashboard main content. The only "tabs-like" text (外围市场 指数·原油·贵金属) is decorative.

### Empty/loading states
- 涨跌分布 shows "暂无涨跌分布数据" empty state.
- Stat strip tiles render "—" (blank) when a value isn't available.
- 涨幅榜 / 成交额榜 / 活跃换手 render as empty list cards when data isn't present.
- 外围市场 shows "外围行情加载中…" while data loads (observed in an earlier snapshot).
---

## 4. AI 持仓管家 (/watchlist)

Page title: "AI 持仓管家 (0/0只)".

### Regions top-to-bottom
1. **Header/search row**
   - Search input "搜索持仓股" (filters the holdings list)
   - "添加股票" button (title="添加股票", enabled) — opens the representative "add stock" dialog
   - "清空搜索" × button (title="清空搜索", **disabled when search is empty**)

2. **Action row**
   - "📸 生成今日战报" button (camera icon, enabled)

3. **Email reminder banner card**
   - Title: "开启持仓破位邮件提醒"
   - Subtext describes the 5% below-cost email trigger to the user's review email
   - Toggle switch [role=switch] on the far right — observed **OFF** (checked=false). The switch is enabled in this account (the disabled state observed earlier was a transient; stable state = enabled toggle, OFF).

4. **Status line**
   - "行情更新：<time> · 已刷新 N 个标的 · 缺失 N 个" (read-only status counters)

5. **Main content area** — currently shows the **empty state**:
   - Centered info icon
   - Heading: "您还没有添加持仓股票"
   - Hint: "点击上方「添加股票」，按代码或名称搜索后加入。"
   - No table, no column headers (table would render when holdings exist).

6. **Footer counter** — "共 0 条"
7. **Footer** disclaimer

### Representative dialog opened: "添加股票" dialog
- Modal dialog with close button "关闭" (top-right).
- Title: "添加股票"
- Subtitle: "支持代码精确匹配与名称模糊匹配。"
- Hint: "输入代码或名称开始搜索。例如：600519、600519.SH、贵州茅台。"
- One search input "搜索股票代码或名称" (placeholder "输入代码或名称，如 600519 / 600519.SH / 贵州茅台"), autofocuses on open.
- When a stock is typed, an autocomplete result list appears below; selecting a result would add it (NOT done in structure-only audit — no stock was added).
- Disclaimer footer inside the dialog.

### Controls/toggles/dropdowns
- Search input (filters holdings) + 添加股票 (opens dialog) + 清空搜索 (disabled when empty).
- 生成今日战报 button.
- 持仓破位邮件提醒 role=switch toggle (ON/OFF).
- No tabs, no sub-tabs, no dropdowns, no date pickers.

### Empty/loading states
- Main content renders the empty-state card ("您还没有添加持仓股票") when there are no holdings.
- The holdings search input exists even in the empty state; 清空搜索 is disabled when the search string is empty.
- The page counter reads "共 0 条" in the empty state.## 6. 个股分析 /stock-analysis/<code> (贵州茅台 600519.SH)

Reached via the /stock-analysis search autocomplete, not by bare-code URL: `/stock-analysis/600519` → 302 to `/`, `/stock-analysis/600519.SH` → 302 to `/`. Selecting the autocomplete suggestion "贵州茅台 600519.SH / SH" navigated to `/stock-analysis/600519.SH` (canonical code+exchange format).

**How to reach:**
- `/stock-analysis` search input (placeholder "股票代码或名称，如 300033.SZ") has an inline autocomplete. Typing a code (e.g. 600519) shows a highlighted suggestion chip "贵州茅台 / 600519.SH / SH" (type=button) plus the page's market-focus pills below. Clicking the suggestion navigates to `/stock-analysis/<code>.<EX>`.
- No other in-page nav leads to this URL; direct `/stock-analysis/<naked-code>` does NOT work.

**Regions top-to-bottom:**

1. **Header search row**
   - Stock search input: placeholder "输入股票代码或名称，如 600519 / 天娱数科", pre-filled with the resolved code (e.g. "600519.SH").
   - Button "AI 个股分析" (sibling of the search input): initially a plain action button; when pressed it starts an inline AI report (spinner replaces icon, a light-blue banner appears with "AI 大模型正在生成个股深度研报..."). **Not pressed to completion** — that is "run AI analysis" / 生成, which is forbidden. The loading banner state was only observed to record its label.
   - Button "点位提醒": adds a price-level alert for the selected stock.
   - A quote tile renders next to the search once a stock is loaded: fields `股票名称`, `代码`, `最新价`, `涨跌额`, `涨跌幅`, and `行情时间：YYYY-MM-DD HH:MM`. (Values not recorded — structure only.)

2. **专业 K 线量价分析** (chart card)
   - Title: "专业 K 线量价分析". Subtitle: "最近 250 个交易日 · 当前价 <price>".
   - Chart type: candlestick + volume bars, rendered on a canvas.
   - Axes/legend: legend top-left lists **MA5, MA10, MA20, MA60** (moving-average lines drawn on the candles). Left Y axis = price, bottom X axis = date, lower panel Y axis = volume (labeled in 万).
   - **Four indicator tabs** (segmented button row immediately under the chart title, equal width, pill-style):
     - **压力支撑** — default active. Adds pressure/support overlay; the same 4 readout fields below render (pressure R1 / pivot P / support S1 / 20日区间).
     - **枢轴点** — clicking swaps active tab. Readout card fields below remain R1 / P / S1 / 20日区间 (i.e. the below-chart card set is the same component, just re-labelled/recomputed per tab; labels rendered are the R1/P/S1/20日区间 set).
     - **前高前低** — adds canvas-drawn dashed horizontal reference lines labelled at the right edge **"20D High"** and **"20D Low"** (orange / green). No additional legend entry; the 20D High/Low values match the "20日区间" readout.
     - **布林带** — draws an upper/middle/lower band envelope over the candles (faint gray lines; upper band above candles, lower band below, middle overlapping the MA20 area). No "BOLL / UB/MB/LB / 上轨/中轨/下轨" entry is added to the chart legend — the MA5/10/20/60 legend is unchanged.
   - **Indicator readout fields** (four compact stat tiles rendered below the chart, shared across tabs):
     - 压力位 R1 — value + percentage delta
     - 枢轴 P — value + percentage delta
     - 支撑位 S1 — value + percentage delta
     - 20日区间 — "low – high" range

3. **AI 量价推演** (card, bottom)
   - Title: "AI 量价推演". Subtitle: "由智能量化引擎结合均线、量价与资金流，推演目标价路径、触发条件和概率。"
   - Fields: label "当前价" (read-only current price), input **目标价格** (type=number, pre-filled with a suggested target), button **开始推演**.
   - **开始推演 is a 生成-style action and was NOT pressed** (forbidden).
   - Footer disclaimers (two lines): "数据仅供研究参考，不构成投资建议。" and "本平台仅提供数据辅助分析，不提供保本理财及代客操盘服务，投资决策需由您独立作出。"

**Controls / dropdowns:**
- No dropdowns/selects on this page.
- No date picker (the "最近 250 个交易日" window is not user-adjustable; no range control exists).
- No expand/collapse, no cards-with-more, no hover-expanding cards.
- The "点位提醒" button was not pressed (it would add an alert — a setting change).
- The "AI 个股分析" loading banner label was observed but the generation was not let run.

**Empty/loading states observed:**
- Before a stock is loaded, the search input shows the placeholder and the AI 个股分析 / 点位提醒 buttons are disabled (same pattern as the /stock-analysis landing).
- While AI 个股分析 is running: light-blue inline banner "AI 大模型正在生成个股深度研报..." with a spinner, and the AI 个股分析 button itself shows a spinner icon. (Generation was not let finish.)
- No empty-state for the K-line or readout tiles once a code is resolved.

**Representative card dialogs/drawers:**
- The only dialog-like expansion reachable from a card is the "AI 个股分析" inline loading state (a banner, not a dialog). 点位提醒 likely opens a price-alert drawer, but it was not opened because it writes an alert (a setting change).

**Notes on the requested /stock-analysis/600519:**
- The URL `/stock-analysis/600519` (no exchange suffix) does NOT load — it 302s back to `/`. Same for `/stock-analysis/600519.SH` via direct navigation. The route only resolves when reached through the search autocomplete's suggestion chip, which produces `/stock-analysis/600519.SH` as the canonical URL. This is a structure finding the clone should reflect: bare-code paths are not supported; the code+exchange suffix is the canonical segment.
