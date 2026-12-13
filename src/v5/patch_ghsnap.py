# 打开页面时读 GitHub（yugecn/hero 的 latest.json，Actions 收盘自动生成），比内嵌快照新就替换
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
a='        window.__heroReady = refresh();\n'
assert s.count(a)==1
b='''        function loadGH() {
          var U = ["https://raw.githubusercontent.com/yugecn/hero/main/latest.json", "https://cdn.jsdelivr.net/gh/yugecn/hero@main/latest.json"], t0 = Date.now();
          function one(i) {
            if (i >= U.length) return Promise.reject(new Error("全部失败"));
            var ac = window.AbortController ? new AbortController() : null, tm = setTimeout(function () { if (ac) ac.abort(); }, 5000);
            return fetch(U[i] + "?t=" + Math.floor(Date.now() / 300000), ac ? { signal: ac.signal, cache: "no-cache" } : {}).then(function (r) { clearTimeout(tm); if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
              .catch(function () { clearTimeout(tm); return one(i + 1); });
          }
          return one(0).then(function (j) {
            if (j && j.date && j.zt && j.date > SNAP.date) { Object.assign(SNAP, j); render(HERO.modelFromSnap("snapshot")); HS("快照-GitHub", true, "已更新到 " + j.date + " · " + (Date.now() - t0) + "ms"); }
            else HS("快照-GitHub", true, "内嵌已是最新 " + SNAP.date);
          }).catch(function (e) { HS("快照-GitHub", false, (e && e.message) || "失败"); });
        }
        window.__heroReady = loadGH().then(refresh);
'''
s=s.replace(a,b); open(SRC,'w').write(s); print('ok')
