import assert from "node:assert/strict";
import fs from "node:fs";
import { transportHistory, QuaternionSU2Backend } from "../../modules/naht/src/index.ts";
const data=JSON.parse(fs.readFileSync(new URL("./results.json",import.meta.url),"utf8"));
const backend=new QuaternionSU2Backend();
const axes={A:[1,0,0],B:[0,1,0]};
let n=0,maxError=0;
for(const {word,images} of data.path.exactEndpoints)for(let i=0;i<3;i++){
 const channels=[0,0,0];channels[i]=1;
 const steps=[...word].map((c,j)=>({id:c+":"+j,pathLength:1,rotationAxis:axes[c],angleRadians:Math.PI/2}));
 const out=transportHistory({frameId:"synthetic-probe",channels},steps,backend);
 const e=Math.hypot(...out.finalState.channels.map((x,k)=>x-images[i][k]));maxError=Math.max(maxError,e);assert.ok(e<1e-12);
 assert.equal(out.history.length,steps.length);
 for(let j=0;j<steps.length;j++){assert.equal(out.history[j].stepId,steps[j].id);assert.ok(Math.abs(out.history[j].normAfterTransport-1)<1e-12);assert.ok(Math.abs(out.history[j].couplingNormDelta)<1e-12);}
 n++;
}
console.log(JSON.stringify({status:"PASS",pathsTimesProbes:n,maxError}));
