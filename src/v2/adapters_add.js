
  /* 10. 东财涨停板行情池（push2ex，CORS 回显 Origin；思路参考开源 akshare stock_zt_pool_em）
   * kind: zt 涨停池 / yzt 昨日涨停 / zb 炸板池 / dt 跌停池 / qs 强势股池；date 形如 20261211 */
  const ZTP = { zt: ['getTopicZTPool', 'fbt:asc'], yzt: ['getYesterdayZTPool', 'zs:desc'], zb: ['getTopicZBPool', 'fbt:asc'], dt: ['getTopicDTPool', 'fund:asc'], qs: ['getTopicQSPool', 'zdp:desc'] };
  HD.ztPool = async function (kind, date) {
    const p = ZTP[kind];
    const j = await HD.transport.json('https://push2ex.eastmoney.com/' + p[0] + '?ut=7eea3edcaed734bea9cbfc24409ed989&dpt=wz.ztzt&Pageindex=0&pagesize=5000&sort=' + p[1] + '&date=' + date + '&_=' + Date.now());
    const d = j.data || {};
    return { qdate: String(d.qdate || ''), tc: d.tc || 0, pool: (d.pool || []).map(x => ({ code: x.c, name: x.n, price: x.p / 1000, chg: x.zdp, amount: x.amount, lbc: x.lbc, ylbc: x.ylbc, zbc: x.zbc, fbt: x.fbt, lbt: x.lbt, fund: x.fund, ind: x.hybk, tr: x.hs })) };
  };

  /* 11. 东财盘口异动（push2ex getAllStockChanges；参考 akshare stock_changes_em）
   * types 为数字数组；返回 {tc, list:[{tm, code, mkt, name, type, i:[...]}]}，按时间倒序 */
  HD.CHG_TYPES = [8201, 8202, 8193, 4, 32, 64, 8207, 8209, 8211, 8213, 8215, 8204, 8203, 8194, 8, 16, 128, 8208, 8210, 8212, 8214, 8216];
  HD.changes = async function (types, size) {
    const j = await HD.transport.json('https://push2ex.eastmoney.com/getAllStockChanges?type=' + (types || HD.CHG_TYPES).join(',') + '&pageindex=0&pagesize=' + (size || 1000) + '&ut=7eea3edcaed734bea9cbfc24409ed989&dpt=wzchanges&_=' + Date.now());
    const d = j.data || {};
    return { tc: d.tc || 0, list: (d.allstock || []).map(x => ({ tm: x.tm, code: x.c, mkt: x.m, name: x.n, type: x.t, i: String(x.i || '').split(',').map(Number) })) };
  };

  /* 12. 东财全球指数（push2 ulist，JSONP）：日经/韩国/德国/英国 */
  const GLB = [['100.N225', '日经225'], ['100.KS11', '韩国KOSPI'], ['100.GDAXI', '德国DAX'], ['100.FTSE', '富时100']];
  HD.globalEM = async function () {
    const j = await HD.transport.jsonp(cb => 'https://push2.eastmoney.com/api/qt/ulist.np/get?fltt=2&invt=2&fields=f2,f3,f12,f14,f124&secids=' + GLB.map(x => x[0]).join(',') + '&cb=' + cb + '&_=' + Date.now());
    const by = {}; GLB.forEach(x => { by[x[0].split('.')[1]] = x[1]; });
    return ((j.data && j.data.diff) || []).filter(x => by[x.f12] && x.f2 > 0).map(x => ({ code: x.f12, name: by[x.f12], price: +x.f2, chg: +x.f3, kind: 'index', ts: x.f124 }));
  };
