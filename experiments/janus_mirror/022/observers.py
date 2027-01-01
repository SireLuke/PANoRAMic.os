"""Pulse, lineage, adversary and control experiments for 022."""
from fractions import Fraction as F
from itertools import product
from mirror import command, design, pilot, witness, decode, show, robust

signs = (-1,1)


def taps(s, polarity=1, u=3, v=-2, p=1, q=1):
    return u+polarity*p,u-polarity*p,v+polarity*q*s,v-polarity*q*s


def main():
    count = 0
    for s,inv,u,v,p,q in product(signs, signs, (-8,0,7), (-3,0,9), (1,3), (1,2)):
        for noise in product(signs, repeat=4):
            raw = [x+F(99,100)*e for x,e in zip(taps(s,inv,u,v,p,q),noise)]
            assert pilot(raw)==s
            count+=1
    print('pulse endpoint cases at .99',count)
    assert all(max(abs(x-y) for x,y in zip(taps(s), (3,3,-2,-2)))==1 for s in signs)
    print('at unit noise both signs permit', (3,3,-2,-2))
    for n in (1,2,3,4,5):
        # g arbitrary origins can lie, each honest origin reads the true sign.
        for g in range(n+1):
            ambiguous=0
            for votes in product(signs,repeat=n):
                plausible = [s for s in signs if votes.count(-s)<=g]
                ambiguous += len(plausible)==2
            assert bool(ambiguous)==(n<=2*g)
            if g==1:
                print('origins',n,'g=1 ambiguous binary records',ambiguous)
    for s in signs:
        for j,wrong in product(range(3),(-1,0,1)):
            raw=[taps(s)]*3
            raw[j]=taps(wrong)
            assert witness(raw)==s
    # Observer 0 is inside the mirror, 1 and 2 are separate checks.
    # Each of the 21 descendants retransmits the most recent report in a chain.
    reports=[-1,1,1]
    parent=0
    for depth in range(1,22):
        reports.append(reports[parent])
        parent=len(reports)-1
    assert len(reports)==24 and sum(reports)<0 and sum(reports[:3])>0
    print('mirror wrong, 21 relays and two new taps: negative / positive',reports.count(-1),reports.count(1))
    print('origin votes',reports[:3],'corrected',witness([taps(s) for s in reports[:3]]))
    # Four command pairs, bypass and live. Score a stable response of 3.
    plan=design((2,2,2,2))
    for i,r in enumerate(plan):
        rows=[(*k,command(*k)*(-1 if i==j else 1)) for j,k in enumerate(plan)]
        assert robust(rows,1)==(1 if r[1]==1 else 2)
    rows=[(*r,command(*r)) for r in plan]
    nuisance=lambda a,b,m: 5+4*a-3*b+7*a*b+9*m
    # Pure electrical interaction looks like theta=7 in a live-only readout.
    pickup=[(a,b,m,s,nuisance(a,b,m)) for a,b,m,s in rows]
    live=[r for r in pickup if r[2]]
    naive=F(sum(s*y for a,b,m,s,y in live),len(live))
    assert naive==7 and decode(live,0,0)[0]==[(float('-inf'),float('inf'))]
    assert decode(pickup,0,1)[0]==[(0,0)]
    print('pickup control naive live coefficient',naive,'paired',show(decode(pickup,0,1)[0]))
    # Commands are uniformly reversed relative to delivery.
    actual=[(a,b,m,-s,y-3*s) for a,b,m,s,y in pickup]
    logged=[(a,b,m,-s,y) for a,b,m,s,y in actual]
    assert decode(actual,0,1)[0]==[(3,3)] and decode(logged,0,1)[0]==[(-3,-3)]
    print('global inversion, observed / logged',show(decode(actual,0,1)[0]),show(decode(logged,0,1)[0]))
    # Twin world with + sign delivery per command, negative response and
    # reversed output tap polarity. The complete pulse records match.
    for (a,b,m,s,y),other in zip(actual,logged):
        assert y==nuisance(a,b,m)-3*other[3]
        for inv in signs:
            assert taps(s,inv)==taps(other[3],inv,q=-1)
    print('shared output polarity twin matches pulses and response',len(actual))
    # Split pilot (honest pilot measures a different path) and tracking pickup.
    for a,b,m,s,y in actual:
        assert 3*s==(-3)*(-s)
        assert y==nuisance(a,b,m)+0*s+3*s
    print('split-path and sign-sensitive pickup twins match',len(actual))
    data=[(1,-1,1,s,y) for s,y in [(1,0),(1,0),(-1,4),(-1,-4)]]
    out=decode(data,0,1)[0]
    assert out==[(-2,-2),(2,2)]
    print('single-cell dissent',show(out),'zero excluded, sign unknown')


if __name__=='__main__':
    main()
