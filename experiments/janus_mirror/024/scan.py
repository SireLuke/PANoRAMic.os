"""Numerical Hardy sign survey. Python 3.12 with mpmath 1.3.0."""
from mpmath import mp
import json,sys
from pathlib import Path

starts=(10,100,1000,10000)
N=384

def run(t):
    with mp.workdps(28):
        values=[mp.siegelz(t+mp.mpf(60)*i/N) for i in range(N+1)]
        counts=[mp.nzeros(t+i) for i in (0,60)]
    with mp.workdps(46):
        for i,v in enumerate(values):
            z=mp.siegelz(t+mp.mpf(60)*i/N)
            assert abs(z-v)<mp.mpf('1e-20') and z*v>0
        assert counts==[mp.nzeros(t+i) for i in (0,60)]
        print(t,*counts,'min |Z|',mp.nstr(min(map(abs,values)),8),flush=True)
        return dict(start=t,counts=counts,Z=[mp.nstr(x,14) for x in values])

if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'samples.json')
    out.write_text(json.dumps([run(t) for t in starts],indent=1)+'\n')
