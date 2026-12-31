"""Reproduce the two numerical studies. Use --quick to skip the time evolutions."""
from hashlib import sha256
import argparse
import os
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory
import shutil

root=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--quick',action='store_true')
args=parser.parse_args()
env=dict(os.environ,PYTHONOPTIMIZE='0',OPENBLAS_NUM_THREADS='1')
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,name=line.split()
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('Digest mismatch '+name)
print('Manifest passed',flush=True)
tasks=[('paths','paths'),('timing','timing')]
if not args.quick:
    tasks += [('kick','kick'),('test_walls','collision')]
for task,out in tasks:
    run=subprocess.check_output([sys.executable,'-B',task+'.py'],cwd=root,env=env,text=True)
    if run!=(root/(out+'.txt')).read_text():
        sys.exit('Inspect output for numerical or platform differences\n'+run)
    print(task,'matched',flush=True)
if not args.quick:
    with TemporaryDirectory() as td:
        for f in ('walls.py','kick.py','render.py','lab.template'):
            shutil.copy(root/f,td)
        subprocess.run([sys.executable,'-B','render.py'],cwd=td,env=env,check=True)
        if (Path(td)/'Janus-013.html').read_bytes()!=(root/'Janus-013.html').read_bytes():
            sys.exit('Lab regeneration differed')
        print('Lab regeneration matched',flush=True)
subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
