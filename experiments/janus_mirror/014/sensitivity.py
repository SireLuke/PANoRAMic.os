"""Stress the phase result and account for gain uncertainty in the exterior reports."""
from run import *
from trials import gaussian_filter1d, find_peaks

def phase_checks(exe):
    for sign in (1,-1):
        D=solve(exe,2000,seeds=((1.14,.94,1),(1.26,.94,sign)))[0]
        E=density(D)
        gaps=[]
        for width in (.006,.012,.018):
            for prom in (.05,.10,.20):
                smoothed=gaussian_filter1d(E,width/.002,axis=1)
                ids=[find_peaks(row,prominence=prom*row.max(),distance=20)[0] for row in smoothed]
                sel=ids[-1]
                print('phase',sign,'width %.3f'%width,'prominence',prom,
                      'two-peak frames',sum(len(x)==2 for x in ids),'end radii',R[sel].round(3))
                if len(sel)==2:
                    gaps.append(R[sel[1]]-R[sel[0]])
        assert len(gaps)==9
        assert max(gaps)<.12 if sign==1 else min(gaps)>.12

def gain_interval(h,y,error=.03):
    # All intervals for b must have common intersection for y_i = a h_i + b + e_i.
    # Eliminate b by intersecting every pairwise constraint.
    a,b=.6,1.4
    i,j=np.triu_indices(len(h),1)
    x=h[i]-h[j]
    z=y[i]-y[j]
    if np.any(abs(z[x==0])>2*error):
        return None
    nz=x!=0
    if nz.any():
        center=z[nz]/x[nz]
        radius=2*error/abs(x[nz])
        a=max(a,max(center-radius))
        b=min(b,min(center+radius))
    if a>b:
        return None
    assert np.ptp(y-((a+b)/2)*h)<=2*error+1.e-10
    return a,b

def observer(exe):
    r=trajectory()
    use=r>1
    x=r[use]
    arrival=T[use]+x[0]-x+2*(np.sqrt(x[0])-np.sqrt(x))+2*np.log((np.sqrt(x[0])-1)/(np.sqrt(x)-1))
    freqs=[.80,.90,.93,.94,.95,.96]
    templates=[trace(solve(exe,1000,seeds=((1.2,v,1),))[0])[use] for v in freqs]
    truth=trace(solve(exe,2000,seeds=((1.2,.94,1),))[0])[use]
    obs=truth+.7+.02*np.sin(np.arange(len(x))*1.17)
    prev=None
    for k in range(1,len(x)+1):
        choices=[v for v,h in zip(freqs,templates) if gain_interval(h[:k],obs[:k])]
        assert .94 in choices
        if choices!=prev:
            print('Gain free. Sample',k,'emitted %.3f received %.5f'%(T[k-1],arrival[k-1]),choices)
        prev=choices
    assert prev==[.94]
    known=next(k for k in range(1,len(x)+1)
               if sum(np.ptp(obs[:k]-h[:k])<=.06 for h in templates)==1)
    print('Known gain. First unique sample',known,'received %.5f'%arrival[known-1])
    print('Before crossing: %d emission times, final interval stretched by %.2f'%
          (len(x),(arrival[-1]-arrival[-2])/.002))

if __name__=='__main__':
    with TemporaryDirectory() as td:
        exe=build(td)
        phase_checks(exe)
        observer(exe)
