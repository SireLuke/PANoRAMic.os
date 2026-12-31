const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-014.html','utf8');
const nodes={},document={getElementById:id=>nodes[id]??(nodes[id]={})};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,atob});
for(let i=0;i<=60;i++){
 nodes.step.oninput({target:{value:i}});
 assert.equal(nodes.read.textContent,(i*.008).toFixed(3));
 assert.ok(nodes.where.textContent.endsWith(i<27?'outside':'inside'));
 for(const id of ['probe','pair']){
  assert.ok(!nodes[id].innerHTML.includes('NaN'));
  assert.equal(nodes[id].innerHTML.split('<polyline').length,3);
 }
}
for(const [key,n] of [['start',0],['cross',26],['end',60]]){
 nodes[key].onclick();assert.equal(nodes.step.value,n);
}
console.log('61 display times and three presets passed with Node stand-ins.');
