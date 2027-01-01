"""Replay 021 from a temporary working copy. Use Python 3.12 and the README pins."""
import os
from pathlib import Path
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory
from hashlib import sha256

root = Path(__file__).resolve().parent
env = dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',
           PYTHONOPTIMIZE='0',PYTHONDONTWRITEBYTECODE='1')
manifest = (root/'SHA256SUMS').read_text().splitlines()
for line in manifest:
    digest,name = line.split()
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('Digest mismatch '+name)
print(len(manifest),'digests verified',flush=True)


def same(name,values):
    if values!=(root/name).read_bytes():
        sys.exit('Inspect receipt difference for '+name)
    print(name,'matched',flush=True)


with TemporaryDirectory() as td:
    w = Path(td)
    for f in root.glob('*.py'):
        if f.name!='replay.py':
            shutil.copyfile(f,w/f.name)
    for name in ('test-demo.cjs','Janus-021.html'):
        shutil.copyfile(root/name,w/name)

    def run(*args):
        return sp.check_output([sys.executable,'-B',*args],cwd=w,env=env)

    schedule = run('-c',"from panel import schedule,json; print(json.dumps(schedule(),separators=(',',':')))")
    same('schedule.json',schedule)
    (w/'schedule.json').write_bytes(schedule)
    for stage in ('panel','dissent','bounds','paired','nine','ten','decode','extension','export'):
        value = run(stage+'.py')
        same(stage+'.txt',value)
        (w/(stage+'.txt')).write_bytes(value)
    for name in ('nine.json','ten.json','example.csv'):
        same(name,(w/name).read_bytes())
    same('export.txt',run('reader.py','example.csv','1/10'))
    sp.run(['node','test-demo.cjs'],cwd=w,env=env,check=True)
