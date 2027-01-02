"""Static panel and adaptive two-vote stopping rule. Python 3.12."""
from itertools import product

VOTERS='ABC'
MARKS='-ABC'


def ballots(majority,marks):
    """Each row has one majority bit and either no dissenter or one dissenter."""
    return [tuple(int(m) ^ (name==d) for name in VOTERS)
            for m,d in zip(majority,marks,strict=True)]


def sit(rows,order='ABC'):
    """Direct vote implementation. A skipped ballot is never read."""
    transcript=[]
    for row in rows:
        u,v,w=order
        a,b=row[VOTERS.index(u)],row[VOTERS.index(v)]
        if a==b:
            transcript.append((a,'?'))
        else:
            majority=row[VOTERS.index(w)]
            loser=u if a!=majority else v
            transcript.append((majority,loser))
            order=w+v+u if loser==u else u+w+v
    return (''.join(str(t) for t,_ in transcript),
            ''.join(k for _,k in transcript),order)


def trace(marks,last='C'):
    """Reduced implementation for a fixed majority stream."""
    t=[]
    for mark in marks:
        if mark=='-' or mark==last:
            t.append('?')
        else:
            t.append(mark)
            last=mark
    return ''.join(t)


def options(record,last='C'):
    """World set factors into choices at each position."""
    for event in record:
        if event=='?':
            yield '-'+last
        else:
            assert event in VOTERS and event!=last
            yield event
            last=event


def replay_pair(w):
    # First complete pass and second complete pass with different initial last.
    return trace(w,'C'),trace(w,'B')


def words(n):
    return map(''.join,product(MARKS,repeat=n))


def bits(n):
    return map(''.join,product('01',repeat=n))
