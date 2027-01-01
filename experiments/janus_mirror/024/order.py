"""Robustness of a tie-breaking convention and brackets versus a denser grid."""
from collections import Counter
from decimal import Decimal
from pathlib import Path
import json
from scale import adaptive,changes,grid


def rotated(v,k):
    ids=grid(48)
    while len(ids)<97:
        _,_,_,i,j=min((v[a]*v[b]<0,a-b,(a-8*k)%384,a,b)
                      for a,b in zip(ids,ids[1:]) if b-a>1)
        ids.append((i+j)//2)
        ids.sort()
    return ids


def main():
    for row in json.loads(Path('samples.json').read_text()):
        v=list(map(Decimal,row['Z']))
        rot=Counter(changes(v,rotated(v,k)) for k in range(48))
        baseline=adaptive(v,96,False)
        assert baseline==rotated(v,0)
        assert adaptive([-x for x in v],96,False)==baseline
        print('start',row['start'],'48 cyclic tie orders',sorted(rot.items()))
        for ids,name in [(grid(96),'uniform'),(baseline,'adaptive')]:
            totals=Counter(changes(v,list(range(a,b+1))) for a,b in zip(ids,ids[1:]))
            assert sum(k*n for k,n in totals.items())==changes(v,grid(384))
            assert sum(n for k,n in totals.items() if k%2)==changes(v,ids)
            print(name,'fine sign brackets per bin',sorted(totals.items()))


if __name__=='__main__':
    main()
