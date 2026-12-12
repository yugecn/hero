const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
const mk=(n,p,pct)=>{const a=Array(40).fill('0');a[1]=n;a[3]=p;a[32]=pct;a[30]='20261211161459';return a.join('~');};
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#portfolio',
 beforeParse(w){w.fetch=()=>Promise.reject(new Error('offline'));w.TextDecoder=TextDecoder;w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.HTMLCanvasElement.prototype.getContext=()=>null;w.scrollTo=()=>{};
  const ap=w.HTMLHeadElement.prototype.appendChild;w.HTMLHeadElement.prototype.appendChild=function(n){if(n.tagName==='SCRIPT'&&/qt\.gtimg\.cn\/q=sh600519/.test(n.src)){setTimeout(()=>{w.v_sh600519=mk('贵州茅台','1542.00','1.08');n.onload&&n.onload();},50);return n;}if(n.tagName==='SCRIPT'){setTimeout(()=>n.onerror&&n.onerror(),10);return n;}return ap.call(this,n);};}});
const w=dom.window,d=w.document;const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{await sleep(4000);d.getElementById('z-pf-add').click();d.getElementById('z-pf-c').value='600519';d.getElementById('z-pf-p').value='1500';d.getElementById('z-pf-n').value='100';
 d.querySelector('#z-pf-f button[type=submit]').click();await sleep(600);
 const rows=[...d.querySelectorAll('#z-pf-t tbody tr')].map(r=>[...r.cells].slice(0,9).map(c=>c.textContent.trim()).join(' | '));console.log(rows.join('\n'));console.log(d.getElementById('z-pf-bar').textContent,'errs',errs);process.exit(0);})();
