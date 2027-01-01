"""Lesson-only evaluator. No simulator, learner, or training data imported."""
from fractions import Fraction as Q
from itertools import combinations,product
from pathlib import Path
from json import loads
import sys


def row_times(x,M):
    return [sum(a*b for a,b in zip(x,c,strict=True)) for c in zip(*M,strict=True)]


def atom(x):
    return Q(x) if isinstance(x,str) else x


def check(lesson):
    x,m,y=lesson['peer']
    matrices={k:[[atom(a) for a in row] for row in M] for k,M in m.items()}
    final=[atom(v) for v in y]
    T=[[atom(a) for a in row] for row in lesson['bridge']]
    labels=lesson['states']
    weights=lesson['weights']
    tests=0
    for n in range(6):
        for t in product('cefr',repeat=n):
            w=''.join(t)
            # Literal enumeration, including the empty subsequence.
            z=[''.join(u) for i in range(min(3,n)+1) for u in combinations(w,i)]
            expected=sum(weights.get(s,0) for s in z)
            v=row_times([z.count(s) for s in labels],T)
            for j,table in enumerate(lesson['choices']):
                state=list(map(atom,x))
                for a in w.translate(str.maketrans('cefr',table)):
                    state=row_times(state,matrices[a])
                if j==0:
                    assert state==v
                assert sum(a*b for a,b in zip(state,final,strict=True))==expected
                tests+=1
    return tests


if __name__=='__main__':
    data=loads(Path(sys.argv[1] if len(sys.argv)>1 else 'lesson.json').read_text())
    total=0
    for name,entry in data.items():
        packet={k:entry[k] for k in ('peer','bridge','states','weights','choices')}
        n=check(packet)
        print(name,n,'lesson-only translations PASS')
        total+=n
    print('total',total)
