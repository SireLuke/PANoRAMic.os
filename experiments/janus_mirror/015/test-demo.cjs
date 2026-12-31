const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-015.html','utf8');
const nodes={p:{value:0},d:{value:0},e:{value:10}};
let update;
const document={getElementById:id=>nodes[id]??(nodes[id]={}),addEventListener:(_,fn)=>update=fn};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
assert.equal(nodes.ab.textContent,'50.00%');
nodes.demo.onclick();assert.equal(nodes.ab.textContent,'80.00%');
assert.equal(nodes.test.textContent,'71.88%');
nodes.blind.onclick();assert.equal(nodes.ab.textContent,'50.00%');
nodes.zero.onclick();assert.equal(nodes.single.value,.5);
for(let i=0;i<=400;i++){nodes.d.value=i;update();assert.equal(nodes.eligible.textContent,i<=187?2:i<=302?1:0)}
console.log('Stand-in checks passed');
