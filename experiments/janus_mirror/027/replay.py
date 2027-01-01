"""Run from anywhere, with Python 3.12 and Node 18+ on PATH."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile

root=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--quick',action='store_true',help='skip the 58,368 receiver test only')
quick=args.parse_args().quick
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
files=(root/'SHA256SUMS').read_text().splitlines()
for row in files:
    digest,name=row.split('  ',1)
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,name
print(len(files),'manifest entries PASS',flush=True)
with tempfile.TemporaryDirectory() as tmp:
    for stem,extra in [('event',None),('checks',None),('forks','disputes.json'),
                       ('memory',None),('turnover','turnover.csv')]:
        if stem=='turnover' and quick:
            print('SKIPPED turnover')
            continue
        cmd=[sys.executable,'-B',stem+'.py']
        if extra:
            cmd.append(str(Path(tmp)/extra))
        out=sp.check_output(cmd,cwd=root)
        assert out==(root/(stem+'.txt')).read_bytes(),stem
        if extra:
            assert (Path(tmp)/extra).read_bytes()==(root/extra).read_bytes(),extra
        print(stem,extra or '', 'byte match PASS',flush=True)
sp.run(['node','test-demo.cjs'],cwd=root,check=True)
