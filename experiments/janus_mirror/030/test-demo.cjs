const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync('Janus-030.html','utf8'),nodes={};
for(const [,id] of html.matchAll(/id="(\w+)"/g))nodes[id]={};
const sites=Array.from({length:8},(_,site)=>({dataset:{site},focus(){}}));
nodes.ring.querySelectorAll=()=>sites;nodes.gate.value='4';
const ctx=vm.createContext({document:{getElementById:id=>nodes[id]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
const [analyze,read]=vm.runInContext('[analyze,read]',ctx);
assert.equal(nodes.number.textContent,'8 of 32');
nodes.move.onclick();nodes.test.onclick();assert.equal(nodes.actions.textContent,'XXXXMMMX');
nodes.ordinary.onclick();assert.match(nodes.result.textContent,/detects memory/);
nodes.swap.onclick();assert.match(nodes.result.textContent,/separates the two/);
nodes.clear.onclick();for(const k of 'xms')nodes[k].onclick();
assert.equal(nodes.actions.textContent,'XMS');
sites[3].onclick();assert.equal(nodes.number.textContent,'1 of 32');
sites[3].onkeydown({key:'Enter',preventDefault(){}});assert.equal(nodes.number.textContent,'32 of 32');
let hidden=0;
for(let g=0;g<8;g++){
 nodes.gate.value=g;nodes.gate.onchange();nodes.blind.onclick();assert.equal(nodes.test.disabled,true);
 nodes.robust.onclick();assert.equal(nodes.script.textContent.length,g+4);
 for(let i=0;i<256;i++){
  const f=i.toString(2).padStart(8,'0'),[num,w]=analyze(g,f);
  const delta=[1,2,3].find(t=>f[(g+t)%8]!==f[(g+8-t)%8]);
  if(!delta){
    hidden++;assert.equal(w,null);
    assert.equal(num,[1,2,4,8].find(k=>f.slice(k)+f.slice(0,k)===f));
  }else{
    assert.equal(num,32);assert.equal(w.length,g+3+delta);
    assert.notEqual(read(g,f,w,'passive')[2],read(g,f,w,'body')[2]);
    assert.equal(read(g,f,w,'body')[2],read(g,f,w,'reader')[2]);
  }
 }
}
assert.equal(hidden,256);
console.log('Node stand-ins PASS, 2048 gate/mask pairs, 256 hidden, placement and reset controls');
