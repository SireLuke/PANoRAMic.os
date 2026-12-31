"""Localization, multiple shells, and exterior telemetry. See README for limits."""
from run import *
from scipy.ndimage import gaussian_filter1d
from scipy.signal import find_peaks

def count_two(e):
    # Count significant radial maxima after smoothing on a scale .012.
    profile=gaussian_filter1d(e,6,axis=1)
    ids=[find_peaks(row,prominence=.1*max(row),distance=35)[0] for row in profile]
    return np.array([len(v)==2 for v in ids]),ids

def pairs(exe,n):
    for separation in (.12,.20):
        print('Spacing',separation,'grid',n)
        a,b=1.2-separation/2,1.2+separation/2
        A=solve(exe,n,seeds=((a,.94,1),))[0]
        B=solve(exe,n,seeds=((b,.94,1),))[0]
        for sign in (1,-1):
            D=solve(exe,n,seeds=((a,.94,1),(b,.94,sign)))[0]
            e=density(D)
            two,ids=count_two(e)
            delta=abs(section(D)-section(A)-sign*section(B)).max(axis=1)
            print(' sign',sign,'two peaks %d/%d'%(sum(two),len(T)),
                  'end locations',R[ids[-1]].round(4),'max nonlinear departure %.6f'%max(delta))
            print(' intervals',[(round(float(T[i]),3),round(float(T[j]),3)) for i,j in
                 zip(np.where(two & ~np.r_[False,two[:-1]])[0], np.where(two & ~np.r_[two[1:],False])[0])])

def sweep(exe):
    for flat,lin,label in [(2,False,'Flat spherical'),(0,True,'Linear infall'),(0,False,'Curved nonlinear')]:
        for om in ((.8,.9,.94,.96) if label=='Curved nonlinear' else (.94,)):
            D=solve(exe,1000,flat=flat,linear=lin,seeds=((1.2,om,1),))[0]
            print(label,om)
            summary(D,flat=flat,linear=lin)
            frac=fraction(D,flat,lin)
            lost=np.flatnonzero(frac<.9)
            print('  first below 90%',T[lost[0]] if len(lost) else 'none')
    D=solve(exe,2000,seeds=((1.2,.8,1),))[0]
    print('Curved nonlinear .80 fine mesh')
    summary(D)

def reception(exe):
    # An infalling ideal probe encodes signed readings in radial outward signals.
    r=(1.2**1.5-1.5*T)**(2/3)
    outside=r>1
    def travel(x):
        return x+2*np.sqrt(x)+2*np.log(np.sqrt(x)-1)
    t=T[outside]+travel(1.2)-travel(r[outside])
    assert np.all(np.diff(t)>0)
    print('Horizon crossing %.8f, exterior samples %d, last relative arrival %.5f'%(
        (1.2**1.5-1)*2/3,len(t),t[-1]))
    # Unknown constant instrument offset and a per-sample error of +/- .03.
    candidates=[.80,.90,.93,.94,.95,.96]
    templates=np.array([trace(solve(exe,1000,seeds=((1.2,v,1),))[0]) for v in candidates])[:,outside]
    truth=trace(solve(exe,2000,seeds=((1.2,.94,1),))[0])[outside]
    obs=truth+.7+.02*np.sin(np.arange(len(t))*1.17)
    for wait in (0,.1,.25,.5,1,2,4,8,15):
        use=t<=wait
        residual=obs[use]-templates[:,use]
        possible=np.ptp(residual,axis=1)<=.06
        assert possible[3]
        print('Wait',wait,'readings',sum(use),'last emission %.3f'%max(T[outside][use]),
              'allowed',np.array(candidates)[possible])
    for j,(a,b) in enumerate(zip(templates,templates[1:])):
        print('Adjacent',candidates[j],candidates[j+1],'minimax half gap %.6f'%(np.ptp(a-b)/4))

if __name__=='__main__':
    with TemporaryDirectory() as td:
        exe=build(td)
        sweep(exe)
        for n in (500,1000):
            pairs(exe,n)
        reception(exe)
