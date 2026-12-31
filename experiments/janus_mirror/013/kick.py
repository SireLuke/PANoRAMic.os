"""Radial velocity pulse wholly inside the horizon. Two controls share the grid."""
from walls import np, MU, evolve

def half_turn(r,q):
    ii=np.flatnonzero(np.diff((q>np.pi).astype(int)))
    return r[ii]+(r[1]-r[0])*(np.pi-q[ii])/(q[ii+1]-q[ii])

def run(n):
    r,H=evolve(n,.14,kick=True)
    phi=H[:,0]
    assert not H[:,:,:,r>=1].any()
    assert not phi[0].any()
    for i in (0,5,10,20,40,60,70):
        q=phi[i,0]
        walls=half_turn(r,q)
        print('t %.3f'%(.002*i),'pi crossings',walls.round(6),
              'max fields / 2pi',np.round(phi[i].max(axis=1)/(2*np.pi),4))
    print('post-launch >pi samples, controls included',
          (phi.max(axis=2)>np.pi).sum(axis=0))
    pairs=np.array([half_turn(r,q) for q in phi[20:,0]])
    assert pairs.shape==(51,2) and np.all(pairs<1)
    assert np.all(np.diff(pairs,axis=0)<0) and np.all(np.diff(pairs[:,1]-pairs[:,0])>0)
    assert np.max(phi[20:,1:])<np.pi
    plateau=np.array([np.interp(row.mean(),r,q) for row,q in zip(pairs,phi[20:,0])])/(2*np.pi)
    print('Midpoint range / 2pi %.6f %.6f'%(min(plateau),max(plateau)))
    assert min(plateau)>.95 and max(plateau)<1.05
    return phi[:,0,::n//1000].copy()

if __name__=='__main__':
    old=None
    for n in (1000,2000,4000):
        print('Resolution',n)
        Q=run(n)
        if old is not None:
            if n==4000: assert abs(Q-old).max()<.02
            print('Successive field difference %.7g'%abs(Q-old).max())
        old=Q
