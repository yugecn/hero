// 模拟沙箱：原生表单提交不派发 submit 事件（覆盖 requestSubmit/隐式提交），只靠垫片
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#chat',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.HTMLCanvasElement.prototype.getContext=()=>null;w.scrollTo=()=>{};
  // 拦截原生：按钮激活行为不提交
  const orig=w.HTMLFormElement.prototype.requestSubmit;w.HTMLFormElement.prototype.requestSubmit=function(){};}});
const w=dom.window,d=w.document;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let native=0;d.addEventListener('submit',e=>{if(e.isTrusted)native++},true);
(async()=>{await sleep(4000);
 d.getElementById('z-chat-in').value='成交额多少？';d.querySelector('#z-chat-f button[type=submit]').click();await sleep(500);
 const ms=[...d.querySelectorAll('#z-chat p.x-msg')];console.log('chat last:',ms[ms.length-1].textContent.slice(0,40),'| count',ms.length,'native',native);
 w.location.hash='#home';await sleep(300);const hi=d.getElementById('z-hm-in');hi.value='最高板是谁？';hi.dispatchEvent(new w.Event('input',{bubbles:true}));d.getElementById('z-hm-go').click();await sleep(500);
 const ms2=[...d.querySelectorAll('#z-chat p.x-msg')];console.log('home→chat hash',w.location.hash,'last:',ms2[ms2.length-1].textContent.slice(0,30),'count',ms2.length);
 console.log('errs',errs);process.exit(0);})();
