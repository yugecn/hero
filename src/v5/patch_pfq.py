# 持仓管家接全A报价：先用实时全A(m.stocks)，缺的批量拉腾讯 qt.gtimg.cn
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:50]; s=s.replace(a,b)
rep('''          var q = {}, L = lists(), m = curM(), got = 0, miss = 0;
          L.zt.concat(L.zb, L.dt).forEach(function (x) { q[x.s] = x; });''',
'''          var q = {}, L = lists(), m = curM(), got = 0, miss = 0;
          Object.keys(PFQ).forEach(function (k) { q[k] = PFQ[k]; });
          if (m && m.stocks) m.stocks.forEach(function (x) { q[x.s] = x; });
          L.zt.concat(L.zb, L.dt).forEach(function (x) { q[x.s] = x; });
          var need = PF.filter(function (h) { return !q[h.s]; }).map(function (h) { return h.s; });
          if (need.length) pfFetch(need);''')
rep('''        function rPf() {''','''        var PFQ = {}, PFT = {}, PFQt = "";
        function pfFetch(codes) {
          var now = Date.now(); codes = codes.filter(function (c) { return !PFT[c] || now - PFT[c] > 30000; }); if (!codes.length) return;
          codes.forEach(function (c) { PFT[c] = now; });
          var sc = document.createElement("script"), fin = false, tm;
          function done(ok) {
            if (fin) return; fin = true; clearTimeout(tm); if (sc.parentNode) sc.parentNode.removeChild(sc);
            var n = 0;
            codes.forEach(function (c) {
              var v = ok && window["v_" + c], f = v ? String(v).split("~") : null;
              if (f && f.length > 32 && (+f[3] > 0 || +f[4] > 0)) { PFQ[c] = { s: c, n: f[1], c: +f[3] > 0 ? +f[3] : +f[4], chg: +f[32] || 0 }; n++; var t = f[30] || ""; if (t.length >= 14) PFQt = t.slice(8, 10) + ":" + t.slice(10, 12) + ":" + t.slice(12, 14); }
            });
            if (typeof HS === "function") HS("持仓-报价(腾讯)", n > 0, n ? null : "无返回");
            if (n) rPf();
          }
          sc.charset = "gbk"; sc.src = "https://qt.gtimg.cn/q=" + codes.join(",") + "&r=" + Math.random();
          sc.onload = function () { done(true); }; sc.onerror = function () { done(false); };
          tm = setTimeout(function () { done(false); }, 8000); document.head.appendChild(sc);
        }
        function rPf() {''')
rep('''"行情更新：" + ((m && m.time) || "15:00:00")''','''"行情更新：" + ((m && m.time) || PFQt || "15:00:00")''')
open(SRC,'w').write(s); print('ok')
