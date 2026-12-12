// 全路由断网巡检：每个模块显示后查错误文本、空容器、JS 错误
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,160)));
vc.on('error',e=>errs.push('console.error '+String(e).slice(0,160)));
const html=fs.readFileSync(process.argv[2],'utf8');
const routes=[...new Set([...html.matchAll(/data-route="([a-z-]+)"/g)].map(m=>m[1]))];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});
  w.IntersectionObserver=class{observe(){}unobserve(){}disconnect(){}};w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;w.HTMLElement.prototype.scrollIntoView=()=>{};}});
const w=dom.window,d=w.document;let k=0;
function vis(el){for(let e=el;e&&e!==d.body;e=e.parentElement){if(e.hidden)return false}return true}
function next(){
 if(k>=routes.length){console.log('JS errs',[...new Set(errs)].slice(0,15));process.exit(0)}
 const r=routes[k++];w.location.hash='#'+r;
 setTimeout(()=>{const mod=d.querySelector('[data-route="'+r+'"]');
  const t=mod?mod.textContent.replace(/\s+/g,' '):'';const bad=(t.match(/.{0,25}(NaN|undefined|Invalid Date|null|\[object|Infinity).{0,25}/g)||[]).slice(0,3);
  const fail=(t.match(/.{0,20}(失败|出错|错误).{0,20}/g)||[]).slice(0,3);
  const loading=[...mod.querySelectorAll('[aria-busy="true"]')].filter(vis).map(e=>e.id||e.className).slice(0,5);
  console.log(r,'shown',mod&&!mod.hidden,'len',t.length,bad.length?'BAD '+JSON.stringify(bad):'',fail.length?'FAIL '+JSON.stringify(fail):'',loading.length?'BUSY '+loading:'');next();},1500);}
setTimeout(next,6000);
