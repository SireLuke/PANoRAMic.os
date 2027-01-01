const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const els={},ctx={document:{getElementById:id=>els[id]??={value:0}}};
const html=fs.readFileSync('Janus-026.html','utf8');
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],ctx);
const data=JSON.parse(vm.runInNewContext('JSON.stringify(D)',ctx));
const signs=JSON.parse(fs.readFileSync('../025/signs.json','utf8'))[10000].signs;
const support=[];
for(let i=0;i<768;i++)if(signs[i]!==signs[i+1])support.push(i);
assert.deepEqual(data.ids,support);
const truth=ctx.rank(support);
const csv=fs.readFileSync('twins.csv','utf8').trim().split('\n').filter(s=>s.startsWith('10000,'));
for(let i=0;i<24;i++){
 const diff=csv[i].split(',').slice(3).map(s=>s.split(' ').map(Number));
 assert.deepEqual(data.twins[i],diff);
 assert.equal(truth%BigInt(data.primes[i]),BigInt(data.words[i]));
 els.slot.value=i;els.quota.value=i%7;els.pattern.value=(i*327)%6561;els.fault.value=i%16;
 ctx.render();
 assert.equal(els.score.textContent,(i%7<5?70:72)+' / 72');
}
let tests=0;
for(let m=0;m<6561;m+=27)for(let k=0;k<16;k++){
 const a=ctx.scenario(m,k);
 assert.equal(a.answer.x,truth);assert.equal(a.answer.i,a.changed);tests++;
}
console.log('24 local alternatives and',tests,'additional recovery cases passed in stand-ins');
