"use strict";
function run(){
 const N=24,W=8,phi=(1+Math.sqrt(5))/2,b=[1,-1,phi,-phi,phi*phi,-phi*phi,1/phi,-1/phi],rad=Math.PI/180;
 const checks={};const ck=(n,x)=>{if(!x)throw Error(n);checks[n]=(checks[n]||0)+1};
 // Direct port of MOSAIC-004 phase(t); no adaptive junction policy in this pilot.
 function phase(t){let e=new Set();const add=(a,b)=>e.add([Math.min(a,b),Math.max(a,b)].join(","));for(let c=0;c<8;c++)for(let i=0;i<3;i++){add(3*c+i,3*c+(i+1)%3);if(c<4)add(3*c+i,3*(c+4)+(i+t)%3);if(c%2===0)add(3*c+i,3*((c+(t%2===0?3:5))%8)+(i+2*t)%3)}return [...e].map(s=>s.split(",").map(Number))}
 const graphs=Array.from({length:6},(_,t)=>phase(t));
 for(const g of graphs){ck("phase_edges",g.length===48);for(let i=0;i<N;i++)ck("degree_four",g.filter(e=>e.includes(i)).length===4)}
 const mean=v=>v.reduce((s,x)=>s+x,0)/W;
 const L=v=>v.map((x,i)=>.7*x+.3*b[i]*mean(v));
 const D=v=>v.map((x,i)=>.4*x+.6*b[i]);
 const H=Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>{let k=i&j,p=0;while(k){p^=k&1;k>>=1}return p?-1:1}));
 const transform=v=>H.map(r=>r.reduce((s,x,i)=>s+x*v[i],0)/Math.sqrt(8));
 const err=(a,b)=>Math.hypot(...a.map((x,i)=>x-b[i]));
 function observe(v){let a=transform(v),z=[];for(let i=0;i<8;i+=2){const g=10*a[i]*rad,d=10*a[i+1]*rad,q=Math.tan(g),p=Math.tan(d)/Math.cos(g),s=p*p+q*q;if(!(s<1))throw Error("grazing");let x=60*p/(1-s),y=60*q/(1-s),h=30+Math.hypot(30,x,y),q2=y/h,p2=x/h,g2=Math.atan(q2);z.push(g2/rad/10,Math.atan(p2*Math.cos(g2))/rad/10)}return transform(z)}
 const mix=(v,g)=>{let u=v.map(r=>r.map(x=>.5*x));for(const [a,b] of g)for(let k=0;k<W;k++){u[a][k]+=.125*v[b][k];u[b][k]+=.125*v[a][k]}return u};
 const zero=()=>Array.from({length:N},()=>Array(W).fill(0));
 const norm=v=>Math.hypot(...v.flat());
 const diff=(a,b)=>a.map((r,i)=>r.map((x,k)=>x-b[i][k]));
 let maxRecon=0;const runs={};
 for(const policy of ["isolated","frozen","undulating"]){
  let arrivals=[],reach3=[],finalNorm=[],trace=[],meanResidual=0;
  for(let start=0;start<6;start++)for(let source=0;source<N;source++){
   let a=zero(),c=zero();a[source][0]=1;let reached=new Set([source]);let first=Array(N).fill(null);first[source]=0;let steps=[];
   for(let t=0;t<12;t++){
    const g=policy==="isolated"?null:graphs[policy==="frozen"?0:(start+t)%6];
    let op=t%2===0?L:D;
    let before=diff(a,c);
    a=a.map(op);c=c.map(op);
    if(g){const pre=diff(a,c),sum=k=>pre.reduce((s,r)=>s+r[k],0);a=mix(a,g);c=mix(c,g);const post=diff(a,c);for(let k=0;k<W;k++)meanResidual=Math.max(meanResidual,Math.abs(sum(k)-post.reduce((s,r)=>s+r[k],0)))}
    let delta=diff(a,c),n=norm(delta);ck("paired_nonexpansion",n<=norm(before)*(t%2===0?0.98942206424459:.4)+1e-12);
    for(let i=0;i<N;i++){let back=observe(a[i]),e=err(a[i],back);maxRecon=Math.max(maxRecon,e);ck("four_view_reconstruction",e<1e-12);if(Math.hypot(...delta[i])>1e-12&&first[i]===null){first[i]=t+1;reached.add(i)}}
    steps.push({t:t+1,reached:reached.size,norm:n});
   }
   arrivals.push(first.filter(x=>x!==null).length);reach3.push(first.every(x=>x!==null&&x<=3));finalNorm.push(norm(diff(a,c)));if(start===0&&source===0)trace=steps;
  }
  ck("mean_conservation_mixing",meanResidual<1e-12);
  runs[policy]={cases:arrivals.length,meanReached:arrivals.reduce((s,x)=>s+x,0)/arrivals.length,allReachedWithin3:reach3.filter(Boolean).length,meanFinalDifference:finalNorm.reduce((s,x)=>s+x,0)/finalNorm.length,trace,maxMixMeanResidual:meanResidual};
 }
 ck("isolated_single_lane",runs.isolated.meanReached===1);
 ck("undulating_all_lanes",runs.undulating.allReachedWithin3===144);
 ck("frozen_not_all",runs.frozen.allReachedWithin3===0);
 return {status:"PASS",checks,total:Object.values(checks).reduce((a,b)=>a+b,0),maxRecon,runs,scope:"synthetic continuous lane states on direct port of MOSAIC phase topology; no adaptive junctions, ecology feedback, neural or consciousness claim"};
}
console.log(JSON.stringify(run(),null,2));
