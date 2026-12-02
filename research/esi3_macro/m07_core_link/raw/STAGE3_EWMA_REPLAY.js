// Reproduce baseline from Binance spot daily CSV; node STAGE3_EWMA_REPLAY.js data/binance_spot_daily.csv
const fs=require('fs');
const a=fs.readFileSync(process.argv[2],'utf8').trim().split('\n').slice(1).map(l=>{let x=l.split(',');return {d:x[0].slice(0,10),h:+x[3],l:+x[4],c:+x[5]}});
const tr=a.map((z,i)=>i?Math.max(z.h-z.l,Math.abs(z.h-a[i-1].c),Math.abs(z.l-a[i-1].c)):z.h-z.l),atr=i=>tr.slice(i-14,i).reduce((s,v)=>s+v,0)/14;
let events=[],dir=0,ext=14,signals=[],ew=0,prev=0,last={};
for(let i=4;i<a.length;i++){let old=dir,c=a[i].c;if(i>=14){if(!dir){if(c-a[ext].c>=1.5*atr(i)){dir=1;ext=i}else if(a[ext].c-c>=1.5*atr(i)){dir=-1;ext=i}}else if(dir===1){if(c>=a[ext].c)ext=i;else if(a[ext].c-c>=1.5*atr(i)){events.push({d:-1,e:ext,k:i});dir=-1;ext=i}}else{if(c<=a[ext].c)ext=i;else if(c-a[ext].c>=1.5*atr(i)){events.push({d:1,e:ext,k:i});dir=1;ext=i}}}let y=a.slice(i-4,i+1).map(z=>Math.log(z.c)),acc=(2*y[0]-y[1]-2*y[2]-y[3]+2*y[4])/7;ew=.5*acc+.5*ew;let d=Math.sign(ew);if(d!==Math.sign(prev)&&d===-old&&i-(last[d]??-100)>=4){signals.push({i,d});last[d]=i}prev=ew}
let out=[];
for(let [start,end] of [['2020-03-06','2024-12-31'],['2025-01-01','2026-11-29']]){let s=a.findIndex(z=>z.d>=start),e=a.findIndex(z=>z.d===end),es=events.filter(z=>z.e>=s&&z.k<=e),ss=signals.filter(z=>z.i>=s&&z.i+10<=e),used=new Set(),normal=0,dup=0,early=0,err=0,rows=[];for(let z of ss){let m=es.find(v=>v.d===z.d&&z.i>=v.e-3&&z.i<=v.k&&v.k-z.i<=10),status;if(!m){err++;status='error'}else if(used.has(m.k)){dup++;status='duplicate'}else{used.add(m.k);normal++;status='normal';if(z.i<m.e)early++}rows.push({...z,date:a[z.i].d,status,early:status==='normal'&&z.i<m.e,event:m||null})}out.push({start,end,events:es.length,signals:ss.length,normal,dup,early,err,rows})}
console.log(JSON.stringify(out,null,2));
