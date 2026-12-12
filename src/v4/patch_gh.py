# 接入 GitHub 公开数据仓库：DANGNIANQIN 涨停连板（连板梯队）、sunshineplan 资金流（资金流向）
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
assert 'gh-senti' not in s, 'already patched'

CSS='''      .x-gh-svg { display: block; width: 100%; height: auto; }
      .x-gh-svg .b { fill: var(--x-up); opacity: .55; } .x-gh-svg .b.hi { opacity: 1; }
      .x-gh-svg .l { fill: none; stroke: var(--x-brand); stroke-width: 2; }
      .x-gh-svg .ax { fill: var(--x-text-3); font: 10px var(--sans); }
      .x-gh-lg { display: flex; flex-wrap: wrap; gap: 12px; font: 12px var(--sans); color: var(--x-text-3); margin: 6px 0; }
      .x-gh-lg i { display: inline-block; width: 10px; height: 10px; border-radius: 2px; margin-right: 4px; vertical-align: -1px; background: var(--x-up); }
      .x-gh-lg i.l { background: var(--x-brand); height: 3px; vertical-align: 2px; }
      .x-gh-th { display: flex; flex-wrap: wrap; gap: 8px; list-style: none; padding: 0; margin: 8px 0 0; }
      .x-gh-th li { padding: 6px 10px; border-radius: 999px; background: var(--x-red-soft); color: var(--x-up); font: 13px var(--sans); }
      .x-gh-th li b { margin-left: 4px; }
      .x-gh-src { font: 12px/1.5 var(--sans); color: var(--x-text-3); margin: 8px 0 0; }
      .x-gh-tabs { display: flex; gap: 8px; margin: 8px 0; }
      .x-gh-tabs .btn { min-height: 44px; }
'''
rep('      .x-up { color: var(--x-up); }\n', CSS + '      .x-up { color: var(--x-up); }\n')

LAD='''          <div class="x-lc">
            <h3>情绪长周期 · 近120个交易日</h3>
            <p class="x-line" id="gh-senti-sum">载入中…</p>
            <div class="x-gh-lg"><span><i></i>涨停家数</span><span><i class="l"></i>最高板</span></div>
            <svg class="x-gh-svg" id="gh-senti" viewBox="0 0 640 200" role="img" aria-label="近120日涨停家数与最高板"></svg>
            <p class="x-gh-src" id="gh-senti-src">数据：GitHub DANGNIANQIN/astock-sample-library（MIT 许可），每交易日约 18:00 更新；口径为未复权收盘价＝涨停价</p>
          </div>
          <div class="x-lc">
            <h3>连板历史统计（2021 年起）</h3>
            <div class="table-wrap">
              <table>
                <thead><tr><th scope="col">高度</th><th scope="col">样本</th><th scope="col">次日晋级率</th><th scope="col">次日开盘溢价</th><th scope="col">次日收红率</th></tr></thead>
                <tbody id="gh-streak"></tbody>
              </table>
            </div>
            <p class="x-gh-src">次日晋级率＝次日继续涨停的比例；同源仓库，样本 10 只以上才列出</p>
          </div>
          <div class="x-lc">
            <h3>近5日涨停题材</h3>
            <p class="x-line" id="gh-theme-sum"></p>
            <ul class="x-gh-th" id="gh-theme"></ul>
            <p class="x-gh-src">题材取该仓库的 main_theme 字段；数字为近 5 个交易日涨停次数</p>
          </div>
        </div>

        <div class="x-mod" data-route="home" hidden>'''
rep('''          </div>
        </div>

        <div class="x-mod" data-route="home" hidden>''', '\n'.join(['          </div>', LAD]) if False else '          </div>\n' + LAD)

FLOW='''              <p class="fineprint">口径：新浪板块资金流，净额=流入−流出</p>
            </div>
            <div class="x-panel x-card" id="gh-cf-card">
              <div class="x-ch"><h3>板块主力资金 · 近5个交易日</h3><span class="chip" id="gh-cf-d"></span></div>
              <div class="x-gh-tabs" role="group" aria-label="方向"><button type="button" class="btn x-tab" data-ghcf="1" aria-selected="true">5日净流入</button><button type="button" class="btn x-tab" data-ghcf="-1" aria-selected="false">5日净流出</button></div>
              <div class="table-wrap">
                <table>
                  <thead><tr><th scope="col">板块</th><th scope="col">最新一日</th><th scope="col">5日累计</th><th scope="col">逐日</th></tr></thead>
                  <tbody id="gh-cf"><tr><td colspan="4">打开本页时载入…</td></tr></tbody>
                </table>
              </div>
              <p class="x-gh-src">数据：GitHub sunshineplan/capital-flows-data，收盘后当晚或次日更新；单位亿元，取每日最后一笔累计主力净额，板块口径以该仓库为准（行业一二级混排）</p>
            </div>'''
rep('''              <p class="fineprint">口径：新浪板块资金流，净额=流入−流出</p>
            </div>''', FLOW)

JS=r'''
    <script>
      /* GitHub 公开数据仓库：连板长周期（DANGNIANQIN）+ 板块资金近5日（sunshineplan） */
      (function () {
        var $ = function (i) { return document.getElementById(i); };
        function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
        function hs(k, ok, m) { try { if (window.HS) window.HS(k, ok, m); } catch (e) {} }
        function get(url, json) {
          function once() { return fetch(url, { cache: "no-cache" }).then(function (r) { if (!r.ok) { var e = new Error("HTTP " + r.status); e.status = r.status; throw e; } return json ? r.json() : r.text(); }); }
          return once().catch(function (e) { if (e && e.status === 404) throw e; return new Promise(function (r) { setTimeout(r, 800); }).then(once); });
        }
        function csv(t) {
          var L = String(t).replace(/^\ufeff/, "").trim().split(/\r?\n/), h = L.shift().split(",");
          return L.map(function (l) { var f = l.split(","), o = {}; h.forEach(function (k, i) { o[k] = f[i]; }); return o; });
        }
        function pct(v, d) { v = +v; return isFinite(v) && String(v) !== "" ? (v * 100).toFixed(d == null ? 1 : d) + "%" : "—"; }
        var DNQ = "https://dangnianqin.github.io/astock-sample-library/live/";

        /* 1) 近120日情绪 */
        function drawSenti(rows) {
          rows = rows.filter(function (r) { return r.date && isFinite(+r.zt_n); });
          if (!rows.length) throw new Error("empty");
          var W = 640, H = 200, pl = 30, pr = 26, pt = 10, pb = 22, n = rows.length, bw = (W - pl - pr) / n;
          var mz = Math.max.apply(null, rows.map(function (r) { return +r.zt_n; })), ms = Math.max.apply(null, rows.map(function (r) { return +r.max_streak || 0; }));
          mz = Math.ceil(mz / 50) * 50 || 50; ms = Math.max(ms, 5);
          var y = function (v) { return pt + (H - pt - pb) * (1 - v / mz); }, y2 = function (v) { return pt + (H - pt - pb) * (1 - v / ms); };
          var g = "";
          [0, mz / 2, mz].forEach(function (v) { g += '<text class="ax" x="' + (pl - 4) + '" y="' + (y(v) + 3) + '" text-anchor="end">' + v + "</text>"; });
          [0, ms].forEach(function (v) { g += '<text class="ax" x="' + (W - pr + 4) + '" y="' + (y2(v) + 3) + '">' + v + "板</text>"; });
          rows.forEach(function (r, i) {
            var x = pl + i * bw, h = H - pb - y(+r.zt_n);
            g += '<rect class="b' + (i === n - 1 ? " hi" : "") + '" x="' + (x + bw * 0.15).toFixed(1) + '" y="' + y(+r.zt_n).toFixed(1) + '" width="' + Math.max(bw * 0.7, 1).toFixed(1) + '" height="' + Math.max(h, 0).toFixed(1) + '"><title>' + esc(r.date) + " 涨停 " + r.zt_n + " · 最高 " + r.max_streak + "板</title></rect>";
          });
          g += '<polyline class="l" points="' + rows.map(function (r, i) { return (pl + i * bw + bw / 2).toFixed(1) + "," + y2(+r.max_streak || 0).toFixed(1); }).join(" ") + '"/>';
          [0, Math.floor(n / 2), n - 1].forEach(function (i) { g += '<text class="ax" x="' + (pl + i * bw + bw / 2) + '" y="' + (H - 6) + '" text-anchor="' + (i === 0 ? "start" : i === n - 1 ? "end" : "middle") + '">' + esc(rows[i].date.slice(5)) + "</text>"; });
          $("gh-senti").innerHTML = g;
          var L = rows[n - 1], last20 = rows.slice(-20), avg = last20.reduce(function (a, r) { return a + (+r.zt_n); }, 0) / last20.length;
          var nz = rows.filter(function (r) { return r.next_zt_rate !== "" && r.next_zt_rate != null; }), P = nz[nz.length - 1];
          $("gh-senti-sum").innerHTML = esc(L.date) + " 涨停 <b>" + L.zt_n + "</b> 家（连板 " + L.lianban_n + "、一字 " + L.one_word_n + "），最高 <b>" + L.max_streak + "</b> 板；近20日日均 " + avg.toFixed(0) + " 家" + (P ? "；" + esc(P.date.slice(5)) + " 涨停次日再涨停率 " + pct(P.next_zt_rate) : "");
        }
        function drawStreak(rows) {
          $("gh-streak").innerHTML = rows.filter(function (r) { return +r.n >= 10; }).map(function (r) {
            var og = +r.avg_open_gap;
            return '<tr><th scope="row">' + esc(r.streak) + '板</th><td class="num" data-label="样本">' + Number(r.n).toLocaleString("en-US") + '</td><td class="num" data-label="次日晋级率">' + pct(r.p_next_limit) + '</td><td class="num ' + (og > 0 ? "x-up" : og < 0 ? "x-dn" : "") + '" data-label="次日开盘溢价">' + (og > 0 ? "+" : "") + pct(og, 2) + '</td><td class="num" data-label="次日收红率">' + pct(r.winrate_close) + "</td></tr>";
          }).join("");
        }
        function drawTheme(rows) {
          var ds = []; rows.forEach(function (r) { if (ds.indexOf(r.date) < 0) ds.push(r.date); }); ds.sort(); ds = ds.slice(-5);
          var c = {}, hi = {};
          rows.forEach(function (r) { if (ds.indexOf(r.date) < 0) return; var t = (r.main_theme || "").trim() || "其他"; c[t] = (c[t] || 0) + 1; hi[t] = Math.max(hi[t] || 0, +r.streak || 0); });
          var top = Object.keys(c).filter(function (k) { return k !== "其他"; }).sort(function (a, b) { return c[b] - c[a] || hi[b] - hi[a]; }).slice(0, 12);
          $("gh-theme").innerHTML = top.map(function (k) { return "<li>" + esc(k) + "<b>" + c[k] + "</b>" + (hi[k] >= 3 ? " · " + hi[k] + "板" : "") + "</li>"; }).join("");
          $("gh-theme-sum").textContent = ds.length ? ds[0].slice(5) + " 至 " + ds[ds.length - 1].slice(5) + "，共 " + rows.filter(function (r) { return ds.indexOf(r.date) >= 0; }).length + " 次涨停" : "";
        }
        var dnqDone = false;
        function loadDnq() {
          if (dnqDone) return; dnqDone = true;
          var p1 = get(DNQ + encodeURIComponent("情绪日度_近120交易日.csv")).then(function (t) { drawSenti(csv(t)); });
          var p2 = get(DNQ + encodeURIComponent("连板统计.csv")).then(function (t) { drawStreak(csv(t)); });
          var p3 = get(DNQ + encodeURIComponent("涨停明细_近40交易日.csv")).then(function (t) { drawTheme(csv(t)); });
          Promise.all([p1.then(function () { return 1; }, function (e) { return e; }), p2.then(function () { return 1; }, function (e) { return e; }), p3.then(function () { return 1; }, function (e) { return e; })]).then(function (r) {
            var bad = r.filter(function (x) { return x !== 1; });
            if (bad.length) { dnqDone = false; if (r[0] !== 1) $("gh-senti-sum").textContent = "GitHub 数据暂时拉取失败，稍后切回本页重试"; }
            hs("连板-GitHub涨停库", !bad.length, bad.length ? bad.length + "/3 失败 " + (bad[0] && bad[0].message) : "120日情绪/连板统计/题材");
          });
        }

        /* 2) 板块资金近5日 */
        var CF = "https://raw.githubusercontent.com/sunshineplan/capital-flows-data/main/data/", cfData = null, cfDir = 1, cfBusy = false;
        function bjDay(off) { var d = new Date(Date.now() + 8 * 3600e3 - off * 864e5); return d.toISOString().slice(0, 10); }
        function lastVal(tl) { var o = tl && tl[tl.length - 1]; if (!o) return NaN; for (var k in o) return +o[k]; return NaN; }
        function yi(v) { return isFinite(v) ? (v > 0 ? "+" : "") + (v / 1e8).toFixed(2) : "—"; }
        function drawCf() {
          if (!cfData) return;
          var D = cfData.days, rows = Object.keys(cfData.map).map(function (k) { var a = cfData.map[k]; return { k: k, a: a, last: a[a.length - 1], sum: a.reduce(function (s, v) { return s + (isFinite(v) ? v : 0); }, 0) }; });
          rows.sort(function (a, b) { return cfDir > 0 ? b.sum - a.sum : a.sum - b.sum; });
          var mx = 0; rows.forEach(function (r) { r.a.forEach(function (v) { if (isFinite(v)) mx = Math.max(mx, Math.abs(v)); }); });
          $("gh-cf").innerHTML = rows.slice(0, 10).map(function (r) {
            var sp = '<svg viewBox="0 0 50 20" width="60" height="22" aria-hidden="true">' + r.a.map(function (v, i) { v = isFinite(v) ? v : 0; var h = mx ? Math.abs(v) / mx * 9 : 0; return '<rect x="' + (i * 10 + 1) + '" y="' + (v >= 0 ? 10 - h : 10).toFixed(1) + '" width="8" height="' + Math.max(h, 0.5).toFixed(1) + '" fill="var(' + (v >= 0 ? "--x-up" : "--x-dn") + ')"/>'; }).join("") + "</svg>";
            return '<tr><th scope="row">' + esc(r.k) + '</th><td class="num ' + (r.last >= 0 ? "x-up" : "x-dn") + '" data-label="最新一日">' + yi(r.last) + '</td><td class="num ' + (r.sum >= 0 ? "x-up" : "x-dn") + '" data-label="5日累计"><b>' + yi(r.sum) + '</b></td><td data-label="逐日">' + sp + "</td></tr>";
          }).join("");
          $("gh-cf-d").textContent = D[0].slice(5) + " 至 " + D[D.length - 1].slice(5);
        }
        function loadCf() {
          if (cfData || cfBusy) return; cfBusy = true;
          var cand = []; for (var i = 0; i < 12; i++) cand.push(bjDay(i));
          var found = [];
          function step(i) {
            if (found.length >= 5 || i >= cand.length) return Promise.resolve();
            var d = cand[i], wd = new Date(d + "T00:00:00Z").getUTCDay();
            if (wd === 0 || wd === 6) return step(i + 1);
            return get(CF + d.slice(0, 4) + "/" + d.slice(5, 7) + "/" + d.slice(8) + ".json", true).then(function (j) { if (Array.isArray(j) && j.length) found.push({ d: d, j: j }); }, function () {}).then(function () { return step(i + 1); });
          }
          step(0).then(function () {
            cfBusy = false;
            if (!found.length) { $("gh-cf").innerHTML = '<tr><td colspan="4">GitHub 资金流数据暂时拉取失败，稍后切回本页重试</td></tr>'; hs("资金流-GitHub日度", false, "近12天无文件"); return; }
            found.reverse(); var map = {};
            found.forEach(function (f, i) { f.j.forEach(function (x) { if (!x || !x.sector) return; if (!map[x.sector]) { map[x.sector] = []; for (var k = 0; k < found.length; k++) map[x.sector].push(NaN); } map[x.sector][i] = lastVal(x.timeline); }); });
            cfData = { days: found.map(function (f) { return f.d; }), map: map }; drawCf();
            hs("资金流-GitHub日度", true, found.length + "日 至 " + found[found.length - 1].d);
          });
        }
        document.addEventListener("click", function (e) {
          var b = e.target.closest && e.target.closest("[data-ghcf]"); if (!b) return;
          cfDir = +b.getAttribute("data-ghcf");
          [].forEach.call(document.querySelectorAll("[data-ghcf]"), function (x) { x.setAttribute("aria-selected", String(x === b)); });
          drawCf();
        });

        function vis(r) { var m = document.querySelector('.x-mod[data-route="' + r + '"]'); return m && !m.hidden; }
        function check() { if (vis("ladder")) loadDnq(); if (vis("flow")) loadCf(); }
        window.addEventListener("hashchange", function () { setTimeout(check, 50); });
        document.addEventListener("click", function () { setTimeout(check, 80); });
        setTimeout(check, 300);
        setTimeout(loadDnq, 4000);
        window.__ghData = { loadDnq: loadDnq, loadCf: loadCf };
      })();
    </script>
  </body>
</html>'''
assert s.rstrip().endswith('</body>\n</html>')
i = s.rstrip().rfind('  </body>')
s = s[:i].rstrip('\n') + '\n' + JS.lstrip('\n') + '\n'
open(SRC,'w').write(s); print('ok', len(s.encode()))
