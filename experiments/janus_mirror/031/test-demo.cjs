const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm');
const html=fs.readFileSync('Janus-031.html','utf8'),nodes={};
for(const [,id] of html.matchAll(/id="(\w+)"/g))nodes[id]={value:0};
const ctx=vm.createContext({document:{getElementById:id=>nodes[id]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
const measure=vm.runInContext('measure',ctx);
nodes.leak.onclick();assert.deepEqual([...measure('cfcecfcfc',3,2,0,3)],[20,28,39,54,71]);
nodes.clean.onclick();assert.equal(nodes.alpha.textContent,3);
nodes.trap.onclick();assert.equal(nodes.alpha.textContent,5);assert.match(nodes.verdict.textContent,/bias/);
let n=0;
for(let a=-6;a<=6;a++) for(let s=-4;s<=4;s++) for(let t=-4;t<=4;t++) for(let d=-5;d<=5;d++){
 nodes.a.value=a;nodes.s.value=s;nodes.t.value=t;nodes.d.value=d;nodes.a.oninput();
 assert.equal(nodes.alpha.textContent,a+t);assert.equal(nodes.sigma.textContent,s);
 const got=[...nodes.short.innerHTML.matchAll(/<td>([-.0-9]+)<\/td>/g)].map(m=>+m[1]);
 assert.deepEqual(got,[a+t+s,a+t+2*s,a+t+s/2,a+t+s]);
 assert.deepEqual([...measure('cfcecfcfc',a,s,t,d)],[...measure('cfcecfcfc',a+t,s,0,d)]);
 n++;
}
console.log(n,'slider combinations and three presets PASS (Node stand-ins)');
