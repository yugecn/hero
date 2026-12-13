# snapshot.json + index.json -> embed.json（页面内嵌的收盘快照，供离线回退与实时计算基准）
import json
try:
    from pypinyin import lazy_pinyin, Style
    def _py(n): return ''.join(x[0] for x in lazy_pinyin(n.replace('*',''),style=Style.FIRST_LETTER,errors=lambda t:[c for c in t]) if x).lower()
except Exception:
    def _py(n): return ''
S=json.load(open('snapshot.json'));I=json.load(open('index.json'))
try:
    _NM={x['symbol']:x['name'] for x in json.load(open('spot.json'))}
except Exception:
    _NM={}
def _nm(r): return (r.get('n') or _NM.get(r['s'],'')).replace('|','')
rows=[r for r in S['rows'] if not r.get('new')]
names=sorted(set(S['ind'].values()))
def bins(rs):
    B=['跌停','≤-7%','-7~-5%','-5~-3%','-3~0%','平盘','0~3%','3~5%','5~7%','≥7%','涨停'];c=[0]*11
    for r in rs:
        x=r['chg']
        if r['dt']:i=0
        elif r['zt']:i=10
        elif x<=-7:i=1
        elif x<=-5:i=2
        elif x<=-3:i=3
        elif x<0:i=4
        elif x==0:i=5
        elif x<3:i=6
        elif x<5:i=7
        elif x<7:i=8
        else:i=9
        c[i]+=1
    return dict(zip(B,c))
def pick(r): return {k:r[k] for k in ('s','n','c','chg','amt','tr','nmc','ht','ind','up','dn')}
T=S['date']
zt=[pick(r) for r in rows if r['zt']];dt=[pick(r) for r in rows if r['dt']];zb=[pick(r) for r in rows if r['zb']]
up=sum(1 for r in rows if r['chg']>0);dn=sum(1 for r in rows if r['chg']<0);fl=len(rows)-up-dn
yz=S['ladderHist'][S['prev']];ych=[r['chg'] for r in rows if r['s'] in yz]
E={'date':T,'prev':S['prev'],'index':I,'amt':S['amt'],'amtPrev':S['amtPrev'],'updn':[up,dn,fl],'bins':bins(rows),
 'zt':sorted(zt,key=lambda r:(-r['ht'],-r['amt'])),'dt':dt,'zb':zb,'yztAvg':round(sum(ych)/len(ych),2),'yztN':len(ych),
 'prom':S['prom'],'ladderHist':S['ladderHist'],'days':S['days'],
 'baseHeight':S['baseHeight'],'trend':S.get('trend'),  # 截至快照日收盘的连续涨停天数（>0）
 'codes':{k:''.join(sorted(r['s'][2:] for r in S['rows'] if r['s'][:2]==k)) for k in ('sh','sz','bj')},  # 全A代码表（6位连写），供腾讯批量行情
 'names':{k:'|'.join(_nm(r) for r in sorted((r for r in S['rows'] if r['s'][:2]==k),key=lambda r:r['s'])) for k in ('sh','sz','bj')},  # 与 codes 同序的名称，供个股搜索
 'py':{k:'|'.join(_py(_nm(r)) for r in sorted((r for r in S['rows'] if r['s'][:2]==k),key=lambda r:r['s'])) for k in ('sh','sz','bj')},  # 拼音首字母
 'indNames':names,'ind':{s:names.index(n) for s,n in S['ind'].items()}}
try:
    TH=json.load(open('ths.json'))
    if TH.get('date')==T and TH.get('zb') is not None:
        for r in E['zt']:
            v=TH['r'].get(r['s'][2:])
            if v: r['r']=v[0]; r['fd']=v[1]
        zs=set(TH['zb']); E['zb']=[r for r in E['zb'] if r['s'][2:] in zs]; E['zbSrc']=TH.get('src','同花顺')
except FileNotFoundError: pass
json.dump(E,open('embed.json','w'),ensure_ascii=False,separators=(',',':'))
import os;print(os.path.getsize('embed.json'),E['bins'],E['updn'],E['yztAvg'],len(zt),len(dt),len(zb))
