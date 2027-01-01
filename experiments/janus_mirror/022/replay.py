"""Run with python -B replay.py from the 022 directory."""
import hashlib
import subprocess as sp
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

root=Path(__file__).resolve().parent


def check(ok,label):
    if not ok:
        raise SystemExit('FAIL '+label)
    print(label)


def receipt(name,*args):
    out=sp.check_output([sys.executable,'-B',name+'.py',*args],cwd=root)
    check(out==(root/(name+'.txt')).read_bytes(),name+'.txt matched')


def main():
    if not __debug__:
        sys.exit('Assertions required')
    manifest=(root/'SHA256SUMS').read_text().splitlines()
    for line in manifest:
        digest,name=line.split('  ')
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            sys.exit('digest mismatch '+name)
    print(len(manifest),'digests verified')
    for name in ['observers','census','validate','feedback','budget']:
        receipt(name)
    with TemporaryDirectory() as td:
        receipt('trial',td)
        for file in ('blind.csv','key.csv'):
            check((Path(td)/file).read_bytes()==(root/file).read_bytes(),file+' matched')
        receipt('reader',str(Path(td)/'blind.csv'),str(Path(td)/'key.csv'),'1/10','1')
    print(sp.check_output(['node','test-demo.cjs'],cwd=root,text=True).strip())


if __name__=='__main__':
    main()
