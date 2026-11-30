"""Independent direct-address witness check; not a lower-bound certificate."""
import math
import json
import numpy as np
from collision_audit import ROOTS, PHI, frames
CASES=[
("fixed",[1,239,239],[150,0,0],.055728090000841134),
("weyl",[1,226,0],[150,13,239],.055728090000841134),
("golden",[5,118,8],[7,121,5],.07616305768672482),
("funnel",[1,99,90],[11,140,149],.09473057651598908),
("random",[0,0,164],[0,40,75],.13121528768651755)]
def verify():
    out=[]
    for mode,a,b,expected in CASES:
        f=frames(mode,214)
        def point(path):
            return [math.fsum((PHI**-2)**j*float(f[j][i,k]) for j,i in enumerate(path)) for k in range(8)]
        actual=math.dist(point(a),point(b))
        if not math.isclose(actual,expected,rel_tol=0,abs_tol=1e-12):
            raise AssertionError((mode,actual,expected))
        out.append({"mode":mode,"distance":actual,"reported":expected})
    return out
if __name__=="__main__": print(json.dumps(verify(),indent=2))
