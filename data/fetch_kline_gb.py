# 日K备胎：用 GitHub guidebee/china-stock-data 的每日全A CSV（新浪源、未复权）补 kline.json
# 腾讯日K拉取失败或缺行的股票才补；失败超过 10% 时整表改用 GitHub 数据。行格式同 fetch_kline：[日期,开,收,高,低,量手,换手%,成交额万元]
import json,urllib.request,datetime,sys
from concurrent.futures import ThreadPoolExecutor
N=66
K=json.load(open('kline.json'))
bad=[s for s,v in K.items() if not v or len(v)<N-5]
print('kline 缺失/不足',len(bad),'/',len(K))
if not bad: print('GB skip'); sys.exit(0)
base=datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)+datetime.timedelta(hours=8)
days=[(base-datetime.timedelta(days=i)).strftime('%Y-%m-%d') for i in range(0,110)]
days=[d for d in days if datetime.date.fromisoformat(d).weekday()<5]
def get(d):
    u=f'https://raw.githubusercontent.com/guidebee/china-stock-data/main/data/price/{d[:4]}/{d[5:7]}/stock_price_{d.replace("-","_")}.csv'
    for a in range(3):
        try: return d,urllib.request.urlopen(u,timeout=30).read().decode()
        except urllib.error.HTTPError as e:
            if e.code==404: return d,None
        except Exception: pass
    return d,None
F={}
with ThreadPoolExecutor(8) as ex:
    for d,t in ex.map(get,days[:90]):
        if t: F[d]=t
ds=sorted(F)[-N:]
print('GB 文件',len(ds),ds[0] if ds else None,'→',ds[-1] if ds else None)
if len(ds)<20: print('GB 文件太少，放弃'); sys.exit(0)
G={}
for d in ds:
    for l in F[d].splitlines():
        f=l.split(',')
        if len(f)<7: continue
        s,_,o,c,h,lo,v=f[:7]; a=f[7] if len(f)>7 else ''
        G.setdefault(s,[]).append([d,o,c,h,lo,f'{float(v)/100:.2f}' if v else '','',f'{float(a)/1e4:.2f}' if a else ''])
today=base.strftime('%Y-%m-%d')
whole=len(bad)>len(K)*0.1 and ds[-1]==today
if ds[-1]!=today: print('GB 最新',ds[-1],'不是今天，只补缺')
tgt=list(K) if whole else bad
n=0
for s in tgt:
    if G.get(s): K[s]=G[s]; n+=1
json.dump(K,open('kline.json','w'))
print('GB 补入',n,'只','（整表替换）' if whole else '（仅补缺）')
