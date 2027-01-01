"""Finite sampling results from archived values of Hardy Z."""
import json
from pathlib import Path
from decimal import Decimal

N=384

def grid(n):
    return list(range(0,N+1,N//n))


def changes(v,ids):
    return sum(v[i]*v[j]<0 for i,j in zip(ids,ids[1:]))


def adaptive(v,n,mag):
    points=grid(48)
    while len(points)<n+1:
        # Prefer equal endpoint signs, then the largest gap. Optional amplitude tie-break.
        candidates=[(v[i]*v[j]<0,i-j,min(abs(v[i]),abs(v[j])) if mag else 0,i,j)
                    for i,j in zip(points,points[1:]) if j-i>=2]
        *_,l,r=min(candidates)
        points.append((l+r)//2)
        points.sort()
    return points


def main():
    for row in json.loads(Path('samples.json').read_text()):
        v=list(map(Decimal,row['Z']))
        assert len(v)==N+1 and all(v)
        ref=row['counts'][1]-row['counts'][0]
        ladder=[changes(v,grid(n)) for n in (3,6,12,24,48,96,192,384)]
        assert sorted(ladder)==ladder and ladder[-1]==ref
        print('start',row['start'],'reference',ref,'nested',*ladder)
        # A common endpoint t0 plus 24 observers with 16 slots each.
        for k in (1,2,3,4,6,8,12,24):
            # k distinct phase offsets on a 16-bin lattice. Others duplicate.
            tracks=[[i*N//16+(p%k+1)*N//(16*k) for i in range(16)] for p in range(24)]
            ids=sorted({0}.union(*tracks))
            assert ids==grid(16*k)
            if k in (1,3,6,12,24):
                print('phases',k,'unique intervals',16*k,'brackets',changes(v,ids))
        for n in (72,96,192):
            result=[]
            for mag in (False,True):
                ids=adaptive(v,n,mag)
                assert len(set(ids))==n+1
                result.append(changes(v,ids))
            if N%n==0:
                uniform=grid(n)
            else:
                uniform=[round(i*N/n) for i in range(n+1)]
            print('budget',n+1,'near-uniform / sign / amplitude',changes(v,uniform),*result)
        # Relative sign chain with one private polarity per block of 16 intervals.
        signs=[1 if z>0 else -1 for z in v]
        edges=[a*b for a,b in zip(signs,signs[1:])]
        assert edges.count(-1)==ref
        lost=[i for i in range(15,N-1,16)]
        keep=[e for i,e in enumerate(edges) if i not in lost]
        lo=keep.count(-1)
        assert lo<=ref<=lo+len(lost)
        print('23 joins erased: feasible sign-change counts',lo,'through',lo+len(lost))
        for orient in (1,-1):
            z=[orient]
            for e in edges:
                z.append(z[-1]*e)
            assert z==[orient*signs[0]*s for s in signs]
        # Preserve counts under sign reversal but test a physically missing sign record.
        print('global polarity alternatives 2, separated blocks',2**(1+len(lost)))
        assert all((ref-i)%2==0 for i in ladder)


if __name__=='__main__':
    main()
