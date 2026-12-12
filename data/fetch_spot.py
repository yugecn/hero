# 拉新浪全A快照 -> spot.json
import json,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
def get(p):
    u=f'https://vip.stock.finance.sina.com.cn/quotes_service/api/json_v2.php/Market_Center.getHQNodeData?page={p}&num=100&sort=symbol&asc=1&node=hs_a'
    for a in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0','Referer':'https://finance.sina.com.cn'}),timeout=30).read().decode('gbk','ignore') or '[]')
        except Exception as e: time.sleep(2*(a+1))
    return None
R=[]
with ThreadPoolExecutor(8) as ex:
    res=list(ex.map(get,range(1,62)))
for i,r in enumerate(res):
    if r is None: print('FAIL page',i+1)
    else: R+=r
json.dump(R,open('spot.json','w'),ensure_ascii=False)
print(len(R), sum(float(x['amount']) for x in R)/1e8)
