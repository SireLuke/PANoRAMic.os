// Logic replay with DOM stand-ins. Compute signals from the filed schedule.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync('Janus-021.html','utf8');
const r=JSON.parse(fs.readFileSync('schedule.json','utf8')).slice(0,3);
const nodes={};
for(const [,id] of html.matchAll(/ id="(\w+)"/g)) nodes[id]={setAttribute(k,v){this[k]=v}};
nodes.cause.value=4;nodes.twin.checked=false;nodes.bad.value=1;nodes.eps.value=10;
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{getElementById:id=>nodes[id]}});
const obs=r.map(o=>[1,o.line.indexOf(0)+1,(o.site.indexOf(0)+1)*o.sign,
 Number(o.site[0]===0),Number(o.site[0]===0)*o.sign,Number(o.site[0]===0)*o.sign]);
let count=0;
for(let c=0;c<5;c++)for(const twin of [false,true])for(let n=0;n<3;n++){
 nodes.cause.value=c;nodes.cause.onchange();
 nodes.twin.checked=twin;nodes.twin.onchange();
 nodes['step'+n].onclick();
 const expected=obs[0].slice(0,twin?6:5).filter((_,j)=>obs.slice(0,n+1).every(v=>v[j]===v[c])).length;
 assert.equal(parseInt(nodes.answer.textContent),expected);
 const tiles=[...nodes.panel.innerHTML.matchAll(/tile (\w*)">(\d+)</g)];
 assert.equal(tiles.length,24);
 const hot=tiles.filter(t=>t[1]);
 assert.equal(hot.length,Number(obs[n][c]!==0));
 if(hot.length) assert.equal((+hot[0][2]+1)*(hot[0][1]==='pos'?1:-1),obs[n][c]);
 count++;
}
const table=fs.readFileSync('extension.txt','utf8').trim().split('\n').slice(2);
let settings=0;
for(const row of table){
 const [f,a,b]=row.split(' ').map(Number);
 for(let t=0;t<=100;t++){
  nodes.bad.value=f;nodes.bad.oninput();nodes.eps.value=t;nodes.eps.oninput();
  assert.equal(nodes.first.textContent,a+' rounds');
  assert.equal(nodes.best.textContent,b+' rounds');
  assert.equal(nodes.err5.textContent,'±'+(t/20).toFixed(2));
  assert.equal(nodes.err4.textContent,'±'+(t/25).toFixed(2));
  settings++;
 }
}
console.log('Stand-in controls passed',count,'dissent settings and',settings,'planning settings');
