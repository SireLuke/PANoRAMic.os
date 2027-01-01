const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const els={},ctx={document:{getElementById:id=>els[id]??={value:0}}};
vm.runInNewContext(fs.readFileSync('Janus-023.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
let n=0;
for(let i=0;i<625;i++)for(let y=-4;y<=6;y++){
 [...'ABCD'].forEach((id,j)=>els[id].value=Math.floor(i/5**j)%5);
 els.Y.value=y;
 const [more,r]=ctx.render();
 if(more&&r)assert.ok(r[1]-r[0]<=2);
 n++;
}
console.log(n,'stand-in settings passed');
