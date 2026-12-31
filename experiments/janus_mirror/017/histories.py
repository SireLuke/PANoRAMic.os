"""All compatible discrete emissions, continuous shared bias, stretch and intercept."""
from itertools import permutations, product
from fractions import Fraction as F
from clocks import ALL, models, snapshot, A, H

KEY=(2000,120)
Z=models[KEY]
GRID=tuple(range(A,H+1,10000000))
TIMES=(360000000,390000000,420000000)
BAD=(94,Z[94][5])
BIAS=6000000
LIMIT=80000000

def read(t,skip):
    active=next((w for w in ALL if (w,max(z for z in Z[w] if z<=t))==skip),None)
    return snapshot(KEY,ALL,t,active)

def generate():
    # Same reset missed across the entire episode. Every field reports its age.
    records=[]
    for i,t in enumerate(TIMES):
        y=tuple(v+BIAS for v in read(t,BAD))
        a=600000000+5*(t-A)//4+(70000000,0,30000000)[i]
        records.append((a,y))
    return sorted(records)

def transport(times,arrival,lag):
    # For any stretch g, feasibility means max_i(lower_i-g*x_i) <= min_j(upper_j-g*x_j).
    # Include a dummy constraint on the intercept. Pairwise line comparisons are exact.
    lines=[(0,500000000,800000000)]+[(t-A,a-lag,a) for t,a in zip(times,arrival)]
    lo,hi=F(1),F(3,2)
    for (x,l,_),(y,_,h) in product(lines,repeat=2):
        # g*(y-x) <= h-l
        if y>x: hi=min(hi,F(h-l,y-x))
        if y<x: lo=max(lo,F(h-l,y-x))
        if x==y and l>h: return None
    if lo>hi: return None
    # Each intercept bound decreases as g increases.
    dmin=max(l-hi*x for x,l,_ in lines)
    dmax=min(h-lo*x for x,_,h in lines)
    assert dmin<=dmax
    return lo,hi,dmin,dmax

def histories(records,eps=4000000,bounds=(-10000000,10000000),fault=True,lag=LIMIT,fields=ALL,ordered=False):
    skips=[None]
    if fault:
        skips += [(w,z) for w in fields for z in Z[w] if z>0 and
                  any(z==max(u for u in Z[w] if u<=t) for t in GRID)]
    cases=[]
    for skip in skips:
        options=[]
        for a,y in records:
            possible=[]
            for t in GRID:
                residual=[v-u for w,v,u in zip(ALL,y,read(t,skip)) if w in fields]
                l=max(bounds[0],max(residual)-eps)
                h=min(bounds[1],min(residual)+eps)
                if l<=h: possible.append((t,l,h))
            options.append(possible)
        for triple in product(*options):
            t,l,h=zip(*triple)
            if len(set(t))<3 or max(l)>min(h) or (ordered and t!=tuple(sorted(t))): continue
            feasible=transport(t,[a for a,_ in records],lag)
            if feasible is None: continue
            effective=skip if any(read(s,skip)!=read(s,None) for s in t) else None
            cases.append((t,effective,max(l),min(h),*feasible))
    return sorted(set(cases),key=str)

def main():
    records=generate()
    truth=(TIMES[1],TIMES[0],TIMES[2])
    print('observations sorted by arrival, billionths',records)
    print('true emission order in that list',truth,'missed reset',BAD,'bias',BIAS)
    print('setting / timestamp vectors / effective histories / compatible orders / truth included')
    for name,kw in [('blind to miss',dict(fault=False)),('blind to bias',dict(bounds=(0,0))),
                    ('ordered',dict(ordered=True)),('no path jitter',dict(lag=0)),
                    ('two clocks',dict(fields=(90,98))),('four clocks',{}),
                    ('bias anchor',dict(bounds=(5000000,7000000))),
                    ('coarse',dict(eps=10000000)),('coarse anchor',dict(eps=10000000,bounds=(5000000,7000000)))]:
        rows=histories(records,**kw)
        vectors={r[0] for r in rows}
        orders={tuple(sorted(t).index(v)+1 for v in t) for t in vectors}
        print(name,len(vectors),len(rows),sorted(orders),truth in vectors)
        if name in ('four clocks','bias anchor'):
            assert any(t==truth and k==BAD and l<=BIAS<=h and g1<=F(5,4)<=g2 and d1<=600000000<=d2
                       for t,k,l,h,g1,g2,d1,d2 in rows)
            for t,k,l,h,g1,g2,d1,d2 in rows:
                print(' ',t,k,'b',l,h,'slope',g1,g2,'intercept',d1,d2)
    # Check all ordered triples and every arrival permutation under zero differential lag.
    count=0
    arrivals=[a for a,_ in records]
    for t in permutations(GRID,3):
        if transport(t,arrivals,0) is not None:
            assert t==tuple(sorted(t))
        count+=1
    print('ordered triples tested',count,'no delivered records leaves all triples possible')
    assert count==5814
if __name__=='__main__':
    main()
