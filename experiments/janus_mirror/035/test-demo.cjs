const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-035.html','utf8');
const fields=Object.fromEntries([...html.matchAll(/id="(\w+)"/g)].map(m=>[m[1],{value:0,checked:false}]));
const document={getElementById:id=>fields[id]};
const {mapPoint,inspect,all}=vm.runInNewContext(html.split('<script>')[1].split('</script>')[0]+';({mapPoint,inspect,all})',{document});
const receipt=JSON.parse(fs.readFileSync('evidence.json','utf8'));
let n=0;
for(const world of ['time','space'])for(let t=0;t<5;t++)for(const erased of [true,false]){
 fields.clock.value=t;fields.erase.checked=erased;fields[world].onclick();
 const ref=receipt[world+(erased&&t>=3?'_erased':Math.min(t,3))];
 const expected=t===2&&erased?'UNRESOLVED':ref.verdict;
 assert.equal(fields.result.textContent,expected);
 if(!(t===2&&erased))assert.equal(parseInt(fields.count.textContent),ref.feasible);
 n++;
}
assert.equal(all.length,24);
for(const p of all)assert.equal(inspect(p,3,false)[0],1);
const W=[1,-6,15,-20,15,-6,1];
for(let i=0;i<=32;i++)for(let j=0;j<=32;j++){
 fields.u.value=i;fields.v.value=j;fields.v.oninput();
 const [a,c]=mapPoint(i/32,j/32),b=c+3*a;
 for(let k=0;k<7;k++)for(let l=k+1;l<7;l++){
  const L=l-k+a*(l*W[k]-k*W[l])+b*(W[l]-W[k]);
  assert(L>=-1e-12);
 }
}
fields.change.checked=true;fields.change.onchange();
assert(fields.fiber.innerHTML.includes('Five edges'));
console.log(n,'deadline presets, 24 complete histories and 1089 map points PASS (Node stand-ins)');
