// 断网渲染测试：node render_test.js <index.html>
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');
const fs=require('fs');const html=fs.readFileSync(process.argv[2],'utf8');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e)));vc.on('error',e=>errs.push(String(e)));
const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://example.invalid/',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=w.matchMedia||(()=>({matches:false,addEventListener(){},addListener(){}}));
  w.IntersectionObserver=class{observe(){}unobserve(){}disconnect(){}};w.ResizeObserver=class{observe(){}disconnect(){}};}});
setTimeout(()=>{const t=dom.window.document.body.textContent.replace(/\s+/g,' ');
 const pick=re=>{const m=t.match(re);return m?m[0]:'NOT FOUND'};
 console.log('errors',errs.slice(0,5));
 console.log(pick(/涨停\s*\d+/),'|',pick(/跌停\s*\d+/),'|',pick(/炸板\s*\d+/));
 console.log(pick(/16,?693\.1\s*亿/),'|',pick(/41\.1/),'|',pick(/中性/),'|',pick(/实时拉取失败[^。]{0,30}/));
 ['浙文影业','闽发铝业','*ST亿晶'].forEach(n=>console.log(n,t.includes(n)));
 console.log(pick(/5板[^0-9]{0,40}/));
 process.exit(0)},20000);
