"""Fixed-background probe clocks. Times to the nearest 10^-9 for further calculations."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'014'))
from run import build, TemporaryDirectory, solve, crossings, trace

if __name__=='__main__':
    with TemporaryDirectory() as td:
        exe=build(td)
        for n in (500,1000,2000):
            for center in (1.2,1.17,1.23):
                for omega in (.90,.94,.96,.98):
                    D=solve(exe,n,seeds=((center,omega,1),))[0]
                    z=crossings(trace(D,center=center))
                    assert z[0]==0 and z[1]<.30 and z[-1]<.48
                    print(n,round(100*center),round(100*omega),*[round(1e9*t) for t in z],flush=True)
