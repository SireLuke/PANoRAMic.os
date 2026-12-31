const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-010.html','utf8');
const c={phase:{value:120},mode:{value:8},err:{value:30},choose:{},read:{},result:{}};
const svg={};
let draw;
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{
  getElementById:id=>c[id],querySelector:()=>svg,addEventListener:(_,fn)=>draw=fn
}});
assert.match(c.read.textContent,/gap 0.00/);
assert.match(c.result.textContent,/can overlap.*π\/16 separates/);
c.choose.onclick();
assert.match(c.read.textContent,/0.40 and 1.60.*gap 1.20/);
assert.ok(!svg.innerHTML.includes('NaN'));
c.err.value=71;
draw();
assert.match(c.result.textContent,/Abstain/);
console.log('Stand-in controls PASS');
