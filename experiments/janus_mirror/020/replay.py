"""Check the pinned input bytes, then run the study in a temporary folder."""
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', PYTHONOPTIMIZE='0',
           OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
manifest = (root/'SHA256SUMS').read_text().splitlines()
for line in manifest:
    digest,name = line.split()
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('Digest mismatch '+name)
print(len(manifest),'digests verified',flush=True)
field = (root/'fields.txt').read_bytes()
if sha256(field).hexdigest()!='18ddcb1617f5ca500eabb785952d37e0e34b61987dfa980ec1524b4032b34ad5':
    sys.exit('Unexpected field table')
source = root.parent/'019'/'fields.txt'
if source.exists():
    if field!=source.read_bytes():
        sys.exit('019 field mismatch')
    print('019 field receipt matched',flush=True)
else:
    print('Standalone mode, pinned field receipt',flush=True)
stages = ('witness','regions','review','midpoints','depth')
with TemporaryDirectory() as td:
    work=Path(td)
    for name in ('fields.txt','test-demo.cjs','lab.html.in','lab.py'):
        shutil.copyfile(root/name,work/name)
    for stage in stages:
        shutil.copyfile(root/(stage+'.py'),work/(stage+'.py'))
        out=sp.check_output([sys.executable,'-B',stage+'.py'],cwd=work,env=env)
        if out!=(root/(stage+'.txt')).read_bytes():
            sys.exit('Inspect difference in '+stage+'\n'+out.decode())
        (work/(stage+'.txt')).write_bytes(out)
        print(stage,'matched',flush=True)
    sp.run([sys.executable,'-B','lab.py'],cwd=work,env=env,check=True)
    if (work/'Janus-020.html').read_bytes()!=(root/'Janus-020.html').read_bytes():
        sys.exit('Lab differs')
    print('Offline lab matched',flush=True)
    sp.run(['node','test-demo.cjs'],cwd=work,env=env,check=True)
