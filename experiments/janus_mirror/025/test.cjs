const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const els={},values={start:10000,teams:1,depth:1,budget:97,loss:8};
const ctx={document:{getElementById:id=>els[id]??={value:values[id]??0,checked:false}}};
vm.runInNewContext(fs.readFileSync('Janus-025.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
const grid=JSON.parse(fs.readFileSync('signs.json','utf8'));
assert.equal(vm.runInNewContext('JSON.stringify(table)',ctx),JSON.stringify(grid));
const receipt=fs.readFileSync('observers.txt','utf8').trim().split('\n');
const memory=fs.readFileSync('compress.txt','utf8').trim().split('\n');
let tests=0;
Object.entries(grid).forEach(([t,{total,signs}],i)=>{
 els.start.value=t;
 for(const k of [8,1]){
  const [_,hits,finish]=receipt[3*i+(k===8?1:2)].match(/at 97 (\d+) first exhaustion samples (\d+)/);
  els.teams.value=k;
  for(const step of [8,4,2,1])for(const flip of [true,false]){
   els.depth.value=step;els.flip.checked=flip;els.budget.value=97;ctx.update();
   if(step===1)assert.equal(els.found.textContent,+hits);
   els.stop.onclick();
   if(step===1){
    assert.equal(els.found.textContent,total);
    assert.equal(els.positions.textContent,+finish);
   }
   assert.ok(els.positions.textContent<=768/step+1);
   tests++;
  }
 }
 for(let loss=0;loss<=8;loss++)for(const extra of [true,false]){
  const r=ctx.restore(signs,loss,extra);
  assert.equal(r.ok,!extra||!loss);
  assert.equal(r.b,+memory[i+1].match(/per observer (\d+)/)[1]);tests++;
 }
});
console.log(tests,'stand-in schedule and memory cases passed');
