"""Run from the repository with the sibling 011 directory intact."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
old = here.parent/'011'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--full', action='store_true')
args = parser.parse_args()
if not __debug__:
    sys.exit('Run with assertions enabled')
env = dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONOPTIMIZE='0')
for folder in (here,old):
    for line in (folder/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split()
        if sha256((folder/name).read_bytes()).hexdigest()!=digest:
            sys.exit('File mismatch '+name)
    print(folder.name,'manifest passed',flush=True)

def compare(folder,script,receipt):
    actual=subprocess.check_output([sys.executable,'-B',script],cwd=folder,env=env,text=True)
    expected=(folder/receipt).read_text()
    if actual!=expected:
        sys.exit('Check numerical or platform difference in '+script+'\n'+actual)
    print(script,'matched',flush=True)

for study in ['depth','geometry','witnesses','choices']:
    compare(here,study+'.py',study+'.txt')
if args.full:
    compare(old,'survey.py','census.txt')
subprocess.run(['node','test-demo.cjs'],cwd=here,check=True)
