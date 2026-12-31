// Test the standalone page logic under Node with small DOM stand-ins. No rendering.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const page=fs.readFileSync(__dirname+'/Janus-003.html','utf8')
const fields=Object.fromEntries([...page.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{style:{}}]))
const buttons=Array.from(page.matchAll(/<button>/g),()=>({setAttribute(){}}))
const document={getElementById:k=>fields[k],querySelectorAll:()=>buttons}
vm.runInNewContext(page.split('<script>')[1].split('</script>')[0],{document});
const count=()=>parseInt(fields.count.textContent)
assert.equal(count(),1)
assert.equal(buttons.length,6)
for(let [i,n] of [125,1,7,1,2,0].entries()){
 buttons[i].onclick()
 assert.equal(count(),n)
 assert.equal(fields.graph.innerHTML.includes('NaN'),false)
}
buttons[1].onclick()
let checks=0
for(let k=0;k<=100;k++){
 fields.t.value=k
 for(let r of [0,8,32]){
  fields.eps.value=r
  fields.t.oninput()
  let n=0
  for(let i=0;i<125;i++){
   let p=Math.floor(i/25)-2,q=Math.floor(i/5)%5-2,s=i%5-2
   if(1024*Math.abs((s*k+q*100)*k+p*10000)<=r*10000)n++
  }
  // For r=32, there may be other compatible odd triples. Count by brute force.
  let m=0
  for(let a of [-2,-1,1,2])for(let b=-2;b<=2;b++)for(let f=-2;f<=2;f++){
   if(Math.max(Math.abs(1/(16*a)-1/32),Math.abs(b/(16*a*a)),Math.abs((6*b*b-5*a*f)/(32*a**4)))<=r/1024)m++
  }
  assert.equal(count(),n*m)
  checks++
 }
}
console.log('PASS • 6 presets and '+checks+' slider configurations')
