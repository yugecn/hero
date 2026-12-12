# 收盘后自动更新：判断今天是否交易日 → 拉数据 → 生成快照 → 把 SNAP 换进已发布页面副本 ../src/publish/index.html
# 用法: python3 update_snap.py   （非交易日打印 SKIP 并退出码 3）
import json,re,subprocess,sys,os,urllib.request,datetime
os.chdir(os.path.dirname(os.path.abspath(__file__)))
today=(datetime.datetime.utcnow()+datetime.timedelta(hours=8)).strftime('%Y-%m-%d')
t=urllib.request.urlopen('https://qt.gtimg.cn/q=sh000001',timeout=20).read().decode('gbk','ignore')
d=t.split('~')[30][:8]; qd=f'{d[:4]}-{d[4:6]}-{d[6:]}'
if qd!=today: print('SKIP 非交易日',today,'腾讯最新',qd); sys.exit(3)
for c in (['fetch_spot.py'],['fetch_kline.py'],['fetch_kline_gb.py'],['fetch_index.py',today],['build_snapshot.py',today],['fetch_ths.py',today],['build_embed.py']):
    r=subprocess.run(['python3']+c,capture_output=True,text=True,timeout=1100); print(r.stdout[-1500:])
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
E=open('embed.json').read().strip()
assert json.loads(E)['date']==today
SRC='/workspace/built/sites/79392266-0704-4e55-8c50-6601b7524a41/index.html'
s=open(SRC).read()
m=re.search(r'const SNAP = (\{.*?\});?\s*</script>',s,re.S); assert m
s=s[:m.start(1)]+E+s[m.end(1):]
os.makedirs('../src/publish',exist_ok=True); open('../src/publish/index.html','w').write(s)
print('READY',today,'../src/publish/index.html',len(s.encode()))
