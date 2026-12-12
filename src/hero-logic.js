/* A股英雄台 · 数据与计算层（无 DOM）。依赖全局 SNAP（embed.json 内联）。
   暴露 window.HERO = { fetchLive, modelFromSnap, modelFromLive, sentiment, limitPrices, classify, isTradingTime, bjNow }
   model 结构见 makeModel()。仅研究自用，非投资建议。 */
(function (G) {
  'use strict';
  var IDX = ['sh000001', 'sz399001', 'sz399006', 'sh000688', 'sh000300', 'sh000852', 'bj899050'];
  var IDX_NAME = { sh000001: '上证指数', sz399001: '深证成指', sz399006: '创业板指', sh000688: '科创50', sh000300: '沪深300', sh000852: '中证1000', bj899050: '北证50' };
  var BINS = ['跌停', '≤-7%', '-7~-5%', '-5~-3%', '-3~0%', '平盘', '0~3%', '3~5%', '5~7%', '≥7%', '涨停'];

  function r2(x) { return Math.round(x * 100 + 1e-6) / 100; }
  function limitPct(sym) {
    var c = sym.slice(2);
    if (sym.indexOf('bj') === 0) return 0.30;
    var p3 = c.slice(0, 3);
    if (p3 === '300' || p3 === '301' || p3 === '688' || p3 === '689') return 0.20;
    return 0.10; // 主板（含 ST/*ST：2025年7月起由5%调为10%）
  }
  function limitPrices(sym, prev) { var p = limitPct(sym); return { up: r2(prev * (1 + p)), dn: r2(prev * (1 - p)) }; }
  function binIndex(chg, zt, dt) {
    if (dt) return 0; if (zt) return 10;
    if (chg <= -7) return 1; if (chg <= -5) return 2; if (chg <= -3) return 3; if (chg < 0) return 4;
    if (chg === 0) return 5; if (chg < 3) return 6; if (chg < 5) return 7; if (chg < 7) return 8; return 9;
  }
  /* 单只新浪行 → 分类结果；返回 null 表示排除（type 标明原因） */
  function classify(row) {
    var sym = row.symbol, name = row.name || '';
    var trade = +row.trade, prev = +row.settlement, high = +row.high, vol = +row.volume;
    if (!(trade > 0) || !(vol > 0) || !(prev > 0)) return { excluded: 'halt' };
    if (/^[NC]/.test(name)) return { excluded: 'new' };
    var lp = limitPrices(sym, prev);
    var zt = Math.abs(trade - lp.up) < 0.005, dt = Math.abs(trade - lp.dn) < 0.005;
    var zb = !zt && high >= lp.up - 0.005;
    var chg = +row.changepercent; if (!isFinite(chg)) chg = (trade / prev - 1) * 100;
    chg = Math.round(chg * 100) / 100;
    return { s: sym, n: name, c: trade, chg: chg, amt: Math.round((+row.amount || 0) / 1e4), tr: Math.round((+row.turnoverratio || 0) * 100) / 100,
      nmc: Math.round(+row.nmc || 0), up: lp.up, dn: lp.dn, zt: zt, dt: dt, zb: zb, ind: indOf(sym) };
  }
  function indOf(s) { var i = SNAP.ind[s]; return i == null ? '—' : SNAP.indNames[i]; }
  function clamp(x) { return Math.max(0, Math.min(100, x)); }
  function round1(x) { return Math.round(x * 10) / 10; }
  /* 情绪分：公开公式 */
  function sentiment(st) {
    var zbr = (st.zt + st.zb) ? st.zb / (st.zt + st.zb) : 0;
    var parts = [
      { k: 'A', name: '上涨占比', raw: (st.up + st.down ? 100 * st.up / (st.up + st.down) : 0), rawLabel: null, w: 0.25 },
      { k: 'B', name: '涨停家数', raw: st.zt, w: 0.15 },
      { k: 'C', name: '跌停压力', raw: st.dt, w: 0.15 },
      { k: 'D', name: '封板质量', raw: zbr * 100, w: 0.15 },
      { k: 'E', name: '连板高度', raw: st.maxH, w: 0.10 },
      { k: 'F', name: '接力赚钱效应', raw: st.yztAvg, w: 0.20 }
    ];
    var sc = [clamp(parts[0].raw), clamp(Math.min(st.zt, 100)), clamp(100 * (1 - st.dt / 50)), clamp(100 * (1 - zbr / 0.5)), clamp(100 * st.maxH / 7), clamp((st.yztAvg + 5) * 10)];
    var total = 0;
    parts.forEach(function (p, i) { p.score = round1(sc[i]); total += p.w * sc[i]; });
    parts[0].rawLabel = round1(parts[0].raw) + '%'; parts[1].rawLabel = st.zt + '家'; parts[2].rawLabel = st.dt + '家';
    parts[3].rawLabel = '炸板率' + round1(parts[3].raw) + '%'; parts[4].rawLabel = st.maxH + '板'; parts[5].rawLabel = (st.yztAvg >= 0 ? '+' : '') + st.yztAvg.toFixed(2) + '%';
    total = round1(total);
    var level = total < 20 ? '冰点' : total < 40 ? '偏冷' : total < 60 ? '中性' : total < 80 ? '偏暖' : '过热';
    return { score: total, level: level, parts: parts, zbRate: round1(zbr * 100) };
  }
  function ladderFrom(list) { // list of {s,n,ind,ht}
    var by = {};
    list.forEach(function (x) { (by[x.ht] = by[x.ht] || []).push(x); });
    return Object.keys(by).map(Number).sort(function (a, b) { return b - a; }).map(function (h) { return { height: h, stocks: by[h] }; });
  }
  function history() {
    return SNAP.days.slice().reverse().map(function (d) {
      var m = SNAP.ladderHist[d] || {}, mx = 0, names = [];
      Object.keys(m).forEach(function (s) { if (m[s][0] > mx) mx = m[s][0]; });
      Object.keys(m).forEach(function (s) { if (m[s][0] === mx) names.push(m[s][1]); });
      return { date: d, zt: Object.keys(m).length, maxH: mx, top: names };
    });
  }
  function promTable(prom) {
    var rows = [], b = 0, u = 0;
    Object.keys(prom).map(Number).sort(function (a, c) { return a - c; }).forEach(function (k) {
      var p = prom[k]; rows.push({ from: k, to: k + 1, up: p.up, base: p.base, rate: p.base ? round1(100 * p.up / p.base) : 0 });
      b += p.base; u += p.up;
    });
    return { rows: rows, overall: b ? round1(100 * u / b) : 0, up: u, base: b };
  }
  function amtCmp(a, p) {
    var t = a.sh + a.sz + a.bj, tp = p.sh + p.sz + p.bj;
    return { sh: a.sh, sz: a.sz, bj: a.bj, total: round1(t), prevTotal: round1(tp), diff: round1(t - tp), pct: tp ? round1(100 * (t / tp - 1)) : 0 };
  }
  function makeModel(o) { return o; }

  /* 从内嵌快照生成 model */
  function modelFromSnap(mode) {
    var zt = SNAP.zt, maxH = zt.reduce(function (m, x) { return Math.max(m, x.ht); }, 0);
    var st = { up: SNAP.updn[0], down: SNAP.updn[1], flat: SNAP.updn[2], zt: SNAP.zt.length, dt: SNAP.dt.length, zb: SNAP.zb.length, maxH: maxH, yztAvg: SNAP.yztAvg };
    return makeModel({
      mode: mode || 'snapshot', date: SNAP.date, baseDate: SNAP.date, time: null,
      index: SNAP.index.map(function (x) { return { s: x.s, n: x.n, price: x.c, chg: x.chg }; }),
      amount: amtCmp(SNAP.amt, SNAP.amtPrev), breadth: { up: st.up, down: st.down, flat: st.flat, halt: null, newStock: null },
      bins: BINS.map(function (b) { return { label: b, count: SNAP.bins[b] }; }),
      lists: { zt: SNAP.zt, dt: SNAP.dt, zb: SNAP.zb }, maxH: maxH,
      maxStocks: zt.filter(function (x) { return x.ht === maxH; }),
      ladder: ladderFrom(zt), prom: promTable(SNAP.prom), yzt: { avg: SNAP.yztAvg, n: SNAP.yztN },
      sentiment: sentiment(st), history: history()
    });
  }

  /* 从实时新浪行 + 腾讯指数生成 model。liveDate 形如 '2026-11-09' */
  function modelFromLive(rows, idx, liveDate, timeStr) {
    var up = 0, down = 0, flat = 0, halt = 0, nw = 0, bins = BINS.map(function () { return 0; });
    var amt = { sh: 0, sz: 0, bj: 0 }, zt = [], dt = [], zb = [], chgMap = {};
    rows.forEach(function (r) {
      var c = classify(r);
      if (c.excluded) { if (c.excluded === 'halt') halt++; else nw++; return; }
      chgMap[c.s] = c.chg;
      var pre = c.s.slice(0, 2); if (amt[pre] != null) amt[pre] += (+r.amount || 0) / 1e8;
      if (c.chg > 0) up++; else if (c.chg < 0) down++; else flat++;
      bins[binIndex(c.chg, c.zt, c.dt)]++;
      if (c.zt) { c.ht = (SNAP.baseHeight[c.s] || 0) + 1; zt.push(c); }
      if (c.dt) dt.push(c);
      if (c.zb) zb.push(c);
    });
    zt.sort(function (a, b) { return b.ht - a.ht || b.amt - a.amt; });
    dt.sort(function (a, b) { return b.amt - a.amt; }); zb.sort(function (a, b) { return b.amt - a.amt; });
    var y = SNAP.ladderHist[SNAP.date] || {}, ys = Object.keys(y), sum = 0, n = 0, prom = {}, ztSet = {};
    zt.forEach(function (x) { ztSet[x.s] = 1; });
    ys.forEach(function (s) {
      var h = y[s][0]; prom[h] = prom[h] || { base: 0, up: 0 }; prom[h].base++; if (ztSet[s]) prom[h].up++;
      if (chgMap[s] != null) { sum += chgMap[s]; n++; }
    });
    var yAvg = n ? Math.round(100 * sum / n) / 100 : 0;
    var maxH = zt.reduce(function (m, x) { return Math.max(m, x.ht); }, 0);
    var st = { up: up, down: down, flat: flat, zt: zt.length, dt: dt.length, zb: zb.length, maxH: maxH, yztAvg: yAvg };
    var a = { sh: round1(amt.sh), sz: round1(amt.sz), bj: round1(amt.bj) };
    return makeModel({
      mode: 'live', date: liveDate, baseDate: SNAP.date, time: timeStr,
      index: idx, amount: amtCmp(a, SNAP.amt), breadth: { up: up, down: down, flat: flat, halt: halt, newStock: nw },
      bins: BINS.map(function (b, i) { return { label: b, count: bins[i] }; }),
      lists: { zt: zt, dt: dt, zb: zb }, maxH: maxH, maxStocks: zt.filter(function (x) { return x.ht === maxH; }),
      ladder: ladderFrom(zt), prom: promTable(prom), yzt: { avg: yAvg, n: n }, sentiment: sentiment(st), history: history()
    });
  }

  /* ---------- 网络 ---------- */
  function withTimeout(p, ms) { return Promise.race([p, new Promise(function (_, rej) { setTimeout(function () { rej(new Error('timeout')); }, ms); })]); }
  function sinaPage(p) {
    var u = 'https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData?page=' + p + '&num=100&sort=symbol&asc=1&node=hs_a';
    function once() {
      return withTimeout(fetch(u, { cache: 'no-store' }), 8000).then(function (r) { if (!r.ok) throw new Error('http ' + r.status); return r.arrayBuffer(); })
        .then(function (b) { var t = new TextDecoder('gbk').decode(b).trim(); if (!t || t === 'null') return []; return JSON.parse(t); });
    }
    return once().catch(function () { return once(); });
  }
  function fetchSina(onProgress) {
    var all = [], page = 1, done = false, inflight = 0, finished = 0, MAXP = 70;
    return new Promise(function (resolve, reject) {
      function next() {
        while (!done && inflight < 6 && page <= MAXP) {
          (function (p) {
            inflight++;
            sinaPage(p).then(function (rows) {
              inflight--; finished++; if (onProgress) onProgress(finished);
              all = all.concat(rows); if (rows.length < 100) done = true;
              if ((done || page > MAXP) && inflight === 0) return finish();
              next();
            }).catch(function (e) { done = true; inflight--; reject(e); });
          })(page++);
        }
      }
      function finish() {
        var seen = {}, out = all.filter(function (r) { if (seen[r.symbol]) return false; seen[r.symbol] = 1; return true; });
        if (out.length < 5000) reject(new Error('rows ' + out.length)); else resolve(out);
      }
      next();
    });
  }
  function fetchTencent() {
    return new Promise(function (resolve, reject) {
      var doc = G.document, sc = doc.createElement('script'), t;
      sc.charset = 'gbk';
      sc.src = 'https://qt.gtimg.cn/q=' + IDX.join(',') + '&r=' + Math.random();
      function clean() { clearTimeout(t); if (sc.parentNode) sc.parentNode.removeChild(sc); }
      sc.onload = function () {
        clean();
        try {
          var date = null, time = null, out = IDX.map(function (s) {
            var v = G['v_' + s]; if (!v) throw new Error('no ' + s); var f = v.split('~');
            if (!date && f[30]) { date = f[30].slice(0, 4) + '-' + f[30].slice(4, 6) + '-' + f[30].slice(6, 8); time = f[30].slice(8, 10) + ':' + f[30].slice(10, 12) + ':' + f[30].slice(12, 14); }
            return { s: s, n: IDX_NAME[s], price: +f[3], chg: +f[32], amtWan: +f[37] };
          });
          resolve({ index: out, date: date, time: time });
        } catch (e) { reject(e); }
      };
      sc.onerror = function () { clean(); reject(new Error('tencent')); };
      t = setTimeout(function () { clean(); reject(new Error('tencent timeout')); }, 10000);
      doc.head.appendChild(sc);
    });
  }
  /* 主入口：返回 Promise<model>；失败时 reject（调用方回退 modelFromSnap('fallback')） */
  function fetchLive(onProgress) {
    return fetchTencent().then(function (tx) {
      if (!tx.date || tx.date <= SNAP.date) {
        var m = modelFromSnap('snapshot'); m.index = tx.index; return m;
      }
      return fetchSina(onProgress).then(function (rows) { return modelFromLive(rows, tx.index, tx.date, tx.time); });
    });
  }
  function bjNow() { var d = new Date(Date.now() + 8 * 3600e3); return { day: d.getUTCDay(), hm: d.getUTCHours() * 100 + d.getUTCMinutes(), str: ('0' + d.getUTCHours()).slice(-2) + ':' + ('0' + d.getUTCMinutes()).slice(-2) + ':' + ('0' + d.getUTCSeconds()).slice(-2) }; }
  function isTradingTime() { var n = bjNow(); if (n.day === 0 || n.day === 6) return false; return (n.hm >= 915 && n.hm <= 1132) || (n.hm >= 1258 && n.hm <= 1503); }

  G.HERO = { fetchLive: fetchLive, modelFromSnap: modelFromSnap, modelFromLive: modelFromLive, sentiment: sentiment, limitPrices: limitPrices, classify: classify, isTradingTime: isTradingTime, bjNow: bjNow, BINS: BINS };
})(typeof window !== 'undefined' ? window : globalThis);
