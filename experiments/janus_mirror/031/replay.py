"""Python 3.12 and Node 18+. Only adjacent input is 030/bench.csv."""
from pathlib import Path
import hashlib,os,subprocess as sp,sys,tempfile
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
    path=Path(folder)/'SYMBOLS.md'
    for stem in ['reset','scan','sensitivity','language','design','challenge']:
        cmd=[sys.executable,'-B',stem+'.py']
        if stem=='language':
            cmd.append(str(path))
        out=sp.check_output(cmd,cwd=here)
        assert out==(here/(stem+'.txt')).read_bytes(),stem
        if stem=='language':
            assert path.read_bytes()==(here/'SYMBOLS.md').read_bytes()
        print(stem,'byte match PASS',flush=True)
    sp.run(['node','test-demo.cjs'],cwd=here,check=True)
