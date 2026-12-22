// Independent ternary-address census, reconstructed 2026-12-21.
function census(s) {
 const V=new Set(), E=new Set();
 for(let k=0;k<3**s;k++){
  let x=0,y=0,t=k;
  for(let i=0;i<s;i++){let d=t%3;t=Math.floor(t/3);if(d===1)x+=2**i;if(d===2)y+=2**i;}
  let v=[x+','+y,(x+1)+','+y,x+','+(y+1)];
  v.forEach(p=>V.add(p));
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)E.add([v[i],v[j]].sort().join('|'));
 }
 const A=new Map([...V].map(v=>[v,new Set()]));
 for(const e of E){let [a,b]=e.split('|');A.get(a).add(b);A.get(b).add(a);}
 let T=0;
 for(const [a,ns] of A)for(const b of ns)if(a<b)for(const c of ns)if(b<c&&A.get(b).has(c))T++;
 const d=[...A.values()].map(n=>n.size);
 return [s,V.size,E.size,T,[d.reduce((a,b)=>a+b,0),d.reduce((a,b)=>a+b*b+b,0),d.reduce((a,b)=>a+b**3+3*b*b,0)-6*T]];
}
const rows=Array.from({length:5},(_,s)=>census(s));
const expected=[[0,3,3,1,[6,18,54]],[1,6,9,4,[18,78,372]],[2,15,27,12,[54,258,1332]],[3,42,81,36,[162,798,4212]],[4,123,243,108,[486,2418,12852]]];
if(JSON.stringify(rows)!==JSON.stringify(expected))throw Error("census mismatch");
console.log(JSON.stringify(rows));
