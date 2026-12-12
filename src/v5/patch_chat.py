# 智能问答接真实数据：规则引擎读 window.__heroModel（实时或收盘快照）+ 全A名称表
import re
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
def rep(a,b):
    global s; assert s.count(a)==1,(a[:60],s.count(a)); s=s.replace(a,b)
rep('<div class="x-ch"><h3>对话</h3><span class="x-demo">示例数据 · 待接入</span></div>',
    '<div class="x-ch"><h3>对话</h3><span class="x-tag x-flat" id="z-chat-src">基于当日数据</span></div>')
# 种子示例对话 → 问候
i=s.index('        [["今天市场情绪怎么样？", 1], ["示例回答'); j=s.index('\n',i)
s=s[:i]+'        say("我是英雄台小助手，答案都从页面当日数据现算：问情绪、最高板、涨停跌停、成交额、指数、强势板块、晋级率，或直接问某只股票（如「茅台怎么样」）。仅供参考，不构成投资建议。", 0);'+s[j:]
rep('''$("z-qq").innerHTML = ["今天情绪怎么样？", "最高板是谁？", "明天关注什么？", "如何设置异动提醒？"]''',
    '''$("z-qq").innerHTML = ["今天情绪怎么样？", "最高板是谁？", "哪些板块最强？", "成交额多少？", "明天关注什么？", "茅台怎么样？"]''')
OLD='function ask(q) { q = q.trim(); if (!q) return; say(q, 1); setTimeout(function () { say(ANS[q] || "接入中，敬请期待", 0); }, 400); }'
NEW=r'''/* 问答引擎：只读页面已有数据，现算现答 */
        function qaF(x, d) { return isFinite(x) ? (+x).toFixed(d == null ? 2 : d) : "—"; }
        function qaS(x) { return isFinite(x) ? (x > 0 ? "+" : "") + (+x).toFixed(2) + "%" : "—"; }
        function qaWhen(m) { return m.time ? m.date + " " + m.time + " 实时" : (m.date || SNAP.date) + " 收盘"; }
        function qaTopInd(L, k) {
          var c = {}; L.forEach(function (x) { var i = indN(x); if (i && i !== "—") c[i] = (c[i] || 0) + 1; });
          return Object.keys(c).sort(function (a, b) { return c[b] - c[a]; }).slice(0, k || 5).map(function (i) { return i + " " + c[i] + " 家"; });
        }
        function qaStock(q) {
          var P = skPool(), c6 = (q.match(/\b(\d{6})\b/) || [])[1], best = null;
          for (var i = 0; i < P.length; i++) {
            var x = P[i], c = x.s.slice(-6), n = (x.n || "").replace(/\s+/g, "").replace(/^\*?ST/i, "");
            if (c6 && c === c6) { best = x; break; }
            if (n.length >= 2 && q.indexOf(n) >= 0 && (!best || n.length > best.n.length)) best = x;
          }
          if (!best && !c6) { var t = q.replace(/怎么样|如何|走势|分析|行情|今天|今日|能买吗|还能拿吗|个股|股票|[？?！!。，,\s]/g, ""); if (t.length >= 2) { var M = skMatch(t); if (M.length && M[0].r <= 1) best = skFind(M[0].c); } }
          return best;
        }
        function qaStockAns(x, m) {
          var c = x.s.slice(-6), L = m.lists || lists(), tag = "", h = 0;
          [["zt", "涨停"], ["zb", "炸板"], ["dt", "跌停"]].forEach(function (k) { (L[k[0]] || []).forEach(function (y) { if (y.s === x.s) { tag = k[1]; h = y.ht || 0; } }); });
          var t = x.n + "（" + c + "）";
          if (isFinite(x.chg)) t += (m.time ? "现报 " : "收盘 ") + (x.c ? qaF(x.c) + " 元，" : "") + qaS(x.chg);
          else t += "暂无当日报价";
          if (x.amt) t += "，成交 " + qaF(x.amt / 1e4, 2) + " 亿";
          var ind = indN(x); if (ind && ind !== "—") t += "，所属 " + ind;
          if (tag) t += "。今天" + tag + (tag === "涨停" && h > 1 ? "，" + h + " 连板" : "");
          return t + "。K 线、量价和支撑压力位在「个股分析」里。";
        }
        function qa(q) {
          var m = curM(); if (!m) return "数据还在加载，稍等几秒再问我。";
          var s = m.sentiment || {}, L = m.lists || lists(), b = m.breadth || {}, a = m.amount || {}, zt = L.zt || [], dt = L.dt || [], zb = L.zb || [];
          var zbr = zt.length + zb.length ? 100 * zb.length / (zt.length + zb.length) : 0, W = "（" + qaWhen(m) + "）", qs = q.replace(/\s+/g, "");
          var names = function (A, k) { return A.slice(0, k || 5).map(function (x) { return x.n; }).join("、"); };
          if (/明天|明日|关注什么|下一步|怎么操作|仓位/.test(qs)) {
            var tone = s.score < 20 ? "冰点区，通常等修复信号再出手" : s.score < 40 ? "偏冷，防守为主，少追高" : s.score < 60 ? "分歧期，盯主线、轻仓试错" : s.score < 80 ? "偏暖，主线清晰时可跟随，别追后排" : "过热，留意高位分歧和炸板";
            return "情绪分 " + s.score + "（" + s.level + "），" + tone + "。可关注：最高 " + m.maxH + " 板 " + names(m.maxStocks || [], 3) + " 的晋级与否（决定空间）；涨停集中的方向 " + qaTopInd(zt, 3).join("、") + "；炸板率 " + qaF(zbr, 1) + "%" + (zbr > 35 ? "偏高，接力要谨慎" : "") + "。" + W + " 仅供参考，不构成投资建议。";
          }
          if (/情绪|氛围|冷|热|赚钱效应|市场怎么样|大盘怎么样|行情怎么样/.test(qs)) {
            var P = (s.parts || []).slice().sort(function (x, y) { return (y.score || 0) - (x.score || 0); });
            return "情绪分 " + s.score + "（" + s.level + "）" + W + "：上涨 " + b.up + " 家、下跌 " + b.down + " 家，涨停 " + zt.length + "、跌停 " + dt.length + "、炸板 " + zb.length + "（炸板率 " + qaF(zbr, 1) + "%），最高 " + m.maxH + " 板" + (m.yzt && isFinite(m.yzt.avg) ? "，昨日涨停今日平均 " + qaS(m.yzt.avg) : "") + "。" + (P.length ? "得分最高的一项是「" + P[0].name + "」，最低的是「" + P[P.length - 1].name + "」。" : "");
          }
          if (/最高板|连板|空间板|龙头|梯队|几板/.test(qs)) {
            var lad = (m.ladder || []).filter(function (r) { return r.height >= 2; }).map(function (r) { return r.height + " 板 " + r.stocks.length + " 只"; });
            return "最高 " + m.maxH + " 板：" + (m.maxStocks || []).map(function (x) { var i = indN(x); return x.n + (i && i !== "—" ? "（" + i + "）" : ""); }).join("、") + W + "。" + (lad.length ? "梯队：" + lad.join("，") + "。" : "今天没有 2 板以上。") + (m.prom ? "整体晋级率 " + m.prom.overall + "%。" : "");
          }
          if (/晋级/.test(qs)) {
            var R = (m.prom && m.prom.rows) || [];
            return R.length ? "晋级率" + W + "：" + R.map(function (r) { return r.from + "进" + r.to + " " + r.up + "/" + r.base + "（" + r.rate + "%）"; }).join("，") + "；整体 " + m.prom.overall + "%。" : "暂无晋级数据。";
          }
          if (/板块|题材|主线|行业|方向|热点/.test(qs)) {
            var top = qaTopInd(zt, 5);
            return top.length ? "按涨停家数，最强的方向" + W + "：" + top.join("，") + "。概念涨跌排行看「概念板块」，资金看「资金流向」。" : "今天涨停太少，看不出明显主线。";
          }
          if (/跌停/.test(qs)) return "跌停 " + dt.length + " 家" + W + (dt.length ? "，包括 " + names(dt) + (dt.length > 5 ? " 等" : "") : "") + "。";
          if (/炸板/.test(qs)) return "炸板 " + zb.length + " 家，炸板率 " + qaF(zbr, 1) + "%" + W + (zb.length ? "，包括 " + names(zb) + (zb.length > 5 ? " 等" : "") : "") + "。";
          if (/涨停/.test(qs)) return "涨停 " + zt.length + " 家" + W + (zt.length ? "，按连板高度前几名：" + zt.slice().sort(function (x, y) { return (y.ht || 0) - (x.ht || 0); }).slice(0, 5).map(function (x) { return x.n + (x.ht > 1 ? x.ht + "板" : ""); }).join("、") : "") + "。";
          if (/成交|量能|成交额|放量|缩量/.test(qs)) return "全A成交 " + qaF(a.total, 0) + " 亿" + W + "，比上一交易日" + (a.diff >= 0 ? "放量 " : "缩量 ") + qaF(Math.abs(a.diff), 0) + " 亿（" + qaS(a.pct) + "）；沪 " + qaF(a.sh, 0) + "、深 " + qaF(a.sz, 0) + "、北 " + qaF(a.bj, 0) + " 亿。";
          if (/上涨|下跌|涨跌家数|涨了多少家|普涨|普跌/.test(qs)) return "上涨 " + b.up + " 家，下跌 " + b.down + " 家，平盘 " + b.flat + " 家" + W + "。";
          if (/指数|上证|深证|深成|创业板|科创|沪深300|中证|北证|大盘/.test(qs)) return "指数" + W + "：" + (m.index || []).map(function (x) { return x.n + " " + qaF(x.price) + " " + qaS(x.chg); }).join("；") + "。";
          if (/提醒|异动规则|预警/.test(qs)) return "两种方式：个股详情里点「点位提醒」设价格提醒；或去「异动规则」新建条件（涨速、封板、炸板等）。页面开着时盘中按条件扫描。";
          var st = qaStock(q); if (st) return qaStockAns(st, m);
          return "这个我还答不上。可以问：今天情绪、最高板、涨停/跌停/炸板、成交额、指数、哪些板块最强、晋级率、明天关注什么，或某只股票（名称或 6 位代码）。";
        }
        function ask(q) {
          q = q.trim(); if (!q) return; say(q, 1);
          setTimeout(function () {
            var t; try { t = ANS[q] || qa(q); } catch (e) { t = "这题算崩了，换个问法试试。"; }
            say(t, 0);
            var st = null; try { if (!ANS[q] && !/情绪|最高板|连板|板块|涨停|跌停|炸板|成交|指数|晋级|明天/.test(q)) st = qaStock(q); } catch (e) {}
            if (st) { var a = document.createElement("a"); a.className = "link x-msg"; a.href = "#stock?code=" + st.s.slice(-6); a.textContent = "打开 " + st.n + " 个股分析 ›"; $("z-chat").appendChild(a); $("z-chat").scrollTop = 1e6; }
            var m = curM(); $("z-chat-src").textContent = m ? (m.time ? "实时 " + m.time : "收盘 " + (m.date || SNAP.date)) : "基于当日数据";
          }, 300);
        }'''
rep(OLD,NEW)
open(SRC,'w').write(s); print('ok')
