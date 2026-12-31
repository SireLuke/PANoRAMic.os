const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-017.html','utf8');
const nodes=Object.fromEntries(Array.from(html.matchAll(/id="([^"]+)"/g),m=>[m[1],{}]));
for(const m of html.matchAll(/<input [^>]*value="([0-9]+)" id="([^"]+)"/g))nodes[m[2]].value=m[1];
let draw;
const document={getElementById:id=>nodes[id],addEventListener:(_,fn)=>draw=fn};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
nodes.back.onclick();assert.equal(nodes.bias.textContent,'0.01000');
nodes.next.onclick();assert.equal(nodes.intercept.textContent,'0.598750');
nodes.base.onclick();assert.equal(nodes.sv.textContent,'0.0000');
for(let k=-40;k<=10;k++){
 nodes.s.value=k;draw();
 const arrivals=Array.from(nodes.packets.innerHTML.matchAll(/<strong>([.0-9]+)</g),m=>m[1]);
 assert.deepEqual(arrivals,['0.7450','0.7125','0.7800']);
}
nodes.bad.onclick();assert.match(nodes.decision.textContent,/Unresolved/);
nodes.good.onclick();assert.match(nodes.decision.textContent,/Separated/);
for(let k=0;k<=400;k++){
 nodes.e.value=k;draw();assert.equal(nodes.decision.textContent.startsWith('Separated'),k<=177);
}
assert.match(nodes.law.innerHTML,/0.832151/);
console.log('017 stand-in controls passed for 51 shifts and 401 error levels');
