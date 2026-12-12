# 页面运行在 sandbox="allow-scripts"（无 allow-forms）里，原生表单提交被浏览器拦截，submit 事件不触发。
# 垫片：点提交按钮（含回车隐式提交触发的点击）时阻止原生提交，改为派发合成 submit 事件。
SRC='/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/src/publish/index.html'
s=open(SRC).read()
SHIM='''    <script>
      /* 表单提交垫片：沙箱 iframe 无 allow-forms，原生 submit 被拦截 */
      (function () {
        document.addEventListener("click", function (e) {
          var b = e.target && e.target.closest && e.target.closest('button[type="submit"],button:not([type]),input[type="submit"]');
          if (!b || b.disabled) return;
          var f = b.form || b.closest("form"); if (!f) return;
          e.preventDefault();
          if (f.checkValidity && !f.checkValidity()) { if (f.reportValidity) f.reportValidity(); return; }
          var ev; try { ev = new SubmitEvent("submit", { bubbles: true, cancelable: true, submitter: b }); } catch (er) { ev = new Event("submit", { bubbles: true, cancelable: true }); }
          f.dispatchEvent(ev);
        }, true);
      })();
    </script>
'''
i=s.rindex('</body>'); s=s[:i]+SHIM+s[i:]
open(SRC,'w').write(s); print('ok')
