# 同花顺 Financial-API：涨停原因/封单额 + 炸板池（口径：曾封板后开板）。key 由保险库按 host 注入，仅服务端用。
# 用法: python3 fetch_ths.py YYYY-MM-DD → ths.json ；失败不致命（退出码 0，写 WARN）
import json,sys,urllib.request,datetime
D=sys.argv[1]; B='https://fuyao.aicubes.cn/api/a-share/special-data/'
ms=int(datetime.datetime.strptime(D,'%Y-%m-%d').replace(tzinfo=datetime.timezone(datetime.timedelta(hours=8))).timestamp()*1000)
def pool(p,sf):
    out=[];pg=1
    while True:
        j=json.loads(urllib.request.urlopen(f'{B}{p}?date_ms={ms}&size=200&page={pg}&sort_field={sf}',timeout=30).read())
        if j.get('code')!=0: raise RuntimeError(f"{p}: {j.get('message')}")
        d=j['data'];out+=d.get('item') or []
        if pg>=(d.get('pagination') or {}).get('pages',1): return out
        pg+=1
try:
    zt=pool('limit-up-pool','continue_day_cnt'); zb=pool('limit-break-pool','last_price')
    R={x['ticker']:[x.get('limit_up_reason') or '',round((x.get('seal_money') or 0)/1e8,2),x.get('limit_up_time') or ''] for x in zt}
    json.dump({'date':D,'r':R,'zb':[x['ticker'] for x in zb],'nzt':len(zt)},open('ths.json','w'),ensure_ascii=False)
    print('THS ok',D,'涨停',len(zt),'炸板',len(zb))
except Exception as e:
    print('WARN THS 失败（不影响快照）:',e)
