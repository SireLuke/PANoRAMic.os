function run(){
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a};
function search(k){
 const N=1n<<BigInt(k), S=new Set([1n]);
 for(let b=2n;b**4n<N;b++)for(let p=b**4n;p<N;p*=b)S.add(p);
 const T=new Set(S);for(let b=1n;b**3n<N;b++)T.add(b**3n);
 const B=16777216, mask=B-1, seen=new Uint8Array(B), buckets=new Map();
 for(const t of T){const lo=Number(t&16777215n),hi=Number(t>>24n);seen[lo]=1;let a=buckets.get(lo);if(a===undefined)buckets.set(lo,hi);else if(typeof a==="number")buckets.set(lo,[a,hi]);else a.push(hi);}
 const s=[...S].sort((a,b)=>a<b?-1:a>b?1:0),l=s.map(t=>Number(t&16777215n)),h=s.map(t=>Number(t>>24n));let sums=0,diffs=0,primitive=0,pairs=0;
 function hit(lo,hi){const a=buckets.get(lo);return typeof a==="number"?a===hi:a!==undefined&&a.includes(hi)}
 for(let i=0;i<s.length;i++){const x=l[i],u=h[i];for(let j=i;j<s.length;j++){pairs++;let raw=x+l[j],lo=raw&mask;if(seen[lo]&&hit(lo,u+h[j]+(raw>=B?1:0))){sums++;if(gcd(s[i],s[j])===1n)primitive++}raw=l[j]-x;lo=raw&mask;if(seen[lo]&&hit(lo,h[j]-u-(raw<0?1:0))){diffs++;if(gcd(s[i],s[j])===1n)primitive++}}}
 return {k,S:S.size,T:T.size,pairs,sums,diffs,primitive};
}
function geometry(){
 const roots=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)for(const a of [-2,2])for(const b of [-2,2]){let r=Array(8).fill(0);r[i]=a;r[j]=b;roots.push(r)}
 for(let bits=0;bits<256;bits++){let r=Array.from({length:8},(_,i)=>bits&(1<<i)?-1:1);if(r.filter(x=>x<0).length%2===0)roots.push(r)}
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),idx=new Map(roots.map((r,i)=>[r.join(","),i])),groups=new Map();let ordered=0;
 for(const a of roots)for(const b of roots)if(dot(a,b)===-4){ordered++;const sum=a.map((v,i)=>v+b[i]),six=[a,b,sum,a.map(x=>-x),b.map(x=>-x),sum.map(x=>-x)].map(r=>idx.get(r.join(","))).sort((x,y)=>x-y);if(new Set(six).size!==6||six.includes(undefined))throw Error("root closure");groups.set(six.join(","),[a,b]);}
 let hist={},normChecks=0;for(const [a,b] of groups.values()){const n=roots.filter(r=>dot(r,a)===0&&dot(r,b)===0).length;hist[n]=(hist[n]||0)+1;for(let u=-3;u<=3;u++)for(let v=-3;v<=3;v++){let w=a.map((x,i)=>u*x+v*b[i]);if(dot(w,w)!==8*(u*u-u*v+v*v))throw Error("norm");normChecks++;}}
 return {roots:roots.length,ordered,subsystems:groups.size,complementHistogram:hist,normChecks}
}
function local(){
 let pairs=0,ramified=0,unramified=0,fail=0;
 for(let a=1;a<=256;a++)for(let b=1;b<=256;b++)if(gcd(BigInt(a),BigInt(b))===1n){pairs++;let n=a*a-a*b+b*b,v=0;while(n%3===0){n/=3;v++}const expected=(a+b)%3===0?1:0;if(v!==expected)fail++;if(expected)ramified++;else unramified++;}
 const signatures=[[3,3,3],[3,3,4],[3,4,4],[4,4,4],[3,5,7],[5,7,11]];
 const sieve=[];for(const m of [9,27,7,13,19,31]){const p=m%3===0?3:m;for(const e of signatures){const r=e.map(k=>Array.from({length:m},(_,a)=>Number(BigInt(a)**BigInt(k)%BigInt(m))));let primitive=0,allUnits=0,oneNonunit=0;for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++){if((r[0][a]+r[1][b]-r[2][c])%m!==0)continue;let z=Number(a%p===0)+Number(b%p===0)+Number(c%p===0);if(z>=2)continue;primitive++;if(z===0)allUnits++;else oneNonunit++;}sieve.push({m,e,primitive,allUnits,oneNonunit});}}
 return {bound:256,pairs,ramified,unramified,fail,sieve};
}
const result={search:[search(24),search(36),search(57)],geometry:geometry(),local:local()};
return result;
}
console.log(JSON.stringify(run(), null, 2));
