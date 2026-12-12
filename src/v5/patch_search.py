# 个股搜索：内嵌全A名称+拼音首字母，非交易日/实时失败也能按名称、拼音搜
import json
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
E=json.load(open('/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/data/embed.json'))
s=open(SRC).read()
i=s.index('const SNAP = ')+13; S,end=json.JSONDecoder().raw_decode(s[i:])
for k in S: assert S[k]==E[k],k
s=s[:i]+json.dumps(E,ensure_ascii=False,separators=(',',':'))+s[i+end:]
def rep(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
rep('''        function skPool() {
          var m = curM();
          if (m && m.stocks && m.stocks.length) return m.stocks;
          var L = lists(), seen = {}, out = [];
          L.zt.concat(L.zb, L.dt).forEach(function (x) { if (!seen[x.s]) { seen[x.s] = 1; out.push(x); } });
          return out;
        }''','''        var SK_ALL = null;
        function skAll() {
          if (SK_ALL) return SK_ALL; SK_ALL = [];
          var C = SNAP.codes || {}, N = SNAP.names || {}, Y = SNAP.py || {};
          ["sh", "sz", "bj"].forEach(function (k) {
            var x = C[k] || "", n = (N[k] || "").split("|"), y = (Y[k] || "").split("|");
            for (var i = 0, j = 0; i + 6 <= x.length; i += 6, j++) SK_ALL.push({ s: k + x.substr(i, 6), n: n[j] || "", py: y[j] || "", chg: null });
          });
          return SK_ALL;
        }
        function skPool() {
          var m = curM(), live = {}, A = skAll();
          if (m && m.stocks && m.stocks.length) m.stocks.forEach(function (x) { live[x.s] = x; });
          else { var L = lists(); L.zt.concat(L.zb, L.dt).forEach(function (x) { live[x.s] = x; }); }
          if (!A.length) return Object.keys(live).map(function (k) { return live[k]; });
          return A.map(function (a) { var x = live[a.s]; return x ? { s: a.s, n: x.n || a.n, py: a.py, chg: x.chg, c: x.c, amt: x.amt } : a; });
        }''')
rep('''          var c6 = skCode(q), P = skPool(), out = [];
          for (var i = 0; i < P.length && out.length < 8; i++) {
            var x = P[i], c = x.s.slice(-6);
            if ((c6 && c === c6) || c.indexOf(q) === 0 || (x.n && x.n.toLowerCase().indexOf(q) >= 0)) out.push({ c: c, n: x.n, chg: x.chg });
          }''','''          var c6 = skCode(q), P = skPool(), hit = [], qn = q.replace(/\\s+/g, "");
          for (var i = 0; i < P.length; i++) {
            var x = P[i], c = x.s.slice(-6), n = (x.n || "").toLowerCase().replace(/\\s+/g, ""), py = x.py || "", r = -1;
            if (c6 && c === c6) r = 0; else if (n === qn) r = 0; else if (n.indexOf(qn) === 0) r = 1; else if (c.indexOf(qn) === 0) r = 2;
            else if (/^[a-z]+$/.test(qn) && py.indexOf(qn) === 0) r = py === qn ? 1 : 3; else if (n.indexOf(qn) >= 0) r = 4;
            if (r >= 0) hit.push({ r: r, c: c, n: x.n, chg: x.chg });
          }
          hit.sort(function (a, b) { return a.r - b.r || (a.c < b.c ? -1 : 1); });
          var out = hit.slice(0, 8);''')
rep('var top = skPool().slice().sort(','var top = skPool().filter(function (x) { return x.amt > 0; }).sort(')
open(SRC,'w').write(s); print('ok',len(s.encode()))
