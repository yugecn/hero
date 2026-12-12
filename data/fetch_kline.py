# 拉全A 66日前复权日K(腾讯) -> kline.json  行=[日期,开,收,高,低,量手,换手%,成交额万元]
import json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
S=[x['symbol'] for x in json.load(open('spot.json'))]
def get(s):
    u=f'https://proxy.finance.qq.com/ifzqgtimg/appstock/app/newfqkline/get?param={s},day,,,66,qfq'
    for a in range(4):
        try:
            d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read())['data'][s]
            r=d.get('qfqday') or d.get('day') or []
            return s,[[x[0],x[1],x[2],x[3],x[4],x[5],x[7] if len(x)>7 else '',x[8] if len(x)>8 else ''] for x in r]
        except Exception: time.sleep(1.5*(a+1))
    return s,None
K={}
with ThreadPoolExecutor(16) as ex:
    for s,r in ex.map(get,S): K[s]=r
json.dump(K,open('kline.json','w'))
print('ok',sum(1 for v in K.values() if v),len(K),'fail',[s for s,v in K.items() if v is None][:20])
