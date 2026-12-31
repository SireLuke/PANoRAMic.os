"""From this directory run python -B replay.py. Python 3.12, g++ and Node 18+."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse,os,subprocess as sp,sys
root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--quick',action='store_true')
args=parser.parse_args()
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,name=line.split()
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('Digest mismatch '+name)
print('Manifest verified',flush=True)
env=dict(os.environ,PYTHONOPTIMIZE='0',OPENBLAS_NUM_THREADS='1')
sp.run(['node','test-demo.cjs'],cwd=root,check=True)
if args.quick: sys.exit(0)
for script,out in [('run','refine'),('verify','verify'),('boundary','boundary'),('trials','trials'),('sensitivity','sensitivity')]:
    result=sp.check_output([sys.executable,'-B',script+'.py'],cwd=root,env=env,text=True)
    if result!=(root/(out+'.txt')).read_text():
        sys.exit(script+' output differs. Inspect platform differences and thresholds.\n'+result)
    print(out,'matched',flush=True)
with TemporaryDirectory() as tmp:
    sp.run([sys.executable,'-B',str(root/'render.py')],cwd=tmp,env=env,check=True)
    if (Path(tmp)/'Janus-014.html').read_bytes()!=(root/'Janus-014.html').read_bytes():
        sys.exit('Lab regeneration differed')
    print('Lab matched')
