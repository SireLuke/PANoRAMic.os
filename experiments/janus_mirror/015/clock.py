"""015: rerun the 014 probes. The synthetic link never enters the field solver."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'014'))
from run import solve,trace,build,crossings,TemporaryDirectory,T,fraction,np

def rerun():
    with TemporaryDirectory() as td:
        exe=build(td)
        th=2*(1.2**1.5-1)/3
        for n in (500,1000,2000):
            D=solve(exe,n,seeds=((1.2,.94,1),))[0]
            q=trace(D)
            times=crossings(q)
            inside=times[times>th]
            assert len(inside)==3 and min(fraction(D))>.98
            print(n,'inside returns',inside.round(6),'periods',np.diff(inside).round(6))
            if n==1000:
                negative=solve(exe,n,seeds=((1.2,.94,-1),))[0]
                assert np.max(abs(negative+D))<1e-10
                y=trace(negative)
                assert np.max(abs(q*q-y*y))<1e-10
                print('Squared trace ambiguity, maximum signed difference %.6f'%max(abs(q-y)))
                linear=solve(exe,n,linear=True,seeds=((1.2,.94,1),))[0]
                print('Linear fraction at end %.6f, nonlinear %.6f'%(fraction(linear,linear=True)[-1],fraction(D)[-1]))
        return inside-th

def schedules(ticks):
    # A clock and gate on the same hypothetical time axis. No spacetime identification.
    t=ticks[1:]
    P=ticks[1]-ticks[0]
    assert t[-1]>t[0]>0
    print('Elapsed since crossing',t.round(6),'gate period %.6f'%P)
    phases=2*np.pi*np.arange(360)/360
    for ratio in (.25,1,10,np.inf):
        amp=.45*np.exp(-t/(P*ratio))
        prob=.5+amp[:,None]*np.cos(2*np.pi*t[:,None]/P+phases)
        assert np.all((prob>=0)&(prob<=1))
        # One scheduled attempt after a perfect initial phase readout.
        blind=prob.mean(axis=1).max()
        tracked=prob.max(axis=0).mean()
        # Two attempts, losses independent conditional on phase.
        correlated=1-np.prod(1-prob,axis=0).mean()
        jitter=1-np.prod(1-prob.mean(axis=1))
        print('tau/P %-4s one attempt blind %.6f phase known %.6f two shared %.6f reset %.6f'%
              (ratio,blind,tracked,correlated,jitter))
        assert tracked>=blind-1e-12 and abs(jitter-.75)<1e-12
    # A noisy pre-crossing cue Z predicts sign(p1-p2) with a stipulated
    # accuracy. Integrate both cue likelihoods at each of the 360 phases.
    good=prob.argmax(axis=0)
    for acc in (.5,.75,1.):
        correct=prob[good,np.arange(len(good))]
        wrong=prob[1-good,np.arange(len(good))]
        value=np.mean(acc*correct+(1-acc)*wrong)
        print('Cue accuracy',acc,'single scheduled delivery %.6f'%value)
        assert abs(value-(.5+(2*acc-1)*(tracked-.5)))<1e-12
    # A pilot replacing the first report cannot improve probability of ANY
    # payload arrival: after it, only slot 2 is available, mean p2=1/2.
    assert prob[1].mean()<correlated
    print('In-band pilot then one report %.6f vs two payloads %.6f'%(prob[1].mean(),correlated))
    for delay in (0,2,3,4):
        alive=sum(t>=delay*P)
        print('Delay/P',delay,'eligible completions',alive)
    # Sensitivity of a fixed lag to which period was used.
    print('Assumed delay 0.2 divided by each inside period',(.2/np.diff(ticks)).round(5))
    # Different delays modulo P yield the same sinusoidal readouts.
    assert np.allclose(np.cos(2*np.pi*(t-.2)/P),np.cos(2*np.pi*(t-.2-3*P)/P))
    print('Periodic gate delay alias verified for shift 3P')

if __name__=='__main__':
    schedules(rerun())
