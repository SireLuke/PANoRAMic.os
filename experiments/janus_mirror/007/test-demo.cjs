const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const page=fs.readFileSync(__dirname+'/Janus-007.html','utf8')
const nodes=Object.fromEntries([...page.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{value:0,selectedIndex:0,setAttribute(){},getContext(){return {createImageData:()=>({data:new Uint8ClampedArray(48*48*4)}),putImageData(){}}}}]))
nodes.gain.checked=true
nodes.frames.textContent=page.split('id="frames">')[1].split('</script>')[0]
let callback
const ctx=vm.createContext({document:{getElementById:k=>nodes[k]},setInterval:f=>{callback=f;return 1},clearInterval:()=>{callback=null}})
vm.runInContext(page.split('<script>')[1].split('</script>')[0],ctx)
const pulse=vm.runInContext('pulse',ctx),fields=vm.runInContext('fields',ctx)
for(let i=-300;i<=300;i++){
 const x=i/25
 assert(Math.abs(pulse(x,0)-6/Math.cosh(x)**2)<1e-12)
}
for(let i=0;i<=55;i++){
 nodes.time.value=i;nodes.time.oninput()
 const shape=nodes.even.innerHTML;nodes.swap.onclick()
 assert.equal(shape,nodes.even.innerHTML)
}
nodes.later.onclick();assert(nodes.center.textContent.includes('2.5748 / 5.7663'))
nodes.zero.onclick();nodes.gain.checked=false;nodes.gain.oninput()
assert(nodes.center.textContent.includes('6.0000 / 2.0000'))
nodes.flowTab.onclick()
for(let i=0;i<=20;i++){
 const a=fields(i,0),b=fields(i,1),c=fields(i,2),d=fields(i,3),e=fields(i,4)
 for(let j=0;j<2304;j++){
  assert(Math.abs(a.vis[j]-d.vis[j])<1e-12)
  assert(Math.abs(b.vis[j]-c.vis[j])<1e-12)
  assert(Math.abs(e.vis[j])<1e-12)
 }
 assert(Math.abs(a.coef+b.coef)<1e-12)
}
nodes.nf.onclick();for(let i=0;i<20;i++)callback()
assert.equal(callback,null);assert.equal(nodes.coef.textContent,'2.114891')
nodes.both.onclick();assert.equal(nodes.coef.textContent,'2.114891')
nodes.case.selectedIndex=1;nodes.case.oninput();assert.equal(nodes.coef.textContent,'-2.114891')
console.log('PASS KdV overlay, time reflection, 21 fluid frames, 4 sign cases, control and playback logic')
