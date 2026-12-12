# QA 修复：个股搜索选中即跳转 + 回车；侧栏加「个股分析」；股吧人气榜重试；日韩欧改腾讯 gz 源(东财备)；K线鼠标拖动光标
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
# 1 选中即进入详情
rep('function skPick(o) { SK.sel = o.c; $("z-sk-in").value = (o.n ? o.n + " " : "") + o.c; skAc(false); skBtns(); }',
    'function skPick(o) { SK.sel = o.c; $("z-sk-in").value = (o.n ? o.n + " " : "") + o.c; skAc(false); skBtns(); $("z-sk-in").blur(); skGo(o.c); }')
# 回车：不依赖表单隐式提交
rep('''            else if (e.key === "Escape" && open) { skAc(false); e.stopPropagation(); }''',
    '''            else if (e.key === "Escape" && open) { skAc(false); e.stopPropagation(); }
            else if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); var M2 = open ? SK.m : skMatch(ip.value), o2 = M2[open && SK.act >= 0 ? SK.act : 0]; if (o2) skPick(o2); else toast(ip.value.trim() ? "未找到匹配股票，可直接输入 6 位代码" : "请输入股票代码或名称"); }''')
# skGo 同代码也要刷新
rep('function skGo(c) { location.hash = "#stock?code=" + c; }',
    'function skGo(c) { var h = "#stock?code=" + c; if (location.hash === h) skRoute(); else location.hash = h; }')
# 2 侧栏入口
rep('''      <a href="#strategy"><svg class="x-ic" aria-hidden="true"><use href="#i-target"/></svg>选股</a>''',
    '''      <a href="#strategy"><svg class="x-ic" aria-hidden="true"><use href="#i-target"/></svg>选股</a>
      <a href="#stock"><svg class="x-ic" aria-hidden="true"><use href="#i-search"/></svg>个股分析</a>''')
# 3 股吧人气榜：失败重试 2 次，打开热搜页时若无数据再拉
rep('''  HD.gubaRank = async function (size) {
    const j = await HD.transport.json(''','''  HD.gubaRank = async function (size, _try) {
    _try = _try || 0;
    try { return await HD._gubaRank(size); } catch (e) { if (_try >= 2) throw e; await new Promise(r => setTimeout(r, 1500 * (_try + 1))); return HD.gubaRank(size, _try + 1); }
  };
  HD._gubaRank = async function (size) {
    const j = await HD.transport.json(''')
rep('''          setInterval(function () { if (!document.hidden && !document.querySelector('.x-mod[data-route="hot"]').hidden) grLoad(); }, 300000);''',
    '''          setInterval(function () { if (!document.hidden && !document.querySelector('.x-mod[data-route="hot"]').hidden) grLoad(); }, 300000);
          window.addEventListener("hashchange", function () { if (!GR && location.hash.split("?")[0] === "#hot") grLoad(); });''')
# 4 日韩欧：腾讯 gz（CORS*）优先，东财 push2 备
rep('''  HD.globalEM = async function () {
    const j = await''','''  const GLT = [['gzN225', '日经225'], ['gzKS11', '韩国KOSPI'], ['gzGDAXI', '德国DAX'], ['gzFTSE', '富时100']];
  HD.globalEM = async function () {
    try {
      const txt = await HD.transport.text('https://qt.gtimg.cn/q=' + GLT.map(x => x[0]).join(',') + '&r=' + Date.now(), 'gbk');
      const out = [];
      for (const [code, label] of GLT) {
        const m = txt.match(new RegExp('v_' + code + '="([^"]*)"')); if (!m) continue;
        const f = m[1].split('~'); if (+f[3] > 0 && isFinite(+f[5])) out.push({ code: f[0], name: label, price: +f[3], chg: +f[5], kind: 'index', ts: f[2] });
      }
      if (out.length >= 2) return out;
    } catch (e) {}
    return HD._globalEM();
  };
  HD._globalEM = async function () {
    const j = await''')
rep("root.HS('外围-日韩欧(东财)', true)","root.HS('外围-日韩欧(腾讯/东财)', true)")
rep("root.HS('外围-日韩欧(东财)', false","root.HS('外围-日韩欧(腾讯/东财)', false")
# 5 鼠标拖动时的光标
rep('      .x-sk-rg { display: flex;','      .x-sk-cv canvas:active { cursor: grabbing; }\n      .x-sk-rg { display: flex;')
open(SRC,'w').write(s); print('ok',len(s.encode()))
