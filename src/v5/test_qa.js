const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const gz='v_gzN225="N225~日经225指数~2026-12-11 14:30:01~57564.39~-2249.65~-3.76~AP~";v_gzKS11="KS11~韩国~2026-12-11~5064.32~-286.77~-5.36~AP~";v_gzGDAXI="GDAXI~DAX~x~25315.60~-289.45~-1.13~EU~";v_gzFTSE="FTSE~F~x~10790.92~-86.40~-0.79~EU~";';
let gb=0;
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#stock',
 beforeParse(w){w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.HTMLCanvasElement.prototype.getContext=function(){return new Proxy({},{get:(t,k)=>k==='measureText'?()=>({width:30}):(typeof k==='string'&&/Style|font|lineWidth|textAlign|textBaseline|globalAlpha/.test(k)?t[k]:()=>{}),set:(t,k,v)=>{t[k]=v;return true}})};w.scrollTo=()=>{};w.TextDecoder=TextDecoder;
  w.fetch=(u)=>{u=String(u);if(u.includes('gzN225'))return Promise.resolve({ok:true,arrayBuffer:()=>Promise.resolve(new TextEncoder().encode(gz).buffer)});
   if(u.includes('stockrank')){gb++;return gb<3?Promise.reject(new TypeError('Failed to fetch')):Promise.resolve({ok:true,json:()=>Promise.resolve({data:[{sc:'SH600797',rk:1,rc:0,hisRc:10}]})});}
   return Promise.reject(new Error('offline'));};}});
const w=dom.window,d=w.document;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{await sleep(4000);
 const ip=d.getElementById('z-sk-in');ip.value='茅台';ip.dispatchEvent(new w.Event('input',{bubbles:true}));
 d.querySelector('#z-sk-ac li').click();await sleep(300);console.log('pick hash',w.location.hash,'nm',d.getElementById('z-sk-nm').textContent.trim().slice(0,20));
 ip.value='宁德';ip.dispatchEvent(new w.Event('input',{bubbles:true}));ip.dispatchEvent(new w.KeyboardEvent('keydown',{key:'Enter',bubbles:true}));await sleep(300);
 console.log('enter hash',w.location.hash,'nm',d.getElementById('z-sk-nm').textContent.trim().slice(0,20));
 console.log('nav stock link',!!d.querySelector('a[href="#stock"] use[href="#i-search"]'), 'current',[...d.querySelectorAll('[aria-current]')].map(a=>a.textContent.trim()).join(','));
 await sleep(5000);
 console.log('global',d.getElementById('z-gl').textContent.replace(/\s+/g,' ').slice(0,200));
 const hs=w.__hs||{};console.log('hs',JSON.stringify(Object.fromEntries(Object.entries(hs).filter(([k])=>/日韩|股吧/.test(k)))));
 console.log('gb tries',gb,'fail chip hidden',d.getElementById('z-ht-fail').hidden);
 const g=await w.HD.globalEM();console.log('gEM',JSON.stringify(g));console.log('errs',errs.slice(0,5));process.exit(0);})();
