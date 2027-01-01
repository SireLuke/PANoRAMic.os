"""Binary phase discrimination with four simultaneous uses and a sequential control."""
from itertools import product, combinations
from math import sin, pi, sqrt
import numpy as np
from paths019 import schedule, data
from fractions import Fraction as F

BITS = np.array(list(product((0,1), repeat=4)))
HAMMING = np.abs(BITS[:,None,:]-BITS[None,:,:]).sum(axis=2)
PLUS = np.ones(16)/4
CAT = np.zeros(16)
CAT[[6,9]] = 1/sqrt(2)   # 0110 and 1001
PROFILE = np.array([0., .5, .5, 0.])


def averaged(psi, positions, theta, eta):
    # Integrate alpha and beta over a full period independently. Integer
    # Fourier orders are < 9, so nine roots for each angle are exact here.
    grid = np.arange(9)*2*pi/9
    angles = np.array([a+b*np.array(positions)+theta*PROFILE for a,b in product(grid,repeat=2)])
    states = np.exp(1j*angles@BITS.T)*psi
    rho = (states.T@states.conj()/len(states)) * eta**HAMMING
    assert abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho).min()>-1e-12
    return rho


def helstrom(psi, positions, theta, eta):
    delta = averaged(psi,positions,theta,eta)-averaged(psi,positions,-theta,eta)
    return .5+np.abs(np.linalg.eigvalsh(delta)).sum()/4


def pairs(t):
    keys = [(sum(b),sum(int(v)*w for v,w in zip(b,t))) for b in BITS]
    return [(i,j) for i,j in combinations(range(16),2) if keys[i]==keys[j]]


def sequential(theta, eta):
    # Accumulate phases with signs minus, plus, plus, minus using X conjugation.
    swap = np.array([[0,1],[1,0]])
    rho = np.ones((2,2),dtype=complex)/2
    for j, sign in enumerate((-1,1,1,-1)):
        phase = .37-.51*j+theta*PROFILE[j]
        gate = np.diag([1,np.exp(1j*phase)])
        if sign<0:
            gate = swap@gate@swap
        rho = (gate@rho@gate.conj().T)*np.array([[1,eta],[eta,1]])
    return rho


def main():
    regular, broken = (0,1,2,3), (0,1,2,4)
    assert pairs(regular)==[(6,9)] and not pairs(broken)
    print('equal count and moment pairs',pairs(regular),'broken',pairs(broken))
    count = 0
    for n,r in product((500,1000,2000),(117,120,123)):
        for a in (F(i,10) for i in range(-9,10)):
            xx,_ = data(schedule(n,r),a,0)
            assert not pairs(xx)
            count += 1
    print('field x schedules without equal-moment pairs',count)
    print('theta/pi eta entangled product sequential broken-entangled')
    for angle,eta in product((0.,1/32,1/6,1/2,1.,3/2),(1.,.9,.5,0.)):
        theta = pi*angle
        ent, sep = [helstrom(p,regular,theta,eta) for p in (CAT,PLUS)]
        seq = .5+sum(abs(np.linalg.eigvalsh(sequential(theta,eta)-sequential(-theta,eta))))/4
        off = helstrom(CAT,broken,theta,eta)
        gain = eta**4*abs(sin(theta))/2
        assert max(abs(ent-.5-gain),abs(sep-.5-gain/8),abs(seq-ent),abs(off-.5))<1e-12
        print(f'{angle:.6f} {eta:.1f}',*(f'{v:.8f}' for v in (ent,sep,seq,off)))
    rng = np.random.default_rng(19002)
    for _ in range(512):
        psi = np.array([1])
        for _ in range(4):
            v = rng.normal(size=2)+1j*rng.normal(size=2)
            psi = np.kron(psi,v/np.linalg.norm(v))
        p = helstrom(psi,regular,pi/2,1.)
        assert abs(p-.5-abs(psi[6]*psi[9]))<1e-12 and p<=.5625+1e-12
    print('512 random pure products, matrix formula matches within 1e-12')


if __name__ == '__main__':
    main()
