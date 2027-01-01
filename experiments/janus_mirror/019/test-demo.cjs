// Stand-in DOM only. Recompute the chord from the filed field returns.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-019.html','utf8');
const nodes={};
for(const [,id,attrs] of html.matchAll(/ id="(\w+)"([^>]*)>/g)){
  nodes[id]={style:{},value: Number(attrs.match(/value="(\d+)"/)?.[1]||0)};
}
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],
                   {document:{getElementById:id=>nodes[id]}});
const rows=fs.readFileSync('fields.txt','utf8').trim().split('\n').map(row=>row.split(' ').map(Number));
const ticks=rows.filter(([n,r,w])=>n===2000&&r===120&&w!==96)
  .flatMap(row=>row.slice(3).filter(v=>v>300000000).slice(0,2)).sort((a,b)=>a-b);
const u=ticks.slice(1,-1).map(v=>(v-ticks[0])/(ticks[5]-ticks[0]));
const h=u.map(v=>v*(1-v)),x=u.map((v,i)=>v-h[i]/4);
let peak=0;
for(let i=0;i<2;i++)for(let j=i+1;j<3;j++)for(let k=j+1;k<4;k++){
  peak=Math.max(peak,h[j]-h[i]-(x[j]-x[i])*(h[k]-h[i])/(x[k]-x[i]));
}
let count=0;
for(let gap=-50;gap<=50;gap++){
  nodes.gap.value=gap;
  nodes.gap.oninput();
  for(const e of [0,100,200,300,420,1000,2500]){
    nodes.err.value=e;
    nodes.err.oninput();
    const r=Math.abs(gap)*peak/2000;
    assert.equal(nodes.limit.textContent,r.toFixed(8));
    assert.equal(nodes.half.textContent,(r/2).toFixed(8));
    assert.equal(nodes.answer.textContent,e/1e6>=r?'Equal paths fit':gap>0?'Positive gap':'Negative gap');
    assert(!/NaN|Infinity/.test(nodes.chart.innerHTML));
    count++;
  }
  nodes.hide.onclick();
  assert(nodes.err.value<=2500);
  assert.equal(nodes.answer.textContent,'Equal paths fit');
}
nodes.reset.onclick();
assert.equal(nodes.answer.textContent,'Positive gap');
nodes.merge.onclick();
assert.equal(nodes.answer.textContent,'Equal paths fit');
nodes.wrap.onclick();
assert.equal(nodes.entv.textContent,'50.00%');
nodes.ideal.onclick();
assert.equal(nodes.entv.textContent,'100.00%');
const rowsQ=fs.readFileSync('probes.txt','utf8').trim().split('\n').slice(3,-1);
for(const row of rowsQ){
  const [ang,v,a,b,c]=row.split(' ').map(Number);
  nodes.angle.value=Math.round(ang*180*8)/8;
  nodes.eta.value=v*100;
  nodes.eta.oninput();
  for(const [id,value] of [['ent',a],['prod',b],['seq',c]]){
    assert(Math.abs(parseFloat(nodes[id+'v'].textContent)-value*100)<.0051);
  }
}
console.log('Stand-in controls passed',count,'timing settings and',rowsQ.length,'phase rows');
