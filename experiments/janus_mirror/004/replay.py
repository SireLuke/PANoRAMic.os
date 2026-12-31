"""Repeat the proof generation and compare outputs without changing the archive."""
from pathlib import Path
import subprocess, sys, hashlib, json
from fractions import Fraction as F
from placement import gap,main
root=Path(__file__).resolve().parent
def slider():
    return [[r,t,int(10**12*gap(F(t,10**6),F(r,10**6)))]
            for r in (0,5000,10000) for t in range(0,1000001,10000)
            if r<=t<=1000000-r]+[[5000,399839,int(10**12*gap(F(399839,10**6),F(1,200)))]]

if __name__=='__main__':
    for line in (root/'SHA256SUMS').read_text().splitlines():
        h,path=line.split()
        if hashlib.sha256((root/path).read_bytes()).hexdigest()!=h:
            raise ValueError(path)
    print("PASS manifest",flush=True)
    for n,data in zip(('results','covers','slider'),(*main(),slider())):
        if (json.dumps(data,indent=2,default=str)+'\n').encode()!=(root/(n+'.json')).read_bytes():
            raise ValueError(n)
        print("PASS byte-identical",n,flush=True)
    subprocess.run([sys.executable,'verify.py'],cwd=root,check=True)
    subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
