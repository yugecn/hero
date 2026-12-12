# 问答个股：快照模式下非涨跌停股没报价 → 现拉腾讯 qt.gtimg.cn 单只报价并更新回答
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
a='''            say(t, 0);
            var st = null;'''
b='''            say(t, 0); var bub = $("z-chat").lastChild;
            var st = null;'''
assert s.count(a)==1; s=s.replace(a,b)
a='''            if (st) { var a = document.createElement("a");'''
b='''            if (st && !(st.chg != null && st.c > 0)) qaQuote(st, function (x) { try { bub.textContent = qaStockAns(x, curM() || {}); } catch (e) {} });
            if (st) { var a = document.createElement("a");'''
assert s.count(a)==1; s=s.replace(a,b)
a='''        function qa(q) {'''
b='''        function qaQuote(x, cb) {
          var sym = x.s, sc = document.createElement("script"), fin = false, tm;
          function done(ok) {
            if (fin) return; fin = true; clearTimeout(tm); if (sc.parentNode) sc.parentNode.removeChild(sc);
            var v = ok && window["v_" + sym], f = v ? String(v).split("~") : null;
            if (f && f.length > 37 && (+f[3] > 0 || +f[4] > 0)) cb({ s: x.s, n: f[1] || x.n, c: +f[3] > 0 ? +f[3] : +f[4], chg: +f[32] || 0, amt: +f[37] || 0, ind: x.ind });
          }
          sc.charset = "gbk"; sc.src = "https://qt.gtimg.cn/q=" + sym + "&r=" + Math.random();
          sc.onload = function () { done(true); }; sc.onerror = function () { done(false); };
          tm = setTimeout(function () { done(false); }, 8000); document.head.appendChild(sc);
        }
        function qa(q) {'''
assert s.count(a)==1; s=s.replace(a,b)
s=s.replace('else t += "：当日报价还没加载到（实时行情拉取后即可显示）";','else t += "：正在取报价…";')
open(SRC,'w').write(s); print('ok')
