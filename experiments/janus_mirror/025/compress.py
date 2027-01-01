"""Fixed-length archive of occupied bins, given the count and saturation."""
from math import comb
from itertools import combinations,product
from observers import records,G
from archive import decode


def rank(ids):
    return sum(comb(x,i) for i,x in enumerate(ids,1))


def unpack(n,k,r):
    assert 0<=r<comb(n,k)
    out=[]
    for i in range(k,0,-1):
        lo,hi=i-1,n
        while hi-lo>1:
            m=(lo+hi)//2
            if comb(m,i)<=r:
                lo=m
            else:
                hi=m
        r-=comb(lo,i)
        n=lo
        out.append(lo)
    assert r==0
    return tuple(reversed(out))


def main():
    tests=0
    for n in range(1,15):
        for k in range(n+1):
            for ids in combinations(range(n),k):
                assert unpack(n,k,rank(ids))==ids
                tests+=1
    print('small subset inversions',tests)
    for t,s,N in records():
        ids=tuple(i for i in range(G) if s[i]!=s[i+1])
        assert len(ids)==N
        cardinality=comb(G,N)
        bits=(cardinality-1).bit_length()
        b=(bits+15)//16
        assert 2**(16*(b-1))<cardinality<=2**(16*b)
        r=rank(ids)
        chunks=[(r>>(j*b))&((1<<b)-1) for j in range(16)]
        options=[]
        for x,y in zip(chunks[::2],chunks[1::2]):
            possible=[]
            for k in range(3):
                block=[x,y,x^y]
                block[k]=None
                p,q=decode(*block,k)
                possible.append(p+(q<<b))
            options.append(possible)
        for words in product(*options):
            restored=sum(w<<(2*b*i) for i,w in enumerate(words))
            assert restored==r
        assert unpack(G,N,r)==ids
        print('start',t,'count',N,'index bits',bits,'per observer',b,'payload',24*b)
    print('all eight-window recovery scripts',8*3**8)


if __name__=='__main__':
    main()
