"""Replay from this experiment's directory. Python 3.12 and Node 18+."""
import sys
import subprocess as sp
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
if not __debug__:
    sys.exit('Assertions must be enabled')
manifest=(root/'SHA256SUMS').read_text().splitlines()
for line in manifest:
    digest,name=line.split('  ')
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('digest mismatch '+name)
print(len(manifest),'digests verified',flush=True)


def receipt(name,*args):
    output=sp.check_output([sys.executable,'-B',name+'.py',*args],cwd=root)
    if output!=(root/(name+'.txt')).read_bytes():
        sys.exit('receipt mismatch '+name)
    print(name+'.txt matched',flush=True)

if '--full' in sys.argv:
    import mpmath
    assert mpmath.__version__=='1.3.0'
    with TemporaryDirectory() as td:
        path=Path(td)/'samples.json'
        receipt('scan',str(path))
        assert path.read_bytes()==(root/'samples.json').read_bytes()
        print('samples.json matched',flush=True)
    receipt('fresh')
else:
    print('Using archived samples. Add --full for special-function recomputation.')
for name in ['scale','order','limits']:
    receipt(name)
sp.run(['node','test.cjs'],cwd=root,check=True)
