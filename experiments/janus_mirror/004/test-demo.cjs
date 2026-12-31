/* Stand-in controls. Cross-check UI math against rational Python reference. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const page=fs.readFileSync(__dirname+'/Janus-004.html','utf8')
const fields=Object.fromEntries([...page.matchAll(/ id="(\w+)"/g)].map(m=>[m[1],{setAttribute(){}}]))
const buttons=Array.from(page.matchAll(/<button>/g),()=>({setAttribute(){}}))
const document={getElementById:k=>fields[k],querySelectorAll:()=>buttons}
const window={innerWidth:360,addEventListener(){},requestAnimationFrame:f=>f()}
const ctx=vm.createContext({document,window})
vm.runInContext(page.split('<script>')[1].split('</script>')[0],ctx)
const expected=[.04,.017975,0,.018430343684,0]
for(let i=0;i<5;i++){
 buttons[i].onclick()
 assert.equal(Number(fields.distance.textContent),expected[i])
 assert.ok(!/NaN|undefined|Infinity/.test(fields.chart.innerHTML))
}
window.innerWidth=1100
const rows=JSON.parse(fs.readFileSync(__dirname+'/slider.json','utf8'))
let n=0
for(let [r,t,gap] of rows){
 fields.radius.value=r;fields.center.value=t;fields.center.oninput()
 assert.equal(Number(fields.distance.textContent),gap/1e12)
 assert.ok(!/NaN|undefined|Infinity/.test(fields.chart.innerHTML))
 n++
}
console.log('PASS · 5 presets and '+n+' rational-reference settings')
