# GitHub Actions 入口：交易日收盘后生成快照 → ../latest.json、../history/日期.json、../meta.json
# FORCE=1 时不判断今天，直接用腾讯最新交易日
import json,os,subprocess,sys,urllib.request,datetime,shutil
os.chdir(os.path.dirname(os.path.abspath(__file__)))
today=(datetime.datetime.utcnow()+datetime.timedelta(hours=8)).strftime('%Y-%m-%d')
t=urllib.request.urlopen(urllib.request.Request('https://qt.gtimg.cn/q=sh000001',headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('gbk','ignore')
d=t.split('~')[30][:8]; qd=f'{d[:4]}-{d[4:6]}-{d[6:]}'
force=os.environ.get('FORCE')=='1'
if qd!=today and not force: print('SKIP 非交易日',today,'最新',qd); sys.exit(0)
try:
    if json.load(open('../meta.json')).get('date')==qd and not force: print('SKIP 已更新',qd); sys.exit(0)
except FileNotFoundError: pass
for c in (['fetch_spot.py'],['fetch_kline.py'],['fetch_kline_gb.py'],['fetch_index.py',qd],['build_snapshot.py',qd],['fetch_ths.py',qd],['build_embed.py']):
    print('==',*c,flush=True)
    r=subprocess.run([sys.executable]+c,capture_output=True,text=True,timeout=1500); print(r.stdout[-2000:])
    if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
E=json.load(open('embed.json')); assert E['date']==qd,(E['date'],qd)
assert len(E['zt'])+len(E['dt'])>0 and sum(E['updn'])>4000, '数据异常'
shutil.copy('embed.json','../latest.json'); shutil.copy('embed.json',f'../history/{qd}.json')
json.dump({'date':qd,'built':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'),'zt':len(E['zt']),'dt':len(E['dt']),'zb':len(E['zb']),'zbSrc':E.get('zbSrc',''),'amt':E['amt']},open('../meta.json','w'),ensure_ascii=False)
print('READY',qd,len(E['zt']),len(E['dt']),len(E['zb']),E.get('zbSrc'))
