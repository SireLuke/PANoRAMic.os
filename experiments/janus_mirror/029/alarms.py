"""Which local distinctions are essential to detect an omitted possibility?"""
from itertools import combinations,product
from trials import cases,reads
from observer import perfect,merge,legal
from pathlib import Path
import sys


def distance(x,y,ps):
    return sum(x%p!=y%p for p in ps)


def certify():
    lines=['window,slot,reason,reference,outside']
    for start,pair,c,ps in cases():
        a,b=pair
        # Each length-3 difference forces all three local inequalities.
        z=perfect(reads(a,ps[:13]),exclude=pair)
        assert distance(a,z,ps)==distance(b,z,ps)==3
        for j in range(13):
            kept=ps[:j]+ps[j+1:14]
            y=perfect(reads(a,kept),exclude=pair)
            assert distance(a,y,ps)==3 and y%ps[j]!=a%ps[j]
            lines.append(f'{start},{j+1},common,A,{y}')
        for j in range(13,16):
            for k,x in zip('AB',pair):
                assert x%ps[j]!=z%ps[j]
                lines.append(f'{start},{j+1},other,{k},{z}')
        # A mixed 14-slot match can force separation of A from B locally.
        needed=set(range(13,16))
        for J in combinations(range(16),14):
            for zbits in product((0,1),repeat=sum(j>=13 for j in J)):
                if len(set(zbits))<2:
                    continue
                it=iter(zbits)
                rows=[(ps[j],pair[0 if j<13 else next(it)]%ps[j]) for j in J]
                y=merge(rows)[0]
                if not legal(y) or y in pair:
                    continue
                for j in sorted(needed):
                    for k,x,o in [('A',a,b),('B',b,a)]:
                        if distance(x,y,ps)==3 and y%ps[j]==o%ps[j]:
                            lines.append(f'{start},{j+1},split,{k},{y}')
                            needed.remove(j)
                            break
            if not needed:
                break
        assert not needed
        print(start,'13 binary and 3 ternary lower bounds witnessed')
    print('forced inequalities',len(lines)-1,'alphabet product',2**13*3**3)
    return '\n'.join(lines)+'\n'


if __name__=='__main__':
    output=certify()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(output)
