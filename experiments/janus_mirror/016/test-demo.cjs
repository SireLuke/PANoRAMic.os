const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-016.html','utf8');
const nodes=Object.fromEntries(Array.from(html.matchAll(/id="([^"]+)"/g),m=>[m[1],{style:{}}]));
for(const m of html.matchAll(/<input [^>]*id="([^"]+)"[^>]*value="([0-9]+)"/g))nodes[m[1]].value=m[2];
let draw;
const document={getElementById:id=>nodes[id],addEventListener:(_,fn)=>draw=fn};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
const check=(id,v)=>assert.equal(nodes[id].textContent,v);
check('guess','50.00%');check('bit','50.00%');check('ent','0.0000');
nodes.late.onclick();check('guess','87.50%');nodes.early.onclick();check('guess','50.00%');
nodes.sync.onclick();check('both','50.00%');check('ent','0.2500');
nodes.split.onclick();check('any','100.00%');check('ent','0.0000');
nodes.fine.onclick();assert.match(nodes.fit.textContent,/distinguishes/);
nodes.rough.onclick();assert.match(nodes.fit.textContent,/Ambiguous/);
for(let w=0;w<=24;w++)for(let d=0;d<24;d++){
 nodes.w.value=w;nodes.d.value=d;draw();
 const b=Math.max(0,w-d)+Math.max(0,w+d-24);
 check('both',(100*(b/24)).toFixed(2)+'%');check('any',(100*((2*w-b)/24)).toFixed(2)+'%');
}
nodes.c.value=0;draw();check('ent','0.0000');nodes.off.onclick();check('bit','50.00%');
console.log('016 stand-in controls passed including 600 schedules');
