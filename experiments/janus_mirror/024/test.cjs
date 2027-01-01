const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const els={},ctx={document:{getElementById:id=>els[id]??={value:0}}};
vm.runInNewContext(fs.readFileSync('Janus-024.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
const samples=JSON.parse(fs.readFileSync('samples.json','utf8'));
const data=vm.runInNewContext('data',ctx);
const table=fs.readFileSync('scale.txt','utf8').split('\n').filter(s=>s.includes(' nested '));
for(let k=0;k<4;k++){
 assert.equal(data[k][2],samples[k].Z.map(v=>+v>0?'+':'-').join(''));
 let ok=0;
 for(let t=0;t<48;t++){
  const n=ctx.run(k,1,t,false);
  assert.equal(ctx.run(k,1,t,true),n);
  if(n===data[k][1])ok++;
 }
 assert.equal(ok,k===3?3:48);
 const expected=table[k].split(' nested ')[1].split(' ').map(Number);
 for(let t=0;t<8;t++)for(const s of [true,false])assert.equal(ctx.run(k,0,t,s),expected[t]);
}
console.log('448 stand-in settings passed');
