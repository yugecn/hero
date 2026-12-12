# 个股 K 线：缩放（双指/滚轮）、拖动平移、1月/3月/6月/1年 快捷范围
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
assert 'z-sk-rg' not in s

rep('      .x-sk-cv canvas { display: block; width: 100%; height: 100%; }\n',
    '      .x-sk-cv canvas { display: block; width: 100%; height: 100%; cursor: grab; }\n'
    '      .x-sk-rg { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; margin: 0 0 6px; }\n'
    '      .x-sk-rg .btn { min-height: 44px; min-width: 52px; border-radius: var(--r-pill); }\n'
    '      .x-sk-rg .btn[aria-pressed="true"] { background: var(--x-brand); color: #fff; border-color: var(--x-brand); }\n'
    '      .x-sk-rg small { font: var(--type-caption); color: var(--text-secondary); font-variant-numeric: tabular-nums; margin-left: auto; }\n')

rep('                <p class="x-sk-ro" id="z-sk-ro">&nbsp;</p>\n',
    '                <div class="x-sk-rg" role="group" aria-label="显示范围" id="z-sk-rg"><button type="button" class="btn" data-rg="22" aria-pressed="false">1月</button><button type="button" class="btn" data-rg="66" aria-pressed="false">3月</button><button type="button" class="btn" data-rg="125" aria-pressed="true">6月</button><button type="button" class="btn" data-rg="250" aria-pressed="false">1年</button><small id="z-sk-vw">双指缩放 · 左右拖动</small></div>\n'
    '                <p class="x-sk-ro" id="z-sk-ro">&nbsp;</p>\n')

rep('hov: -1, act: -1, m: [] };', 'hov: -1, act: -1, m: [], v0: 0, v1: 0, span: 125 };')
# 新数据载入：默认显示最近 span 根
rep('              SK.K = K; skCalc();', '              SK.K = K; skCalc(); skView(K.length - (SK.span || 125), K.length, true);')

# skDraw 改为只画视窗
rep('''          var K = SK.K, A = SK.A, cv = $("z-sk-cv"), box = $("z-sk-cvw");
          if (!K || !A || $("z-sk-det").hidden) return;''',
'''          var KF = SK.K, A0 = SK.A, cv = $("z-sk-cv"), box = $("z-sk-cvw");
          if (!KF || !A0 || $("z-sk-det").hidden) return;
          if (!(SK.v1 > SK.v0) || SK.v1 > KF.length) skView(KF.length - (SK.span || 125), KF.length, true);
          var s0 = SK.v0, s1 = SK.v1, K = KF.slice(s0, s1), sl = function (a) { return a.slice(s0, s1); };
          var A = { li: A0.li, P: A0.P, R1: A0.R1, S1: A0.S1, H20: A0.H20, L20: A0.L20, ma: A0.ma.map(sl), bu: sl(A0.bu), bm: sl(A0.bm), bd: sl(A0.bd) };''')
rep('''          if (SK.hov >= 0) { var hx = Math.round(X(SK.hov)) + 0.5;''',
    '''          if (SK.hov >= s0 && SK.hov < s1) { var hx = Math.round(X(SK.hov - s0)) + 0.5;''')
rep('''          var cur = skCur(); cv.setAttribute("aria-label", "日K线 " + n + " 根''',
    '''          $("z-sk-vw").textContent = K[0].d.slice(2) + " 至 " + K[n - 1].d.slice(2) + " · " + n + " 根";
          var cur = skCur(); cv.setAttribute("aria-label", "日K线 " + n + " 根''')

# 悬停索引按视窗换算 + 视窗/手势函数
rep('''          var i = x > r.width - padR ? -1 : Math.max(0, Math.min(SK.K.length - 1, Math.floor(x / ((r.width - padR) / SK.K.length))));
          if (i !== SK.hov) { SK.hov = i; skDraw(); skRo(); }
        }''',
'''          var span = SK.v1 - SK.v0, i = x > r.width - padR ? -1 : SK.v0 + Math.max(0, Math.min(span - 1, Math.floor(x / ((r.width - padR) / span))));
          if (i !== SK.hov) { SK.hov = i; skDraw(); skRo(); }
        }
        /* 视窗：v0..v1（不含 v1），最少 15 根 */
        function skView(a, b, quiet) {
          var n = SK.K ? SK.K.length : 0; if (!n) return;
          var sp = Math.max(Math.min(15, n), Math.min(n, Math.round(b - a)));
          a = Math.round(a); if (a < 0) a = 0; if (a + sp > n) a = n - sp;
          SK.v0 = a; SK.v1 = a + sp; SK.span = sp;
          [].forEach.call(document.querySelectorAll("#z-sk-rg [data-rg]"), function (x) { var r = +x.getAttribute("data-rg"); x.setAttribute("aria-pressed", String(SK.v1 === n && (sp === Math.min(r, n)))); });
          if (!quiet) skDraw();
        }
        function skPlotW() { var r = $("z-sk-cv").getBoundingClientRect(); return { r: r, w: r.width - (r.width < 480 ? 50 : 60) }; }
        function skZoom(f, cx) {
          if (!SK.K) return; var P = skPlotW(), sp = SK.v1 - SK.v0, fr = Math.max(0, Math.min(1, (cx - P.r.left) / P.w));
          var anchor = SK.v0 + fr * sp, ns = Math.max(15, Math.min(SK.K.length, Math.round(sp * f)));
          skView(anchor - fr * ns, anchor - fr * ns + ns);
        }
        var SKG = { pts: {}, mode: null };
        function skPD(e) {
          if (!SK.K) return;
          SKG.pts[e.pointerId] = { x: e.clientX, y: e.clientY };
          var ids = Object.keys(SKG.pts);
          try { $("z-sk-cv").setPointerCapture(e.pointerId); } catch (x) {}
          if (ids.length === 2) { var a = SKG.pts[ids[0]], b = SKG.pts[ids[1]]; SKG.mode = "pinch"; SKG.d0 = Math.abs(a.x - b.x) || 1; SKG.sp0 = SK.v1 - SK.v0; SKG.c0 = (a.x + b.x) / 2; SKG.va = SK.v0; if (SK.hov >= 0) { SK.hov = -1; skRo(); } }
          else { SKG.mode = "tap"; SKG.x0 = e.clientX; SKG.y0 = e.clientY; SKG.va = SK.v0; if (e.pointerType !== "mouse") skHover(e); }
        }
        function skPM(e) {
          if (!SKG.pts[e.pointerId]) { if (e.pointerType === "mouse") skHover(e); return; }
          SKG.pts[e.pointerId] = { x: e.clientX, y: e.clientY };
          var ids = Object.keys(SKG.pts), P = skPlotW();
          if (SKG.mode === "pinch" && ids.length >= 2) {
            var a = SKG.pts[ids[0]], b = SKG.pts[ids[1]], d = Math.abs(a.x - b.x) || 1, fr = Math.max(0, Math.min(1, (SKG.c0 - P.r.left) / P.w));
            var anchor = SKG.va + fr * SKG.sp0, ns = Math.max(15, Math.min(SK.K.length, Math.round(SKG.sp0 * SKG.d0 / d)));
            skView(anchor - fr * ns, anchor - fr * ns + ns); return;
          }
          var dx = e.clientX - SKG.x0;
          if (SKG.mode === "tap" && Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(e.clientY - SKG.y0)) { SKG.mode = "pan"; if (SK.hov >= 0) { SK.hov = -1; skRo(); } }
          if (SKG.mode === "pan") { var sp = SK.v1 - SK.v0, sh = Math.round(-dx / (P.w / sp)); skView(SKG.va + sh, SKG.va + sh + sp); }
          else if (SKG.mode === "tap") skHover(e);
        }
        function skPU(e) {
          delete SKG.pts[e.pointerId];
          var ids = Object.keys(SKG.pts);
          if (ids.length === 1 && SKG.mode === "pinch") { var p = SKG.pts[ids[0]]; SKG.mode = "pan"; SKG.x0 = p.x; SKG.y0 = p.y; SKG.va = SK.v0; }
          else if (!ids.length) SKG.mode = null;
        }''')

# 事件绑定
rep('''          cv.addEventListener("pointermove", skHover); cv.addEventListener("pointerdown", skHover);''',
'''          cv.addEventListener("pointerdown", skPD); cv.addEventListener("pointermove", skPM);
          cv.addEventListener("pointerup", skPU); cv.addEventListener("pointercancel", skPU);
          cv.addEventListener("wheel", function (e) { if (!SK.K) return; e.preventDefault(); var dy = e.deltaMode === 1 ? e.deltaY * 30 : e.deltaY; if (Math.abs(e.deltaX) > Math.abs(dy)) { var sp = SK.v1 - SK.v0, sh = Math.round(e.deltaX / (skPlotW().w / sp)); skView(SK.v0 + sh, SK.v0 + sh + sp); } else skZoom(Math.exp(dy * 0.0015), e.clientX); }, { passive: false });
          cv.addEventListener("dblclick", function () { if (SK.K) skView(SK.K.length - 125, SK.K.length); });
          $("z-sk-rg").addEventListener("click", function (e) { var b = e.target.closest("[data-rg]"); if (!b || !SK.K) return; var r = +b.getAttribute("data-rg"); skView(SK.K.length - r, SK.K.length); });''')
open(SRC,'w').write(s); print('ok',len(s.encode()))
