"""Manifest, byte replay, interval checks and demo decisions."""
from pathlib import Path
import hashlib, subprocess, sys
root=Path(__file__).resolve().parent
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest,file=line.split()
    if hashlib.sha256((root/file).read_bytes()).hexdigest()!=digest:
        raise ValueError(file)
print('PASS manifest',flush=True)
output=subprocess.check_output([sys.executable,'-B','observers.py'],cwd=root)
if output.replace(b'\r\n',b'\n')!=(root/'results.json').read_bytes():
    raise ValueError('archived census differs')
print('PASS census replay matches archived JSON',flush=True)
subprocess.run([sys.executable,'-B','verify.py'],cwd=root,check=True)
subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
