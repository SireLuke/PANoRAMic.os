import importlib.util,sys,json,numpy as np
from scipy.optimize import root
sys.path.insert(0,'/home/claude/audit'); import pot
spec=importlib.util.spec_from_file_location('up','/home/claude/gbdl/ds-frontier/VolumeBarrier/check_minimum.py')
up=importlib.util.module_from_spec(spec); spec.loader.exec_module(up)
J=pot.images(3800.); Ju=up.images(3800.)
rng=np.random.default_rng(1); worst=[0,0]
for _ in range(5):
    z=rng.normal(0,1e-3,11); a=pot.V(z,J); b=up.value_gradient(z,Ju)
    worst=[max(worst[0],abs(a[0]/b[0]-1)),max(worst[1],np.max(abs(a[1]-b[1]))/np.max(abs(b[1])))]
print("images",J.shape[1],Ju.shape[1],"rel diff value/grad vs upstream",worst)
def fit(J):
    z=np.zeros(11)
    for _ in range(30):
        g=pot.V(z,J)[1]
        H=np.column_stack([(pot.V(z+1e-6*e,J)[1]-pot.V(z-1e-6*e,J)[1])/2e-6 for e in np.eye(11)])
        dz=np.linalg.solve((H+H.T)/2,-g); z+=dz
        if np.max(abs(dz))<1e-12: break
    return z,(H+H.T)/2
for cut in (3400.,3800.):
    Jc=pot.images(cut); z,H=fit(Jc); v,g=pot.V(z,Jc)
    print("cut",cut,"z*",z,"V*",v,"max|grad|",np.max(abs(g)),"min eig",np.linalg.eigvalsh(H)[0])
z,H=fit(J); np.save('out/zstar.npy',z); np.save('out/H.npy',H)
# uniform rescaling
(S,gS),(O,gO),(C,gC)=pot.parts(z,J)
print("shear tree force",gS[7:10]+gO[7:10],"casimir shear force",-gC[7:10])
for eps in (-1e-3,1e-3,0.1):
    zz=z.copy(); zz[:7]+=eps; g=pot.V(zz,J)[1]
    A=(gS+gO)[9]*np.exp(-pot.L0.size*0)
    Tw=(gS+gO)[9]; pred=np.exp(-z[:7].sum())*Tw*(np.exp(-15*eps)-np.exp(-18*eps))
    print(f"eps={eps:+}: dV/d(dx,dy,dw)={g[7:10]}  predicted w={pred:.12e}")
