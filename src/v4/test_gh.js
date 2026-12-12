// jsdom 测试：fetch 返回本地缓存的 GitHub 文件，检查三张连板卡 + 资金流卡渲染
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const L={'情绪日度_近120交易日.csv':'/tmp/dnq_情绪日度_近120交易日.csv','连板统计.csv':'/tmp/dnq_连板统计.csv','涨停明细_近40交易日.csv':'/tmp/dnq_涨停明细_近40交易日.csv'};
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const urls=[];
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#flow',
 beforeParse(w){w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});
  w.fetch=(u)=>{u=String(u);urls.push(u);
   const resp=(st,body)=>Promise.resolve({ok:st===200,status:st,text:()=>Promise.resolve(body),json:()=>Promise.resolve(JSON.parse(body))});
   if(u.includes('dangnianqin')){const k=decodeURIComponent(u.split('/live/')[1]);return L[k]?resp(200,fs.readFileSync(L[k],'utf8')):resp(404,'');}
   if(u.includes('capital-flows-data')){const m=u.match(/(\d{4})\/(\d\d)\/(\d\d)\.json/);const d=m[3];
     if(['07','08','09','10','11'].includes(d)&&m[2]==='12'){const j=JSON.parse(fs.readFileSync('/tmp/cf11.json','utf8'));const f=(+d-6)/3;j.forEach(x=>{const t=x.timeline[x.timeline.length-1];for(const k in t)t[k]=Math.round(t[k]*f)});return resp(200,JSON.stringify(j));}
     return resp(404,'');}
   return Promise.reject(new Error('nope'));};
 }});
const w=dom.window;
setTimeout(()=>{const t=id=>{const e=w.document.getElementById(id);return e?e.textContent.replace(/\s+/g,' ').trim().slice(0,220):null};
 console.log('flow visible',!w.document.querySelector('.x-mod[data-route="flow"]').hidden);
 console.log('cf-d',t('gh-cf-d'));console.log('cf',t('gh-cf'));
 w.document.querySelector('[data-ghcf="-1"]').click();
 setTimeout(()=>{console.log('cf out',t('gh-cf'));
 console.log('senti',t('gh-senti-sum'));console.log('svg rects',w.document.querySelectorAll('#gh-senti rect').length);
 console.log('streak rows',w.document.querySelectorAll('#gh-streak tr').length,t('gh-streak').slice(0,120));
 console.log('theme',t('gh-theme-sum'),'|',t('gh-theme'));
 console.log('hs',JSON.stringify(Object.fromEntries(Object.entries(w.__hs||{}).filter(([k])=>/GitHub/.test(k)))));
 console.log('cf urls',urls.filter(u=>u.includes('capital')).length);
 console.log('errs',errs.filter(e=>!/scrollTo|matchMedia/.test(e)).slice(0,5));process.exit(0);},300);},6500);
