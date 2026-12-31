const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-018.html','utf8');
const nodes=Object.fromEntries(Array.from(html.matchAll(/id="([^"]+)"/g),m=>[m[1],{}]));
for(const m of html.matchAll(/<input [^>]+>/g))nodes[m[0].match(/id="(\w+)"/)[1]].value=m[0].match(/value="(.*?)"/)[1];
nodes.r.value=.5;
let draw;
const document={getElementById:id=>nodes[id],addEventListener:(_,fn)=>draw=fn};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
nodes.same.onclick();assert.equal(nodes.ind.textContent,'Tie');
nodes.near.onclick();assert.match(nodes.verdict.textContent,/Unresolved/);
assert.equal(nodes.crit.textContent,'±0.001178');
nodes.clear.onclick();assert.match(nodes.verdict.textContent,/Distinct/);
nodes.a.value=0;nodes.b.value=5;nodes.n.value=0;draw();
assert.equal(nodes.ind.textContent,'91.72%');
for(let n=0;n<=8;n++){
 nodes.n.value=n;draw();
 assert(parseFloat(nodes.shared.textContent)<parseFloat(nodes.ind.textContent));
}
for(let i=0;i<=150;i++){
 nodes.e.value=i;draw();assert.equal(nodes.verdict.textContent.startsWith('Distinct'),i<=5);
}
const rows=fs.readFileSync(__dirname+'/crossover.txt','utf8').trim().split('\n').slice(1,13);
for(const row of rows){
 const t=row.split(' ').map(Number);nodes.r.value=t[0];draw();
 assert(nodes.table.innerHTML.includes('<tr>'+[1,5,7,2].map(i=>'<td>'+t[i].toFixed(i===1?2:5)+'</td>').join('')+'</tr>'));
}
console.log('Stand-in controls passed for 151 tolerances, 9 repeat counts and 12 physics rows');
