"""Numerical challenge only. Does not enter the interval proof."""
from mpmath import mp
from observers import records
from enclose import grid,S,theta
from fractions import Fraction


def run():
    mp.dps=28
    for t,s,n in records():
        assert n==mp.nzeros(t+60)-mp.nzeros(t)
        for j in range(385):
            assert (mp.siegelz(t+mp.mpf(60)*j/384)>0)==(s[2*j]=='+')
        print(t,'count and 385 signs matched',flush=True)
    mp.dps=75
    for t in (10,100,1000,10000):
        data=grid(t,8,60)
        for j,(l,h) in enumerate(data):
            x=mp.mpf(t)+mp.mpf(60)*j/8
            z=mp.siegelz(x)*S
            assert l<=z<=h
            phase=theta(t+Fraction(60*j,8))
            assert phase.l<=S*mp.siegeltheta(x)<=phase.h
    print('36 Hardy values and phases inside enclosures')


if __name__=='__main__':
    run()
