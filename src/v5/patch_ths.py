# 同花顺涨停原因/封单额（快照）+ 炸板口径改为"曾封板后开板"（快照=同花顺，实时=东财炸板池）
import re,json
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
EMB='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/data/embed.json'
s=open(SRC).read()
def rep(a,b):
    global s; assert s.count(a)==1,a[:60]; s=s.replace(a,b)
m=re.search(r'const SNAP = (\{.*?\});?\s*</script>',s,re.S); E=open(EMB).read().strip(); s=s[:m.start(1)]+E+s[m.end(1):]
# 连板卡片：原因行
rep('''          return '<div class="x-sc2" title="' + esc(x.n + " · " + (x.ind || "")) + '">''',
'''          return '<div class="x-sc2" title="' + esc(x.n + " · " + (x.ind || "") + (x.r ? " · " + x.r : "")) + '">''')
rep('''"%") + "</strong></div></div>";
        }
        function renderLadderBody(m) {''','''"%") + "</strong></div>" +
            (x.r ? '<div class="x-sc2__r">' + esc(x.r) + (x.fd ? " · 封单 " + fmt(x.fd, 2) + " 亿" : "") + "</div>" : "") + "</div>";
        }
        function renderLadderBody(m) {''')
# 涨跌停表：名称下小字加原因
rep('''var r = '<tr><th scope="row">' + esc(x.n) + "<small>" + esc(x.s) + "</small></th>" +''',
'''var r = '<tr><th scope="row">' + esc(x.n) + "<small>" + esc(x.s) + (x.r ? " · " + esc(x.r) : "") + "</small></th>" +''')
# 实时：东财炸板池
rep('''      var emP = (G.HD && G.HD.ztPool) ? Promise.all([G.HD.ztPool('zt', d8), G.HD.ztPool('yzt', d8)]).then(function (r) {
        var lbc = {}; r[0].pool.forEach(function (x) { lbc[x.code] = x.lbc || 1; });
        G.HERO_EM = { qdate: r[0].qdate, lbc: lbc, y: r[1].qdate === r[0].qdate ? r[1].pool : null, zt: r[0].pool };''',
'''      var emP = (G.HD && G.HD.ztPool) ? Promise.all([G.HD.ztPool('zt', d8), G.HD.ztPool('yzt', d8), G.HD.ztPool('zb', d8).catch(function () { return null; })]).then(function (r) {
        var lbc = {}; r[0].pool.forEach(function (x) { lbc[x.code] = x.lbc || 1; });
        var zbs = null; if (r[2] && r[2].qdate === r[0].qdate) { zbs = {}; r[2].pool.forEach(function (x) { zbs[x.code] = 1; }); }
        G.HERO_EM = { qdate: r[0].qdate, lbc: lbc, y: r[1].qdate === r[0].qdate ? r[1].pool : null, zt: r[0].pool, zbs: zbs };''')
rep('''      if (c.zb) zb.push(c);
    });''','''      if (c.zb) { var emz = G.HERO_EM && G.HERO_EM.qdate === liveDate.replace(/-/g, '') && G.HERO_EM.zbs; if (!emz || emz[c.s.slice(2)]) zb.push(c); }
    });''')
# 样式
rep('</style>','.x-sc2__r{font-size:12px;line-height:1.4;color:var(--text-secondary);margin-top:4px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n</style>')
open(SRC,'w').write(s); print('ok',len(s.encode()))
