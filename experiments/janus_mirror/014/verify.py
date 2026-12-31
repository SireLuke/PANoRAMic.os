"""Cross-check the numerical diagnostics without relying on formatted receipts."""
from run import *

def evolve(exe,n=1000,**options):
    return solve(exe,n,seeds=((1.2,.94,1),),**options)[0]

def verify(exe):
    planar=evolve(exe,flat=1)
    assert abs(section(planar)-exact()).max()<5e-6
    S=evolve(exe)
    t=crossings(trace(S))
    assert len(t)==7 and min(fraction(S))>.98
    th=(1.2**1.5-1)*2/3
    assert np.count_nonzero(t>th)==3
    print('Schwarzschild crossing %.8f'%th)
    print('Full cycles entirely inside',sum(t[:-1]>th))
    assert fraction(evolve(exe,linear=True),linear=True)[-1]<.6
    diff=abs(S-evolve(exe,lower=.30))
    print("Excision differences by field, all and r >= .5",diff.max(axis=(0,1,2)),diff[:,R>=.5].max(axis=(0,1,2)))
    assert diff[:,R>=.5].max()<1e-6
    print('Inner excision shift passed')
    # A free-fall probe samples dp along its worldline. Compare q derivative with p.
    q=trace(S)
    p=sample(S[:,:,0,1],trajectory())
    dq=(q[:-4]-8*q[1:-3]+8*q[3:-1]-q[4:])/(12*.002)
    residual=abs(dq-p[2:-2]).max()/MU
    print('Probe derivative max residual / mu %.7g'%residual)
    assert residual<.01
    # Two equivalent angular calculations when spin vanishes.
    zero=evolve(exe,500,m=3)
    assert abs(zero-evolve(exe,500)).max()<1e-6
    print('Zero-spin angular reduction passed')
    samples=np.linspace(0,1,21)
    prev=None
    for m in (8,12,16):
        D=evolve(exe,spin=.6,m=m)
        Q=D[:,:,:,0]@interp(m,samples).T
        if prev is not None:
            delta=abs(Q-prev).max()
            print('Angular order',m,'field delta %.7g'%delta)
        prev=Q
        z=[crossings(trace(D,spin=.6,x=x)) for x in (0.,1.)]
        assert all(len(row)==7 for row in z)
        print('Sixth return (equator, pole) %.7f %.7f'%(z[0][-1],z[1][-1]))
    assert delta<.005 and z[1][-1]-z[0][-1]>.002
    assert max(z[1])<t[-1]

if __name__=='__main__':
    with TemporaryDirectory() as td:
        verify(build(td))
