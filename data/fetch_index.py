# 指数日K(腾讯) -> index.json : 最近收盘日的收盘/涨跌%/成交额
import json,urllib.request,sys
IDX=[('sh000001','上证指数'),('sz399001','深证成指'),('sz399006','创业板指'),('sh000688','科创50'),('sh000300','沪深300'),('sh000852','中证1000'),('bj899050','北证50')]
T=sys.argv[1]
out=[]
for s,n in IDX:
    u=f'https://proxy.finance.qq.com/ifzqgtimg/appstock/app/newfqkline/get?param={s},day,,,10,qfq'
    d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read())['data'][s]
    r=d.get('qfqday') or d.get('day');m={x[0]:x for x in r};ds=sorted(m);i=ds.index(T)
    c=float(m[T][2]);pc=float(m[ds[i-1]][2])
    out.append({'s':s,'n':n,'c':c,'pc':pc,'chg':round((c/pc-1)*100,2)})
json.dump(out,open('index.json','w'),ensure_ascii=False);print(out)
