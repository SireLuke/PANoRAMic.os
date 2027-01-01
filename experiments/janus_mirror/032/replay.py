"""Run from a clean archive on Linux with Python 3.12, g++ and Node 18+."""
import hashlib
import os
from pathlib import Path
from subprocess import check_call,check_output
import sys
import tempfile

if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
lines=(here/'SHA256SUMS').read_text().splitlines()
for line in lines:
    h,p=line.split('  ',1)
    assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h,p
print('manifest',len(lines),'PASS',flush=True)


def match(stem,args):
    out=check_output(args,cwd=here)
    assert out==(here/(stem+'.txt')).read_bytes(),stem
    print(stem,'byte match PASS',flush=True)


with tempfile.TemporaryDirectory() as td:
    py=[sys.executable,'-B']
    match('bench',py+['bench.py',td])
    for f in ['lesson.json','grid.csv']:
        assert (Path(td)/f).read_bytes()==(here/f).read_bytes(),f
        print(f,'byte match PASS',flush=True)
    match('teach',py+['teach.py',str(Path(td)/'lesson.json')])
    match('limits',py+['limits.py'])
    for stem in ('seventeen','projection','pair'):
        exe=Path(td)/stem
        check_call(['g++','-std=c++17','-O3','-Wall','-Wextra','-pedantic',stem+'.cpp','-o',str(exe)],cwd=here)
        match(stem,[str(exe)])
    check_call(['node','test-demo.cjs'],cwd=here)
