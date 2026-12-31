const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-012.html','utf8');
let draw;
const nodes={g:{value:2},d:{value:4},budget:{value:1}};
const document={getElementById:id=>nodes[id]??(nodes[id]={selectedIndex:0}),addEventListener:(_,fn)=>draw=fn};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
for(const [k,label] of ['UNRESOLVED','TRUE','FALSE','INCONSISTENT'].entries()){
 nodes.obs.selectedIndex=k;draw();assert.ok(nodes.answer.textContent.startsWith(label));
}
nodes.obs.selectedIndex=0;
for(const g of [.5,1,2])for(let d=0;d<=70;d++){
 nodes.g.value=g;nodes.d.value=d;draw();
 assert.equal(nodes.answer.textContent.startsWith('TRUE'),d<({0.5:Infinity,1:60,2:4})[g]);
 assert.ok(!nodes.plot.innerHTML.includes('NaN'));
}
for(let roots=0;roots<2;roots++)for(let k=0;k<3;k++)for(let i=0;i<4;i++){
 nodes.source.selectedIndex=roots;nodes.budget.value=k;nodes.new.selectedIndex=i;draw();
 const n=[roots?23:1,1,0];if(i)n[i-1]+=i===3?3:1;
 const a=n.map((c,j)=>n[0]+n[1]+n[2]-c<=k?'ABC'[j]:'').filter(Boolean);
 assert.equal(nodes.decision.textContent,a.length?(a.length===1?'UNIQUE':'UNRESOLVED')+' · '+a.join(' or '):'INCONSISTENT');
}
console.log('PASS: 4 interval labels, 213 depth cases and 24 provenance settings (Node stand-ins).');
