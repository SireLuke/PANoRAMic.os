"use strict";
function run(){
 const rad=Math.PI/180, checks={};const ck=(n,v)=>{if(!v)throw Error(n);checks[n]=(checks[n]||0)+1};
 const roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(const a of [-2,2])for(const b of [-2,2]){const r=Array(8).fill(0);r[i]=a;r[j]=b;roots.push(r)}
 for(let mask=0;mask<256;mask++){let r=Array.from({length:8},(_,i)=>mask>>i&1?-1:1);if(r.filter(x=>x<0).length%2===0)roots.push(r)}
 ck("root_count",roots.length===240);ck("root_unique",new Set(roots.map(r=>r.join(","))).size===240);
 for(const r of roots)ck("root_norm",r.reduce((s,x)=>s+x*x,0)===8);
 const H=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>{let x=i&j,p=0;while(x){p^=x&1;x>>=1}return p?-1:1}));
 for(let i=0;i<8;i++)for(let j=0;j<8;j++)ck("hadamard_orthogonality",H[i].reduce((s,x,k)=>s+x*H[j][k],0)===(i===j?8:0));
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
 const transform=v=>H.map(r=>dot(r,v)/Math.sqrt(8));
 const forward=(g,d)=>{const q=Math.tan(g*rad),p=Math.tan(d*rad)/Math.cos(g*rad),s=p*p+q*q;if(!(s<1))throw Error("outside domain");return [60*p/(1-s),60*q/(1-s)]};
 const inverse=(x,y)=>{const h=30+Math.hypot(30,x,y),p=x/h,q=y/h,g=Math.atan(q);return [g/rad,Math.atan(p*Math.cos(g))/rad]};
 const observe=(v,i)=>{const a=transform(v);return forward(10*a[2*i],10*a[2*i+1])};
 const decode=z=>inverse(...z).map(x=>x/10);
 const err=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]));
 const phi=(1+Math.sqrt(5))/2,b=[1,-1,phi,-phi,phi**2,-(phi**2),1/phi,-1/phi];
 const N=v=>b.map(x=>x*v.reduce((s,t)=>s+t,0)/8);
 const L=v=>v.map((x,i)=>.7*x+.3*N(v)[i]);
 const D=v=>v.map((x,i)=>.4*x+.6*b[i]);
 const ops=[L,D,L];
 const evolve=(v,t)=>{for(let i=0;i<t;i++)v=ops[i](v);return v};
 const basis=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>+(i===j)));
 const rows=[],offset=[];
 for(let t=0;t<4;t++){const c=transform(evolve(Array(8).fill(0),t));for(let k=0;k<2;k++){let j=2*t+k;offset.push(c[j]);rows.push(basis.map(e=>transform(evolve(e,t))[j]-c[j]))}}
 function solve(A,y){let m=A.map((r,i)=>[...r,y[i]]);for(let i=0;i<8;i++){let p=i;for(let j=i+1;j<8;j++)if(Math.abs(m[j][i])>Math.abs(m[p][i]))p=j;if(Math.abs(m[p][i])<1e-10)throw Error("rank deficient");[m[i],m[p]]=[m[p],m[i]];const q=m[i][i];m[i]=m[i].map(x=>x/q);for(let j=0;j<8;j++)if(j!==i){const f=m[j][i];m[j]=m[j].map((x,k)=>x-f*m[i][k])}}return m.map(r=>r[8])}
 let staticMax=0,dynamicMax=0,naiveSum=0,filmSq=0,angleSq=0,firstViews=new Set(),allViews=new Set();
 for(const r of roots){const v=r.map(x=>x/2),y=Array.from({length:4},(_,i)=>decode(observe(v,i))).flat(),back=transform(y),e=err(v,back);staticMax=Math.max(e,staticMax);ck("static_reconstruction",e<1e-12);
 const a=H.map(row=>dot(row,r));firstViews.add(a.slice(0,2).join(","));allViews.add(a.join(","));
 const timed=Array.from({length:4},(_,i)=>decode(observe(evolve(v,i),i))).flat();const fit=solve(rows,timed.map((x,i)=>x-offset[i]));const d=err(v,fit);dynamicMax=Math.max(d,dynamicMax);ck("known_dynamics_reconstruction",d<1e-10);naiveSum+=err(v,transform(timed))**2;
 const fy=Array.from({length:4},(_,i)=>decode(observe(v,i).map(x=>Math.round(x*10)/10))).flat();filmSq+=err(v,transform(fy))**2;
 const ay=transform(v).map(x=>Math.round(x*100)/100);angleSq+=err(v,transform(ay))**2;
 }
 ck("one_view_collisions",firstViews.size<240);ck("four_views_unique",allViews.size===240);
 return {status:"PASS",checks,total:Object.values(checks).reduce((a,b)=>a+b,0),roots:roots.length,oneViewUnique:firstViews.size,fourViewUnique:allViews.size,staticMax,dynamicMax,naiveAsyncRms:Math.sqrt(naiveSum/240),filmQuantizedRms:Math.sqrt(filmSq/240),angularQuantizedRms:Math.sqrt(angleSq/240),scope:"synthetic E8 roots and known affine dynamics; no canonical V8 encoding or physical tomography"};
}
console.log(JSON.stringify(run(),null,2));
