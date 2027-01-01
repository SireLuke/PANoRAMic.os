const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const src=fs.readFileSync('Janus-022.html','utf8');
const els=Object.fromEntries([...src.matchAll(/id="(\w+)"/g)].map(m=>[m[1],{value:0}]));
const ctx={document:{getElementById:id=>els[id]}};
vm.runInNewContext(src.split('<script>')[1].split('</script>')[0],ctx);
for(const k of ['flip','bad','wire','split'])for(let n=0;n<=21;n++){
 els.case.value=k;els.copies.value=n;els.copies.oninput();
 const z=ctx.experiment(k,n);
 assert.equal(z.roots===z.s,!['wire','split'].includes(k));
 assert.equal(z.all,k==='bad'?Math.sign(1-n):z.roots);
 assert.ok(els.vote.textContent.endsWith(z.s===1?'+':'−'));
}
for(let m=0;m<3;m++)for(let j=0;j<2;j++){
 els.miss.value=m;els.lie.value=j;els.lie.oninput();
 const v=ctx.schedule(m,j);
 assert.equal(v.rows.length,m===2&&j===1?10:12+m+j);
 assert.equal(els.used.textContent,v.rows.length);
 assert.ok(Math.min(...v.counts)>=2*v.left+1);
}
console.log('88 origin and 6 feedback settings passed using stand-ins');
