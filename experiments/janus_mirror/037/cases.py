"""Vera review fixtures and exhaustive checks using only exact arithmetic."""
import json
import sys
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from anchors import support, union

# A four-cycle of 2x2 sites in cyclic order. Treat repeated locations as
# separate instruments only when their fault budgets truly are separate.
pairs = [(i,(i+1)%4,20,0) for i in range(4)]
locations = [0,2,0,1,3,1]


def read(sites, values, error=0):
    return [(i,y,error,(-1)**i) for i,y in zip(sites,values,strict=True)]


def examples():
    output = []
    for name,mode,sites,values,e,extra,want in [
        ('two split','fixed',[0,1],[12,12],0,[],[(8,8),(12,12)]),
        ('three recover','fixed',[0,1,2],[12,8,8],0,[],[(12,12)]),
        ('all agree','fixed',[0,1,2],[12,8,12],0,[],[(12,12)]),
        ('contradiction','fixed',[0,1,2],[12,10,8],0,[],[]),
        ('noise gap','fixed',[0,1,2],[10,9,13],1,[],[(10,11),(12,12)]),
        ('five raw','raw',locations[:5],[15,15,15,11,15],0,[],[(10,10),(12,12)]),
        ('six raw','raw',locations,[15,15,15,11,15,11],0,[],[(12,12)]),
        ('oriented','oriented',locations,[12,12,12,8,8,8],0,[],[(0,20)]),
        ('new channel','oriented',locations,[12,12,12,8,8,8],0,[(0,2,24,0)],[(12,12)])]:
        r = read(sites,values,e)
        U, cases = support(4,pairs+extra,r,0,mode=mode)
        assert U == want, (name,U)
        forced = sorted(set.intersection(*(set(c[0]) for c in cases))) if cases else []
        status = 'INCONSISTENT' if not U else 'DETERMINED' if len(U)==1 and U[0][0]==U[0][1] else 'UNRESOLVED'
        print(name, status, 'or'.join(' ['+str(a)+','+str(b)+'] ' for a,b in U).strip(),
              'forced exclusions', forced if cases else 'n/a')
        output.append(dict(name=name,mode=mode,edges=pairs+extra,anchors=r,status=status,
                     support=U,forced_exclusions=forced,feasible_deletions=cases))
    return dict(model='four-cycle in cyclic order, nonnegative levels, target X0, at most one arbitrary anchor',
                keys='edges (i,j,sum,error), anchors (site,report,error,parity), feasible deletions (IDs,lo,hi,lo witness,hi witness). Witness = X0..X3 and bias slot. IDs start at zero.',
                cases=output)


def census():
    # Independent enumeration of truth and bias. Exact sums and reports imply
    # half-integer endpoints in these fixed and two-color raw fixtures.
    for mode,m in [('fixed',3),('raw',6)]:
        sites = [0,1,2] if mode=='fixed' else locations
        # Build the observation-to-truth relation forward from all states.
        table = {}
        for theta2 in range(-4,5):
            for bias2 in ([0] if mode=='fixed' else range(-4,5)):
                expected = tuple(20+(-1)**i*theta2+bias2 for i in sites)
                for bad in range(m):
                    for value in (18,20,22):
                        vals = expected[:bad]+(value,)+expected[bad+1:]
                        if set(vals) <= {18,20,22}:
                            table.setdefault(tuple(v//2 for v in vals),set()).add(10+Q(theta2,2))
        counts = [0,0,0]
        for values in product((9,10,11),repeat=m):
            U,_ = support(4,pairs,read(sites,values),0,mode=mode)
            truth = table.get(values,set())
            assert U == [(v,v) for v in sorted(truth)]
            counts[min(2,len(truth))] += 1
        print(mode, 'records',3**m,'inconsistent / unique / ambiguous', *counts)
    # Binary flip reports. All counts of 0..8 independent sources and faults.
    checks = 0
    for m in range(1,9):
        for f in range(m+1):
            both = [r for r in product((0,1),repeat=m) if max(sum(r),m-sum(r))<=f]
            assert bool(both) == (m<=2*f)
            checks += 2**m
    print('binary records with budgets', checks)
    # Replication and recursive majority can amplify a single source.
    votes = [1,1,0]
    for depth in range(7):
        copies = [1,1]+[0]*(3**depth)
        assert (sum(copies)*2>len(copies)) == (depth==0)
        assert sum(votes)==2
        print('copy depth',depth,'ballots',len(copies),'naive',int(sum(copies)*2>len(copies)), 'source vote',1)
    # Same transcript at every depth in two distinct worlds.
    for size in (4,8,64):
        A,B = [[10+(-1)**i*t for i in range(size)] for t in (2,-2)]
        def record(x,b):
            return ([x[i]+x[(i+1)%size] for i in range(size)],
                    [x[i]+(-1)**i*b for i in range(size)])
        assert record(A,0)==record(B,4) and A[0]+A[2]!=B[0]+B[2]
    print('orientation-linked twins, cycle sizes 4 8 64, new sum separates')


if __name__=='__main__':
    Path(sys.argv[1]).write_text(json.dumps(examples(),indent=2,default=str)+'\n')
    census()
