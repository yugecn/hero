// 每个模块内逐个点击可见按钮/链接，收集 JS 错误与“无反应”的按钮
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();let errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const html=fs.readFileSync(process.argv[2],'utf8');
const routes=[...new Set([...html.matchAll(/data-route="([a-z-]+)"/g)].map(m=>m[1]))];
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});
  w.IntersectionObserver=class{observe(){}unobserve(){}disconnect(){}};w.scrollTo=()=>{};w.HTMLCanvasElement.prototype.getContext=()=>null;w.HTMLElement.prototype.scrollIntoView=()=>{};
  w.navigator.clipboard={writeText:()=>Promise.resolve()};w.open=()=>null;w.print=()=>{};w.alert=()=>{};w.confirm=()=>true;}});
const w=dom.window,d=w.document;
function vis(el){for(let e=el;e&&e!==d.body;e=e.parentElement){if(e.hidden)return false}return true}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{await sleep(6000);
 for(const r of routes){w.location.hash='#'+r;await sleep(800);
  const mod=d.querySelector('[data-route="'+r+'"]');
  const btns=[...mod.querySelectorAll('button,a[href="#"],[role=tab],[data-act]')].filter(b=>vis(b)&&!b.disabled);
  const dead=[];let n=0;
  for(const b of btns.slice(0,60)){ if(!d.body.contains(b)||!vis(b))continue;
const h0=d.body.innerHTML;const e0=errs.length;const hs=w.location.hash;
    try{b.click()}catch(e){errs.push('throw '+e.message)}await sleep(120);n++;
    if(errs.length>e0)console.log('  ERR in',r,JSON.stringify((b.textContent||b.getAttribute('aria-label')||'').trim().slice(0,20)),errs.slice(e0));
    if(d.body.innerHTML===h0&&w.location.hash===hs)dead.push((b.textContent||b.getAttribute('aria-label')||b.id||'').trim().replace(/\s+/g,' ').slice(0,14));
    // 关闭弹窗
    d.querySelectorAll('[role=dialog]:not([hidden]),.x-modal:not([hidden])').forEach(m=>{m.hidden=true});
    if(w.location.hash!=='#'+r){w.location.hash='#'+r;await sleep(300);}
  }
  console.log(r,'clicked',n,'dead',dead.length?JSON.stringify(dead):'');
 }
 console.log('done errs',errs.length);process.exit(0);})();
