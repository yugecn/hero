# 生成 v2 页面：在已发布 index.html 上做精确替换
import sys,re
SRC='/workspace/built/sites/79392266-0704-4e55-8c50-6601b7524a41/index.html'
OUT='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/v2/index.html'
s=open(SRC).read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old)
    if n!=cnt: sys.exit('COUNT %d != %d for: %s'%(n,cnt,old[:90]))
    s=s.replace(old,new)
ADD=open('/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/v2/adapters_add.js').read()
# 1 适配层
rep("\n  root.HD = HD;",ADD+"\n  root.HD = HD;")
# 1b 外围：腾讯之后补东财全球指数
rep("""      else out.push({ code, name: label, price: +f[3], chg: +f[32], kind: 'index' });
    }
    return out;""","""      else out.push({ code, name: label, price: +f[3], chg: +f[32], kind: 'index' });
    }
    try { const g = await HD.globalEM(); if (root.HS) root.HS('外围-日韩欧(东财)', true); g.forEach(x => out.push(x)); } catch (e) { if (root.HS) root.HS('外围-日韩欧(东财)', false, e && e.message); }
    return out;""")
# 2 实时连板高度/晋级/昨日涨停：优先用东财涨停池（与 liveDate 同日）
rep("      if (c.zt) { c.ht = (SNAP.baseHeight[c.s] || 0) + 1; zt.push(c); }",
    "      if (c.zt) { var em = G.HERO_EM && G.HERO_EM.qdate === liveDate.replace(/-/g, '') ? G.HERO_EM : null; c.ht = em && em.lbc[c.s.slice(2)] ? em.lbc[c.s.slice(2)] : (SNAP.baseHeight[c.s] || 0) + 1; zt.push(c); }")
rep("""    var yAvg = n ? Math.round(100 * sum / n) / 100 : 0;
    var maxH""","""    var emY = G.HERO_EM && G.HERO_EM.qdate === liveDate.replace(/-/g, '') && G.HERO_EM.y ? G.HERO_EM.y : null;
    if (emY && emY.length) {
      sum = 0; n = 0; prom = {}; var lbcT = G.HERO_EM.lbc;
      emY.forEach(function (x) { var h = x.ylbc || 1; prom[h] = prom[h] || { base: 0, up: 0 }; prom[h].base++; if (lbcT[x.code] === h + 1) prom[h].up++; if (isFinite(x.chg)) { sum += x.chg; n++; } });
    }
    var yAvg = n ? Math.round(100 * sum / n) / 100 : 0;
    var maxH""")
rep("""      return fetchSina(onProgress).then(function (rows) { return modelFromLive(rows, tx.index, tx.date, tx.time); });""",
"""      var d8 = tx.date.replace(/-/g, '');
      var emP = (G.HD && G.HD.ztPool) ? Promise.all([G.HD.ztPool('zt', d8), G.HD.ztPool('yzt', d8)]).then(function (r) {
        var lbc = {}; r[0].pool.forEach(function (x) { lbc[x.code] = x.lbc || 1; });
        G.HERO_EM = { qdate: r[0].qdate, lbc: lbc, y: r[1].qdate === r[0].qdate ? r[1].pool : null, zt: r[0].pool };
        if (G.HS) G.HS('连板-涨停池(东财)', true, '涨停 ' + r[0].tc + ' · 昨涨停 ' + r[1].tc);
      }).catch(function (e) { if (G.HS) G.HS('连板-涨停池(东财)', false, e && e.message); }) : Promise.resolve();
      return Promise.all([fetchSina(onProgress), emP]).then(function (a) { return modelFromLive(a[0], tx.index, tx.date, tx.time); });""")
# 3 趋势强度 HTML
rep("""<div class="x-dch"><h3>趋势强度</h3><span class="x-tag x-dmock">示例 · 待接入</span></div>
              <div class="x-dbars">
                <div class="x-dbar"><span>站上MA5</span><div class="x-hb x-hb--up" aria-hidden="true"><i style="width:38%"></i></div><em>38%</em></div>
                <div class="x-dbar"><span>站上MA20</span><div class="x-hb x-hb--up" aria-hidden="true"><i style="width:45%"></i></div><em>45%</em></div>
                <div class="x-dbar"><span>站上MA60</span><div class="x-hb x-hb--up" aria-hidden="true"><i style="width:52%"></i></div><em>52%</em></div>
              </div>
              <div class="x-d3"><p><span>60日新高</span><b class="x-up">86</b></p><p><span>60日新低</span><b class="x-dn">212</b></p><p><span>高低比</span><b>0.41</b></p></div>""",
"""<div class="x-dch"><h3>趋势强度</h3><small id="d-tr-src">收盘快照</small></div>
              <div class="x-dbars" id="d-tr-bars"></div>
              <div class="x-d3"><p><span>60日新高</span><b class="x-up" id="d-tr-hi">–</b></p><p><span>60日新低</span><b class="x-dn" id="d-tr-lo">–</b></p><p><span>高低比</span><b id="d-tr-r">–</b></p></div>""")
# 4 概念热度标签
rep("""<h3>概念热度</h3><span class="x-tag x-dmock">示例</span>""","""<h3>概念热度</h3><span class="x-tag x-dmock" id="d-con-tag">示例</span><small id="d-con-src" hidden>新浪概念 · 实时</small>""")
rep("""function saLive(){ HD.boards('concept').then(function(a){ SA.d.概念 = saMap(a); saScore(SA.d.概念);""","""function saLive(){ HD.boards('concept').then(function(a){ SA.d.概念 = saMap(a); saScore(SA.d.概念); try { conHeat(SA.d.概念); } catch (e) {}""")
rep("""        saLive(); saLiveI(); setInterval(function(){ if(visSec()&&isTrading()){ saLive(); saLiveI(); } }, 60000);""",
"""        function conHeat(d){ if(!d||!d.length||!$("d-con-up")) return; var o=d.slice().sort(function(a,b){return b.c-a.c;}); function crow(x){ return '<li><a href="#concept"><b>'+esc(x.n)+'</b></a><span class="num '+cls(x.c)+'">'+sg(x.c)+'%</span></li>'; } $("d-con-up").innerHTML=o.slice(0,5).map(crow).join(""); $("d-con-dn").innerHTML=o.slice(-5).reverse().map(crow).join(""); $("d-con-tag").hidden=true; $("d-con-src").hidden=false; $("d-con-src").textContent="新浪概念 · "+o.length+" 个 · 北京时间 "+saHM(new Date()); }
        saLive(); saLiveI(); setInterval(function(){ if(isTrading()){ saLive(); if(visSec()) saLiveI(); } }, 60000);""")
# 5 实时异动
rep("""<h3>实时异动</h3><span class="x-bdg x-bdg--g" id="z-al-snap"></span><span class="x-demo">示例数据 · 待接入</span><span class="x-al-r">最近扫描 15:00:00</span>""",
"""<h3>实时异动</h3><span class="x-bdg x-bdg--g" id="z-al-snap"></span><span class="x-demo" id="z-al-demo">示例数据 · 待接入</span><span class="chip" id="z-al-fail" hidden>实时拉取失败，显示示例</span><span class="x-al-r" id="z-al-scan">最近扫描 15:00:00</span>""")
rep("""<th scope="col">量比</th><th scope="col">振幅</th>""","""<th scope="col" id="z-al-h1">量比</th><th scope="col" id="z-al-h2">振幅</th>""")
rep("""        function alPill(s) {""","""        var AL_LIVE = null;
        var EMT = { 8201: ["火箭发射", "急涨"], 8202: ["快速反弹", "急涨"], 8193: ["大笔买入", "大单流入"], 4: ["封涨停板", "封板"], 32: ["打开跌停板", "急涨"], 64: ["有大买盘", "大单流入"], 8207: ["竞价上涨", "急涨"], 8209: ["高开5日线", "急涨"], 8211: ["向上缺口", "急涨"], 8213: ["60日新高", "急涨"], 8215: ["60日大幅上涨", "急涨"], 8204: ["加速下跌", "急跌"], 8203: ["高台跳水", "急跌"], 8194: ["大笔卖出", "大单流出"], 8: ["封跌停板", "急跌"], 16: ["打开涨停板", "炸板"], 128: ["有大卖盘", "大单流出"], 8208: ["竞价下跌", "急跌"], 8210: ["低开5日线", "急跌"], 8212: ["向下缺口", "急跌"], 8214: ["60日新低", "急跌"], 8216: ["60日大幅下跌", "急跌"] };
        function emRow(x) {
          var t = EMT[x.type]; if (!t) return null;
          var f = x.i, p, chg, info = "—", ty = x.type;
          if (ty === 64 || ty === 128 || ty === 8193 || ty === 8194) { p = f[1]; chg = f[2]; info = (f[3] / 1e4).toFixed(0) + " 万"; }
          else if (ty === 4 || ty === 8) { p = f[0]; chg = f[3]; }
          else if (ty === 16 || ty === 32) { p = f[0]; chg = f[1]; }
          else if (ty === 8213 || ty === 8214) { p = f[1]; chg = f[2]; }
          else { p = f[1]; chg = f[2]; info = (f[0] > 0 ? "+" : "") + (f[0] * 100).toFixed(2) + "%"; }
          var code = x.code, sym = (x.mkt === 1 ? "sh" : /^(92|8|4)/.test(code) ? "bj" : "sz") + code, m = mkt(sym), tm = x.tm, hm = Math.floor(tm / 100);
          var st = window.__heroModel && window.__heroModel.stocks ? (emRow.ix || {})[sym] : null;
          var ts = String(1e6 + tm).slice(1);
          return { live: 1, s: sym, code: code, n: x.name, c: +p || 0, chg: (+chg || 0) * 100, sig: t[1], raw: t[0], dir: t[1] === "封板" || t[1] === "急涨" || t[1] === "大单流入" ? "u" : t[1] === "量能异动" ? ((+chg || 0) >= 0 ? "u" : "d") : "d",
            per: tm < 93000 ? "竞价" : (hm >= 930 && hm <= 1130) || (hm >= 1300 && hm <= 1500) ? "盘中" : "偏移", m: m[0], brd: m[1], tmS: ts.slice(0, 2) + ":" + ts.slice(2, 4) + ":" + ts.slice(4), info: info, tr: st ? st.tr : null,
            hold: typeof PF !== "undefined" && PF.some(function (h) { return String(h.s).slice(-6) === code; }) };
        }
        function alLoad() {
          if (!window.HD || !HD.changes) return;
          var m = window.__heroModel; emRow.ix = {}; if (m && m.stocks) m.stocks.forEach(function (x) { emRow.ix[x.s] = x; });
          HD.changes(null, 1000).then(function (r) {
            var L = r.list.map(emRow).filter(Boolean); if (!L.length) throw new Error("empty");
            AL_LIVE = L; AL_LIVE.tc = r.tc; AL_LIVE.at = new Date();
            HS("实时异动(东财)", true, "共 " + r.tc + " 条，取最新 " + L.length);
            $("z-al-demo").hidden = true; $("z-al-fail").hidden = true; $("z-al-h1").textContent = "时间"; $("z-al-h2").textContent = "异动值";
            $("z-al-scan").textContent = "最近扫描 " + HERO.bjNow().str + " · 当日共 " + r.tc + " 条";
            rAl();
          }).catch(function (e) { HS("实时异动(东财)", false, e && e.message); if (!AL_LIVE) $("z-al-fail").hidden = false; });
          if (HD.changes) Promise.all([HD.changes([8213], 1), HD.changes([8214], 1)]).then(function (r) { TR.live = { hi: r[0].tc, lo: r[1].tc }; trDraw(); HS("趋势-60日新高低(东财)", true); }).catch(function (e) { HS("趋势-60日新高低(东财)", false, e && e.message); });
        }
        /* 趋势强度：MA 占比取收盘快照（构建时由 66 日K算出），60 日新高/新低盘中取东财异动当日家数 */
        var TR = { live: null };
        function trDraw() {
          var t = SNAP.trend; if (!$("d-tr-bars")) return;
          $("d-tr-bars").innerHTML = t ? [["站上MA5", t.ma5], ["站上MA20", t.ma20], ["站上MA60", t.ma60]].map(function (b) { return '<div class="x-dbar"><span>' + b[0] + '</span><div class="x-hb x-hb--up" aria-hidden="true"><i style="width:' + b[1] + '%"></i></div><em>' + b[1] + "%</em></div>"; }).join("") : '<p class="fineprint">快照暂无趋势数据</p>';
          var hi = TR.live ? TR.live.hi : t ? t.hi60 : null, lo = TR.live ? TR.live.lo : t ? t.lo60 : null;
          $("d-tr-hi").textContent = hi == null ? "–" : hi; $("d-tr-lo").textContent = lo == null ? "–" : lo; $("d-tr-r").textContent = hi == null || !lo ? "–" : (hi / lo).toFixed(2);
          $("d-tr-src").textContent = "MA 收盘 " + (SNAP.date || "").slice(5) + (TR.live ? " · 新高低 东财当日" : " · 收盘快照");
        }
        trDraw(); setTimeout(alLoad, 1500); setInterval(function () { if (HERO.isTradingTime()) alLoad(); }, 60000);
        function alPill2(x) { return '<span class="x-bdg ' + (x.sig === "炸板" ? "x-al-n" : AUP[x.sig] ? "" : "x-bdg--g") + '">' + esc(x.raw) + "</span>"; }
        function alPill(s) {""")
rep("""          $("z-al-snap").textContent = "腾讯实时快照 · " + SNAP.date;""","""          $("z-al-snap").textContent = AL_LIVE ? "东方财富盘口异动" : "腾讯实时快照 · " + SNAP.date;
          var AL = AL_LIVE || AL0;""")
rep("""        var AL = (function () {
          var r = rng(606)""","""        var AL0 = (function () {
          var r = rng(606)""")
rep("""(!q || (x.code + x.n + x.sig).toLowerCase().indexOf(q) >= 0);""","""(!q || (x.code + x.n + x.sig + (x.raw || "")).toLowerCase().indexOf(q) >= 0);""")
rep("""'</td><td>' + x.c.toFixed(2) + '</td><td class="' + cls(x.chg) + '">' + sg(x.chg) + "%</td><td>" + alPill(x.sig) + '<span class="x-al-x">×' + Math.round(x.mo * 10) + "</span></td><td>" + x.vr.toFixed(2) + "</td><td>" + x.amp.toFixed(2) + "%</td><td>" + x.tr.toFixed(2) + "%</td></tr>";""",
"""'</td><td>' + x.c.toFixed(2) + '</td><td class="' + cls(x.chg) + '">' + sg(x.chg) + "%</td><td>" + (x.live ? alPill2(x) + "</td><td>" + x.tmS + "</td><td>" + x.info + "</td><td>" + (x.tr == null ? "—" : x.tr.toFixed(2) + "%") + "</td></tr>" : alPill(x.sig) + '<span class="x-al-x">×' + Math.round(x.mo * 10) + "</span></td><td>" + x.vr.toFixed(2) + "</td><td>" + x.amp.toFixed(2) + "%</td><td>" + x.tr.toFixed(2) + "%</td></tr>");""")
rep('P.concat(AL.map(','P.concat(AL0.map(')
E=open('/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/data/embed.json').read().strip()
m=re.search(r'const SNAP = (\{.*?\});?\s*</script>',s,re.S)
assert m, 'no SNAP'
s=s[:m.start(1)]+E+s[m.end(1):]
open(OUT,'w').write(s)
print('ok',len(s))
