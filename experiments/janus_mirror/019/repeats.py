"""Gaussian ranking under a persistent interior offset and slope."""
from math import sqrt, erf
import numpy as np
from paths019 import schedule, data, q


def phi(z):
    return (1+erf(z/sqrt(2)))/2


def main():
    rng = np.random.default_rng(190019)
    u = np.array(list(map(float, schedule())))
    x = np.array(data(u,.25,.05)[0])
    h = q(u)
    # A reference-free chord chooses its middle label by x geometry alone.
    j = np.argmax((x-x[0])*(x[-1]-x))
    t = (x[j]-x[0])/(x[-1]-x[0])
    chord = np.array([t-1.,0.,0.,-t])
    chord[j] = 1
    A = np.column_stack((np.ones(4), x))
    projected = h-A@np.linalg.lstsq(A,h,rcond=None)[0]
    assert max(abs(A.T@chord)) < 1e-14 and max(abs(A.T@projected)) < 1e-14
    W = np.stack((np.ones(4)/4, chord, projected))
    W = W/np.linalg.norm(W,axis=1)[:,None]
    signal = W@h
    bias = .005*np.linalg.norm(W@A,axis=1)
    assert min(signal)>0
    print('chord middle label', j+1, 'unit-weight responses', *(f'{v:.9f}' for v in signal))
    print('N gap mean chord known-shape-projection | empirical with 50000 trials')
    # Both nuisance coefficients are fresh per episode and fixed over repeats.
    worst = 0.
    for n in (1,16,256,4096,65536):
        for gap in (.05, .05/sqrt(n), .05/n):
            sd = .01*sqrt(2/n)
            truth = [phi(gap*s/sqrt(sd**2+b**2)) for s,b in zip(signal,bias)]
            sample = gap*h + rng.normal(0,.005,(50000,2))@A.T + rng.normal(0,sd,(50000,4))
            empirical = np.mean(sample@W.T>0,axis=0)
            worst = max(worst, max(abs(empirical-truth)))
            print(n, f'{gap:.9f}', *(f'{v:.6f}' for v in truth), '|', *(f'{v:.5f}' for v in empirical))
    assert worst < .012
    print('largest absolute simulation deviation',f'{worst:.6f}')
    # Prediction for 95% sign accuracy at fixed gap .01, no aligned error.
    from statistics import NormalDist
    from math import ceil
    k = NormalDist().inv_cdf(.95)
    for label,s in zip(('chord','projection'), signal[1:]):
        n = ceil(2*(.01*k/(.01*s))**2)
        assert phi(.01*s*sqrt(n/2)/.01)>=.95>phi(.01*s*sqrt((n-1)/2)/.01)
        print('95% at .01 gap',label,n,'repeats per label')
    print('ceiling with shape-aligned Gaussian error sd .005 at .01 gap', f'{phi(2):.8f}')


if __name__ == '__main__':
    main()
