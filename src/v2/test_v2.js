const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const mode=process.argv[3]||'offline';
// 模拟东财接口
const CH={tc:3,allstock:[{tm:145555,c:'300866',m:0,n:'安克创新',t:64,i:'114003,124.10000,0.023843,14110141.31'},{tm:92404,c:'600371',m:1,n:'万向德农',t:8207,i:'0.017530,24.96000,0.017530'},{tm:144604,c:'600000',m:1,n:'ST中路',t:16,i:'6.890000,0.100639'}]};
const fakeFetch=(u)=>{ if(mode==='offline') return Promise.reject(new Error('offline'));
  if(/getAllStockChanges/.test(u)) return Promise.resolve({ok:true,json:()=>Promise.resolve({data:/type=8213&/.test(u)?{tc:152,allstock:[]}:/type=8214&/.test(u)?{tc:40,allstock:[]}:CH})});
  return Promise.reject(new Error('nope'));};
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/',
 beforeParse(w){w.fetch=fakeFetch;w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});w.IntersectionObserver=class{observe(){}disconnect(){}};w.ResizeObserver=class{observe(){}disconnect(){}};}});
setTimeout(()=>{const d=dom.window.document;const g=i=>{const e=d.getElementById(i);return e?e.textContent.replace(/\s+/g,' ').trim().slice(0,160):'X'};
 ['d-tr-src','d-tr-bars','d-tr-hi','d-tr-lo','d-tr-r','d-con-up','z-al-snap','z-al-scan','z-al-cnt','z-al-h1','z-al-h2'].forEach(i=>console.log(i,'=>',g(i)));
 dom.window.location.hash='#alerts'; setTimeout(()=>{console.log('row1',g('z-al-tb').slice(0,200));console.log('hs',JSON.stringify(dom.window.__hs));console.log('errs',errs.slice(0,6));process.exit(0)},800);},12000);
