"""Observer-side logic. Receives a pair, public tags, and available answers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'027'))
from event import LIMIT, unpack, pack
from relay import inspect, merge


def legal(x):
    pattern=unpack(x)
    if pattern is None:
        return False
    assert pack(pattern)==x
    return True


def perfect(rows,exclude=()):
    """First admissible rank in an arithmetic progression. Used on short views."""
    x,step=merge(rows)
    for rank in range(x,LIMIT,step):
        if rank not in exclude and legal(rank):
            return rank
    raise ValueError('no exact fit')


def short(pair,rows):
    return tuple(x for x in pair if sum(x%p!=w for p,w in rows)<=1)


def trace(pair,rows):
    a,b=pair
    return ''.join('+' if a%p==w==b%p else 'A' if a%p==w else
                   'B' if b%p==w else '.' for p,w in rows)


def plan(pair,opening,available):
    """Only the opening triplet and unopened tag identifiers enter this call."""
    a,b=pair
    assert short(pair,opening)==(a,)
    assert sum(w!=a%p for p,w in opening)==1
    guess=perfect(opening)
    other=perfect(opening,exclude=(guess,))
    assert {guess,other}.isdisjoint(pair)
    # A has used its only error. Its entire continuation is forced.
    forecasts=[(p,a%p) for p in available]
    sizes=[]
    for j in range(len(available)):
        answers=inspect(opening+forecasts[:j]+forecasts[j+1:])
        assert a in answers
        sizes.append(len(answers))
    # Leave the first successful omission until last.
    last=sizes.index(1)
    order=available[:last]+available[last+1:]+[available[last]]
    return guess,other,sizes,order


def membership(pair,rows):
    """Called on the specified opening and its extensions only."""
    old=short(pair,rows)
    if not old:
        return 'outside, conditional on full model'
    if len(rows)<15:
        return 'unresolved'
    full=inspect(rows)
    if not full:
        return 'inconsistent'
    return 'inside' if set(full)<=set(pair) else 'unresolved'
