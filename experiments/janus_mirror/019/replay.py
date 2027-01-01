"""Replay the five receipts in isolation with the archived field inputs."""
from hashlib import sha256
from pathlib import Path
import os
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
           PYTHONOPTIMIZE='0', PYTHONDONTWRITEBYTECODE='1')
manifest = (root/'SHA256SUMS').read_text().splitlines()
for entry in manifest:
    expected, name = entry.split()
    if sha256((root/name).read_bytes()).hexdigest() != expected:
        sys.exit('Digest mismatch '+name)
print(len(manifest), 'digests verified', flush=True)
field = (root/'fields.txt').read_bytes()
if sha256(field).hexdigest() != '18ddcb1617f5ca500eabb785952d37e0e34b61987dfa980ec1524b4032b34ad5':
    sys.exit('Unexpected field input')
source = root.parent/'017'/'fields.txt'
if source.exists():
    if field != source.read_bytes():
        sys.exit('017 field mismatch')
    print('017 field receipt matched', flush=True)
else:
    print('Standalone mode, using pinned field receipt', flush=True)
with TemporaryDirectory() as td:
    work = Path(td)
    for name in ('fields.txt','Janus-019.html','test-demo.cjs'):
        shutil.copyfile(root/name, work/name)
    for stage in ('paths019','limits','repeats','probes','weights'):
        shutil.copyfile(root/(stage+'.py'), work/(stage+'.py'))
        out = sp.check_output([sys.executable, '-B', stage+'.py'], cwd=td, env=env)
        if out != (root/(stage+'.txt')).read_bytes():
            sys.exit('Inspect output difference for '+stage+'\n'+out.decode())
        (work/(stage+'.txt')).write_bytes(out)
        print(stage, 'matched', flush=True)
    sp.run(['node','test-demo.cjs'], cwd=td, env=env, check=True)
