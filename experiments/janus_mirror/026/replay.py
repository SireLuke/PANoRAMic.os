"""Replay from this folder using Python 3.12 and Node 18+."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os
import sys

root=Path(__file__).resolve().parent
if not __debug__ or os.getenv('PYTHONOPTIMIZE') not in (None,'','0'):
    sys.exit('Assertions must be enabled')
lines=(root/'SHA256SUMS').read_text().splitlines()
for line in lines:
    digest,name=line.split('  ')
    if sha256((root/name).read_bytes()).hexdigest()!=digest:
        sys.exit('digest mismatch '+name)
print(len(lines),'digests verified',flush=True)
with TemporaryDirectory() as td:
    generated={'panel':'bids.csv','alternatives':'twins.csv'}
    for stem in ('panel','integration','recovery','alternatives'):
        cmd=[sys.executable,'-B',stem+'.py']
        if stem in generated:
            dest=Path(td)/generated[stem]
            cmd.append(str(dest))
        output=sp.check_output(cmd,cwd=root)
        if output!=(root/(stem+'.txt')).read_bytes():
            sys.exit('receipt mismatch '+stem)
        print(stem+'.txt matched',flush=True)
        if stem in generated:
            if dest.read_bytes()!=(root/dest.name).read_bytes():
                sys.exit('CSV mismatch '+stem)
            print(dest.name,'matched',flush=True)
sp.run(['node','test.cjs'],cwd=root,check=True)
