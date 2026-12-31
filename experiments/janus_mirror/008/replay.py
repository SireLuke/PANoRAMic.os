"""Use Python 3.12 with requirements.txt and Node 18+. Does not edit records."""
import json,sys,math,hashlib,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
for row in (root/'SHA256SUMS').read_text().splitlines():
    h,p=row.split()
    if hashlib.sha256((root/p).read_bytes()).hexdigest()!=h:raise ValueError(p)
print('PASS manifest',flush=True)
import energy,alias_control,jets,visual

def verify(ref,result):
    if isinstance(ref,dict):
        if ref.keys()!=result.keys():raise ValueError('different fields')
        for key in ref:verify(ref[key],result[key])
    elif isinstance(ref,list):
        for a,b in zip(ref,result,strict=True):verify(a,b)
    elif isinstance(ref,float):
        if not math.isclose(ref,result,rel_tol=1e-8,abs_tol=1e-10):raise ValueError((ref,result))
    elif ref!=result:raise ValueError((ref,result))

for label,fn in [('alias',alias_control.main),('jets',jets.main),('results',energy.main)]:
    saved=(root/(label+'.json')).read_bytes()
    out=fn()
    match=(json.dumps(out,indent=2,default=str,allow_nan=False)+'\n').encode()==saved
    if label!='results' and not match:raise ValueError(label)
    if label=='results':verify(json.loads(saved),out)
    print('PASS',label,'Byte identical:',match,flush=True)
page=(root/'Janus-008.html').read_text(encoding='utf8')
verify(json.loads(page.split('id="data">')[1].split('</script>')[0]),visual.rows(out))
subprocess.run(['node','test-demo.cjs'],cwd=root,check=True)
