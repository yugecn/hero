# 数据源对照（2026-11-09 验证，浏览器可直连 = CORS* 或 JSONP/script）

原站自述/页面可见来源：实时异动「腾讯实时快照」；异动规则扫描「日线涨跌、量比、东方财富主力大单净流入」；快讯「财联社 / 金十数据」；热搜「东财股吧人气 / 财联社热点 / 微博·百度财经」；并购「东方财富真实公告」+东财舆情；龙虎榜每日全市场（东财数据中心口径）。

| 模块 | 我们的源 | 接口 | 浏览器 |
|---|---|---|---|
| 全A行情/涨跌停/排行 | 新浪 | json_v2/jsonp_v2 Market_Center.getHQNodeData node=hs_a | ✅ |
| 指数/外围 | 腾讯 qt | qt.gtimg.cn/q=sh000001,…,usDJI,usIXIC,usINX,hkHSI,hf_GC(纽约金),hf_XAU(伦敦金),hf_OIL(布伦特),hf_SI,hf_NG,hf_CAD(LME铜) ；日经/韩国无 | ✅ CORS* |
| 指数近12日 | 腾讯 newfqkline sh000001,day,,,12 | ✅ |
| 个股K线 | 腾讯 newfqkline | ✅ |
| 概念/行业板块列表 | 新浪 newFLJK.php?param=class(175概念 gn_*) / param=industry / newSinaHy.php(新浪行业 new_*)；var 脚本 | ✅ script |
| 板块成分股 | 新浪 jsonp_v2 getHQNodeData node=gn_xxx / new_xxx | ✅ JSONP |
| 资金流向（板块） | 新浪 jsonp_v2 MoneyFlow.ssl_bkzj_bk fenlei=0行业/1概念 sort=netamount | ✅ JSONP |
| 个股资金 | 新浪 MoneyFlow.ssl_bkzj_ssggzj sort=r0_net | ✅ JSONP |
| 龙虎榜 | 东财 datacenter-web RPT_DAILYBILLBOARD_DETAILSNEW；席位 RPT_BILLBOARD_DAILYDETAILSBUY / ..SELL | ✅ CORS* |
| 并购重组 | 东财 np-anotice-stock /api/security/ann（按标题/栏目筛 收购/重组/股权转让/控制权…） | ✅ CORS* |
| 快讯 | 东财 np-weblist getFastNewsList biz=web_724；备用 新浪 zhibo feed zhibo_id=152 (callback) | ✅ |
| 热搜-股票人气 | 东财 emappdata stockrank/getAllCurrentList (POST json) | ✅ CORS |
| 热搜-财经话题 | 百度 top.baidu.com api/board tab=finance（无CORS，需快照） | ❌ 构建时快照 |
| 东财 push2 板块/资金 | 沙箱 502，未验证 | ? |
| 财联社/金十/微博 | 签名或403 | ❌ |
