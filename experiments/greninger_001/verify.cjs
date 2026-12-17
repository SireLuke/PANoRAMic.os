"use strict";
function run(){
const rad=Math.PI/180,deg=180/Math.PI, checks={};
const check=(k,v)=>{if(!v)throw Error(k);checks[k]=(checks[k]||0)+1};
function forward(g,d,D){
 if(!Number.isFinite(D)||D<=0||!Number.isFinite(g)||!Number.isFinite(d)||Math.abs(g)>=90||Math.abs(d)>=90)throw RangeError("invalid chart arguments");
 const q=Math.tan(g*rad),p=Math.tan(d*rad)/Math.cos(g*rad),s=p*p+q*q;
 if(s>=1-1e-14)throw RangeError("outside finite back-reflection domain");
 return [2*D*p/(1-s),2*D*q/(1-s)];
}
function inverse(x,y,D){
 if(![x,y,D].every(Number.isFinite)||D<=0)throw RangeError("invalid film arguments");
 const h=D+Math.hypot(D,x,y),p=x/h,q=y/h,g=Math.atan(q);
 return [g*deg,Math.atan(p*Math.cos(g))*deg];
}
function reflection(g,d,D){
 const G=g*rad,T=d*rad;
 const n=[Math.sin(T),Math.sin(G)*Math.cos(T),-Math.cos(G)*Math.cos(T)];
 const k=[0,0,1], dot=n[2],u=k.map((x,i)=>x-2*dot*n[i]);
 return [D*u[0]/(-u[2]),D*u[1]/(-u[2])];
}
let maxAngle=0,maxFilm=0,maxRay=0,N=0;
for(const D of [10,30,50,100]){
 for(let g=-40;g<=40;g+=2)for(let d=-40;d<=40;d+=2){
  const p=Math.tan(d*rad)/Math.cos(g*rad),q=Math.tan(g*rad);if(p*p+q*q>=.95)continue;
  const xy=forward(g,d,D),a=inverse(...xy,D),v=reflection(g,d,D);
  const ea=Math.max(Math.abs(a[0]-g),Math.abs(a[1]-d)),er=Math.hypot(xy[0]-v[0],xy[1]-v[1]);
  maxAngle=Math.max(maxAngle,ea);maxRay=Math.max(maxRay,er);N++;
  check("angular_roundtrip",ea<1e-10);check("independent_reflection",er<1e-8);
  const sc=forward(g,d,2*D);check("distance_scaling",Math.hypot(sc[0]-2*xy[0],sc[1]-2*xy[1])<1e-9);
  const neg=forward(-g,-d,D);check("centrosymmetry",Math.hypot(neg[0]+xy[0],neg[1]+xy[1])<1e-9);
 }
 for(let x=-D;x<=D;x+=D/10)for(let y=-D;y<=D;y+=D/10){
  const xy=forward(...inverse(x,y,D),D),e=Math.hypot(x-xy[0],y-xy[1]);maxFilm=Math.max(maxFilm,e);check("film_roundtrip",e<1e-10);
 }
}
check("center",forward(0,0,30).every(x=>x===0));
check("gamma_axis",Math.abs(forward(10,0,30)[1]-30*Math.tan(20*rad))<1e-12);
check("delta_axis",Math.abs(forward(0,10,30)[0]-30*Math.tan(20*rad))<1e-12);
for(const a of [[45,0,30],[0,45,30],[40,40,30],[0,0,0],[NaN,0,30]]){let ok=false;try{forward(...a)}catch(e){ok=e instanceof RangeError}check("reject_invalid_or_grazing",ok)}
const calibration=inverse(15,20,30);
return {status:"PASS",checks,total:Object.values(checks).reduce((a,b)=>a+b,0),angleFixtures:N,maxAngleErrorDeg:maxAngle,maxFilmErrorMm:maxFilm,maxReflectionErrorMm:maxRay,example:{D:30,x:15,y:20,gamma:calibration[0],delta:calibration[1]},scope:"synthetic reconstruction only; no historical scan calibration or real diffraction validation"};
}
console.log(JSON.stringify(run(),null,2));
