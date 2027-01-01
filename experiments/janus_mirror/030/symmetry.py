"""Binary sensor census and optimal designs against an unknown gate."""
from itertools import product
from math import inf
from machine import period,classes,make,compare,schedules
from bench import ignore_m


def radius(f,g):
    n=len(f)
    return next((t for t in range(1,(n+1)//2) if f[(g+t)%n]!=f[g-t]),inf)


def worst(f):
    return max(radius(f,g) for g in range(len(f)))


def optimum(n):
    if n in (3,5):
        return inf
    return 1 if n%4==0 else (2 if n%2==0 else 3)


def design(n):
    # Run lengths of edge differences. Appending four singleton runs
    # adds two one-edges, so the integrated circular word stays consistent.
    if n in (3,5):
        return None
    seed={0:[1,1,1,1],2:[3,1,1,1],3:[2,3,1,1],1:[2,3,3,1]}[n%4]
    runs=seed+[1]*(n-sum(seed))
    val=0
    mask=''
    for j,length in enumerate(runs):
        for _ in range(length):
            mask+=str(val)
            val^=j%2
    assert val==0 and len(mask)==n
    return mask


def census():
    total=hidden=visible=trivial=0
    for n in range(3,9):
        count=0
        masks=[''.join(s) for s in product('01',repeat=n)]
        for g in range(n):
            fixtures=[(f,period(f),radius(f,g)) for f in masks]
            assert sum(delta==inf for _,_,delta in fixtures)==2**(n//2+1)
            for w in schedules():
                d=period(w)
                for f,t,delta in fixtures:
                    model=make(n,g,w,f)
                    size=classes(model)
                    diff=compare(model,ignore_m(model))
                    if d==1 or delta==inf:
                        assert size==t and diff is None
                        if d==1:
                            trivial+=1
                        else:
                            hidden+=1
                    else:
                        assert size==n*d and len(diff)==g+w.index('1')+delta
                        visible+=1
                    count+=1
        total+=count
        print('ring',n,'graphs',count)
    print('all graphs',total,'constant schedule',trivial,'hidden',hidden,'visible',visible)


def minimax():
    total=0
    for n in range(3,15):
        values=[worst(''.join(x)) for x in product('01',repeat=n)]
        total+=len(values)
        assert min(values)==optimum(n)
        print('size',n,'best',min(values),'optimal masks',values.count(min(values)),
              'example',design(n) or 'none')
    for n in range(3,258):
        if design(n):
            assert worst(design(n))==optimum(n)
    print('exhaustive masks',total,'design rule checked n=3..257')


if __name__=='__main__':
    minimax()
    census()
