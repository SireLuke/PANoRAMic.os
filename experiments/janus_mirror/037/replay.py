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
    for name in ('cases','radius','remote'):
        cmd=[sys.executable,'-B',name+'.py']
        if name=='cases':
            cmd.append(str(out))
        result=subprocess.check_output(cmd,cwd=here)
        assert result==(here/(name+'.txt')).read_bytes(),name
        print(name,'byte match PASS',flush=True)
    assert out.read_bytes()==(here/'evidence.json').read_bytes()
    print('evidence.json byte match PASS',flush=True)
    import json
    from anchors import support
    controls = Path(temp)/'controls.json'
    subprocess.check_call(['node','test-demo.cjs',str(controls)],cwd=here)
    records = json.loads(out.read_text())['cases']
    data = json.loads(controls.read_text())
    assert len(data) == 378
    for k,val,f,sets,bad in data:
        item = records[k]
        item['anchors'][-1][1] = val
        U,C = support(4,item['edges'],item['anchors'],0,f,item['mode'])
        assert U == list(map(tuple,sets))
        assert bad == (C[0][0][0] if f and len(C)==1 else -1)
    print('HTML vs Python support and forced exclusion PASS',len(data))
