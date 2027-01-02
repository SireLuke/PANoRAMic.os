"""Clean replay with the Python 3.12 standard library and Node 18+."""
from pathlib import Path
import hashlib,os,subprocess,sys,tempfile

if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
items=(here/'SHA256SUMS').read_text().splitlines()
for line in items:
    h,p=line.split('  ',1)
    assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h,p
print('manifest',len(items),'PASS',flush=True)
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'dictionary.json'
    for name in ('worlds','family','triplets','intervene'):
        cmd=[sys.executable,'-B',name+'.py']
        if name=='worlds':
            cmd.append(str(out))
        result=subprocess.check_output(cmd,cwd=here)
        assert result==(here/(name+'.txt')).read_bytes(),name
        if name=='worlds':
            assert out.read_bytes()==(here/'dictionary.json').read_bytes()
            print('dictionary byte match PASS',flush=True)
        print(name,'byte match PASS',flush=True)
    subprocess.check_call(['node','test-demo.cjs'],cwd=here)
