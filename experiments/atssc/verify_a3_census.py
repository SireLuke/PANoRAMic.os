from itertools import permutations, product
from collections import Counter

P = list(permutations(range(4)))
E = [(i,j) for i in range(4) for j in range(i+1,4)]
Ts = [frozenset((j,i) if b else (i,j) for (i,j),b in zip(E,bits))
      for bits in product(range(2),repeat=6)]

def act(T,p,s):
    return frozenset((p[j],p[i]) if s else (p[i],p[j]) for i,j in T)

def main():
    nebe = sum(act(T,(3,2,1,0),1)==T for T in Ts)
    hist = Counter((sum(act(T,p,0)==T for p in P),
                    sum(act(T,p,s)==T for p in P for s in range(2))) for T in Ts)
    assert len(set(Ts)) == 64 and nebe == 16
    assert hist == {(1,2):48,(3,3):16}
    print("Nebe",nebe)
    print("hist",hist)
    for full in (False,True):
        remaining=set(Ts)
        counts=Counter()
        while remaining:
            T=next(iter(remaining))
            O={act(T,p,s) for p in P for s in range(2 if full else 1)}
            remaining-=O
            counts[len(O)]+=1
        assert counts == ({24:2,16:1} if full else {24:2,8:2})
        print(full,counts)

if __name__ == "__main__":
    main()
