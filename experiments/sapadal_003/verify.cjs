"use strict";
function run(){
const checks={};const ck=(k,b)=>{if(!b)throw Error(k);checks[k]=(checks[k]||0)+1};const bit=(x,i)=>(x>>i)&1,pc=x=>{let n=0;while(x){x&=x-1;n++}return n};
function rank(rows,n){let p=Array(n).fill(0),r=0;for(let x of rows){for(let i=n-1;i>=0&&x;i--)if(bit(x,i)){if(p[i])x^=p[i];else{p[i]=x;r++;break}}}return r}
const H=ps=>ps.reduce((s,p)=>p?s-p*Math.log2(p):s,0);
const scales=[];
for(const n of [4,8,12]){
 const edge=(i,j)=>(1<<i)^(1<<j),cycle=Array.from({length:n},(_,i)=>edge(i,(i+1)%n)),pathRepeat=[...cycle.slice(0,-1),cycle[0]],matchRepeat=Array.from({length:n},(_,i)=>edge(i-i%2,i-i%2+1));
 const archive={};
 for(const [name,rows] of Object.entries({cycle,pathRepeat,matchRepeat})){
  const r=rank(rows,n),byLoss={};for(let k=0;k<=n;k++){let hist={};for(let e=0;e<2**n;e++)if(pc(e)===k){let a=rank(rows.filter((_,i)=>!bit(e,i)),n);hist[a]=(hist[a]||0)+1;ck("loss_rank",a<=r&&a>=Math.max(0,r-k))}byLoss[k]=hist}
  archive[name]={rank:r,byLoss};
 }
 // Each synchronous round every node sends one stored observation along one outgoing link.
 // Cycle forwards previous round's packet; pair network alternates partner/own.
 // Unlimited receiving archive, duplicates ignored for rank only. IDs and headers not counted.
 const communication={};
 for(const kind of ["ring","pairs"]){
  const successor=i=>kind==="ring"?(i+1)%n:i^1;
  let packets=Array.from({length:n},(_,i)=>i),seen=packets.map(i=>1<<i),history=[];
  for(let t=0;t<n;t++){
   const ranks=seen.map(s=>rank(cycle.filter((_,i)=>bit(s,i)),n));
   const union=seen.reduce((a,b)=>a|b,0);
   ck("global_archive",union===(1<<n)-1);ck("rank_uniform",ranks.every(r=>r===ranks[0]));
   ck("round_formula",ranks[0]===(kind==="ring"?Math.min(t+1,n-1):Math.min(t+1,2)));
   history.push({round:t,transmittedPayloadBits:n*t,perNodeRank:ranks[0],globalRank:rank(cycle,n),perNodeStoredRecords:pc(seen[0])});
   let next=Array(n);for(let i=0;i<n;i++)next[successor(i)]=packets[i];packets=next;seen=seen.map((s,i)=>s|(1<<packets[i]));
  }
  communication[kind]=history;
 }
 // Same per-edge flip marginal p=1/8, different joint distributions, cycle only.
 const m=n,full=(1<<m)-1,encode=x=>cycle.reduce((v,r,i)=>v|((pc(x&r)%2)<<i),0);
 const image=new Set(Array.from({length:2**n},(_,i)=>encode(i)));ck("cycle_image",image.size===2**(n-1)&&[...image].every(x=>pc(x)%2===0));
 const noiseArms={independent:{den:8**m,w:Array.from({length:2**m},(_,e)=>7**(m-pc(e)))},commonFlip:{den:8,w:Array.from({length:2**m},(_,e)=>e===0?7:e===full?1:0)},singleVertexBurst:{den:16,w:Array(2**m).fill(0)}};
 noiseArms.singleVertexBurst.w[0]=16-n;for(let i=0;i<n;i++)noiseArms.singleVertexBurst.w[encode(1<<i)]++;
 const correlated={};for(const [name,{den,w}] of Object.entries(noiseArms)){
  ck("noise_mass",w.reduce((a,b)=>a+b,0)===den);
  for(let i=0;i<m;i++)ck("same_marginal",w.reduce((a,b,e)=>a+(bit(e,i)?b:0),0)*8===den);
  let sums=[0,0],maxes=[0,0];w.forEach((v,e)=>{let k=pc(e)%2;sums[k]+=v;maxes[k]=Math.max(maxes[k],v)});
  const info=n-1+H(sums.map(v=>v/den))-H(w.map(v=>v/den)),map=(maxes[0]+maxes[1])/den;
  ck("information_bound",info>=-1e-10&&info<=n-1+1e-10);
  if(n===4){let direct=0,hy=0;for(let y=0;y<2**m;y++){let s=0,b=0;for(let x=0;x<2**n;x++){let v=w[y^encode(x)];s+=v;b=Math.max(b,v)}direct+=b;let p=s/(den*2**n);if(p)hy-=p*Math.log2(p)}ck("direct_MAP",direct/(den*2**n)===map/2);ck("direct_entropy",Math.abs(hy-H(w.map(v=>v/den))-info)<1e-10)}
  correlated[name]={informationBits:info,relativeMAP:map,absoluteMAP:map/2,undetectableNonzeroErrorProbability:(sums[0]-w[0])/den,noiseEntropy:H(w.map(v=>v/den))};
 }
 scales.push({n,archive,communication,correlated});
}
return {status:"PASS",total:Object.values(checks).reduce((a,b)=>a+b,0),checks,scales};
}
console.log(JSON.stringify(run(),null,2));
