const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const spot=JSON.parse(fs.readFileSync('../data/spot.json','utf8'));const rows=Array.isArray(spot)?spot:spot.rows;
const M={};rows.forEach(r=>M[r.symbol]=r);
function tline(s,date){const r=M[s];const f=new Array(50).fill('0');
 if(r){f[1]=r.name;f[3]=r.trade;f[4]=r.settlement;f[5]=r.open;f[33]=r.high;f[34]=r.low;f[36]=String(r.volume/100);f[37]=String(r.amount/1e4);f[32]=String(r.changepercent);f[38]=String(r.turnoverratio);f[44]=String(r.nmc/1e4);f[45]=String(r.mktcap/1e4);}
 else {f[1]='IDX';f[3]='3600';f[32]='0.1';f[37]='1000';}
 f[30]=date+'150000';return f.join('~');}
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
let txReq=0,sinaReq=0;
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('nope'));
  const orig=w.Node.prototype.appendChild;
  w.Node.prototype.appendChild=function(el){
   if(el&&el.tagName==='SCRIPT'&&el.src){const u=el.src;
    if(u.includes('qt.gtimg.cn/q=')){txReq++;const q=decodeURIComponent(u.split('q=')[1].split('&')[0]).split(',');
      setTimeout(()=>{q.forEach(s=>{w['v_'+s]=tline(s,'20261212')});el.onload&&el.onload();},50);return el;}
    if(u.includes('sina')){sinaReq++;setTimeout(()=>el.onerror&&el.onerror(),10);return el;}
    setTimeout(()=>el.onerror&&el.onerror(),10);return el;}
   return orig.call(this,el);};}});
const w=dom.window;
setTimeout(async()=>{try{await w.__heroReady}catch(e){}
 const t=id=>{const e=w.document.getElementById(id);return e?e.textContent.replace(/\s+/g,' ').trim().slice(0,120):null};
 console.log('txReq',txReq,'sinaReq',sinaReq);
 console.log('hs',JSON.stringify({a:w.__hs['总台-全A'],b:w.__hs['总台-全A(腾讯批量)']}));
 const m=w.__heroModel||{};console.log('mode',m.mode,Object.keys(m).join(','));for(const k of Object.keys(m)){const v=m[k];if(v&&typeof v==='object'&&!Array.isArray(v))console.log(k,JSON.stringify(v).slice(0,200));else if(Array.isArray(v))console.log(k,'len',v.length)}
 console.log('errs',errs.filter(e=>!/scrollTo/.test(e)).slice(0,5));process.exit(0);},6000);
