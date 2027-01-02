"""A private tick after a broadcast home. Only B's lamp is reported."""
from collections import Counter
from itertools import combinations,product


def physical(state,key,m,r,driver):
    a,b,p=state
    if key=='!':
        a=(a+1)%m
        if driver in ('shared','leak'):
            b=(b+1)%m
    elif key=='a':
        a,b=(a+1)%m,(b+1)%m
    elif key=='b':
        a,b=(-a)%m,(-b)%m
    elif key=='c':
        a=b=0
    else:
        assert key=='d'
        p=(p+1)%r
    return a,b,p


def trace(mode,phase,r,e,driver,errors,m=6):
    x=physical((0,0,phase),'c',m,r,driver)
    x=physical(x,'!',m,r,driver)
    slot=hits=0
    zero=[0]*r
    observed=[]
    for i in range(r*(2*e+1)):
        lamp=int(x[1:]==(0,0))
        y=lamp ^ (i in errors)
        observed.append(str(y))
        hits+=y
        zero[slot]+=1-y
        if mode=='adaptive':
            if hits>e:
                return 'copies',''.join(observed)
            if zero[slot]==e+1:
                slot+=1
                if slot==r:
                    return 'shared',''.join(observed)
                op='d'
            else:
                op='b'  # reflection leaves both lamp conditions unchanged
        else:
            op='d'
        x=physical(x,op,m,r,driver)
    assert mode=='fixed'
    return ('copies' if hits>e else 'shared'),''.join(observed)


def masks(n,e):
    for f in range(e+1):
        yield from combinations(range(n),f)


def audit():
    for mode in ('fixed','adaptive'):
        stats=Counter()
        for h,p in product(('shared','copies'),range(3)):
            limit=9 if mode=='fixed' else 7
            for mask in masks(limit,1):
                pred,log=trace(mode,p,3,1,h,mask)
                assert pred==h
                stats[len(log)]+=1
        print(mode,'r 3 e 1, scheduled masks by stop length',dict(sorted(stats.items())))
        assert max(stats)==limit
    count=0
    for r,e,mode in product(range(1,7),range(4),('fixed','adaptive')):
        bound=r*(2*e+1) if mode=='fixed' else r*(e+1)+e
        maxlen=0
        for h,p in product(('shared','copies'),range(r)):
            for mask in masks(bound,e):
                pred,log=trace(mode,p,r,e,h,mask)
                assert pred==h and len(log)<=bound
                maxlen=max(maxlen,len(log))
                count+=1
        assert maxlen==bound
    print('r=1..6, e=0..3, two protocols, scheduled cases',count,'PASS')


def lower_game(r,e):
    # A stronger questioner may choose any one phase and which world
    # (shared or copies) should answer 1 at it. Exhaustive minimax.
    from functools import lru_cache
    @lru_cache(None)
    def can(costs,budget):
        if min(costs[:r])>e or min(costs[r:])>e:
            return True
        if budget==0:
            return False
        for k in range(2*r):
            if costs[k]>e:
                continue
            if all(can(tuple(min(e+1,c+int((i==k)!=answer)) for i,c in enumerate(costs)),
                       budget-1) for answer in (0,1)):
                return True
        return False
    start=(0,)*(2*r)
    return next(t for t in range(r*(e+1)+e+1) if can(start,t))


def alias():
    # Check closure of the synchronized diagonal on the full broadcast alphabet.
    n=0
    for q,p,key in product(range(6),range(3),'abcd'):
        shared=physical((q,q,p),key,6,3,'shared')
        assert physical((q,q,p),key,6,3,'copies')==shared and shared[0]==shared[1]
        n+=1
    print('broadcast diagonal transitions',n,'PASS')
    # Leak driver has two registers but forwards every private pulse.
    n=0
    for q,p,key in product(range(6),range(3),'abcd!'):
        a=physical((q,q,p),key,6,3,'shared')
        b=physical((q,q,p),key,6,3,'leak')
        assert a==b and a[0]==a[1]
        n+=1
    print('cross-talk mimic transitions',n,'PASS')


if __name__=='__main__':
    alias()
    audit()
    for e in range(3):
        values=[lower_game(r,e) for r in range(1,5)]
        assert values==[r*(e+1)+e for r in range(1,5)]
        print('exact adaptive decision tree minima r=1..4 e',e,values)
