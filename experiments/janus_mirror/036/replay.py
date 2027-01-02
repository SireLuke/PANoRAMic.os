"""Offline comparison of three text outputs, one JSON record and the lab controls."""
import hashlib,os,subprocess,sys,tempfile
from pathlib import Path

if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
for row in (here/'INPUTS').read_text().splitlines():
    h,p=row.split('  ',1)
    assert hashlib.sha256((here.parent/p).read_bytes()).hexdigest()==h,p
    print(p,'input PASS',flush=True)
lines=(here/'SHA256SUMS').read_text().splitlines()
for line in lines:
    h,p=line.split('  ',1)
    assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h,p
print('manifest',len(lines),'PASS',flush=True)
with tempfile.TemporaryDirectory() as temp:
    out=Path(temp)/'evidence.json'
    for name in ('network','geometry','observer'):
        cmd=[sys.executable,'-B',name+'.py']
        if name=='observer':
            cmd.append(str(out))
        result=subprocess.check_output(cmd,cwd=here)
        assert result==(here/(name+'.txt')).read_bytes(),name
        print(name,'byte match PASS',flush=True)
    assert out.read_bytes()==(here/'evidence.json').read_bytes()
    print('evidence.json byte match PASS',flush=True)
    subprocess.check_call(['node','test-demo.cjs'],cwd=here)
