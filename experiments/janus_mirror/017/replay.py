"""Check files and rerun from code. Run as python -B replay.py inside 017."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import os, shutil, subprocess as sp, sys
root=Path(__file__).resolve().parent
env=dict(os.environ,PYTHONOPTIMIZE='0',PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
def verify(path):
    lines=(path/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        dg,name=line.split()
        if sha256((path/name).read_bytes()).hexdigest()!=dg:
            raise SystemExit('file mismatch '+name)
    print(path.name,len(lines),'digests verified',flush=True)
verify(root.parent/'014')
verify(root)
with TemporaryDirectory() as temp:
    dest=Path(temp)/'017'
    dest.mkdir()
    (dest.parent/'014').mkdir()
    for dep in ('field.cpp','run.py'):
        shutil.copy(root.parent/'014'/dep,dest.parent/'014'/dep)
    for f in root.glob('*.py'):
        shutil.copy(f,dest/f.name)
    for stage in ('fields','clocks','validate','histories','continuum','bounce','twins'):
        output=sp.check_output([sys.executable,'-B',stage+'.py'],cwd=dest,env=env,text=True)
        if output!=(root/(stage+'.txt')).read_text():
            raise SystemExit('Inspect difference in '+stage+'\n'+output)
        (dest/(stage+'.txt')).write_text(output)
        print(stage,'matched',flush=True)
sp.run(['node','test-demo.cjs'],cwd=root,check=True,env=env)
