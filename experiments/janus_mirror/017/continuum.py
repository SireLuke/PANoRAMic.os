"""Continuous clock-only outer bounds and joint arrival witnesses, in integer billionths."""
from itertools import product
from clocks import ALL, A, H, cells
from histories import KEY, Z, TIMES, BAD, read, generate, transport

def boxes(e,bound):
    # Relax common b separately for each record to prune. Keep the bounds on t+b.
    for skip in [None]+[(w,z) for w in ALL for z in Z[w] if z>0]:
        options=[]
        for _,y in generate():
            found=[]
            for l,h,_ in cells(KEY,ALL,0):
                sums=[v+l-q for v,q in zip(y,read(l,skip))]
                L,R=max(sums)-e,min(sums)+e
                if L>R: continue
                lower,upper=max(l,L-bound),min(h,R+bound)
                if lower<upper or (lower==upper and (lower<h or h==H)):
                    found.append((lower,upper,L,R))
            options.append(found)
        for triple in product(*options):
            yield skip,triple

def main():
    records=generate()
    for eps in (4000000,10000000):
        candidates=list(boxes(eps,10000000))
        assert candidates and {s for s,_ in candidates}=={BAD}
        # Outer boxes cannot create false exclusions. The common bias cancels
        # from the gap of two t+b intervals, strengthening the naive bound.
        print('error',eps,'surviving outer boxes',len(candidates),'only possible skip',BAD)
        for i,j in ((0,1),(2,0)):
            gap=min(max(B[i][0]-B[j][1],B[i][2]-B[j][3]) for _,B in candidates)
            assert gap>0
            print('record',i+1,'later than',j+1,'by at least',gap)
        print('outer hulls',[(min(B[i][0] for _,B in candidates),max(B[i][1] for _,B in candidates)) for i in range(3)])
    # In fact every common shift between these two endpoints fits the
    # observations exactly. The last-zero indices stay fixed in each segment.
    for shift in (-4000000,1000000):
        times=tuple(TIMES[i]+shift for i in (1,0,2))
        b=6000000-shift
        D=600000000-5*shift//4
        assert abs(b)<=10000000 and 500000000<=D<=800000000
        for t,(a,y),lag in zip(times,records,(0,70000000,30000000)):
            assert tuple(v+b for v in read(t,BAD))==y
            assert 4*(a-D-lag)==5*(t-A)
        assert transport(times,[a for a,_ in records],80000000)
        print('exact fit at shift',shift,'times',times,'bias',b,'intercept',D)
    for t in TIMES:
        assert not any(t-4000000<=z<=t+1000000 for w in ALL for z in Z[w])
    print('no intervening resets over the shift interval')

if __name__=='__main__':
    main()
