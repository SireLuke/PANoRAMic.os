const vm=require("node:vm"),fs=require("node:fs"),assert=require("node:assert/strict")
const page=fs.readFileSync(__dirname+"/Janus-008.html","utf8")
const nodes=Object.fromEntries([...page.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{value:0,checked:false,setAttribute(){},getContext(){return {createImageData:()=>({data:new Uint8ClampedArray(288*288*4)}),putImageData(){}}}}]))
nodes.data.textContent=page.split('id="data">')[1].split('</script>')[0]
nodes.cut.value=2
const window={innerWidth:390,addEventListener(){}}
const ctx=vm.createContext({document:{getElementById:k=>nodes[k]},window})
vm.runInContext(page.split('<script>')[1].split('</script>')[0],ctx)
const truth=JSON.parse(fs.readFileSync(__dirname+'/results.json','utf8'))
for(let name of ['outward','inward','baseline','quiet']){
 nodes[name].onclick()
 for(let i=0;i<=40;i++){
  nodes.time.value=i;nodes.time.oninput()
  const row=truth.runs[name].history[i]
  for(let [el,field] of Object.entries({oh:'hidden',ev:'visible',total:'total',transfer:'transfer'}))
    assert(Math.abs(+nodes[el].textContent-row[field])<5.001e-6)
  assert(+nodes.floor.textContent<=+nodes.oh.textContent)
  assert(!/NaN|undefined|Infinity/.test(nodes.graph.innerHTML))
 }
 window.innerWidth=900
}
nodes.t1.onclick();nodes.reveal.onclick();nodes.full.onclick();nodes.raw.checked=true;nodes.raw.oninput()
const sample=vm.runInContext('sample',ctx)
for(const K of [2,16,17,18,19]){
 let u=0,v=0
 for(let i=0;i<64;i++)for(let j=0;j<64;j++){
  const x=i*Math.PI/32,y=j*Math.PI/32
  let a=sample(x,y,K,false,true),b=sample(x,y,K,true,true)
  assert(a===-sample(x,-y,K,false,true))
  assert(b===sample(x,-y,K,true,true))
  assert.equal(sample(x,y,K,true,false),0)
  u+=a*a/8192;v+=b*b/8192
 }
 assert(Math.abs(u-v)<1e-8)
 assert(Math.abs(u-(K<17?0:K<19?578:15063572/11449))<1e-8)
}
console.log('PASS 164 energy rows and five spatial filters. Stand-in controls only.')
