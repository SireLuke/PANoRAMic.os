"""One changed word in every survivor position for every planned loss mask."""
from itertools import product
from math import comb,prod
from witness import (agree,read_sector,layout,inverse,store,Reader,G,SIZE)
from panel import windows


def acquire(s,turn=0):
    # Per-sector pilot. Three readers of one sector with one whole-vector fault.
    sectors=[]
    trace=[]
    for i in range(8):
        local=s[i*SIZE:(i+1)*SIZE+1]
        triple=[read_sector(local),read_sector(local.translate(str.maketrans("+-","-+"))),read_sector(local)]
        bad=(turn+i)%3
        triple[bad]^=(1<<SIZE)-1
        result,dissent=agree(triple)
        assert result==read_sector(local)
        assert [j for j,d in enumerate(dissent) if d]==[bad]
        sectors.append(result)
        trace.append(dissent)
    return sectors,trace


def exercise(s,n):
    sectors,trace=acquire(s)
    slots,prefix=store(sectors,n)
    M,b,P=layout(n)
    # Central check below is a test oracle. No individual encoder gets this rank.
    correct=tuple(i for i in range(G) if s[i]!=s[i+1])
    ref=sum(comb(j,k) for k,j in enumerate(correct,1))
    assert len(correct)==n and inverse(n,ref)==correct
    assert tuple(ref%p for p in P)==slots
    for turn in (1,2):
        assert acquire(s,turn)[0]==sectors
    total=invalid=0
    for loss in product(range(3),repeat=8):
        r=Reader(n,loss)
        received=[slots[i] for i in r.ids]
        assert r.read(received)==(ref,None)
        for k,i in enumerate(r.ids):
            was=received[k]
            # A fixed in-alphabet substitution, varied by slot and mask.
            received[k]=(was+1+k+sum(loss))%P[i]
            assert received[k]!=was
            assert r.read(received)==(ref,i)
            total+=1
            if not k:
                received[k]=(1<<b)-1
                if received[k]>=P[i] and received[k]!=was:
                    assert r.read(received)==(ref,i)
                    invalid+=1
            received[k]=was
    assert total==3**8*16
    return (M-1).bit_length(),b,prod(P[:14]).bit_length(),total,invalid


def boundaries():
    # For the 72-bin case, construct a distance-three pair after erasures.
    r=Reader(72,(2,)*8)
    other=prod(r.p[:13])
    assert 0<other<r.M
    x=[0]*16
    y=[other%p for p in r.p]
    assert sum(a!=b for a,b in zip(x,y))==3
    mixed=x[:13]+y[13:15]+[0]
    assert r.read(mixed)==(other,r.ids[-1])
    print('two changed survivors can mimic one change to another map: confirmed')
    # Two bad local sources move one crossing without changing the count.
    t,s,n=next(r for r in windows() if r[0]==10000)
    sectors,_=acquire(s)
    a=sectors[0]
    assert a&1 and not a&2
    shifted,dissent=agree((a^3,a^3,a))
    assert shifted==a^3 and dissent==(0,0,3)
    sectors[0]=shifted
    code,_=store(sectors,n)
    bad,index=r.read([code[i] for i in r.ids])
    assert index is None and inverse(n,bad)[0]==1
    print('common pre-storage error: count preserved, first occupied bin 0 -> 1, reader accepts')
    # Duplicating a single corrupt measurement is the same failure.
    try:
        sectors[0]^=1
        store(sectors,n)
    except ValueError:
        print('wrong total rejected')
    else:
        raise AssertionError('count mismatch accepted')


def main():
    tallies=[]
    for t,s,n in windows():
        row=exercise(s,n)
        print(t,n,'index bits / slot bits / min product bits / corrupted / invalid',*row,flush=True)
        tallies.append(row)
    print('clean',8*3**8,'substitutions',sum(r[3] for r in tallies),'invalid',sum(r[4] for r in tallies))
    boundaries()


if __name__=='__main__':
    main()
