"""Replay using Python 3.12 and Node 18+. No extra packages."""
from pathlib import Path
import hashlib,os,subprocess as sp,sys,tempfile,shutil

here=Path(__file__).resolve().parent
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
for name,root in (('SHA256SUMS',here),('INPUTS',here.parent)):
    lines=(here/name).read_text().splitlines()
    for line in lines:
        h,p=line.split('  ',1)
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h,p
    print(name,len(lines),'PASS',flush=True)
with tempfile.TemporaryDirectory() as folder:
    dest=Path(folder)
    for stem,data in [('trials','worlds.json'),('bounds','witnesses.csv'),('alarms','alarms.csv')]:
        receipt=sp.check_output([sys.executable,'-B',stem+'.py',str(dest/data)],cwd=here)
        assert receipt==(here/(stem+'.txt')).read_bytes(),stem
        assert (dest/data).read_bytes()==(here/data).read_bytes(),data
        print(stem,data,'byte match PASS',flush=True)
    shutil.copyfile(here/'audit.py',dest/'audit.py')
    audit=sp.check_output([sys.executable,'-I','-B','audit.py'],cwd=dest)
    assert audit==(here/'audit.txt').read_bytes()
    print('independent receipt algorithm byte match PASS',flush=True)
    sp.run(['node','test-demo.cjs'],cwd=here,check=True)
