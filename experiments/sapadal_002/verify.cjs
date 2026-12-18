"use strict";
function run(){
 const checks={};const ck=(k,b)=>{if(!b)throw Error(k);checks[k]=(checks[k]||0)+1};
 const bit=(x,i)=>(x>>i)&1,pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
 const H=ps=>ps.reduce((s,p)=>p? s-p*Math.log2(p):s,0);
 function channel(n,rows,a,d,brute=false){
  const m=rows.length,den=d**m,encode=x=>rows.reduce((v,r,i)=>v|((pc(r&x)%2)<<i),0);
  const C=[...new Set(Array.from({length:2**n},(_,i)=>encode(i)))],rank=Math.log2(C.length),piv=Array(m).fill(0);
  for(let c of C){for(let i=m-1;i>=0&&c;i--)if(bit(c,i)){if(piv[i])c^=piv[i];else{piv[i]=c;break}}}
  const reduce=x=>{for(let i=m-1;i>=0;i--)if(bit(x,i)&&piv[i])x^=piv[i];return x};
  const weights=Array.from({length:2**m},(_,e)=>a**pc(e)*(d-a)**(m-pc(e)));
  const sums=new Map(),maxes=new Map();
  for(let e=0;e<weights.length;e++){let s=reduce(e),w=weights[e];sums.set(s,(sums.get(s)||0)+w);maxes.set(s,Math.max(maxes.get(s)||0,w))}
  ck("noise_mass",[...sums.values()].reduce((a,b)=>a+b,0)===den);
  ck("coset_count",sums.size===2**(m-rank));
  const numerator=[...maxes.values()].reduce((a,b)=>a+b,0),quotientMAP=numerator/den,absoluteMAP=quotientMAP/2**(n-rank);
  const info=rank+H([...sums.values()].map(x=>x/den))-m*H([a/d,1-a/d]);
  ck("information_bounds",info>=-1e-10&&info<=rank+1e-10);
  ck("map_bounds",absoluteMAP>=2**(-n)-1e-12&&absoluteMAP<=2**(rank-n)+1e-12);
  if(a===0){ck("noiseless",Math.abs(info-rank)<1e-12&&quotientMAP===1)}
  if(2*a===d){ck("fair_noise",Math.abs(info)<1e-12&&absoluteMAP===2**(-n))}
  if(brute){let s=0,hy=0;for(let y=0;y<2**m;y++){let mx=0,mass=0;for(let x=0;x<2**n;x++){let w=weights[y^encode(x)];mx=Math.max(mx,w);mass+=w} s+=mx;let p=mass/(den*2**n);if(p)hy-=p*Math.log2(p)}ck("direct_MAP",s/(den*2**n)===absoluteMAP);ck("direct_entropy",Math.abs(hy-m*H([a/d,1-a/d])-info)<1e-10)}
  return {rank,records:m,informationBits:info,conditionalBits:n-info,quotientMAP,absoluteMAP,exactQuotientNumerator:numerator,exactQuotientDenominator:den};
 }
 const scales=[];
 for(const n of [4,8,12]){
  const edge=(i,j)=>(1<<i)^(1<<j),cycle=Array.from({length:n},(_,i)=>edge(i,(i+1)%n)),pathRepeat=[...cycle.slice(0,-1),cycle[0]],matching=Array.from({length:n/2},(_,i)=>edge(2*i,2*i+1)),matchRepeat=[...matching,...matching];
  const arms={cycle,pathRepeat,matchRepeat},noise=[];
  for(const [a,d] of [[0,1],[1,8],[1,4],[1,2]]){let out={p:a/d};for(const [name,rows] of Object.entries(arms))out[name]=channel(n,rows,a,d,n===4);noise.push(out)}
  const missing={};for(const [name,rows] of Object.entries(arms)){let ranks=[];for(let i=0;i<rows.length;i++)ranks.push(channel(n,rows.filter((_,j)=>i!==j),0,1).rank);missing[name]=ranks}
  ck("cycle_single_erasure",missing.cycle.every(r=>r===n-1));ck("path_repeat_single_erasure",missing.pathRepeat.filter(r=>r===n-1).length===2);
  ck("repeat_match_single_erasure",missing.matchRepeat.every(r=>r===n/2));
  // Independent unknown second-matching edge offsets are equivalent to a uniform mask on vertices.
  const second=Array.from({length:n/2},(_,i)=>edge(2*i+1,(2*i+2)%n));
  const enc=(x,rows)=>rows.reduce((v,r,i)=>v|((pc(x&r)%2)<<i),0);
  let offsets=Array(2**(n/2)).fill(0);for(let u=0;u<2**n;u++)offsets[enc(u,second)]++;
  ck("uniform_unknown_offsets",offsets.every(c=>c===2**(n/2)));
  for(let x=0;x<2**n;x++){ck("unknown_global_flip_cancels",enc(x^((1<<n)-1),second)===enc(x,second));}
  const anchored=channel(n,[...cycle,1],1,8,n===4);
  scales.push({n,noise,missing,unknownUpdate:{knownMaskBits:n-1,unknownGlobalFlipBits:n-1,unknownUniformVertexMaskBits:n/2},anchored});
 }
 return {status:"PASS",total:Object.values(checks).reduce((a,b)=>a+b,0),checks,scales};
}
console.log(JSON.stringify(run(),null,2));
