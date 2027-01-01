"""Self-contained handoff rules. Only the boot procedure receives the event."""
from math import isqrt,prod
from event import LIMIT,pack,unpack
from functools import lru_cache


@lru_cache(None)
def tags(bits=24):
    # Finite pool for reproducible, disjoint cohort tags in these tests.
    bound=1<<bits
    lo=bound-180000
    ok=bytearray([1])*(bound-lo)
    for q in range(2,isqrt(bound-1)+1):
        a=(-lo)%q
        ok[a::q]=bytes(len(range(a,len(ok),q)))
    pool=tuple(i+lo for i,v in enumerate(ok) if v)
    assert len(pool)>=24*257 and prod(pool[:14])>=LIMIT
    return pool


@lru_cache(None)
def registered():
    return frozenset(tags())


def boot(ids):
    """External setup, not available to successor nodes."""
    x=pack(ids)
    return tuple((p,x%p) for p in tags()[:24])


def merge(items):
    # All local, no persistent service. Return one residue and its modulus.
    if len(items)==1:
        p,r=items[0]
        return r%p,p
    h=len(items)//2
    x,a=merge(items[:h])
    y,b=merge(items[h:])
    return x+a*((y-x)*pow(a,-1,b)%b),a*b


def inspect(reports,check_shape=True):
    """Complete list for 15 or 16 distinct registered tags, at most one bad word.
    check_shape=False permits unused envelope ranks for a conservative check.
    """
    if len(reports) not in (15,16):
        raise ValueError('Use 15 or 16 responses')
    if len({p for p,r in reports})!=len(reports):
        raise ValueError('Repeated tag')
    if any(p not in registered() or type(r)!=int or not 0<=r<1<<24 for p,r in reports):
        raise ValueError('Unregistered tag or malformed payload')
    invalid=[p for p,r in reports if r>=p]
    if len(invalid)>1:
        return {}
    z,P=merge(reports)
    found={}
    for p,w in reports:
        if invalid and p!=invalid[0]:
            continue
        x=z%(P//p)
        if x>=LIMIT or x in found:
            continue
        if check_shape and unpack(x) is None:
            continue
        found[x]=p if x%p!=w else None
    return found


def successor(newtag,read):
    # read(j) delivers one distinct predecessor record on demand.
    if newtag not in registered():
        raise ValueError('Unknown destination')
    rows=[read(j) for j in range(15)]
    candidates=inspect(rows)
    if len(candidates)>1:
        rows.append(read(15))
        candidates=inspect(rows)
    if len(candidates)!=1:
        raise ValueError('No unique compatible record')
    x,culprit=next(iter(candidates.items()))
    return (newtag,x%newtag),len(rows),culprit


def cohort(newtags,paths):
    """Every member in a batch reads a snapshot of the previous cohort."""
    stats=[]
    for p,read in zip(newtags,paths,strict=True):
        stats.append(successor(p,read))
    return tuple(row for row,k,c in stats),tuple(k for row,k,c in stats)


def paths(old,step,n):
    # Each receiver sees two of three per triplet. Corrupt one of its first
    # 15 transmissions, independently of others. No target or old truth here.
    for dest in range(n):
        keep=[i for i in range(24) if i%3!=(step+dest+i//3)%3]
        # Odd step visits all 16 entries. Stagger order by destination.
        order=[keep[(5*j+step+3*dest)%16] for j in range(16)]
        fault=(7*step+dest)%15
        def get(j,order=order,fault=fault,step=step,dest=dest):
            p,x=old[order[j]]
            if j==fault:
                x=(x+1+(31*step+dest)%(p-1))%p
            return p,x
        yield get


def roll(old,step,batch):
    """Add a batch of fresh observers and remove the oldest batch."""
    start=24+(step-1)*batch
    keys=tags()[start:start+batch]
    assert len(keys)==batch and 1<=batch<=24
    added,stats=cohort(keys,paths(old,step,batch))
    return old[batch:]+added,stats
