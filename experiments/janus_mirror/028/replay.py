"""Portable author replay. Use --scan for the optional direct C++ walk."""
from pathlib import Path
import argparse,hashlib,os,subprocess as sp,sys,tempfile

here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--scan',action='store_true')
args=ap.parse_args()
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
for name,root in (('SHA256SUMS',here),('INPUTS',here.parent/'027')):
    lines=(here/name).read_text().splitlines()
    for line in lines:
        h,p=line.split('  ',1)
        assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h,p
    print(name,len(lines),'PASS',flush=True)
with tempfile.TemporaryDirectory() as folder:
    dest=Path(folder)
    for stem in ['count','verify','ancestry','dissent','repair']:
        cmd=[sys.executable,'-B',stem+'.py']
        if stem=='count':
            cmd.append(str(dest/'caps.txt'))
        receipt=sp.check_output(cmd,cwd=here)
        assert receipt==(here/(stem+'.txt')).read_bytes(),stem
        if stem=='count':
            assert (dest/'caps.txt').read_bytes()==(here/'caps.txt').read_bytes()
        print(stem,'byte match PASS',flush=True)
    sp.run(['node','test-demo.cjs'],cwd=here,check=True)
    if args.scan:
        exe=dest/'scan'
        sp.run(['g++','-std=c++17','-O3','scan.cpp','-o',str(exe)],cwd=here,check=True)
        assert sp.check_output([str(exe)],cwd=dest)==(here/'scan.txt').read_bytes()
        print('direct scan byte match PASS')
    else:
        print('optional direct scan skipped')
