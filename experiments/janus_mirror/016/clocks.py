"""Repeat 014 on scaled backgrounds. No bounce, gate or release in this solver."""
from pathlib import Path
import sys, subprocess
from tempfile import TemporaryDirectory
import numpy as np
root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent/'014'))
from run import solve, trace, crossings, trajectory, T

def build_scaled(td, mu):
    original = (root.parent/'014'/'field.cpp').read_text()
    assert original.count('constexpr double mu=100;') == 1
    source = Path(td)/'scaled.cpp'
    source.write_text(original.replace('constexpr double mu=100;',f'constexpr double mu={mu};'))
    binary = Path(td)/'scaled'
    subprocess.run(['g++','-std=c++17','-O3',str(source),'-o',str(binary)],check=True)
    return binary

def measure(exe, spin, n, m):
    D = solve(exe,n,spin,m,seeds=((1.2,.94,1),))[0]
    for x in ([0.,1.] if spin else [0.]):
        r=trajectory(spin=spin,x=x)
        h=(1+np.sqrt(1-spin*spin))/2
        assert r[0]>h>r[-1]
        horizon=np.interp(h,r[::-1],T[::-1])
        times=crossings(trace(D,spin=spin,x=x))
        inside=times[times>horizon]
        yield int(x),horizon,inside

def main():
    print('mu spin radial angular x horizon  interior upward returns  |  periods  |  0.2/period')
    comparisons=[]
    last={}
    with TemporaryDirectory() as td:
        for mu in (80,100,120):
            exe=build_scaled(td,mu)
            for spin in (0,.6):
                for n,m in ([(500,4),(1000,4),(1000,8)] if spin else [(500,1),(1000,1),(2000,1)]):
                    for x,h,t in measure(exe,spin,n,m):
                        P=np.diff(t)
                        print(mu,spin,n,m,x,'%.6f'%h,*['%.6f'%u for u in t],
                              '|',*['%.6f'%p for p in P],'|',*['%.5f'%(0.2/p) for p in P],flush=True)
                        k=(mu,spin,x)
                        if k in last:
                            assert len(last[k])==len(t)>0
                            comparisons.append(max(abs(last[k]-t)))
                        last[k]=t
    print('adjacent comparisons',len(comparisons),'max return shift %.8f'%max(comparisons))
    assert max(comparisons)<.001
    P=np.diff(last[100,0,0])
    assert np.allclose(P,[.077671,.089702],atol=1e-6,rtol=0)
    print('mass factor, delay/first period with delay = 0.2 * factor^alpha in reference units')
    print('factor   fixed dimensionless mu (alpha 0,1,2)   fixed physical scale (alpha 0,1,2)')
    for mu in (80,100,120):
        f=mu/100
        Q=np.diff(last[mu,0,0])
        print(f,*['%.5f'%(.2*f**a/(f*p)) for p in (P[0],Q[0]) for a in (0,1,2)])

if __name__=='__main__':
    main()
