const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addEventListener(){},addListener(){}});w.IntersectionObserver=class{observe(){}disconnect(){}};w.ResizeObserver=class{observe(){}disconnect(){}};}});
setTimeout(()=>{const d=dom.window.document;
 const ids=['z-race','z-graph','z-heat','z-sec-t','z-gl','z-cm','z-cats','z-st','z-sk-k','z-sk-lv','z-pf-s','z-pf-t','z-lhb-t','z-rv-am','z-nw-tl','z-nw-rk','z-ma-t','z-chat','z-learn','z-al-rl'];
 console.log(ids.map(i=>{const e=d.getElementById(i);return i+':'+(e?e.innerHTML.length:'X')}).join(' '));
 const t=d.body.textContent.replace(/\s+/g,' ');console.log(/涨停\s*33/.test(t),/16,?693\.1/.test(t),/41\.1/.test(t),t.includes('实时拉取失败'));
 console.log('errs',errs.slice(0,6));process.exit(0)},20000);
