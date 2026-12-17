function verify(){
 const assert=(x,m)=>{if(!x)throw Error(m)};
 function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
 function prime(n){if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d===0)return false;return true}
 function factor(n){let f=[];for(let p=2;p*p<=n;p++){let k=0;while(n%p===0){n/=p;k++}if(k)f.push([p,k])}if(n>1)f.push([n,1]);return f}
 function reduce(a,n){if(typeof a!=="bigint"||a<1n||!Number.isSafeInteger(n)||n<3)throw Error("domain");let d=4;for(let p=3;p<=n;p+=2)if(n%p===0){d=p;break}assert(n%d===0&&(d===4||prime(d)),"selector");return {b:a**BigInt(n/d),d,k:n/d}}
 function pow(a,n){let r=1n;while(n){if(n%2)r*=a;a*=a;n=Math.floor(n/2)}return r}
 let witnesses=0, gcdChecks=0, selectorHistogram={}, controls=0;
 for(let n=3;n<=256;n++)for(let a=1n;a<=16n;a++){let {b,d,k}=reduce(a,n);assert(k*d===n&&pow(b,d)===pow(a,n)&&b===pow(a,k),"power");let expected=factor(n).find(([p])=>p!==2)?.[0]??4;assert(d===expected,"canonical");for(let c=1n;c<=16n;c++){assert((gcd(a,c)===1n)===(gcd(b,c)===1n),"support");gcdChecks++}witnesses++;selectorHistogram[d]=(selectorHistogram[d]||0)+1}
 for(const [a,n] of [[0n,3],[-1n,3],[1n,2],[2n,3.5],[2n,NaN],[2,3]]){let rejected=false;try{reduce(a,n)}catch{rejected=true}assert(rejected,"invalid accepted");controls++}
 for(const [n,d] of [[6,3],[8,4],[10,5],[12,3],[14,7],[16,4],[18,3],[30,3],[49,7]]){assert(reduce(2n,n).d===d,"special");controls++}
 // Exhaustive exact factorization of Q, checked against independently enumerated roots of t^2-t+1 mod p.
 const bound=256, roots=new Map();let primeChecks=0;
 for(let p=2;p<=3*bound*bound;p++)if(prime(p)){let rs=[];if(p<=bound*2){for(let t=0;t<p;t++)if((t*t-t+1)%p===0)rs.push(t);assert(rs.length===(p===3?1:p%3===1?2:0),"root count");primeChecks++;}roots.set(p,rs)}
 let pairs=0, factors=0, split=0, ramified=0, noFactors=0, modularChecks=0, shared=0, maxQ=0;
 for(let a=1;a<=bound;a++)for(let b=1;b<=bound;b++)if(gcd(a,b)===1){pairs++;let q=a*a-a*b+b*b;maxQ=Math.max(maxQ,q);let fs=factor(q);if(!fs.length)noFactors++;let prod=1;assert(gcd(a+b,q)===gcd(a+b,3),"factor gcd");if(gcd(a+b,q)===3)shared++;
 for(const [p,e] of fs){factors++;prod*=p**e;assert(roots.has(p),"factor prime");assert(q%p**e===0&&q%p**(e+1)!==0,"valuation");assert(b%p!==0,"invertible b");if(p===3){assert(e===1&&(a+b)%3===0,"ramified");ramified++}else{assert(p%3===1,"split");split++}if(p<=bound*2){assert(roots.get(p).some(t=>(t*b-a)%p===0),"independent root");modularChecks++}}
 assert(prod===q,"factor product");}
 // bucket census by powered residue and divisibility mask; direct triples independent.
 const sigs=[[3,3,3],[3,3,4],[3,4,4],[4,4,4],[3,5,7],[5,7,11]];
 let cells=[],directTriples=0;
 for(const m of [9,27,7,13,19,31]){let p=m%3===0?3:m;for(const ex of sigs){let hist=ex.map(n=>{let h=Array.from({length:m},()=>[0,0]);for(let a=0;a<m;a++)h[Number(BigInt(a)**BigInt(n)%BigInt(m))][+(a%p===0)]++;return h});let counts=[0,0,0,0,0,0,0,0], direct=Array(8).fill(0);
 for(let i=0;i<m;i++)for(let j=0;j<m;j++)for(let mask=0;mask<8;mask++)counts[mask]+=hist[0][i][mask&1]*hist[1][j][(mask>>1)&1]*hist[2][(i+j)%m][(mask>>2)&1];
 let tab=ex.map(n=>Array.from({length:m},(_,a)=>Number(pow(BigInt(a),n)%BigInt(m))));
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)for(let c=0;c<m;c++){directTriples++;if((tab[0][a]+tab[1][b]-tab[2][c])%m===0)direct[+(a%p===0)+2*+(b%p===0)+4*+(c%p===0)]++}
 assert(counts.every((v,i)=>v===direct[i]),"mask census");assert(counts[1]>0&&tab[0][0]+tab[1][1]===tab[2][1],"negative control");cells.push({m,ex,counts,primitive:counts[0]+counts[1]+counts[2]+counts[4]})}}
 // Synthetic proof-dependency closure, NOT real Beal certification.
 const dag={bounded_search:[],height_bound:[],signature_coverage:[],other_cases:[],written_global:["bounded_search","height_bound","signature_coverage","other_cases"],lean_scope:[],lean_kernel:[],lean_statement_match:[],lean_global:["lean_scope","lean_kernel","lean_statement_match"],companion_claim:[]};
 const initial={bounded_search:true,height_bound:true,signature_coverage:true,other_cases:false,lean_scope:true,lean_kernel:true,lean_statement_match:true,companion_claim:false};
 function evaluate(state){let out={};for(const [k,ds] of Object.entries(dag))out[k]=ds.length?ds.every(d=>out[d]===true):state[k]===true;return out}
 // all truth assignments independent oracle: recursively collect necessary leaves
 function leaves(k){return dag[k].length?[...new Set(dag[k].flatMap(leaves))]:[k]}
 const keys=Object.keys(initial);let ledgerChecks=0;
 for(let bits=0;bits<2**keys.length;bits++){let state=Object.fromEntries(keys.map((k,i)=>[k,!!(bits&(1<<i))]));let actual=evaluate(state);for(const k of Object.keys(dag)){assert(actual[k]===leaves(k).every(l=>state[l]),"ledger");ledgerChecks++}}
 const before=evaluate({...initial,other_cases:true}),after=evaluate({...initial,other_cases:true,height_bound:false});assert(before.written_global&&!after.written_global&&after.bounded_search&&after.lean_global&&!after.companion_claim,"revocation");assert(!evaluate(initial).written_global,"missing case");
 return {reduction:{witnesses,gcdChecks,controls,selectorHistogram},splitPrime:{bound,pairs,factors,split,ramified,noFactors,modularChecks,primeChecks,shared,maxQ},residue:{directTriples,cells},ledger:{synthetic:true,assignments:2**keys.length,ledgerChecks,before,after,missingCase:evaluate(initial)}};
}
console.log(JSON.stringify(verify(), null, 2));
