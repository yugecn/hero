# A股英雄台

私有备份：脚本(data/)、页面源(src/)、已发布页面(site/index.html)、每日收盘快照(history/日期.json)。

更新流程：data/update_snap.py（拉新浪全A、腾讯66日K与指数，生成快照并换进页面）。kline.json 体积大、可重拉，不入库。

仅研究自用，非投资建议。

## 自动更新（GitHub Actions）

交易日北京时间 16:10 由 `.github/workflows/update.yml` 运行 `data/ci.py`，生成 `latest.json`（最新快照，页面打开时读取）、`meta.json`、`history/日期.json`，17:40 补跑。可在 Actions 页手动运行（force=1 忽略交易日判断）。配置仓库 Secret `THS_KEY` 后带同花顺涨停原因/封单额，否则炸板用东财炸板池。
