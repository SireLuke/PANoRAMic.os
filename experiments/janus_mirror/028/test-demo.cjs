const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-028.html','utf8'),nodes={};
for(const [,id] of html.matchAll(/id="(\w+)"/g)) nodes[id]={};
nodes.mode.value='separate';nodes.copies.value=1;
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{getElementById:id=>nodes[id]}});
for(const [mode,a,b] of [['separate',2,1],['shared',1,1],['one',1,1],['lost',0,0]]){
 nodes.mode.value=mode;nodes.mode.onchange();
 for(let i=1;i<=1000;i++){
  nodes.copies.value=i;nodes.copies.oninput();
  assert.equal(nodes.costA.textContent,'If A is true · '+a);
  assert.equal(nodes.costB.textContent,'If B is true · '+b);
  assert.equal(nodes.verdict.textContent,a===2?'Only B fits':'Unresolved · A or B');
 }
}
console.log('4 archive settings x 1000 copy counts PASS (Node stand-ins)');
