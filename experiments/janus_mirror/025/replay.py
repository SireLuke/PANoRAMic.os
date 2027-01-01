"""Replay from this experiment's directory. Python 3.12 and Node 18+."""
import sys
import subprocess as sp
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent
if not __debug__ or __import__('os').environ.get('PYTHONOPTIMIZE') not in (None,'','0'):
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

if '--quick' not in sys.argv:
    with TemporaryDirectory() as td:
        dest=Path(td)/'signs.json'
        receipt('enclose',str(dest))
        assert dest.read_bytes()==(root/'signs.json').read_bytes()
        print('signs.json matched',flush=True)
else:
    print('Using archived signs and counts')
for name in ('observers','resolution','archive','compress'):
    receipt(name)
csv=sp.check_output([sys.executable,'-B','brackets.py'],cwd=root)
assert csv==(root/'brackets.csv').read_bytes() and len(csv.splitlines())==449
print('448 brackets matched',flush=True)
sp.run(['node','test.cjs'],cwd=root,check=True)
if '--challenge' in sys.argv:
    import mpmath
    assert mpmath.__version__=='1.3.0'
    receipt('challenge')
