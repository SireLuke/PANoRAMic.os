import sys,numpy as np
sys.path.append('/home/claude/rerun/PAN-DS-REF-IVP-001')
from reference import Reference
r=Reference(); full,_=r.embedding(r.center); _,g0=r.evaluate(full,r.cas)
print("at fit: shear d-gradient",g0[7:10]/r.scale)
for eps in (-1e-3,1e-3):
    z=full.copy(); z[:7]+=eps; _,g=r.evaluate(z,r.cas)
    print(f"eps={eps:+}: dU/d(dx,dy,dw)={g[7:10]/r.scale}")
