"""Run with python -B replay.py beside 014 and 017 in the repository."""
import os,shutil,sys,subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
root=Path(__file__).resolve().parent
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',PYTHONOPTIMIZE='0',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
for name in ('014','017','018'):
    path=root.parent/name
    lines=(path/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        digest,file=line.split()
        if sha256((path/file).read_bytes()).hexdigest()!=digest:
            sys.exit('Mismatch '+name+'/'+file)
    print(name,len(lines),'digests verified',flush=True)
with TemporaryDirectory() as td:
    for name in ('014','017','018'):
        (Path(td)/name).mkdir()
    for file in ('014/field.cpp','014/run.py','017/fields.py'):
        shutil.copy(root.parent/file,Path(td)/file)
    for script in root.glob('*.py'):
        shutil.copy(script,Path(td)/'018')
    for name in ('017/fields','018/network','018/paths','018/relay','018/resolution','018/crossover','018/audit017'):
        out=sp.check_output([sys.executable,'-B',name+'.py'],cwd=td,env=env,text=True)
        if out!=(root.parent/(name+'.txt')).read_text():
            sys.exit('Inspect '+name+' difference\n'+out)
        (Path(td)/(name+'.txt')).write_text(out)
        print(name,'matched',flush=True)
sp.run(['node','test-demo.cjs'],cwd=root,env=env,check=True)
