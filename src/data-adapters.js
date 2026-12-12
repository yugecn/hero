/* A股英雄台 · 数据适配层（浏览器直连公开接口）
 * 浏览器：HD.transport 默认用 <script>/JSONP/fetch；Node 测试时注入 HD.transport。
 * 所有函数返回 Promise，失败抛错，由调用方回退到示例/快照并标注。
 */
(function (root) {
  const HD = {};
  const T = {
    // 运行 <script src> 并读取全局变量 varName
    scriptVar(url, varName) {
      return new Promise((res, rej) => {
        const s = document.createElement('script');
        s.charset = 'gbk';
        s.src = url + (url.includes('?') ? '&' : '?') + '_=' + Date.now();
        const done = () => { s.remove(); };
        s.onload = () => { done(); const v = window[varName]; v === undefined ? rej(new Error('no ' + varName)) : res(v); };
        s.onerror = () => { done(); rej(new Error('script ' + url)); };
        document.head.appendChild(s);
        setTimeout(() => { done(); rej(new Error('timeout')); }, 12000);
      });
    },
    // JSONP：urlFn(cbName) 返回完整 URL
    jsonp(urlFn) {
      return new Promise((res, rej) => {
        const cb = 'hdcb' + Math.random().toString(36).slice(2);
        const s = document.createElement('script');
        let ok = false;
        window[cb] = (d) => { ok = true; res(d); };
        s.src = urlFn(cb);
        s.onerror = () => rej(new Error('jsonp'));
        s.onload = () => setTimeout(() => { if (!ok) rej(new Error('jsonp empty')); delete window[cb]; s.remove(); }, 50);
        document.head.appendChild(s);
        setTimeout(() => { if (!ok) rej(new Error('timeout')); }, 12000);
      });
    },
    json(url, opt) { return fetch(url, opt).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); }); },
    text(url, enc) {
      return fetch(url).then(r => r.arrayBuffer()).then(b => new TextDecoder(enc || 'utf-8').decode(b));
    }
  };
  HD.transport = T;
  const n = (x) => (x === null || x === undefined || x === '' ? NaN : +x);

  /* 1. 板块列表（新浪）：kind='concept' | 'industry' */
  HD.boards = async function (kind) {
    const url = kind === 'concept'
      ? 'https://vip.stock.finance.sina.com.cn/q/view/newFLJK.php?param=class'
      : 'https://vip.stock.finance.sina.com.cn/q/view/newSinaHy.php';
    const v = kind === 'concept' ? 'S_Finance_bankuai_class' : 'S_Finance_bankuai_sinaindustry';
    const obj = await HD.transport.scriptVar(url, v);
    return Object.values(obj).map(s => {
      const f = s.split(',');
      return { id: f[0], name: f[1], count: +f[2], avgPrice: +f[3], chg: +f[5], volume: +f[6], amount: +f[7],
        lead: { symbol: f[8], code: f[8].slice(2), chg: +f[9], price: +f[10], name: f[12] } };
    }).filter(b => b.count > 0);
  };

  /* 2. 板块成分股（新浪 jsonp_v2） */
  HD.boardStocks = function (nodeId, num) {
    return HD.transport.jsonp(cb => 'https://vip.stock.finance.sina.com.cn/quotes_service/api/jsonp_v2.php/' + cb +
      '/Market_Center.getHQNodeData?page=1&num=' + (num || 80) + '&sort=changepercent&asc=0&node=' + nodeId)
      .then(a => (a || []).map(s => ({ code: s.code, symbol: s.symbol, name: s.name, price: +s.trade, chg: +s.changepercent,
        turnover: +s.turnoverratio, amount: +s.amount, nmc: +s.nmc })));
  };

  /* 3. 板块资金流（新浪）：kind='industry'(fenlei=0) | 'concept'(1)；单位元 */
  HD.boardFlow = function (kind, num) {
    const fen = kind === 'concept' ? 1 : 0;
    return HD.transport.jsonp(cb => 'https://vip.stock.finance.sina.com.cn/quotes_service/api/jsonp_v2.php/' + cb +
      '/MoneyFlow.ssl_bkzj_bk?page=1&num=' + (num || 60) + '&sort=netamount&asc=0&fenlei=' + fen)
      .then(a => (a || []).map(b => ({ id: b.category, name: b.name, chg: n(b.avg_changeratio) * 100, inflow: n(b.inamount),
        outflow: n(b.outamount), net: n(b.netamount), netRatio: n(b.ratioamount) * 100,
        lead: { code: (b.ts_symbol || '').slice(2), name: b.ts_name, chg: n(b.ts_changeratio) * 100 } })));
  };

  /* 4. 龙虎榜（东财数据中心，CORS*）：date 'YYYY-MM-DD'，自动回退到最近有数据的日期 */
  const DC = 'https://datacenter-web.eastmoney.com/api/data/v1/get?';
  HD.lhb = async function (date) {
    const q = (rep, extra) => HD.transport.json(DC + 'reportName=' + rep + extra).then(j => (j.result && j.result.data) || []);
    let d = date, rows = [];
    for (let i = 0; i < 6 && !rows.length; i++) {
      rows = await q('RPT_DAILYBILLBOARD_DETAILSNEW', '&columns=ALL&pageNumber=1&pageSize=500&sortColumns=BILLBOARD_NET_AMT&sortTypes=-1&filter=(TRADE_DATE%3D%27' + d + '%27)');
      if (!rows.length) { const t = new Date(d + 'T00:00:00Z'); t.setUTCDate(t.getUTCDate() - 1); d = t.toISOString().slice(0, 10); }
    }
    const seatCols = '&columns=SECURITY_CODE,OPERATEDEPT_NAME,BUY,SELL,NET&pageNumber=1&pageSize=500&filter=(TRADE_DATE%3D%27' + d + '%27)';
    const [buys, sells] = await Promise.all([q('RPT_BILLBOARD_DAILYDETAILSBUY', seatCols), q('RPT_BILLBOARD_DAILYDETAILSSELL', seatCols)]);
    const seats = {};
    for (const s of buys.concat(sells)) {
      const k = s.SECURITY_CODE, arr = seats[k] || (seats[k] = []);
      if (!arr.find(x => x.name === s.OPERATEDEPT_NAME)) arr.push({ name: s.OPERATEDEPT_NAME, buy: n(s.BUY), sell: n(s.SELL), net: n(s.NET) });
    }
    // 同一股票可能因多个上榜原因出现多行，合并
    const map = {};
    for (const r of rows) {
      const c = r.SECURITY_CODE;
      if (map[c]) { map[c].reasons.push(r.EXPLANATION); continue; }
      map[c] = { code: c, name: r.SECURITY_NAME_ABBR, close: n(r.CLOSE_PRICE), chg: n(r.CHANGE_RATE), turnover: n(r.TURNOVERRATE),
        buy: n(r.BILLBOARD_BUY_AMT), sell: n(r.BILLBOARD_SELL_AMT), net: n(r.BILLBOARD_NET_AMT), amount: n(r.ACCUM_AMOUNT),
        market: r.TRADE_MARKET, explain: r.EXPLAIN, reasons: [r.EXPLANATION], seats: (seats[c] || []).sort((a, b) => b.net - a.net) };
    }
    const list = Object.values(map).sort((a, b) => b.net - a.net);
    return { date: d, list, totalNet: list.reduce((s, x) => s + (x.net || 0), 0) };
  };

  /* 5. 并购重组公告（东财公告，CORS*）：拉 pages 页，按标题关键词筛 */
  const MA_RE = /(收购|重组|股权转让|控制权|吸收合并|增资|要约|购买资产|出售资产|发行股份购买|资产置换|股份转让|合并)/;
  const MA_TYPES = [['要约', '要约收购'], ['控制权', '控制权变更'], ['吸收合并', '吸收合并'], ['发行股份购买', '发行股份购买资产'],
    ['重组', '重组进展'], ['股份转让', '股权转让'], ['股权转让', '股权转让'], ['增资', '增资扩股'], ['收购', '收购资产/股权'], ['出售资产', '出售资产']];
  HD.mergers = async function (pages) {
    pages = pages || 10;
    const reqs = [];
    for (let p = 1; p <= pages; p++) reqs.push(HD.transport.json('https://np-anotice-stock.eastmoney.com/api/security/ann?sr=-1&page_size=100&page_index=' + p + '&ann_type=A&client_source=web&f_node=0&s_node=0').catch(() => null));
    const out = [];
    for (const j of await Promise.all(reqs)) {
      for (const a of (j && j.data && j.data.list) || []) {
        if (!MA_RE.test(a.title) || /(提示性|问询|律师|法律意见|核查意见|独立财务顾问)/.test(a.title) && !/控制权/.test(a.title)) continue;
        const c = a.codes && a.codes[0]; if (!c) continue;
        const t = MA_TYPES.find(x => a.title.includes(x[0]));
        out.push({ code: c.stock_code, name: c.short_name, title: a.title.replace(/^\d{6}/, ''), time: a.notice_date.slice(0, 10),
          display: a.display_time.slice(0, 16), type: t ? t[1] : '其他', artCode: a.art_code,
          url: 'https://data.eastmoney.com/notices/detail/' + c.stock_code + '/' + a.art_code + '.html' });
      }
    }
    return out;
  };

  /* 6. 快讯（东财 7x24，CORS*），备用新浪直播（JSONP） */
  HD.news = async function (size) {
    try {
      const j = await HD.transport.json('https://np-weblist.eastmoney.com/comm/web/getFastNewsList?client=web&biz=web_724&fastColumn=102&sortEnd=&pageSize=' + (size || 50) + '&req_trace=' + Date.now());
      return j.data.fastNewsList.map(x => ({ time: x.showTime, title: x.title, body: x.summary, source: '东方财富', important: x.titleColor === 3,
        stocks: (x.stockList || []).map(s => s.split('.')[1]) }));
    } catch (e) {
      const j = await HD.transport.jsonp(cb => 'https://zhibo.sina.com.cn/api/zhibo/feed?page=1&page_size=' + (size || 50) + '&zhibo_id=152&tag_id=0&dire=f&dpc=1&callback=' + cb);
      return j.result.data.feed.list.map(x => {
        const m = x.rich_text.match(/^【(.+?)】(.*)$/s);
        return { time: x.create_time, title: m ? m[1] : x.rich_text.slice(0, 30), body: m ? m[2] : x.rich_text, source: '新浪财经', important: false, stocks: [] };
      });
    }
  };

  /* 7. 股吧人气榜（东财，POST，CORS 回显 Origin）——只返回代码与名次，名称由调用方用行情表补 */
  HD.gubaRank = async function (size) {
    const j = await HD.transport.json('https://emappdata.eastmoney.com/stockrank/getAllCurrentList', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ appId: 'appId01', globalId: '786e4c21-70dc-435a-93bb-38', marketType: '', pageNo: 1, pageSize: size || 50 })
    });
    return (j.data || []).map(x => ({ rank: x.rk, code: x.sc.slice(2), market: x.sc.slice(0, 2), change: x.rc, histChange: x.hisRc }));
  };

  /* 8. 外围市场（腾讯 qt，CORS*，GBK） */
  const OVS = [['usDJI', '道琼斯'], ['usIXIC', '纳斯达克'], ['usINX', '标普500'], ['hkHSI', '恒生指数'], ['hf_CAD', 'LME铜'],
    ['hf_XAU', '伦敦金'], ['hf_OIL', '布伦特原油'], ['hf_SI', 'COMEX白银'], ['hf_NG', '天然气'], ['hf_GC', 'COMEX黄金']];
  HD.overseas = async function () {
    const txt = await HD.transport.text('https://qt.gtimg.cn/q=' + OVS.map(x => x[0]).join(','), 'gbk');
    const out = [];
    for (const [code, label] of OVS) {
      const m = txt.match(new RegExp('v_' + code + '="([^"]*)"')); if (!m) continue;
      const f = m[1].split(m[1].includes('~') ? '~' : ',');
      if (code.startsWith('hf_')) out.push({ code, name: label, price: +f[0], chg: +f[1], kind: 'commodity' });
      else out.push({ code, name: label, price: +f[3], chg: +f[32], kind: 'index' });
    }
    return out;
  };

  /* 9. 指数近 N 日（腾讯日K）：返回 [{date, close, chgPct}] */
  HD.indexHistory = async function (sym, days) {
    const j = await HD.transport.json('https://proxy.finance.qq.com/ifzqgtimg/appstock/app/newfqkline/get?param=' + sym + ',day,,,' + ((days || 12) + 1) + ',qfq');
    const d = j.data[sym]; const rows = d.qfqday || d.day;
    return rows.slice(1).map((r, i) => ({ date: r[0], open: +r[1], close: +r[2], high: +r[3], low: +r[4], chgPct: (r[2] / rows[i][2] - 1) * 100 })).slice(-(days || 12));
  };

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

  root.HD = HD;
  if (typeof module !== 'undefined') module.exports = HD;
})(typeof window !== 'undefined' ? window : globalThis);
