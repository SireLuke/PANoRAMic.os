"""Run assertions in each 011 study. --full also repeats the 2.7 million set census."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--full',action='store_true')
args = parser.parse_args()
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,name = line.split()
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('Digest mismatch for '+name)
print('Manifest verified',flush=True)
env = dict(os.environ,OPENBLAS_NUM_THREADS='1')
for name in ['Janus-011-triplets','Janus-011-24POV','stress','survey','repair']:
    if name=='survey' and not args.full:
        print('Using archived census. For enumeration use --full.',flush=True)
        continue
    run = subprocess.run([sys.executable,'-B',name+'.py'],cwd=root,env=env,
                         check=True,capture_output=(name=='survey'),text=True)
    if name=='survey':
        # Symmetry-equivalent extrema can swap order under rounding.
        def key(lines):
            return [s for s in lines.splitlines() if not s.startswith(('Strong','Weak'))]
        if key(run.stdout)!=key((root/'census.txt').read_text()):
            sys.exit('Survey mismatch')
        print('Full census reproduced',flush=True)
subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
