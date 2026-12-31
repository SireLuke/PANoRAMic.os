"""D and F. Minimize worst Euclidean error amplification over allowed revisits."""
from geometry import matrix, paired, np

def first_loss(r,g=2,eta=1/64):
    # Dimensionless radius in an illustrative downstream margin test.
    d=0
    while r < 1:
        r = g*r+eta
        d += 1
    return d

def menu(ids,base,extra):
    A=base[list(ids)].reshape(-1,24)
    return [(1/np.linalg.svd(np.vstack([A,B[j]]),compute_uv=False)[-1],j,roll)
            for roll,B in extra.items() for j in ids]

def study():
    base=matrix(4)
    extra={k:matrix(4,k) for k in (30,60)}
    records=[]
    for ids in sorted(paired(6)):
        choices=menu(ids,base,extra)
        best=min(choices)
        worst=max(choices)
        assert worst[0]<1e9
        records.append((ids,best,worst,choices))
    print('Menus',len(records),'full rank options',sum(len(x[3]) for x in records))
    for roll in extra:
        ratios=[]
        for ids,_,_,c in records:
            gains=[g for g,j,r in c if r==roll]
            ratios.append(max(gains)/min(gains))
        print('Roll',roll,'median and max gain ratios %.5g %.7g'%(np.median(ratios),max(ratios)))
    print('Largest selected gain %.7g'%max(r[1][0] for r in records))
    gains=[g for _,_,_,c in records for g,_,_ in c]
    print('Largest available gain %.7g'%max(gains))
    example=next(rec for rec in records if rec[0]==(0,1,3,4,6,9,10,13,15,16,21,22))
    for g,j,roll in example[3]:
        if roll==60 and j in (0,9):
            print('Station',j,'roll',roll,'gain %.9g'%g,'first unresolved depth',first_loss(g*1e-4))
    for eps in (1e-4,1e-3):
        vals=[first_loss(rec[1][0]*eps) for rec in records]
        print('Input error',eps,'best revisit, range of first unresolved depths',min(vals),max(vals))
    return records

if __name__=='__main__':
    study()
