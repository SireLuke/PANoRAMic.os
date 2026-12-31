const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict")
const page=fs.readFileSync(__dirname+"/Janus-006.html","utf8")
const fields=Object.fromEntries(Array.from(page.matchAll(/ id="(\w+)"/g),m=>[m[1],{}]))
let cb
const ctx=vm.createContext({document:{getElementById:id=>fields[id]},requestAnimationFrame:f=>{cb=f;return 1},cancelAnimationFrame:()=>{cb=null}})
vm.runInContext(page.split("<script>")[1].split("</script>")[0],ctx)
const frame=vm.runInContext("frame",ctx)
for(let j=0;j<=1250;j++){
 const a=frame(j/1000),b=frame(-j/1000)
 for(let i=0;i<=400;i++){
  assert.equal(a.values[1][i],b.values[1][i])
  assert.equal(a.values[2][i],-b.values[2][i]||0)
  assert(Math.abs(a.values[1][i]+a.values[2][i]-a.values[0][i])<1e-14)
 }
 if(j>0)assert(a.later[0]<a.later[1])
 assert.equal(a.peak>0,j>=165)
}
const click=k=>fields[k].onclick()
const before=fields.even.innerHTML
click('swap');assert.equal(before,fields.even.innerHTML)
click('merge');assert.match(fields.evenText.textContent,/flat/)
click('cross');assert.match(fields.oddText.textContent,/zero/)
click('reset');click('play');cb(100);cb(150);assert.equal(fields.tv.textContent,'-0.740000')
click('play');assert.equal(cb,null)
fields.time.value=1249;fields.time.oninput();click('play');cb(50);cb(110)
assert.equal(fields.play.textContent,'Play')
for(const name of ['raw','even','odd'])assert(!/NaN|Infinity|undefined/.test(fields[name].innerHTML))
console.log('PASS 1251 mirror pairs × 401 spatial samples, controls and playback logic')
