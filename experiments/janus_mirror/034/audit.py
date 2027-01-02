"""Exact recovery with fixed and adaptive agendas. Majority bits already archived."""
from functools import lru_cache
from collections import Counter
from itertools import product,combinations
from council import VOTERS,MARKS,trace,words


def lead(n,i):
    return (i,)+tuple(j for j in range(n) if j!=i)


def other(last):
    return next(t for t in VOTERS if t!=last)


def head(d,last):
    return '?' if d in ('-',last) else d


def fixed(e):
    # One first-row block per question. Multiplicities e+1, e+1, e.
    return 'A'*(e+1)+'B'*(e+1)+'C'*e


def fixed_checks():
    for e in range(5):
        schedule=fixed(e)
        rows={d:''.join(head(d,t) for t in schedule) for d in MARKS}
        distance=min(sum(x!=y for x,y in zip(u,v)) for u,v in combinations(rows.values(),2))
        assert distance==2*e+1
        for n in range(3*e+2):
            assert all(n-max(i,j,n-i-j)<2*e+1 for i in range(n+1) for j in range(n-i+1))
        print('bad runs',e,'fixed per question',len(schedule),'minimum distance',distance)
    for n in range(1,5):
        for i in range(n):
            for d in VOTERS:
                same=d*n
                missing=d*i+'-'+d*(n-1-i)
                for j,last in product(range(n),VOTERS):
                    order=lead(n,j)
                    def answer(w):
                        return trace(''.join(w[k] for k in order),last)
                    assert (answer(same)!=answer(missing))==(j==i and last!=d)


def complete(n,last,record,ask):
    # Correct if this block (baseline plus follow-ups) has no bad runs.
    result=[]
    for i,t in enumerate(record):
        if t=='?':
            # Only '-' and last are possible. Put this question first with
            # that voter in the opening pair.
            t=ask(lead(n,i),other(last))[0]
            result.append('-' if t=='?' else t)
        else:
            result.append(t)
            last=t
    return ''.join(result)


def clean(n,ask):
    return complete(n,'C',ask(tuple(range(n)),'C'),ask)


def robust(n,ask):
    natural=tuple(range(n))
    x=ask(natural,'C')
    y=ask(natural,'B')
    silent='?'*n
    if x==y==silent:
        # Nonempty truth would require one already spoiled baseline.
        a=ask(natural,'A')
        b=ask(natural,'A')
        if a!=b or a==silent:
            return '-'*n
        return complete(n,'A',a,ask)
    u=complete(n,'C',x,ask)
    v=complete(n,'B',y,ask)
    if u==v:
        return u
    # A disagreement proves the only bad run has already occurred.
    i=next(i for i in range(n) if u[i]!=v[i])
    last=next(z for z in VOTERS if head(u[i],z)!=head(v[i],z))
    reply=ask(lead(n,i),last)[0]
    return u if reply==head(u[i],last) else v


@lru_cache(None)
def legal(n,last):
    if n==0:
        return ('',)
    return tuple(t+rest for t in '?ABC' if t!=last
                 for rest in legal(n-1,last if t=='?' else t))


@lru_cache(None)
def reply(w,agenda,last):
    return trace(''.join(w[i] for i in agenda),last)


def trial(w,policy,bad=None):
    count=0
    def ask(agenda,last):
        nonlocal count
        count+=1
        if bad is not None and count==bad[0]:
            return legal(len(w),last)[bad[1]]
        return reply(w,agenda,last)
    result=policy(len(w),ask)
    assert result==w,(w,bad,result)
    return count


def adaptive_checks():
    for n in range(1,9):
        longest=max(trial(w,clean) for w in words(n))
        assert longest==n+1
        print('clean n',n,'worst',longest)
    for n in range(1,5):
        stats=Counter()
        assert all(len(legal(n,h))==3**n for h in VOTERS)
        for w in words(n):
            # Every bad run has a clean prefix. Place it only where the
            # fault-free algorithm actually makes a request.
            m=trial(w,robust)
            for bad in product(range(1,m+1),range(3**n)):
                stats[trial(w,robust,bad)]+=1
        assert max(stats)==2*n+2
        print('one replacement n',n,'cases',sum(stats.values()),'lengths',dict(sorted(stats.items())))


if __name__=='__main__':
    fixed_checks()
    adaptive_checks()
