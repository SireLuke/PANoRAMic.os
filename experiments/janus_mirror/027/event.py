"""A relative event is a subset of a finite ring, up to rotation and reflection."""
from bisect import bisect_right
from functools import lru_cache
from hashlib import sha256
from math import comb
from pathlib import Path
import json

L=768
CAP=72


def windows():
    f=Path(__file__).resolve().parents[1]/'025'/'signs.json'
    assert sha256(f.read_bytes()).hexdigest()=='d3101d20ef0abb5095fbfc7d7177c8fc8b51d87efaa7ee251c0f5e14e49d408d'
    for name,row in json.loads(f.read_text()).items():
        s=row['signs']
        ids=edges(s)
        assert len(s)==L+1 and len(ids)==row['total']
        yield int(name),ids


def edges(s):
    return tuple(i for i,(a,b) in enumerate(zip(s,s[1:])) if a!=b)


def move(ids,shift,direction,n=L):
    return tuple(sorted((shift+direction*x)%n for x in ids))


def canonical(ids,n=L):
    if not ids:
        return ()
    # Use every longest empty run in both directions, then break ties.
    k=len(ids)
    gaps=[(ids[j]-ids[j-1]-1)%n for j in range(k)]
    g=max(gaps)
    return min(move(ids,-ids[j],1,n) if d==1 else move(ids,ids[j-1],-1,n)
               for j in range(k) if gaps[j]==g for d in (1,-1))


def gap(n,k):
    return (n-1)//k


@lru_cache(None)
def offsets(n,cap):
    # [base[k],base[k+1]) covers k occupied positions. Rank zero is empty.
    out=[0,1]
    for k in range(1,cap+1):
        out.append(out[-1]+comb(n-1-gap(n,k),k-1))
    return tuple(out)


LIMIT=offsets(L,CAP)[-1]


@lru_cache(None)
def column(n,j):
    return tuple(comb(i,j) for i in range(n))


def pack(ids,n=L,cap=CAP):
    ids=tuple(sorted(ids))
    k=len(ids)
    if len(set(ids))!=k or k>cap or (ids and (ids[0]<0 or ids[-1]>=n)):
        raise ValueError('support out of range')
    if not ids:
        return 0
    loc=canonical(ids,n)
    assert loc[0]==0 and loc[-1]<n-gap(n,k)
    return offsets(n,cap)[k]+sum(comb(x-1,j) for j,x in enumerate(loc[1:],1))


def unpack(r,n=L,cap=CAP):
    """None for unused ranks. Otherwise return the unique canonical support."""
    bases=offsets(n,cap)
    if not 0<=r<bases[-1]:
        return None
    if r==0:
        return ()
    k=bisect_right(bases,r)-1
    r-=bases[k]
    hi=n-1-gap(n,k)
    ids=[]
    for j in range(k-1,0,-1):
        col=column(n,j)
        i=bisect_right(col,r,0,hi)-1
        r-=col[i]
        hi=i
        ids.append(i+1)
    assert r==0
    loc=(0,)+tuple(reversed(ids))
    return loc if loc==canonical(loc,n) else None


def main():
    checked=classes=0
    for n in range(1,13):
        seen={}
        for mask in range(1<<n):
            ids=tuple(i for i in range(n) if (mask>>i)&1)
            brute=min(move(ids,h,d,n) for h in range(n) for d in (-1,1))
            r=pack(ids,n,n)
            assert unpack(r,n,n)==canonical(ids,n)
            assert seen.setdefault(r,brute)==brute
            assert pack(move(ids,1,-1,n),n,n)==r
            checked+=1
        assert len(set(seen.values()))==len(seen)
        assert all((unpack(i,n,n) is not None)==(i in seen) for i in range(offsets(n,n)[-1]))
        classes+=len(seen)
    print('all supports through 12 bins',checked,'classes',classes)
    for name,ids in windows():
        r=pack(ids)
        orbit={move(ids,h,d) for h in range(L) for d in (-1,1)}
        assert all(pack(x)==r for x in orbit)
        assert unpack(r)==canonical(ids)
        print('start',name,'count',len(ids),'labeled maps',len(orbit),'labeled sign paths',2*len(orbit))
    assert canonical((0,192,384,576))==(0,192,384,576)
    print('symmetric 4-point control orbit',len({move((0,192,384,576),j,d)
          for j in range(L) for d in (-1,1)}))
    labeled=sum(comb(L,k) for k in range(CAP+1))
    assert labeled>2*L*2**(23*14) and LIMIT<2**(24*14)
    assert labeled>2**(24*14) and labeled<=2**(25*14)
    print('labeled namespace bits',(labeled-1).bit_length(),'relative envelope bits',(LIMIT-1).bit_length())
    print('relative rank limit',LIMIT)
    print('slot lower bounds for 16 survivors with one error: labeled 25, relative 24')


if __name__=='__main__':
    main()
