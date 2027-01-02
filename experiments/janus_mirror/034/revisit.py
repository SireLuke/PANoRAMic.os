"""What is visible if we may change the first pair or reverse the agenda?"""
from collections import Counter
from itertools import combinations
from math import prod
from council import VOTERS,words,replay_pair,trace,ballots,sit,options


def compress(w):
    blocks=[]
    for i,x in enumerate(w):
        if x=='-':
            continue
        if not blocks or blocks[-1][0]!=x:
            blocks.append([x,i,i])
        else:
            blocks[-1][-1]=i
    return blocks


def exponents(w):
    blocks=compress(w)
    if not blocks:
        return 0,0
    forward=len(w)-blocks[0][1]-len(blocks)
    both=sum(max(0,b-a-1) for _,a,b in blocks)
    return forward,both


def pool(n,logs):
    allowed=[set('-ABC') for _ in range(n)]
    for agenda,last,record in logs:
        for i,subset in zip(agenda,options(record,last),strict=True):
            allowed[i].intersection_update(subset)
    return allowed


def histories(n):
    F=Counter(); B=Counter()
    for w in words(n):
        p=replay_pair(w)
        q=replay_pair(w[::-1])
        F[p]+=1;B[p,q]+=1
    assert len(F)==(3**(n+1)-1)//2
    for w in words(n):
        p=replay_pair(w)
        q=replay_pair(w[::-1])
        f,b=exponents(w)
        assert F[p]==2**f and B[p,q]==2**b
        logs=[(range(n),k,r) for k,r in zip('CB',p)]
        forward=pool(n,logs)
        logs.extend((range(n-1,-1,-1),k,r) for k,r in zip('CB',q))
        both=pool(n,logs)
        assert prod(map(len,forward))==2**f and prod(map(len,both))==2**b
        # The omitted third starting choice adds no constraints.
        for v,order,seq in [(forward,range(n),w),(both,range(n-1,-1,-1),w[::-1])]:
            assert all(v[i]<=set(choice) for i,choice in zip(order,options(trace(seq,'A'),'A')))
    return F,B


def triangle():
    logs=[]
    for w in ('AAA','A-A'):
        print('forward and reverse records',w,replay_pair(w),replay_pair(w[::-1]))
    for start in range(3):
        agenda=[(start+j)%3 for j in range(3)]
        logs.append((agenda,'C',trace('AAA')))
    for n in range(1,4):
        results=[prod(map(len,pool(3,group))) for group in combinations(logs,n)]
        assert set(results)=={2**(3-n)}
        print(n,'of three cyclic reports',results,'possible worlds')


def drift():
    fixed=ballots('00000000','AAAAAAAA')
    gone=ballots('00000000','--------')
    first=sit(fixed)
    second=sit(fixed,first[-1])
    alternative=sit(gone,first[-1])
    assert first[1]=='A???????' and second==alternative and second[1]=='?'*8
    assert sit(fixed,'ABC')!=sit(gone,'ABC')
    print('unchanged truth, learned order',first,second)
    print('no dissenter, same second transcript',alternative)


if __name__=='__main__':
    for n in range(1,9):
        F,B=histories(n)
        assert max(F.values())==2**(n-1) and max(B.values())==2**max(n-2,0)
        print('n',n,'worlds',4**n,'forward classes',len(F),'both classes',len(B),
              'max sizes',max(F.values()),max(B.values()))
    print('n=8 forward histogram class size:count',dict(sorted(Counter(F.values()).items())))
    print('n=8 both histogram class size:count',dict(sorted(Counter(B.values()).items())))
    triangle()
    drift()
