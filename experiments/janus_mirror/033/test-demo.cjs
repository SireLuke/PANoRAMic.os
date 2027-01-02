const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync('Janus-033.html','utf8');
const ids=Array.from(html.matchAll(/id="(\w+)"/g),r=>r[1]);
const cells=Object.fromEntries(ids.map(k=>[k,{value:'0'}]));
cells.world.value='shared';
const document={getElementById:id=>cells[id]};
const {run}=vm.runInNewContext(html.split('<script>')[1].split('</script>')[0]+';({run})',{document});
assert.equal(cells.lamps.textContent,'A is on · B is off');
const [A,B]=Object.values(JSON.parse(fs.readFileSync('dictionary.json','utf8'))).slice(0,2);
let n=0;
function check(w,i,j){
 cells.reset.onclick();
 for(const c of w)cells[c].onclick();
 assert.equal(cells.lamps.textContent,'A is '+(A[2][i]?'on':'off')+' · B is '+(B[2][j]?'on':'off'));
 n++;
 if(w.length<5)for(let k=0;k<4;k++)check(w+'abcd'[k],A[1][i][k],B[1][j][B[0].indexOf('nmkl'[k])]);
}
check('',0,0);
let m=0;
for(const world of ['copies','shared','leak'])for(let p=0;p<3;p++)for(let e=0;e<=9;e++){
 cells.world.value=world;cells.p.value=p;cells.err.value=e;
 cells.err.onchange();
 for(const adaptive of [true,false]){
   const q=run(world,p,e,adaptive);
   assert(q.data.length<=(adaptive?7:9));
   assert.equal(q.choice,world==='copies'?'isolated copies':'shared driver');
   assert(cells[adaptive?'atext':'ftext'].textContent.includes(q.choice));
   m++;
 }
}
console.log(n,'lamp histories and',m,'intervention runs PASS (Node stand-ins)');
