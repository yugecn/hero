// jsdom：个股 K 线缩放/平移/快捷范围（canvas 用桩，记录 fillRect 数量估算根数）
const {JSDOM,VirtualConsole}=require('/tmp/jd/node_modules/jsdom');const fs=require('fs');
const K=JSON.parse(fs.readFileSync('/workspace/projects/18919c0b-7acc-42d5-99ef-4888a3d997d8/data/kline.json','utf8'))['sh600000'];
let rows=[];const d0=new Date('2025-12-01');for(let i=0;i<250;i++){const b=K[i%K.length];const d=new Date(d0.getTime()+i*864e5);rows.push([d.toISOString().slice(0,10),b[1],b[2],b[3],b[4],b[5]]);}
const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>errs.push(String(e.message||e).slice(0,200)));
let fills=0;
const dom=new JSDOM(fs.readFileSync(process.argv[2],'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,url:'https://x.invalid/#stock?code=600000',
 beforeParse(w){w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});
  w.HTMLCanvasElement.prototype.getContext=function(){return new Proxy({},{get:(t,k)=>k==='measureText'?()=>({width:30}):k==='fillRect'?()=>{fills++}:(typeof k==='string'&&/Style|font|lineWidth|textAlign|textBaseline|globalAlpha/.test(k)?t[k]:()=>{}),set:(t,k,v)=>{t[k]=v;return true}})};
  Object.defineProperty(w.HTMLElement.prototype,'clientWidth',{get(){return 375}});Object.defineProperty(w.HTMLElement.prototype,'clientHeight',{get(){return 300}});
  w.HTMLElement.prototype.getBoundingClientRect=function(){return {left:0,top:0,width:375,height:300,right:375,bottom:300}};
  w.HTMLElement.prototype.setPointerCapture=function(){};
  w.fetch=(u)=>{u=String(u);if(u.includes('newfqkline')){return Promise.resolve({ok:true,status:200,json:()=>Promise.resolve({data:{sh600000:{qfqday:rows}}})});}return Promise.reject(new Error('nope'));};
 }});
const w=dom.window,doc=w.document;
function pe(type,id,x,pt='touch'){const e=new w.Event(type,{bubbles:true});e.pointerId=id;e.clientX=x;e.clientY=100;e.pointerType=pt;doc.getElementById('z-sk-cv').dispatchEvent(e);}
const vw=()=>doc.getElementById('z-sk-vw').textContent;
const pr=()=>[...doc.querySelectorAll('#z-sk-rg [data-rg]')].map(b=>b.textContent+(b.getAttribute('aria-pressed')==='true'?'*':'')).join(' ');
setTimeout(()=>{
 console.log('default',vw(),pr());
 doc.querySelector('[data-rg="22"]').click();console.log('1月',vw(),pr());
 doc.querySelector('[data-rg="250"]').click();console.log('1年',vw(),pr());
 // pinch out (zoom in) around center
 pe('pointerdown',1,100);pe('pointerdown',2,200);pe('pointermove',2,300);pe('pointerup',1,0);pe('pointerup',2,0);
 console.log('pinch in',vw(),pr());
 // pan right finger drag → earlier data
 pe('pointerdown',3,200);pe('pointermove',3,215);pe('pointermove',3,300);pe('pointerup',3,0);
 console.log('pan',vw(),pr());
 const we=new w.Event('wheel',{bubbles:true,cancelable:true});we.deltaY=300;we.deltaX=0;we.deltaMode=0;we.clientX=150;doc.getElementById('z-sk-cv').dispatchEvent(we);
 console.log('wheel out',vw(),'prevented',we.defaultPrevented);
 // tap shows crosshair readout
 pe('pointerdown',4,100);console.log('tap ro',doc.getElementById('z-sk-ro').textContent.slice(0,60));pe('pointerup',4,100);
 console.log('errs',errs.filter(e=>!/scrollTo|matchMedia/.test(e)).slice(0,5));process.exit(0);
},5000);
