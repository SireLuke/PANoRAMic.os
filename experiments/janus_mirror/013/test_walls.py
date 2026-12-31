"""Three meshes, flat benchmark, separate-front controls and horizon stencil check."""
from walls import np, evolve, MU, exact

def analyze(n):
    r,F=evolve(n,.12,flat=True)
    flat=max(abs(F[i,0,0]-exact(r,i*.002-.06)[0]).max() for i in range(len(F)))
    del F
    r,H=evolve(n)
    if n==1000:
        _,J=evolve(n,perturb=True)
        assert np.array_equal(H[:, :, 0, r>=1],J[:, :, 0, r>=1])
        assert abs(H[:,:,0]-J[:,:,0]).max()>1.
        print('Interior stencil control passed')
    q,p,m=H.transpose(1,0,2,3)
    rho=(p**2+m**2)/(4*MU**2)+1-np.cos(q)
    peaks=r[rho[:,1:].argmax(axis=2)]
    crossings=[np.flatnonzero(x<1)[0]*.002 for x in peaks.T]
    force=abs(np.sin(q[:,1]+q[:,2])-np.sin(q[:,1])-np.sin(q[:,2]))
    i,j=np.unravel_index(force.argmax(),force.shape)
    l=np.argmax(abs(q[125,0]-q[125,1]-q[125,2]))
    core=r>.6
    grad=np.gradient(q[:,0],r,axis=1)
    constraint=abs(grad-(p[:,0]-m[:,0])/2)[:,core].max()/MU
    print('N',n,'flat max %.6g'%flat,'constraint/mu %.5g'%constraint)
    print('Single peaks first below 1',*crossings)
    print('Control force peak t %.3f r %.6f norm %.6f max exterior %.6f' %
          (.002*i,r[j],force[i,j],force[:,r>=1].max()))
    print('At t=.25 max field difference %.6f at %.6f'%
          (abs(q[125,0,l]-q[125,1,l]-q[125,2,l]),r[l]))
    for t in (100,125,150):
        f=rho[t,0]
        ids=np.flatnonzero((f[1:-1]>f[2:])&(f[1:-1]>f[:-2])&(f[1:-1]>2))+1
        print('t %.2f peaks > 2'%(.002*t),r[ids].round(5),f[ids].round(4))
    assert max(crossings)<.2 and .75<r[j]<.92 and force[i,j]>1.5
    assert np.isfinite(H).all() and flat<.08
    return flat,constraint,q[:,0,::n//1000].copy()

if __name__=='__main__':
    solutions=[analyze(n) for n in (1000,2000,4000)]
    errs=[]
    for (a,b,f),(c,d,g) in zip(solutions,solutions[1:]):
        assert a>c and b>d
        errs.append(abs(f-g).max())
    print('Successive paired field differences',*['%.6g'%x for x in errs])
    assert errs[1]<errs[0]
