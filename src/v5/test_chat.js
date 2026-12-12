const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#chat',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.HTMLCanvasElement.prototype.getContext=()=>null;w.scrollTo=()=>{};}});
const w=dom.window,d=w.document;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{await sleep(5000);
 const Q=['今天情绪怎么样？','最高板是谁？','哪些板块最强？','成交额多少？','明天关注什么？','茅台怎么样？','600519','宁德时代走势','涨停多少家','炸板','晋级率','上证指数','如何设置异动提醒？','西安饮食','你好','情绪分怎么算？'];
 for(const q of Q){const ip=d.getElementById('z-chat-in');ip.value=q;d.getElementById('z-chat-f').dispatchEvent(new w.Event('submit',{cancelable:true,bubbles:true}));await sleep(400);
  const ms=d.querySelectorAll('#z-chat .x-msg:not(.me)');const last=[...ms].filter(x=>x.tagName==='P').pop();const lk=ms[ms.length-1].tagName==='A'?' [链接:'+ms[ms.length-1].textContent+']':'';
  console.log('Q:',q,'\n A:',last.textContent+lk);}
 console.log('src',d.getElementById('z-chat-src').textContent,'errs',errs);process.exit(0);})();
