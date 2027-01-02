"""Cross-check the classification by paired reachability and undirected components."""
from math import gcd
from itertools import product,permutations
from collections import Counter
from functools import lru_cache
from observe import ring,paired
from common import shared

device=lru_cache(None)(ring)


def predicted(m,r,n,s,code):
    if code=='abcd':
        return gcd(m,n)*gcd(r,s)
    if code=='adcb':  # mirror and private swapped
        return gcd(m,n,2)
    if code[3]=='d':
        return gcd(r,s)
    return 1


def components(a,b,code):
    # Collapse neighborhoods from the reachable relation, separately from common.py.
    edges=paired(a,b,code)
    graph=[set() for _ in a.rows]
    for i,j in edges:
        graph[i].add(j)
    blocks=[]
    for row in graph:
        keep=[]
        for block in blocks:
            if block.isdisjoint(row):
                keep.append(block)
            else:
                row.update(block)
        blocks=keep+[row]
    return len(blocks)


def main():
    tally=Counter(); direct=0
    for m,r,n,s in product(range(2,9),range(1,6),range(2,9),range(1,6)):
        a,b=device(m,r),device(n,s)
        for code in map(''.join,permutations('abcd')):
            k=predicted(m,r,n,s,code)
            observed=components(a,b,code)
            assert observed==k,(m,r,n,s,code,observed,k)
            if m<=4 and n<=4 and r<=3 and s<=3:
                assert shared(a,b,[code])[0]==k
                direct+=1
            tally[k]+=1
    print('all dictionaries',sum(tally.values()),'for 1225 ordered pairs PASS')
    print('explicit transition checks',direct,'PASS')
    print('common state census',dict(sorted(tally.items())))


if __name__=='__main__':
    main()
