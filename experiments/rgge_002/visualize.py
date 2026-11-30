"""Generate standalone SVG from exhaustive evidence, not synthetic results."""
import argparse
import json
import math
from pathlib import Path
from html import escape
from collision_audit import frames, PHI

def render(records):
    modes=[r["mode"] for r in records]
    if len(set(modes))!=len(modes) or not records:
        raise ValueError("missing or duplicate modes")
    maximum=max(float(r["minimum_distance"]) for r in records)
    if not math.isfinite(maximum) or maximum<=0: raise ValueError("invalid scale")
    h=100+150*len(records)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}">',
       f'<rect width="760" height="{h}" fill="#101820"/>',
       '<g fill="#e7edf5" font-family="sans-serif">',
       '<text x="24" y="32" font-size="22">RGGE — exhaustive numerical evidence</text>',
       '<text x="24" y="55" font-size="13">Witness projections: first two coordinates; not an 8D collision test.</text>']
    for i,r in enumerate(records):
        y=90+150*i
        d=float(r["minimum_distance"])
        if not math.isfinite(d) or d<0: raise ValueError("invalid distance")
        f=frames(r["mode"],r["seed"])
        a,b=r["witness_addresses"]
        def point(p):
            return [math.fsum(r["ratio"]**j*float(f[j][k,l]) for j,k in enumerate(p)) for l in range(8)]
        p,q=point(a),point(b)
        actual=math.dist(p,q)
        if not math.isclose(actual,d,rel_tol=0,abs_tol=1e-12): raise ValueError("witness mismatch")
        s.extend([f'<text x="24" y="{y}" font-size="16">{escape(r["mode"])} — {d:.12f}</text>',
                  f'<rect x="24" y="{y+12}" width="{350*d/maximum}" height="16" fill="#67b7b0"/>',
                  f'<text x="24" y="{y+48}" font-size="12">{escape(str(a))} / {escape(str(b))}</text>'])
        for v,color in [(p,"#67b7b0"),(q,"#f4a261")]:
            s.append(f'<circle cx="{570+40*v[0]}" cy="{y+45-40*v[1]}" r="5" fill="{color}"/>')
        s.append(f'<line x1="{570+40*p[0]}" y1="{y+45-40*p[1]}" x2="{570+40*q[0]}" y2="{y+45-40*q[1]}" stroke="#e7edf5"/>')
    return "\n".join(s+["</g></svg>"])
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("inputs",nargs="+",type=Path)
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args()
    a.output.write_text(render([json.loads(f.read_text()) for f in a.inputs]))
