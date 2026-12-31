"""Six labelled returns. Fields supply synthetic event timing, never an outward link."""
from pathlib import Path
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parent
def local(n=2000,r=120):
    events=[]
    for line in (ROOT.parent/'017'/'fields.txt').read_text().splitlines():
        N,R,w,*z=map(int,line.split())
        if N==n and R==r and w in (90,94,98):
            events += [(t,w,k) for k,t in enumerate([v for v in z if v>300000000][:2],1)]
    assert len(events)==6 and len({t for t,w,k in events})==6
    return sorted(events)

def normalize(seq):
    return tuple(F(x-seq[0],seq[-1]-seq[0]) for x in seq)

def phase(n=2000,r=120):
    return normalize([t for t,_,_ in local(n,r)])
