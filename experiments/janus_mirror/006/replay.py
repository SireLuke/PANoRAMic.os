import hashlib,json,math,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
for line in (root/'SHA256SUMS').read_text().splitlines():
    h,name=line.split()
    if hashlib.sha256((root/name).read_bytes()).hexdigest()!=h:
        raise ValueError(name)
ref=json.loads((root/'results.json').read_bytes())
data=subprocess.check_output([sys.executable,'-B','check.py'],cwd=root)
out=json.loads(data)
for k in ('cases','peak_counts','symbolic','tolerance'):
    if out[k]!=ref[k]:raise ValueError(k)
for k in ('critical_k_abs_d','critical_k3_abs_time_from_crossing'):
    if not math.isclose(out[k],ref[k],rel_tol=1e-13):raise ValueError(k)
for k,r in ref['witness'].items():
    for a,b in zip([out['witness'][k]] if not isinstance(r,list) else out['witness'][k],r if isinstance(r,list) else [r],strict=True):
        if not math.isclose(a,b,rel_tol=1e-13):raise ValueError(k)
if not all(x<ref['tolerance'] for x in out['max_abs_errors'].values()):raise ValueError('errors')
print('PASS hashes, symbolic and numerical checks. Byte identical:',data==(root/'results.json').read_bytes(),flush=True)
subprocess.run(['node','test-demo.cjs'],check=True,cwd=root)
