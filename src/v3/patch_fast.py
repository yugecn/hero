# 提速：全A实时改用腾讯批量行情（7 个并发请求，约 800 只/请求），新浪 56 页降为回退
import re,json
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
E=open('/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/data/embed.json').read().strip()
m=re.search(r'const SNAP = (\{.*?\});?\s*</script>',s,re.S); s=s[:m.start(1)]+E+s[m.end(1):]
TX=r'''
  /* 全A实时（腾讯批量）：按内嵌代码表每 800 只一个 script 请求，并发拉取，转换成新浪行格式 */
  var txSeq = 0;
  function txChunk(syms) {
    function once() {
      return new Promise(function (resolve, reject) {
        var doc = G.document, sc = doc.createElement('script'), t, id = ++txSeq;
        function clean() { clearTimeout(t); if (sc.parentNode) sc.parentNode.removeChild(sc); }
        sc.charset = 'gbk';
        sc.src = 'https://qt.gtimg.cn/q=' + syms.join(',') + '&r=' + id + Math.random();
        sc.onload = function () {
          clean(); var out = [];
          syms.forEach(function (s) {
            var v = G['v_' + s]; try { delete G['v_' + s]; } catch (e) { G['v_' + s] = undefined; }
            if (!v) return; var f = v.split('~'); if (f.length < 46) return;
            out.push({ symbol: s, code: s.slice(2), name: f[1], trade: f[3], settlement: f[4], open: f[5], high: f[33], low: f[34],
              volume: (+f[36] || 0) * 100, amount: (+f[37] || 0) * 1e4, changepercent: f[32], turnoverratio: f[38], nmc: (+f[44] || 0) * 1e4, mktcap: (+f[45] || 0) * 1e4, _t: f[30] });
          });
          resolve(out);
        };
        sc.onerror = function () { clean(); reject(new Error('tx')); };
        t = setTimeout(function () { clean(); reject(new Error('tx timeout')); }, 12000);
        doc.head.appendChild(sc);
      });
    }
    return once().catch(function () { return new Promise(function (r) { setTimeout(r, 600); }).then(once); });
  }
  function fetchTxAll(onProgress) {
    var C = SNAP.codes; if (!C) return Promise.reject(new Error('no codes'));
    var syms = [];
    ['sh', 'sz', 'bj'].forEach(function (k) { var x = C[k] || ''; for (var i = 0; i + 6 <= x.length; i += 6) syms.push(k + x.substr(i, 6)); });
    var B = 800, parts = [], done = 0;
    for (var i = 0; i < syms.length; i += B) parts.push(syms.slice(i, i + B));
    return Promise.all(parts.map(function (p) { return txChunk(p).then(function (r) { done++; if (onProgress) onProgress(done, parts.length); return r; }); }))
      .then(function (a) { var out = [].concat.apply([], a); if (out.length < 5000) throw new Error('tx rows ' + out.length); return out; });
  }
  function fetchAllA(onProgress) {
    var t0 = Date.now();
    return fetchTxAll(onProgress).then(function (rows) { G.HERO_SRC = '腾讯批量 ' + ((Date.now() - t0) / 1000).toFixed(1) + 's'; return rows; })
      .catch(function (e) { if (G.HS) G.HS('总台-全A(腾讯批量)', false, e && e.message); return fetchSina(function (n) { if (onProgress) onProgress(n, 56); }).then(function (rows) { G.HERO_SRC = '新浪分页 ' + ((Date.now() - t0) / 1000).toFixed(1) + 's'; return rows; }); });
  }
  function fetchTencent() {'''
rep('\n  function fetchTencent() {', TX)
rep('return Promise.all([fetchSina(onProgress), emP])', 'return Promise.all([fetchAllA(onProgress), emP])')
rep('prog.textContent = "拉取中 0/56";', 'prog.textContent = "拉取中…";')
rep('function (n) { prog.textContent = "拉取中 " + n + "/56"; }', 'function (n, t) { prog.textContent = "拉取中 " + n + "/" + (t || 56); }')
rep('HS("总台-全A", true);', 'HS("总台-全A", true, window.HERO_SRC || "");')
open(SRC,'w').write(s); print('ok',len(s.encode()))
