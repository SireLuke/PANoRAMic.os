const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync(__dirname+'/Janus-011.html','utf8');
const nodes={degree:{value:7},roll:{value:60},spin:{value:30},grid:{appendChild:b=>nodes[b.id]=b}};
let listener;
const svg={},document={
 getElementById:id=>nodes[id]??(nodes[id]={}),
 createElement:()=>({dataset:{},setAttribute(){}}),
 querySelector:()=>svg,addEventListener:(_,fn)=>listener=fn
};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
function check(k){
 assert.equal(Number(nodes.status.textContent.split(' ')[0]),k);
 assert.ok(!svg.innerHTML.includes('NaN'));
}
check(63);
for(let [degree,a,b,c] of [[4,24,24,24],[5,35,35,35],[6,48,48,48],[7,48,63,63],[8,48,80,78]]){
 nodes.degree.value=degree;nodes.reset.onclick();check(a);
 nodes.roll.value=30;nodes.all.onclick();check(b);
 nodes.roll.value=60;listener();check(c);
}
nodes.degree.value=4;nodes.reset.onclick();
for(let i=0;i<24;i++){
 let b=nodes['s'+i]; b.onclick();b.onclick();
}
check(0);
console.log('Stand-in controls passed. Eight-station repair, 15 rank cases and all-off checked.');
const misses=fs.readFileSync(__dirname+'/census.txt','utf8').split('\n').filter(s=>s.startsWith('Exception '));
assert.equal(misses.length,52);
let on=new Set();
for(const line of misses){
 const ids=new Set(line.split(' ').slice(1).map(Number));
 for(const i of on)if(!ids.has(i)){nodes['s'+i].onclick();nodes['s'+i].onclick()}
 for(const i of ids)if(!on.has(i))nodes['s'+i].onclick();
 check(22);on=ids;
}
console.log('Lab reproduced rank 22 for all 52 archived exceptions.');
