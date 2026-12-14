"use strict";
// VERA-TENSOR-001. Synthetic evidence-demand span model, not production memory.
const experiment = function experiment(){
 const sites=["A","B","C","D","E","F","G","H"];
 const train=[{group:["A","D","G"],weight:6},{group:["B","E","H"],weight:6},{group:["C","F"],weight:5},{group:["D","G"],weight:3},{group:["B","H"],weight:2},{group:["C","D","F"],weight:1}];
 const heldout=[{group:["A","B"],weight:5},{group:["D","E"],weight:4},{group:["G","H"],weight:4},{group:["C","F"],weight:2}];
 const matched=[{group:["A","G"],weight:2},{group:["B","H"],weight:2},{group:["D","G","C"],weight:2}];
 function cost(order,demands){
  if(order.length!==sites.length||new Set(order).size!==sites.length||!sites.every(x=>order.includes(x)))throw Error("invalid site permutation");
  const p=Object.fromEntries(order.map((x,i)=>[x,i]));
  return demands.reduce((sum,{group,weight})=>{
   if(!Number.isInteger(weight)||weight<1||group.length<2||new Set(group).size!==group.length||!group.every(x=>sites.includes(x)))throw Error("invalid demand");
   const g=group.map(x=>p[x]);return sum+weight*(Math.max(...g)-Math.min(...g));
  },0);
 }
 function cutCost(order,demands){
  let sum=0;
  for(let cut=1;cut<order.length;cut++){
   const left=new Set(order.slice(0,cut));
   for(const {group,weight} of demands)if(group.some(x=>left.has(x))&&group.some(x=>!left.has(x)))sum+=weight;
  }
  return sum;
 }
 function* permutations(a,start=0){
  if(start===a.length){yield a.slice();return}
  for(let i=start;i<a.length;i++){[a[i],a[start]]=[a[start],a[i]];yield*permutations(a,start+1);[a[i],a[start]]=[a[start],a[i]]}
 }
 function run(){
  let best=null,worst=0,sum=0,count=0,ties=0,hmin=Infinity,hmax=0;
  const baseline=sites.slice();
  for(const order of permutations(sites.slice())){
   const c=cost(order,train);
   if(c!==cutCost(order,train))throw Error("cut parity");
   count++;sum+=c;worst=Math.max(worst,c);
   if(best===null||c<best.train){best={order,train:c};ties=1;hmin=cost(order,heldout);hmax=hmin;}
   else if(c===best.train){ties++;const h=cost(order,heldout);hmin=Math.min(hmin,h);hmax=Math.max(hmax,h);if(order.join("")<best.order.join(""))best={order,train:c};}
  }
  const score=order=>({train:cost(order,train),heldout:cost(order,heldout),matched:cost(order,matched)});
  return {schema:"pan.vera.evidence-span/v1",sites,train,heldout,matched,permutations:count,trainingOptima:ties,baseline:{order:baseline,...score(baseline)},optimized:{order:best.order,...score(best.order)},trainingUniformMean:sum/count,trainingWorst:worst,heldoutRangeAmongTrainingOptima:[hmin,hmax],trainingCutParity:count};
 }
 return {run,cost,cutCost,sites};
};
const verify = function verify(api,r){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 assert(r.permutations===40320&&r.trainingCutParity===40320,"census");
 assert(r.trainingOptima===32&&r.optimized.train===36&&r.baseline.train===111,"training fixture");
 assert(r.optimized.order.join("")==="AGDCFBHE","deterministic tie break");
 assert(r.baseline.heldout===19&&r.optimized.heldout===67,"shifted control");
 assert(r.heldoutRangeAmongTrainingOptima[0]===39&&r.heldoutRangeAmongTrainingOptima[1]===69,"all optima control");
 assert(r.baseline.matched===32&&r.optimized.matched===8,"matched control");
 assert(r.trainingUniformMean===88.5&&r.trainingWorst===123,"uniform distribution");
 const q=[{group:["A","H"],weight:2},{group:["A","C","E"],weight:3}];
 assert(api.cost(api.sites,q)===26&&api.cutCost(api.sites,q)===26,"hand-calculated cut fixture");
 assert(api.cost(api.sites.slice().reverse(),q)===26,"reflection");
 for(const [order,demands] of [[["A"],q],[api.sites,[{group:["A","A"],weight:1}]],[api.sites,[{group:["A","H"],weight:-1}]]]){
  let rejected=false;try{api.cost(order,demands)}catch{rejected=true}assert(rejected,"invalid input");
 }
 return "PASS: census, parity, fixed fixtures, reflection, 3 invalid controls";
};
if(typeof module!=="undefined"){module.exports={experiment,verify};if(require.main===module){const api=experiment(),result=api.run();console.error(verify(api,result));console.log(JSON.stringify(result,null,2));}}
