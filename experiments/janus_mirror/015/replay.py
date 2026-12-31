from hashlib import sha256
from pathlib import Path
import os, subprocess as sp, sys
root=Path(__file__).resolve().parent
for folder in (root,root.parent/'014'):
    for line in (folder/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split()
        if sha256((folder/name).read_bytes()).hexdigest()!=digest:
            sys.exit('Mismatch '+name)
    print(folder.name,'manifest passed')
for name in ('channels','clock'):
    result=sp.check_output([sys.executable,'-B',name+'.py'],cwd=root,text=True,
                           env=dict(os.environ,PYTHONOPTIMIZE='0',OPENBLAS_NUM_THREADS='1'))
    if result!=(root/(name+'.txt')).read_text():
        sys.exit('Inspect difference in '+name+'\n'+result)
    print(name,'matched')
sp.run(['node','test-demo.cjs'],cwd=root,check=True)
