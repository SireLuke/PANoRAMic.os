"use strict";
function run(){
  // Exact Q(phi): (a+b*phi)/d, phi^2=phi+1.
  const abs=x=>x<0n?-x:x;
  const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a};
  const q=(a,b=0n,d=1n)=>{a=BigInt(a);b=BigInt(b);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){a=-a;b=-b;d=-d}const g=gcd(gcd(a,b),d);return [a/g,b/g,d/g]};
  const add=([a,b,d],[c,e,f])=>q(a*f+c*d,b*f+e*d,d*f);
  const mul=([a,b,d],[c,e,f])=>q(a*c+b*e,a*e+b*c+b*e,d*f);
  const neg=([a,b,d])=>q(-a,-b,d);
  const sub=(a,b)=>add(a,neg(b));
  const eq=(a,b)=>a.every((x,i)=>x===b[i]);
  const vadd=(a,b)=>a.map((x,i)=>add(x,b[i]));
  const vsub=(a,b)=>a.map((x,i)=>sub(x,b[i]));
  const scale=(a,c)=>a.map(x=>mul(x,c));
  const veq=(a,b)=>a.every((x,i)=>eq(x,b[i]));
  const zero=Array.from({length:8},()=>q(0));
  const b=[q(1),q(-1),q(0,1),q(0,-1),q(1,1),q(-1,-1),q(-1,1),q(1,-1)];
  const mean=v=>mul(v.reduce(add,q(0)),q(1,0,8));
  const N=v=>scale(b,mean(v));
  const L=v=>vadd(scale(v,q(7,0,10)),scale(N(v),q(3,0,10)));
  const D=v=>vadd(scale(v,q(2,0,5)),scale(b,q(3,0,5)));
  const Li=w=>vsub(scale(w,q(10,0,7)),scale(N(w),q(30,0,49)));
  const Di=w=>scale(vsub(w,scale(b,q(3,0,5))),q(5,0,2));
  const p=scale(b,q(5,0,6)), s=scale(b,q(7,0,12));
  const pow=(a,k)=>{let t=q(1);for(let i=0;i<k;i++)t=mul(t,a);return t};
  const Ap=(v,k)=>scale(vadd(v,scale(N(v),q(3*k,0,7))),pow(q(7,0,25),k));
  const checks={};const check=(name,ok)=>{if(!ok)throw Error("FAIL "+name);checks[name]=(checks[name]??0)+1};
  check("mean_b_zero",eq(mean(b),q(0)));
  check("b_nonzero",!veq(b,zero));
  check("L_fixed_zero",veq(L(zero),zero));
  check("D_fixed_b",veq(D(b),b));
  check("cycle_L",veq(L(p),s));check("cycle_D",veq(D(s),p));
  check("norm_b_squared",eq(b.map(x=>mul(x,x)).reduce(add,q(0)),q(12,6)));
  // Euclidean contraction: c^2 = (.3)^2 ||N||^2, ||N||^2=(12+6phi)/8.
  // phi<5/3 since 5 < (7/3)^2. Therefore c^2 < 99/400 < (1-.7^2)^2.
  check("phi_upper_bound",45<49);
  check("strict_contraction_rational_bound",99*10000<2601*400);
  const basis=Array.from({length:8},(_,i)=>zero.map((_,j)=>q(i===j?1:0)));
  let seed=0x20261217;const next=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
  const vectors=[zero,b,...basis,...Array.from({length:128},()=>Array.from({length:8},()=>q((next()%19)-9,(next()%19)-9,1+next()%7)))];
  for(const v of vectors){
    check("nilpotence",veq(N(N(v)),zero));
    check("inverse_L_left",veq(Li(L(v)),v));check("inverse_L_right",veq(L(Li(v)),v));
    check("inverse_D_left",veq(Di(D(v)),v));check("inverse_D_right",veq(D(Di(v)),v));
    check("order_difference",veq(vsub(D(L(v)),L(D(v))),scale(b,q(9,0,50))));
    let l=v,d=v,dl=v,ld=v;
    for(let k=1;k<=8;k++){
      l=L(l);d=D(d);dl=D(L(dl));ld=L(D(ld));
      check("L_power",veq(l,scale(vadd(v,scale(N(v),q(3*k,0,7))),pow(q(7,0,10),k))));
      check("D_power",veq(d,vadd(b,scale(vsub(v,b),pow(q(2,0,5),k)))));
      check("DL_power",veq(dl,vadd(p,Ap(vsub(v,p),k))));
      check("LD_power",veq(ld,vadd(s,Ap(vsub(v,s),k))));
    }
  }
  const phi=(1+Math.sqrt(5))/2;
  const num=([a,b,d])=>(Number(a)+Number(b)*phi)/Number(d);
  const bn=b.map(num);
  const clip=v=>v.map(x=>Math.max(-1,Math.min(1,num(x))));
  const u=scale(b,q(3)),v=scale(b,q(4));
  check("clipping_inputs_distinct",!veq(u,v));
  check("L_exact_outputs_distinct",!veq(L(u),L(v)));
  check("D_exact_outputs_distinct",!veq(D(u),D(v)));
  check("L_clip_collision",clip(L(u)).every((x,i)=>x===clip(L(v))[i]));
  check("D_clip_collision",clip(D(u)).every((x,i)=>x===clip(D(v))[i]));
  const round=v=>v.map(x=>Math.round(num(x)*1000)/1000);
  const tiny=scale(basis[0],q(1,0,10000));
  check("quantization_exact_distinct",!veq(L(zero),L(tiny)));
  check("quantization_collision",round(L(zero)).every((x,i)=>x===round(L(tiny))[i]));
  let x=Array(8).fill(0),y=[1,0,0,0,0,0,0,0],first=null;
  for(let k=1;k<=128;k++){x=x.map((z,i)=>.4*z+.6*bn[i]);y=y.map((z,i)=>.4*z+.6*bn[i]);if(first===null&&x.every((z,i)=>z===y[i]))first=k}
  check("binary64_collision",first!==null);
  const c=.3*Math.sqrt((12+6*phi)/8),norm=(Math.sqrt(4*.7**2+c*c)+c)/2;
  check("numeric_norm_below_one",norm<1);
  return {status:"PASS",vectors:vectors.length,power_steps:8,checks,total:Object.values(checks).reduce((a,b)=>a+b,0),binary64_first_collision_step:first,operator_2_norm:norm,alternating_linear_2_norm:.4*norm,scope:"exact Q(phi) identities and bounded numeric controls; no biological or consciousness claim"};
}
console.log(JSON.stringify(run(), null, 2));
