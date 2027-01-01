"""A second-stage identification protocol, conditional on a ring and period cap."""
from machine import make,run,schedules,seeds,period


def infer(read,B):
    """Inputs are movable one-bit beacon experiments and B >= 3.
    The instrument is calibrated, site 0 is the starting site.
    """
    assert B>=3
    n=1
    while not read(0,'X'*n):
        n+=1
    for b in [0,1]:
        for site in range(n):
            ahead=(b-site)%n
            back=(site-b)%n
            if ahead==back:
                continue
            # A single terminal bit separates the two predictions here.
            stream=''.join('0' if read(b,'X'*site+'M'*h+'X'*ahead) else '1'
                           for h in range(2*B-2))
            if '1' in stream:
                d=next(p for p in range(1,B+1) if stream[p:]==stream[:-p])
                return n,site,stream[:d],b
    return n,None,'0',None


def check(n,g,w,B):
    plant=make(n,g,w)
    costs=[]
    def read(b,word):
        costs.append(word.count('M'))
        return int(run(plant,word)==b)
    nn,gg,s,b=infer(read,B)
    d=period(w)
    assert nn==n and gg==(g if d>1 else None) and s==w[:d]
    assert max(costs)<=2*B-3
    if d>1:
        assert b==int(2*g%n==0)
    return int(b==1),int(d==1),len(costs)


def main():
    results=[check(n,g,w,5) for n in range(3,9) for g in range(n) for w in schedules()]
    extra=[check(n,g,w,12) for label,n,g,w in seeds()]
    for name,group in [('grid',results),('029',extra)]:
        print(name,len(group),'cases, moved for',sum(x[0] for x in group),
              'nonconstant cases, null',sum(x[1] for x in group),'reads',sum(x[2] for x in group))
    # Every distinct schedule pair in the declared small families.
    for B in range(3,10):
        seqs={w[:period(w)] for p in range(1,B+1)
              for k in range(2**(p-1)) for w in [format(k,'0'+str(p)+'b')]}
        seen=set()
        for w in seqs:
            word=(w*(2*B))[:2*B-2]
            assert word not in seen
            seen.add(word)
        assert len({s[:-1] for s in seen})<len(seen)
        print('cap',B,'distinct primitive schedules',len(seen),
              'all separated at',2*B-3,'effective pulses, shorter collisions')
    for B in range(3,258):
        u='0'*(B-2)+'1'
        v=u+'0'
        assert u[0]==v[0]=='0' and period(u)==B-1 and period(v)==B
        assert (u*3)[:2*B-3]==(v*3)[:2*B-3]
        assert (u*3)[2*B-3]!=(v*3)[2*B-3]
    print('sharp pair for caps 3..257 PASS')


if __name__=='__main__':
    main()
