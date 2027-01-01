"""Equal payload, one erased observer in each triplet. Exact finite comparisons."""
from observers import records,grid,G
from itertools import product
from math import comb


def bits(s,n):
    p=grid(n)
    return [int(s[i]!=s[j]) for i,j in zip(p,p[1:])]


def words(b):
    return [sum(x<<j for j,x in enumerate(b[i:i+32])) for i in range(0,len(b),32)]


def decode(a,b,c,loss):
    if loss==0:
        return b^c,b
    if loss==1:
        return a,a^c
    return a,b


def tally(x):
    return sum(k.bit_count() for k in x)


def possible(u,r):
    # Unknown edge count u and unseen zero multiplicity r.
    return sum(comb(u,k) for k in range(min(u,r)+1) if (r-k)%2==0)


def main():
    # Compare the closed form with enumeration on small paths.
    checks=0
    for n in range(1,11):
        for r in range(13):
            assert possible(n,r)==sum(sum(p)<=r and (r-sum(p))%2==0
                                      for p in product((0,1),repeat=n))
            checks+=1
    print('binary completion checks',checks)
    total=[0]*6
    for t,s,N in records():
        raw=words(bits(s,768))
        copies=words(bits(s,256))
        coded=words(bits(s,512))
        assert tally(raw)==N
        raw_counts=[]
        for loss in product(range(3),repeat=8):
            restored=[]
            keep=[]
            for k,l in enumerate(loss):
                a,b=coded[2*k:2*k+2]
                block=[a,b,a^b]
                block[l]=None
                restored.extend(decode(*block,l))
                keep.append(next(x for i,x in enumerate([copies[k]]*3) if i!=l))
            assert restored==coded and keep==copies
            raw_counts.append(N-sum(raw[3*k+l].bit_count() for k,l in enumerate(loss)))
        assert sum(raw_counts)*3==2*N*len(raw_counts)
        ans=[N,tally(copies),tally(coded),min(raw_counts),max(raw_counts),raw_counts[0]]
        print('start',t,'total / copies / parity / raw min max first',*ans)
        total=[x+y for x,y in zip(total,ans)]
        # Most compact parity constraint when only a single slot was lost.
        for bit in bits(s,G):
            assert possible(1,bit)==1
    print('column sums',*total)
    print('loss cases per design',8*3**8)
    for r in (0,1,2,3):
        print('missing 32, remaining multiplicity',r,'edge completions',possible(32,r))


if __name__=='__main__':
    main()
