"""From a checkout including 014 and 015, run python -B replay.py."""
import hashlib
import os
from pathlib import Path
import subprocess as sp
import sys
root=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',PYTHONOPTIMIZE='0',PYTHONDONTWRITEBYTECODE='1')
for d in ('014','015','016'):
    folder=root.parent/d
    lines=(folder/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        digest,name=line.split()
        if hashlib.sha256((folder/name).read_bytes()).hexdigest()!=digest:
            sys.exit('Digest mismatch '+d+'/'+name)
    print(d,len(lines),'files verified',flush=True)
sp.run([sys.executable,'-B','replay.py'],cwd=root.parent/'015',check=True,env=env)
for name in ('check015','hallway','quantum','traces','clocks'):
    output=sp.check_output([sys.executable,'-B',name+'.py'],cwd=root,env=env,text=True)
    if output!=(root/(name+'.txt')).read_text():
        sys.exit('Inspect '+name+' difference\n'+output)
    print(name,'matched',flush=True)
sp.run(['node','test-demo.cjs'],cwd=root,check=True,env=env)
