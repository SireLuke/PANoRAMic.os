const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const script=fs.readFileSync('Janus-032.html','utf8').split('<script>')[1].split('</script>')[0];
const document={getElementById(id){return this[id]??={};}};
const {patterns,solve,draw}=vm.runInNewContext(script+';({patterns,solve,draw})',{document});
assert.equal(patterns.length,24);
let n=0;
for(const [i,p] of patterns.entries())for(let g=-5;g<=5;g++){
 const q=solve(i,g);
 document.order.value=p;
 document.gain.value=g;
 draw();
 assert.equal(q.known.length,g?1:24);
 assert.equal(q.both.length,g?1:24);
 assert(q.both.includes(p)&&q.known.includes(p)&&q.unknown.includes(p));
 assert(q.recovered===g);
 assert.equal(document.grid.innerHTML.match(/class="match"/g).length,g?1:24);
 assert.equal(document.result.textContent,g?'Order '+p+' · gain '+g:'All 24 orders fit. Gain is zero.');
 ++n;
}
document.twins.onclick();
assert(document.one.textContent.includes('Reading 76'));
assert(document.two.textContent.includes('(2, 2)'));
document.alt.onclick();
assert(document.one.textContent.includes('Reading 76'));
assert(document.two.textContent.includes('(1, 9)'));
document.zero.onclick();
assert(document.result.textContent.includes('24 orders'));
console.log(n,'settings and three presets PASS (Node stand-ins)');
