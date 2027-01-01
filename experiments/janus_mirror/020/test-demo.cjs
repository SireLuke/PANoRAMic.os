// Run the offline logic against stand-ins. No browser rendering implied.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-020.html','utf8');
const nodes={};
for(const [,id] of html.matchAll(/ id="(\w+)"/g)){
 nodes[id]={style:{},setAttribute(k,v){this[k]=v}};
}
nodes.err.value=95; nodes.depth.value=6; nodes.power.value=0;
const context=vm.createContext({document:{getElementById:id=>nodes[id]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],context);
assert.equal(nodes.answer.textContent,'No common timeline');
const rows=fs.readFileSync('regions.txt','utf8').split('\n').slice(0,16);
for(const row of rows){
 const [ratio,id,,vertices]=row.split(' '),[a,b=1]=ratio.split('/').map(Number);
 nodes.err.value=Math.round(100*a/b);
 nodes.err.onchange();nodes[id].onclick();
 assert.equal(nodes.answer.textContent,+vertices===0?'No common timeline':+vertices===1?'One timeline':'Shared timelines');
 assert(!/NaN|Infinity/.test(nodes.map.innerHTML));
 assert.equal(nodes[id]['aria-pressed'],'true');
}
nodes.external.onclick();assert.equal(nodes.display.textContent,'0.416667');
nodes.self.onclick();assert.equal(nodes.truth.textContent,'0.581139');assert.equal(nodes.display.textContent,'0.500000');
const depths=fs.readFileSync('depth.txt','utf8').trim().split('\n').slice(1,13);
for(const row of depths){
 const [d,n,l,r,prop,s,t]=row.split(' ').map(Number);
 nodes.depth.value=d; nodes.depth.oninput();
 for(const [p,a,b] of [[0,l,r],[1,prop,prop],[2,s,t]]){
  nodes.power.value=p; nodes.power.onchange();
  assert(Math.abs(parseFloat(nodes.lp.textContent)-a)<.000051);
  assert(Math.abs(parseFloat(nodes.rp.textContent)-b)<.000051);
  assert(!/NaN|Infinity/.test(nodes.curve.innerHTML));
  if(p>0)assert(nodes.comment.textContent.includes('same worst-case'));
 }
}
console.log('Stand-in controls passed for 16 panel settings, 2 midpoint sources and 36 recursion settings');
