const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const doc=fs.readFileSync("Janus-027.html","utf8");
const items=Object.fromEntries(["sample","mode","tracks","counts","matrix","why","result"].map(x=>[x,{}]));
const ctx=vm.createContext({document:{getElementById:id=>items[id]}});
items.sample.value=3;items.mode.value="none";
vm.runInContext(doc.split("<script>")[1].split("</script>")[0],ctx);
assert.equal(vm.runInContext("JSON.stringify(samples)",ctx),JSON.stringify(JSON.parse(fs.readFileSync("disputes.json"))));
for(let i=0;i<8;i++){
 items.sample.value=i;items.sample.onchange();
 for(const [key,want] of Object.entries({none:"Unresolved · A and B",copy:"Unresolved · A and B",a:"Only A fits",b:"Only B fits"})){
   items.mode.value=key;items.mode.onchange();
   assert.equal(items.result.textContent,want);
   assert.equal(items.matrix.innerHTML.split('×').length-1,key.length===1?3:2);
   assert.equal(items.tracks.innerHTML.split('<path').length-1,2);
 }
}
console.log("8 disputes x 4 evidence settings PASS (Node stand-ins)");
