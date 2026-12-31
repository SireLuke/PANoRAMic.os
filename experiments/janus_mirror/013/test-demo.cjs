const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/Janus-013.html','utf8');
const controls={},document={getElementById:id=>controls[id]??(controls[id]={})};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document,atob});
for(let i=0;i<=70;i++){
 controls.slider.oninput({target:{value:i}});
 assert.equal(controls.time.textContent,(.002*i).toFixed(3));
 assert.ok(!controls.lines.innerHTML.includes('NaN'));
 assert.equal(controls.lines.innerHTML.split('<polyline').length,4);
}
for(const [name,t] of [['reset',0],['mid',20],['end',70]]){
 controls[name].onclick();assert.equal(controls.slider.value,t);
}
console.log('71 frames and three presets passed with stand-in controls.');
