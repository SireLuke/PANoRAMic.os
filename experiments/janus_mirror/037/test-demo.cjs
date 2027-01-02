const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict')
const ui={preset:{selectedIndex:1},depth:{value:1}},ctx={document:{getElementById:id=>ui[id]??={}}}
vm.runInNewContext(fs.readFileSync('Janus-037.html','utf8').split('<script>')[1].split('</script>')[0],ctx)
const saved=JSON.parse(fs.readFileSync('evidence.json','utf8')).cases
const results=[]
for(const [k,item] of saved.entries()){
  ui.preset.selectedIndex=k
  ui.preset.onchange()
  const y=item.anchors.map(a=>a[1])
  assert.equal(+ui.level.value,y.at(-1))
  const [U,bad]=ctx.calc(k,y,true)
  assert.equal(JSON.stringify(U),JSON.stringify(item.support.map(a=>a.map(Number))))
  assert.equal(bad,item.forced_exclusions[0]??-1)
  for(let val=0;val<=20;val++)for(const allow of [false,true]){
    ui.level.value=val
    ui.fault.checked=allow
    ui.level.oninput()
    y[y.length-1]=val
    const [sets,index]=ctx.calc(k,y,allow)
    assert.equal(ui.answer.textContent==='Inconsistent record',sets.length===0)
    assert.equal(ui.readings.innerHTML.includes('forced'),index>=0)
    results.push([k,val,Number(allow),sets,index])
  }
}
for(let d=0;d<=6;d++){
  ui.depth.value=d;ui.depth.oninput()
  assert(ui.copies.textContent.includes((2+3**d)+' ballots'))
}
for(const extra of [false,true]){
  ui.remote.checked=extra;ui.remote.oninput()
  assert(ui.bound.textContent.endsWith(extra?'0.5':'6.5'))
}
if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(results))
console.log('Node controls PASS · 9 examples, 378 anchor settings, 7 depths and 2 remote settings')
