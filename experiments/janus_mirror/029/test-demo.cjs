const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-029.html','utf8'),nodes={};
for(const [,id] of html.matchAll(/id="(\w+)"/g))nodes[id]={};
nodes.sample.value='3';nodes.slider.value=3;nodes.source.value='c';
const ctx=vm.createContext({document:{getElementById:id=>nodes[id]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
assert.equal(vm.runInContext('JSON.stringify(data)',ctx),JSON.stringify(JSON.parse(fs.readFileSync('worlds.json'))));
for(let w=0;w<8;w++){
 nodes.sample.value=w;nodes.sample.onchange();
 for(let k=3;k<=16;k++){
   nodes.slider.value=k;nodes.slider.oninput();
   let labels,raw;
   for(const s of ['c','d','a']){
     nodes.source.value=s;nodes.source.onchange();
     assert.equal(nodes.answer.textContent,k===3||s==='a'&&k<15?'A fits. An outsider also fits.':s==='a'?'Only A fits.':'Both A and B are ruled out.');
     if(k>=15)assert.ok(nodes.full.textContent.startsWith('The raw reports identify '+s.toUpperCase()+'.'));
     if(s==='c'){labels=nodes.tiles.innerHTML;raw=nodes.values.innerHTML;}
     if(k===3||s==='d')assert.equal(nodes.tiles.innerHTML,labels);
     if(k===3)assert.equal(nodes.values.innerHTML,raw);
     if(k>3&&s==='d')assert.notEqual(nodes.values.innerHTML,raw);
   }
 }
}
for(const [id,n] of [['first',3],['four',4],['last',16]]){nodes[id].onclick();assert.equal(nodes.slider.value,n);}
console.log('336 window/world/depth states and three jumps PASS (Node stand-ins)');
