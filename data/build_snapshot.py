# 由 kline.json + spot.json + sw.json 生成 snapshot.json（最近收盘日快照 + 连板历史）
import json,sys
from decimal import Decimal,ROUND_HALF_UP
from collections import Counter
K=json.load(open('kline.json'));SP={x['symbol']:x for x in json.load(open('spot.json'))};SW=json.load(open('sw.json'))
IND={}
for k,v in SW.items():
    if v['lv']=='sw1':
        for s,_ in v['cons']: IND[s]=v['name']
cnt=Counter(r[0] for v in K.values() if v for r in v)
days=sorted(d for d,c in cnt.items() if c>3000)
TARGET=sys.argv[1] if len(sys.argv)>1 else days[-1]
days=[d for d in days if d<=TARGET]
def name(s): return SP[s]['name'] if s in SP else ''
def pct(s,nm):
    c=s[2:]
    if s.startswith('bj') or c[:1] in '48' or c[:2]=='92': return 0.30
    if c[:3] in ('300','301','688','689'): return 0.20
    # 2025-07 起沪深主板风险警示(ST/*ST)涨跌幅由5%改为10%，与主板一致
    return 0.10
def r2(x): return float(Decimal(str(x)).quantize(Decimal('0.01'),ROUND_HALF_UP))
def lims(prev,p): return r2(prev*(1+p)), r2(prev*(1-p))
# per stock dict date->row
ROWS={}
for s,v in K.items():
    if not v: continue
    ROWS[s]={r[0]:r for r in v}
FIRST={s:min(m) for s,m in ROWS.items()}
def stat(s,d):
    """返回该股在 d 日的状态：None(无交易/新股) 或 dict"""
    m=ROWS.get(s);
    if not m or d not in m: return None
    i=days.index(d)
    if i==0: return None
    # 前一个该股有交易的日子
    prevd=None
    for j in range(i-1,-1,-1):
        if days[j] in m: prevd=days[j];break
    if not prevd: return None
    # 新股：上市不足5个交易日（其K线条数<=5 且最早日期在窗口内）
    k=sorted(m);n_before=k.index(d)
    if n_before<5 and FIRST[s]>days[0]: return {'new':1}
    r=m[d];o,c,h,l=map(float,r[1:5]);pc=float(m[prevd][2]);vol=float(r[5])
    if vol<=0: return {'halt':1}
    p=pct(s,name(s));up,dn=lims(pc,p)
    return {'c':c,'h':h,'l':l,'pc':pc,'up':up,'dn':dn,'zt':abs(c-up)<0.005,'dt':abs(c-dn)<0.005,'touch':h>=up-0.005,
            'chg':(c/pc-1)*100,'amt':float(r[7] or 0),'tr':float(r[6] or 0)}
# 连板高度：从最早日往后滚动
H={s:0 for s in ROWS};HIST={}
win=days[-12:]
for d in days[1:]:
    zt=[]
    for s in ROWS:
        st=stat(s,d)
        if st is None or st.get('new') : H[s]=0 if st else H[s];continue
        if st.get('halt'): continue  # 停牌：高度保持
        H[s]=H[s]+1 if st['zt'] else 0
        if st['zt']: zt.append(s)
    if d in win: HIST[d]={s:H[s] for s in zt}
T=TARGET;Y=days[-2]
rows=[];bins=Counter();up=dn=fl=0;amt={'sh':0,'sz':0,'bj':0};amtY={'sh':0,'sz':0,'bj':0}
for s in ROWS:
    st=stat(s,T);sy=stat(s,Y)
    if sy and not sy.get('new') and not sy.get('halt'): amtY[s[:2]]+=sy['amt']
    if not st or st.get('halt'): continue
    if st.get('new'):
        rows.append({'s':s,'new':1});continue
    amt[s[:2]]+=st['amt']
    ch=st['chg']
    if ch>0.0001: up+=1
    elif ch<-0.0001: dn+=1
    else: fl+=1
    nm=name(s);sp=SP.get(s,{})
    nmc=float(sp.get('nmc') or 0)*st['c']/float(sp.get('trade') or st['c'] or 1) if sp.get('trade') and float(sp.get('trade'))>0 else float(sp.get('nmc') or 0)
    rows.append({'s':s,'n':nm,'c':st['c'],'pc':st['pc'],'h':st['h'],'up':st['up'],'dn':st['dn'],'chg':round(ch,2),'amt':round(st['amt']),'tr':round(st['tr'],2),'nmc':round(nmc),
                 'zt':st['zt'],'dt':st['dt'],'zb':st['touch'] and not st['zt'],'ht':H[s] if st['zt'] else 0,'ind':IND.get(s,'')})
zt=[r for r in rows if r.get('zt')];dt=[r for r in rows if r.get('dt')];zb=[r for r in rows if r.get('zb')]
yz=HIST.get(Y,{})
ych=[r['chg'] for r in rows if r['s'] in yz and 'chg' in r]
# 晋级率：昨日高度k -> 今日k+1
prom={}
for k in sorted(set(yz.values())):
    base=[s for s,h in yz.items() if h==k];nx=[s for s in base if HIST[T].get(s)==k+1]
    prom[k]={'base':len(base),'up':len(nx)}
print('DATE',T,'prev',Y,'rows',len(rows),'new',sum(1 for r in rows if r.get('new')))
print('UP/DN/FL',up,dn,fl,'ZT',len(zt),'DT',len(dt),'ZB',len(zb),'zbrate %.1f%%'%(100*len(zb)/max(1,len(zt)+len(zb))))
print('AMT 亿',{k:round(v/1e4) for k,v in amt.items()},round(sum(amt.values())/1e4),'prev',round(sum(amtY.values())/1e4))
mx=max(HIST[T].values());print('MAXH',mx,[ (name(s),s,h) for s,h in sorted(HIST[T].items(),key=lambda x:-x[1]) if h>=3])
print('YZT avg chg %.2f n=%d'%(sum(ych)/max(1,len(ych)),len(ych)))
print('PROM',prom)
print('ZT ST:',[r['n'] for r in zt if 'ST' in r['n']],'BJ:',[r['n'] for r in zt if r['s'].startswith('bj')])
print('ZB',[r['n'] for r in zb])
# 所有股票的“截至T日连板高度”（用于浏览器实时算下一日）
base={s:H[s] for s in ROWS if H[s]>0}
# 趋势强度：收盘站上 MA5/20/60 占比 + 收盘创60日新高/新低家数（需 ≥60 根K线）
def _trend():
    a={5:[0,0],20:[0,0],60:[0,0]};hi=lo=0
    for s,m in ROWS.items():
        ks=[d for d in sorted(m) if d<=T]
        if not ks or ks[-1]!=T or float(m[T][5])<=0: continue
        cs=[float(m[d][2]) for d in ks];c=cs[-1]
        for n in a:
            if len(cs)>=n:
                a[n][1]+=1
                if c>sum(cs[-n:])/n: a[n][0]+=1
        if len(cs)>=60:
            w=cs[-60:]
            if c>=max(w): hi+=1
            elif c<=min(w): lo+=1
    return {'ma5':round(100*a[5][0]/max(1,a[5][1]),1),'ma20':round(100*a[20][0]/max(1,a[20][1]),1),'ma60':round(100*a[60][0]/max(1,a[60][1]),1),'hi60':hi,'lo60':lo,'n60':a[60][1]}
TREND=_trend();print('TREND',TREND)
json.dump({'date':T,'prev':Y,'days':win,'rows':rows,'ladderHist':{d:{s:[h,name(s),IND.get(s,'')] for s,h in v.items()} for d,v in HIST.items()},
  'baseHeight':base,'amt':{k:round(v/1e4,1) for k,v in amt.items()},'amtPrev':{k:round(v/1e4,1) for k,v in amtY.items()},'prom':prom,'ind':IND,'trend':TREND},open('snapshot.json','w'),ensure_ascii=False,separators=(',',':'))
