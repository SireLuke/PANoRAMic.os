const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-009.html','utf8');
const controls={cut:{value:'8'},spacing:{selectedIndex:0},err:{value:'10'},answer:{},gain:{}};
const svg={};
let draw;
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{
  getElementById:id=>controls[id],querySelector:()=>svg,addEventListener:(_,fn)=>draw=fn
}});
assert.match(controls.answer.textContent,/0\.02$/);
assert.match(controls.gain.textContent,/5\.85/);
assert.ok(!svg.innerHTML.includes('NaN'));
controls.spacing.selectedIndex=1;
controls.err.value='200';
draw();
assert.match(controls.gain.textContent,/Blind/);
assert.match(controls.answer.textContent,/No guaranteed/);
console.log('Stand-in controls PASS');
