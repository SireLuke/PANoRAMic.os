"""Check against direct nuisance fits on a grid and stress arbitrary replacements."""
from fractions import Fraction as F
from random import Random
from collections import Counter
from itertools import product
from mirror import design,command,decode,subsets,verdict
from census import margins,factor


def feasible(rows,x,e):
    """For a fixed x, solve directly for cell levels then intersect offset ranges."""
    cells={}
    for a,b,m,s,y in rows:
        if not s:
            return False
        cells.setdefault((a,b),[[],[]])[m].append(y-s*x)
    ds=[]
    for left,right in cells.values():
        if any(z and max(z)-min(z)>2*e for z in (left,right)):
            return False
        if left and right:
            ds.append((max(right)-min(left)-2*e, min(right)-max(left)+2*e))
    return not ds or max(lo for lo,_ in ds)<=min(hi for _,hi in ds)


def inside(x,iset):
    return any(l<=x<=h for l,h in iset)


def main():
    rng=Random(44021)
    tests=0
    for case in range(120):
        f=case%2
        e=case%3
        data=[(*row,rng.choice((-1,1)),rng.randint(-4,4)) for row in design()]
        out,_=decode(data,e,f)
        keeps=[r for _,r in subsets(data,f)]
        for k in range(-24,25):
            x=F(k,4)
            assert inside(x,out)==any(feasible(r,x,e) for r in keeps)
            tests+=1
    print('fixed response feasibility comparisons',tests)
    for ct in [(1,1,2,1),(3,0,3,0),(2,2,2,2)]:
        tally=Counter()
        delta=Counter()
        for case in range(400):
            x=rng.randint(-5,5)
            d=rng.randint(-10,10)
            offsets={g:rng.randint(-20,20) for g in product((-1,1),repeat=2)}
            plan=design(ct)
            sites=rng.sample(range(len(plan)),case%3)
            signs=[command(*r)*(-1 if i in sites else 1) for i,r in enumerate(plan)]
            world=[(*r,s) for r,s in zip(plan,signs)]
            bad=rng.randrange(len(plan))
            readings=[(a,b,m,s,offsets[a,b]+m*d+s*x+rng.randint(-1,1)) for a,b,m,s in world]
            readings[bad]=(*plan[bad],rng.choice((-1,0,1)),rng.randint(-40,40))
            valid=[r[:4] for r in readings if r[3]]
            limit=factor(margins(valid),1-(len(readings)-len(valid)))
            out,fits=decode(readings,1,1)
            assert inside(x,out) and (bad+1,) in fits
            lo,hi=out[0][0],out[-1][1]
            assert hi-lo<=2*limit
            tag=verdict(out)
            assert tag=='unresolved' or (tag=='positive' and x>0) or (tag=='negative' and x<0) or (tag=='zero' and x==0)
            tally[tag]+=1
            delta[limit]+=1
        print('rounds',len(plan),'trials',sum(tally.values()),'positive negative zero unresolved',
              *[tally[k] for k in ('positive','negative','zero','unresolved')],
              'radius 1/2/unbounded',*[delta[k] for k in (1,2,float('inf'))])
    for h in (0,1,2):
        plan=design((3+h,0,3+h,0))
        for case in range(40):
            shifts=rng.sample(range(1,len(plan)),h)
            rows=[]
            for i,r in enumerate(plan):
                s=command(*r)*(-1 if i in shifts else 1)
                rows.append((*r,s,4*r[0]+r[2]+3*s+rng.choice((-1,1))))
            rows[0]=(*plan[0],rng.choice((-1,0,1)),rng.randint(-9,9))
            result,_=decode(rows,1,1,h)
            assert inside(3,result) and result[-1][1]-result[0][0]<=2
    print('budgeted fixed checks 120')
    print('coverage failures 0, false decisions 0')


if __name__=='__main__':
    main()
