"""Manifest, four byte-level receipts and the offline interface logic."""
from pathlib import Path
import hashlib,os,subprocess,sys

if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise RuntimeError('Enable assertions')
here=Path(__file__).resolve().parent
items=(here/'SHA256SUMS').read_text().splitlines()
for line in items:
    h,p=line.split('  ',1)
    assert hashlib.sha256((here/p).read_bytes()).hexdigest()==h,p
print('manifest',len(items),'PASS',flush=True)
for name in ('archive','revisit','audit','minimax'):
    result=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=here)
    assert result==(here/(name+'.txt')).read_bytes(),name
    print(name,'byte match PASS',flush=True)
subprocess.check_call(['node','test-demo.cjs'],cwd=here)
