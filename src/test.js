global.window=global; global.SNAP=require('../data/embed.json'); require('./hero-logic.js');
const H=window.HERO, m=H.modelFromSnap('fallback');
console.log('SNAP',m.lists.zt.length,m.lists.dt.length,m.lists.zb.length,m.maxH,m.maxStocks.map(x=>x.n),m.amount,m.sentiment.score,m.sentiment.level,m.prom);
const t=[{symbol:'sh600537',name:'*ST亿晶',trade:'2.05',settlement:'1.86',high:'2.05',volume:1,amount:1,changepercent:10.22},
 {symbol:'sz300001',name:'测试',trade:'11.50',settlement:'10.00',high:'12.00',volume:1,amount:1,changepercent:15},
 {symbol:'bj920001',name:'北测',trade:'7.00',settlement:'10.00',high:'10',volume:1,amount:1,changepercent:-30}];
t.forEach(r=>{const c=H.classify(r);console.log(r.name,c.up,c.zt,c.zb,c.dt)});
const rows=require('../data/spot.json');
const lm=H.modelFromLive(rows,m.index,'2026-11-09','10:21');
console.log('LIVE',lm.breadth,lm.lists.zt.length,lm.lists.dt.length,lm.lists.zb.length,lm.maxH,lm.maxStocks.map(x=>x.n),lm.amount.total,lm.sentiment.score,lm.prom.rows);
