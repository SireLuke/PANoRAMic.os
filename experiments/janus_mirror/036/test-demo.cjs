const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const ui={team:{selectedIndex:2},scale:{value:6},delta:{value:50}}
const document={getElementById:id=>ui[id]??={}}
vm.runInNewContext(fs.readFileSync('Janus-036.html','utf8').split('<script>')[1].split('</script>')[0],{document})
const original=ui.board.innerHTML
for(let t=0;t<3;t++)for(const anchor of [false,true]){
  ui.team.selectedIndex=t;ui.anchor.checked=anchor;ui.team.oninput()
  const old=ui.status.textContent
  assert(old.includes('· '+(anchor?[32768,8,1]:[65536,16,2])[t]+' possible'))
  ui.flip.onclick()
  assert.notEqual(ui.board.innerHTML,original)
  assert.equal(ui.status.textContent===old,!anchor)
  assert(ui.answer.textContent.endsWith(anchor&&t===2?'= 1.':'= unresolved.'))
  ui.flip.onclick()
}
for(let k=1;k<=10;k++)for(const span of [false,true]){
  ui.span.checked=span;ui.scale.value=k;ui.scale.oninput()
  let radius=0
  for(let m=1;m<=k;m++)radius+=span?2*(2**m-1):2
  assert(ui.cost.textContent.endsWith('nested '+radius+'ε'))
}
for(let p=0;p<100;p++){
  ui.delta.value=p;ui.delta.oninput()
  const d=p/100,w=(6-d)/(120+15*d)-(4-d)/(80+15*d)
  assert(ui.shape.textContent.endsWith(w.toFixed(7)))
  const s=D=>w>2*D/5000?'separated':'unresolved'
  assert.equal(ui.detect.textContent,p?'Local · '+s(10)+' / Nested · '+s(6):'Both alternatives have zero width.')
}
console.log('Node stand-ins PASS · 6 layouts with flips, 20 error settings, 100 shape settings')
