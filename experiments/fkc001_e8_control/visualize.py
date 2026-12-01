"""Generate a standalone interactive HTML view of the exact E8 pair-sum census.
Run: python experiments/fkc001_e8_control/visualize.py --output e8.html
"""
import argparse
from collections import Counter
import json
from pathlib import Path
from census import roots, census

def dataset():
    r = roots()
    h = Counter(tuple(a+b for a,b in zip(u,v)) for u in r for v in r)
    assert len(h)==9361 and sum(h.values())==57600
    assert dict(Counter(h.values()))==census()["multiplicity_histogram"]
    return [[list(s), k, sum(x*x for x in s)//4] for s,k in sorted(h.items())]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--output", type=Path, default=Path("e8.html"))
    args=p.parse_args()
    data=json.dumps(dataset(), separators=(",",":"))
    args.output.write_text(HTML.replace("__DATA__",data), encoding="utf-8")

HTML = """<!doctype html><html lang="en"><meta charset="utf-8">
<title>E8 exact pair sums</title><style>
body{font:16px system-ui;max-width:900px;margin:2rem auto;padding:1rem}
canvas{width:100%;max-width:640px;border:1px solid #888} label{margin-right:1rem}
</style><h1>E8 pair-sum observatory</h1>
<p>Exact doubled integer coordinates; displayed coordinates divided by two.
Source: census.py, validated at 0e42d34573ab89f11537ba768e9acef4c66e3623.
Coordinate-plane projection, not an injective embedding.</p>
<label>X axis <select id="x"></select></label><label>Y axis <select id="y"></select></label>
<label>Squared norm <select id="shell"><option value="all">All</option></select></label>
<p id="stats"></p><canvas id="plot" width="640" height="640"></canvas>
<p>Click a projected point to inspect its overlapping full vectors (first 12 shown).</p><pre id="detail"></pre>
<script>
const data=__DATA__, x=document.getElementById('x'), y=document.getElementById('y'),
shell=document.getElementById('shell'), canvas=document.getElementById('plot'),
ctx=canvas.getContext('2d'), stats=document.getElementById('stats'), detail=document.getElementById('detail');
for(let i=0;i<8;i++){x.add(new Option(i+1,i));y.add(new Option(i+1,i))}
y.value=1;
for(const s of [...new Set(data.map(d=>d[2]))].sort((a,b)=>a-b))shell.add(new Option(s,s));
let groups=new Map();
function draw(){
 if(x.value===y.value)y.value=(Number(x.value)+1)%8;
 groups=new Map();let n=0,m=0;
 for(const d of data){if(shell.value!=='all'&&d[2]!==Number(shell.value))continue;
 const key=[d[0][x.value],d[0][y.value]].join(',');
 if(!groups.has(key))groups.set(key,[]);groups.get(key).push(d);n++;m+=d[1]}
 ctx.clearRect(0,0,640,640);ctx.strokeStyle='#999';ctx.beginPath();
 ctx.moveTo(0,320);ctx.lineTo(640,320);ctx.moveTo(320,0);ctx.lineTo(320,640);ctx.stroke();
 for(const [key,g] of groups){const [a,b]=key.split(',').map(Number);
 ctx.beginPath();ctx.arc(320+65*a,320-65*b,Math.min(23,3+Math.log2(g.length)),0,2*Math.PI);
 ctx.fillStyle='#287a9b';ctx.fill()}
 stats.textContent=n+' distinct 8D sums; '+m+' ordered addresses; '+groups.size+' projected points';
 detail.textContent='';
}
for(const el of [x,y,shell])el.addEventListener('change',draw);
canvas.addEventListener('click',e=>{const r=canvas.getBoundingClientRect();
 const a=Math.round(((e.clientX-r.left)*640/r.width-320)/65),
 b=Math.round((320-(e.clientY-r.top)*640/r.height)/65);
 const g=groups.get([a,b].join(','))||[];
 detail.textContent=g.length+' full vectors; '+g.reduce((n,d)=>n+d[1],0)+' addresses\\n'+
 g.slice(0,12).map(d=>JSON.stringify(d[0].map(v=>v/2))+' multiplicity='+d[1]).join('\\n');
});draw();
</script></html>"""

if __name__=="__main__":
    main()
