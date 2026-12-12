# 同花顺 Financial-API（2026-12-12 试用）
- Base: https://fuyao.aicubes.cn/api/a-share/special-data/ ；key 在保险库按 host 自动注入（curl 不需写 header）。只在服务端/定时脚本用，绝不写进页面。
- limit-up-pool / limit-down-pool / limit-break-pool：date_ms=上海0点毫秒，size≤200；sort_field 各池不同（涨停 continue_day_cnt/limit_up_time…；跌停 last_price…；炸板 last_price/open_times…）。
- limit-up-ladder：近30交易日连板矩阵。
- 字段：limit_up_reason 涨停原因、seal_money 封单额、continue_day_cnt、is_st。
- 12-11 对照：涨停61、跌停12、连板高度逐只一致；炸板 THS 15 vs 我们 21（我们含摸板未封）。
- 已问 Kendy：是否在收盘更新里加涨停原因/封单额、炸板改用 THS 口径（待答）。
