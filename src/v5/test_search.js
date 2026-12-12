const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#stock',
 beforeParse(w){w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.HTMLCanvasElement.prototype.getContext=()=>null;w.fetch=()=>Promise.reject(new Error('offline'));}});
const w=dom.window,doc=w.document;
setTimeout(()=>{
 const ip=doc.getElementById('z-sk-in');
 for(const q of ['贵州茅台','茅台','宁德','gzmt','pfyh','600519','平安']){ip.value=q;ip.dispatchEvent(new w.Event('input',{bubbles:true}));
  console.log(q,'→',[...doc.querySelectorAll('#z-sk-ac li')].map(l=>l.textContent).slice(0,4).join(' | '));}
 console.log('hot',doc.getElementById('z-sk-hot')?doc.getElementById('z-sk-hot').textContent.slice(0,80):'');
 console.log('errs',errs.filter(e=>!/scrollTo/.test(e)).slice(0,5));process.exit(0);},4000);
