/* Compare lab decisions to the archived sets. Does not render a browser. */
const fs=require("node:fs"), vm=require("node:vm"), assert=require("node:assert/strict")
const page=fs.readFileSync(__dirname+"/Janus-005.html","utf8")
const record=JSON.parse(fs.readFileSync(__dirname+"/results.json","utf8"))
function controls(n){return Array.from({length:n},()=>({setAttribute(){}}))}
const tabs=controls(3),toggles=controls(3),sub=controls(7)
const fields=Object.fromEntries(Array.from(page.matchAll(/ id="(\w+)"/g),m=>[m[1],{}]))
fields.pick.querySelectorAll=()=>sub
const document={getElementById:id=>fields[id],querySelectorAll:q=>q==='nav button'?tabs:toggles}
const ctx=vm.createContext({document})
vm.runInContext(page.split('<script>')[1].split('</script>')[0],ctx)
const scenarios=['witness','unanimous','inconsistent']
for(let i=0;i<3;i++){
 tabs[i].onclick()
 for(let [j,name] of ['A','B','C','AB','AC','BC','ABC'].entries()){
  sub[j].onclick()
  const rows=record[scenarios[i]].sets[name]
  const n=rows.length
  assert.equal(parseInt(fields.title.textContent),n)
  assert.equal(fields.state.textContent,n==1?'UNIQUE':n==0?'INCONSISTENT':'UNRESOLVED')
  assert(!/NaN|undefined|Infinity/.test(fields.graph.innerHTML))
  const list=rows.map(p=>vm.runInContext('formula('+JSON.stringify(p)+')',ctx))
  for(const f of list)assert(fields.list.innerHTML.includes('>'+f+'</div>'))
 }
 for(const b of toggles)b.onclick()
 assert.equal(parseInt(fields.title.textContent),125)
}
console.log("PASS 21 nonempty subsets and 3 empty controls")
