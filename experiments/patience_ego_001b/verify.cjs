"use strict";
function run(){
const assert=(v,m)=>{if(!v)throw Error(m)};
let checks=0;const ck=(v,m)=>{assert(v,m);checks++};
const rng=seed=>{let s=seed>>>0;return n=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return Math.floor(s/4294967296*n)}};
const shuffle=(a,r)=>{for(let i=a.length-1;i>0;i--){let j=r(i+1);[a[i],a[j]]=[a[j],a[i]]}return a};
const neighbors=(i,w,h,diag=false)=>{let x=i%w,y=Math.floor(i/w);let ds=diag?[[-1,-1],[0,-1],[1,-1],[-1,0],[1,0],[-1,1],[0,1],[1,1]]:[[0,-1],[1,0],[0,1],[-1,0]];return ds.map(([a,b])=>((y+b+h)%h)*w+(x+a+w)%w)};
const life=(a,w,h)=>a.map((v,i)=>{let n=neighbors(i,w,h,true).reduce((s,j)=>s+a[j],0);return +(n===3||v===1&&n===2)});
const board=(w,h,pts)=>Array.from({length:w*h},(_,i)=>+(pts.some(([x,y])=>i===y*w+x)));
const same=(a,b)=>a.every((v,i)=>v===b[i]);
let bl=board(12,12,[[4,4],[5,4],[4,5],[5,5]]);ck(same(life(bl,12,12),bl),"block");
let bi=board(12,12,[[4,5],[5,5],[6,5]]);ck(same(life(bi,12,12),board(12,12,[[5,4],[5,5],[5,6]])),"blinker phase");ck(same(life(life(bi,12,12),12,12),bi),"blinker period");
let g=[[2,1],[3,2],[1,3],[2,3],[3,3]],gl=board(12,12,g);for(let i=0;i<4;i++)gl=life(gl,12,12);ck(same(gl,board(12,12,g.map(([x,y])=>[x+1,y+1]))),"glider");
let wrap=board(12,12,[[11,11],[0,11],[11,0],[0,0]]);ck(same(life(wrap,12,12),wrap),"toroidal block");
const count=a=>a.reduce((s,v)=>{if(v)s[v.k]++;return s},[0,0,0]);
function tank(w,h,seed,fish,sharks,p){
 const r=rng(seed),a=Array(w*h).fill(null);let id=0;const creature=k=>({k,id:++id,age:0,energy:k===2?p.energy:0});
 const order=shuffle([...a.keys()],r);for(let i=0;i<fish+sharks;i++)a[order[i]]=creature(i<fish?1:2);
 return {a,r,creature,w,h,p};
}
function tick(t){
 const {a,r,creature,w,h,p}=t;const before=count(a);let fb=0,sb=0,eaten=0,dead=0;
 const turns=shuffle(a.flatMap((v,i)=>v?[[i,v.id]]:[]),r);
 for(const [i,id] of turns){
  const v=a[i];if(!v||v.id!==id)continue;
  v.age++;
  const ns=neighbors(i,w,h),prey=v.k===2?ns.filter(j=>a[j]?.k===1):[],empty=ns.filter(j=>!a[j]);
  let options=prey.length?prey:empty, moved=false;
  if(options.length){const j=options[r(options.length)];if(a[j]){eaten++;v.energy+=p.gain}a[j]=v;a[i]=null;moved=true;
   if(v.k===2)v.energy--;
   if(v.k===2&&v.energy<=0){a[j]=null;dead++;continue}
   if(v.age>=(v.k===1?p.fishBreed:p.sharkBreed)){
    a[i]=creature(v.k);v.age=0;if(v.k===1)fb++;else sb++;
   }
  }
  if(!moved&&v.k===2){v.energy--;if(v.energy<=0){a[i]=null;dead++}}
 }
 const after=count(a);
 ck(after[1]===before[1]+fb-eaten,"fish accounting");ck(after[2]===before[2]+sb-dead,"shark accounting");
 ck(after[1]+after[2]<=w*h,"capacity");ck(new Set(a.filter(Boolean).map(v=>v.id)).size===after[1]+after[2],"unique ids");
 ck(a.every(v=>!v||v.k===1||v.energy>0),"positive shark energy");
 return {fish:after[1],sharks:after[2],fb,sb,eaten,dead};
}
const p={fishBreed:3,sharkBreed:8,energy:4,gain:3};
let t=tank(5,5,1,1,1,p);t.a.fill(null);t.a[12]=t.creature(2);t.a[13]=t.creature(1); // RNG order may move fish first: use fixed order with shark first
t.r=n=>n-1;let f=tick(t);ck(f.eaten===1&&f.fish===0,"adjacent prey consumed");
t=tank(5,5,1,0,1,{...p,energy:1});f=tick(t);ck(f.dead===1&&f.sharks===0,"starvation");
t=tank(5,5,1,1,0,{...p,fishBreed:1});f=tick(t);ck(f.fb===1&&f.fish===2,"reproduction");
const hash=(h,n)=>Math.imul(h^n,16777619)>>>0;
function trial(seed,p,sharks=48){
 const t=tank(24,24,seed,192,sharks,p);let eaten=0,dead=0,fb=0,sb=0,fh=null,sh=null,h=2166136261,series=[];
 for(let k=1;k<=300;k++){const z=tick(t);eaten+=z.eaten;dead+=z.dead;fb+=z.fb;sb+=z.sb;if(!z.fish&&fh===null)fh=k;if(!z.sharks&&sh===null)sh=k;for(const v of t.a){h=hash(h,v?.k??0);h=hash(h,v?.age??0);h=hash(h,v?.energy??0);h=hash(h,v?.id??0)}if(k%25===0)series.push([k,z.fish,z.sharks]);}
 const [_,fish,remaining]=count(t.a);return {seed,fish,sharks:remaining,eaten,dead,fishBirths:fb,sharkBirths:sb,fishExtinction:fh,sharkExtinction:sh,trajectoryFingerprint:h.toString(16).padStart(8,"0"),series};
}
const regimes=[["low_gain",{...p,gain:1}],["baseline",p],["high_gain",{...p,gain:6}],["fish_only",p]];
const runs=regimes.map(([name,params])=>{let a=Array.from({length:12},(_,i)=>trial(i+1,params,name==="fish_only"?0:48));return {name,params,coexist:a.filter(v=>v.fish&&v.sharks).length,fishOnly:a.filter(v=>v.fish&&!v.sharks).length,sharkOnly:a.filter(v=>!v.fish&&v.sharks).length,empty:a.filter(v=>!v.fish&&!v.sharks).length,totalEaten:a.reduce((s,v)=>s+v.eaten,0),runs:a}});
const replay=trial(1,p);ck(JSON.stringify(replay)===JSON.stringify(runs[1].runs[0]),"seed replay");
return {status:"PASS",checks,grid:[24,24],steps:300,seeds:12,regimes:runs,scope:"uncoupled 2D reference baselines; asynchronous seeded Wa-Tor variant; noncryptographic replay fingerprint"};
}
console.log(JSON.stringify(run(),null,2));
