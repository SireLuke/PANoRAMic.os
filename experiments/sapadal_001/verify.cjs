"use strict";
function run(){
const count={};function ck(k,b){if(!b)throw Error(k);count[k]=(count[k]||0)+1}
const bit=(x,i)=>(x>>i)&1;
const obs=(x,E)=>E.map(([i,j])=>bit(x,i)^bit(x,j)).join("");
function components(n,E){const p=Array.from({length:n},(_,i)=>i);function root(x){while(p[x]!==x)x=p[x];return x}for(const [a,b] of E)p[root(a)]=root(b);return new Set(p.map((_,i)=>root(i))).size}
function rank(n,E){let piv=Array(n).fill(0),r=0;for(const [a,b] of E){let v=(1<<a)^(1<<b);for(let i=n-1;i>=0&&v;i--)if(bit(v,i)){if(piv[i])v^=piv[i];else{piv[i]=v;r++;break}}}return r}
function census(n,key){const m=new Map();for(let x=0;x<2**n;x++){const k=key(x);m.set(k,(m.get(k)||0)+1)}return {records:m.size,minFiber:Math.min(...m.values()),maxFiber:Math.max(...m.values()),informationBits:Math.log2(m.size),conditionalBits:Math.log2(2**n/m.size)}}
let exhaustive=[];for(const n of [2,3,4,5]){let all=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)all.push([i,j]);let hist={};for(let g=0;g<2**all.length;g++){const E=all.filter((_,i)=>bit(g,i)),c=components(n,E),r=rank(n,E),f=census(n,x=>obs(x,E));ck("rank_component",r===n-c);ck("record_count",f.records===2**r);ck("uniform_fibers",f.minFiber===2**c&&f.maxFiber===2**c);hist[c]=(hist[c]||0)+1;}exhaustive.push({n,graphs:2**all.length,componentsHistogram:hist})}
const scales=[];
for(const n of [4,8,12]){
 const E0=Array.from({length:n/2},(_,k)=>[2*k,2*k+1]),E1=Array.from({length:n/2},(_,k)=>[2*k+1,(2*k+2)%n]),E=[...E0,...E1],mask=(1<<n)-1;
 const known=(t)=>t===0?0:Math.floor(mask/3);
 const local=census(n,x=>obs(x,E0));
 const repeated=census(n,x=>obs(x,E0)+"|"+obs(x^known(1),E0));
 const collective=census(n,x=>obs(x,E0)+"|"+obs(x^known(1),E1));
 const anchored=census(n,x=>obs(x,E0)+"|"+obs(x^known(1),E1)+"|"+bit(x,0));
 const erased=census(n,x=>String(x&~1));
 const retained=census(n,x=>String(x&~1)+"|"+bit(x,0));
 ck("repeated_no_gain",repeated.records===local.records);
 ck("collective_one_missing_bit",collective.records===2**(n-1)&&collective.minFiber===2&&collective.maxFiber===2);
 ck("anchor_recovers",anchored.records===2**n&&anchored.maxFiber===1);
 ck("erase_one_bit",erased.records===2**(n-1)&&erased.minFiber===2&&erased.maxFiber===2);
 ck("retain_erased_bit",retained.records===2**n&&retained.maxFiber===1);
 for(let x=0;x<2**n;x++){ck("global_flip_indistinguishable",obs(x,E0)===obs(x^mask,E0)&&obs(x^known(1),E1)===obs(x^mask^known(1),E1));ck("anchor_separates_flip",bit(x,0)!==bit(x^mask,0));}
 scales.push({n,local,repeated,collective,anchored,erased,retained});
}
return {status:"PASS",total:Object.values(count).reduce((a,b)=>a+b,0),checks:count,exhaustive,scales,scope:"uniform binary labels, known XOR updates, noiseless complete specified records; no consciousness or spacetime claim"};
}
console.log(JSON.stringify(run(),null,2));
