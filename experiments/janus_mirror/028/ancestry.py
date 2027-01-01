"""One fault can change any subset of reports whose paths it touches."""
from itertools import product,combinations
from collections import Counter


def cover(paths):
    # Each path is a bit mask of failure domains.
    union=0
    for p in paths:
        assert p>0
        union|=p
    return min(m.bit_count() for m in range(union+1) if all(m&p for p in paths))


def feasible(paths,observed,truth,faults=1):
    return cover([p for p,w in zip(paths,observed,strict=True) if w!=truth])<=faults


def realizable(paths,truth):
    # Directly enumerate all possible binary outputs after zero or one fault.
    out=set()
    for fault in (0,1,2,4):
        opts=[(0,1) if p&fault else (truth,) for p in paths]
        out.update(product(*opts))
    return out


def census():
    counts=Counter()
    for n in range(1,6):
        for paths in product(range(1,8),repeat=n):
            a,b=realizable(paths,0),realizable(paths,1)
            assert a.isdisjoint(b)==(cover(paths)>2)
            counts['designs']+=1
            counts['guaranteed']+=a.isdisjoint(b)
            for w in product((0,1),repeat=n):
                assert (w in a)==feasible(paths,w,0)
                assert (w in b)==feasible(paths,w,1)
                counts['views']+=1
    print('ordered designs',counts['designs'],'guaranteed',counts['guaranteed'],
          'binary views',counts['views'])


def examples():
    # Archive A has one thousand descendants. B has two original acquisitions.
    assert cover([1]*1000)==1
    paths=[1]*1000+[2,4]
    votes=[0]*1000+[1,1]
    assert not feasible(paths,votes,0) and feasible(paths,votes,1)
    assert all(feasible([1,2],[0,1],t) for t in [0,1])
    print('1000 A against 2 B, one shared A origin, only B fits')
    assert all(feasible([3,5,9],[0,0,0],t) for t in [0,1])
    print('3 paths sharing one domain, unanimous A, both fit')
    # K4 edges all occur. No three disjoint edges exist on four vertices.
    paths=[a|b for a,b in combinations([1,2,4,8],2)]
    assert cover(paths)==3
    assert not any(not (a&b or a&c or b&c) for a,b,c in combinations(paths,3))
    for i in range(6):
        assert cover(paths[:i]+paths[i+1:])==2
    print('six paths on four domains, cover 3, no three disjoint paths')
    print('any single lost path drops cover to 2')


if __name__=='__main__':
    examples()
    census()
