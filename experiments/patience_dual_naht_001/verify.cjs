"use strict";
function run(){
const checks={};const ck=(k,v)=>{if(!v)throw Error(k);checks[k]=(checks[k]||0)+1};
const phi=(1+Math.sqrt(5))/2,b=[1,-1,phi,-phi,phi*phi,-phi*phi,1/phi,-1/phi];
const L=v=>v.map(x=>.7*x).map((x,i)=>x+.3*b[i]*v.reduce((s,t)=>s+t,0)/8);
const D=v=>v.map((x,i)=>.4*x+.6*b[i]);
const zero=()=>Array(8).fill(0),norm=v=>Math.hypot(...v),diff=(a,b)=>a.map((x,i)=>x-b[i]),err=(a,b)=>norm(diff(a,b)),flat=x=>x.flat(),J=x=>[x[1],x[0]];
const F=(x,mu,swapped=false,symmetric=false)=>{let a=(swapped?D:L)(x[0]),b=(symmetric?(swapped?D:L):(swapped?L:D))(x[1]);return [a.map((v,i)=>(1-mu)*v+mu*b[i]),b.map((v,i)=>(1-mu)*v+mu*a[i])]};
const fixtures=[zero(),b,...Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>+(i===j)))];let arms=[];
for(const mu of [0,.125,.25,.5,.75,1]){
 let maxSwap=0,maxAsym=0,maxRatio=0,sumFinal=0,maxDiag=0;
 for(const a of fixtures)for(const c of fixtures){
  const x=[a,c];ck("exchange_involution",err(flat(J(J(x))),flat(x))===0);
  const e=err(flat(J(F(x,mu))),flat(F(J(x),mu,true)));maxSwap=Math.max(e,maxSwap);ck("label_exchange_covariance",e<1e-12);
  maxAsym=Math.max(maxAsym,err(flat(J(F(x,mu))),flat(F(J(x),mu))));
  const s=F([a,a],mu,false,true);maxDiag=Math.max(maxDiag,err(s[0],s[1]));ck("equal_map_diagonal",err(s[0],s[1])<1e-12);
  let u=x,v=[zero(),zero()];
  for(let t=0;t<12;t++){const pre=err(flat(u),flat(v));u=F(u,mu,t%2===1);v=F(v,mu,t%2===1);const post=err(flat(u),flat(v));if(pre>1e-12)maxRatio=Math.max(maxRatio,post/pre);ck("paired_contraction",post<=.98942206424459*pre+1e-12)}
  sumFinal+=err(flat(u),flat(v));
 }
 const w=F([fixtures[2],fixtures[3]],mu);
 if(mu===.5)ck("full_average_channel_collapse",err(w[0],w[1])===0);
 if(mu===.25)ck("genuine_asymmetry",maxAsym>1);
 arms.push({mu,cases:fixtures.length**2,maxSwapResidual:maxSwap,maxFixedLabelDefect:maxAsym,maxSymmetricDiagonalResidual:maxDiag,maxObservedRatio:maxRatio,meanFinalDifference:sumFinal/fixtures.length**2});
}
// Exact quarter-turn real 3-vector controls, matching quaternion backend conventions.
const A=([x,y,z])=>[x,-z,y],B=([x,y,z])=>[z,y,-x],C=([x,y,z])=>[x,-y,-z];
const basis=[[1,0,0],[0,1,0],[0,0,1]];
const words=[];function gen(s,a,b){if(!a&&!b){words.push(s);return}if(a)gen(s+"A",a-1,b);if(b)gen(s+"B",a,b-1)}gen("",4,4);
const canonical=v=>v.map(x=>Object.is(x,-0)?0:x);
const apply=(s,v,commuting=false)=>[...s].reduce((x,k)=>k==="A"?A(x):(commuting?C:B)(x),v);
const matrices=new Map(),vectors=new Set(),comm=new Set(),histories=new Set(),stateHistories=new Set();
for(const w of words){let m=basis.flatMap(v=>canonical(apply(w,v)));let k=m.join(",");matrices.set(k,(matrices.get(k)||0)+1);vectors.add(canonical(apply(w,basis[0])).join(","));comm.add(basis.flatMap(v=>canonical(apply(w,v,true))).join(","));histories.add(w);
 let v=basis[0],h=[];for(const c of w){v=(c==="A"?A:B)(v);h.push(canonical(v).join(","));ck("exact_norm_preserved",norm(v)===1)}stateHistories.add(h.join(";"));}
ck("word_count",words.length===70);ck("noncommuting",err(A(B(basis[0])),B(A(basis[0])))>0);ck("commuting_control",comm.size===1);
ck("endpoint_collision",matrices.size<words.length);ck("history_ids_unique",histories.size===words.length);
const path={words:words.length,distinctEndpointOperators:matrices.size,distinctSingleProbeEndpoints:vectors.size,distinctCommutingEndpointOperators:comm.size,distinctRecordedStepIdHistories:histories.size,distinctSingleProbeStateHistories:stateHistories.size,operatorClassSizes:[...matrices.values()].sort((a,b)=>a-b),wordsList:words,exactEndpoints:words.map(w=>({word:w,images:basis.map(v=>canonical(apply(w,v)))}))};
return {status:"PASS",checks,total:Object.values(checks).reduce((s,x)=>s+x,0),arms,path,scope:"paired affine states and exact 3-channel quarter-turn controls; no autonomous memory or consciousness"};
}
console.log(JSON.stringify(run(),null,2));
