import re,json,pathlib,numpy as np,sys
root=pathlib.Path('/home/claude/pr354/research/pan-ds-ref-ivp-001'); bad={}
for f in root.rglob('*.md'):
    for t in re.findall(r'\]\((?!https?:|#)([^)#\s]+)',f.read_text(errors='replace')):
        if not (f.parent/t).exists(): bad.setdefault(t,set()).add(f.name)
print("broken relative links:",len(bad))
for k,v in sorted(bad.items()): print("  ",k,"<-",", ".join(sorted(v)))
sys.path.insert(0,'/home/claude/audit'); from common import *
J=pot.images(3400.); x=np.r_[qs,als]
for _ in range(3):
    g=np.r_[pot_qa(x[:7],x[7:],J)[1:]]; x+=np.linalg.solve(hess(J,x[:7],x[7:]),-g)
q0,a0=x[:7],x[7:]; S=pot_qa(q0,a0,J)[0]/3
for n in ['slow_amplitude','slow_half','slow_velocity','mixed_tight','stationary']:
    Y=np.load(f'out/x_{n}.npz')['restricted']
    for i in (0,128):
        q=q0+Y[i,:7]; _,gq,ga=pot_qa(q,a0,J)
        normal=np.sqrt(np.sum((ga/S)**2*2*np.exp(-2*B@q)))
        tang=-3*Y[i,14]*Y[i,7:14]-np.linalg.solve(A,gq/S); t=np.sqrt(tang@A@tang)
        print(f"{n:15s} sample {i:3d} |a_normal|={normal:.4e} |a_tangent|={t:.4e} ratio={normal/t if t else float('nan'):.3g}")
