"""Replay from this directory with Python 3.10+, SymPy, NumPy and Node 18+."""
import sys,hashlib,json,math,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
for line in (root/'SHA256SUMS').read_text().splitlines():
    h,p=line.split()
    if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h: raise ValueError(p)
import experiment
ref=json.loads((root/'results.json').read_text())
out=dict(symbolic=experiment.algebra(),kdv=experiment.kdv())
out['ns'],frames=experiment.fluids()
def compare(a,b):
    if isinstance(a,dict):
        if a.keys()!=b.keys(): raise ValueError('keys')
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        for x,y in zip(a,b,strict=True):compare(x,y)
    elif isinstance(a,float):
        if not math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-11): raise ValueError((a,b))
    elif a!=b: raise ValueError((a,b))
compare(ref,out)
print('PASS manifest and archived metrics. Identical JSON bytes:',(json.dumps(out,indent=2)+'\n').encode()==(root/'results.json').read_bytes(),flush=True)
raw=(root/'Janus-007.html').read_text(encoding='utf-8').split('id="frames">')[1].split('</script>')[0]
if frames!=json.loads(raw):raise ValueError('quantized frames')
print('PASS 21 stored frames match replay',flush=True)
subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
