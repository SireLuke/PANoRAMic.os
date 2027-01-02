"""Small minimax games. Use explicit ballots, no imports from the other tests."""
from itertools import permutations,product
from functools import lru_cache

def game(n,e):
    # Fix every known majority to zero. A 1 is a dissent.
    panels=list(product(((0,0,0),(1,0,0),(0,1,0),(0,0,1)),repeat=n))
    actions=set()
    for agenda in permutations(range(n)):
        for initial in permutations(range(3)):
            groups={}
            for i,panel in enumerate(panels):
                order=list(initial)
                report=[]
                for j in agenda:
                    row=panel[j]
                    first,second,last=order
                    if row[first]==row[second]:
                        report.append(3)
                    else:
                        k=0 if row[first] else 1
                        report.append(order[k])
                        order[2],order[k]=order[k],order[2]
                t=tuple(report)
                groups[t]=groups.get(t,0)|(1<<i)
            actions.add(tuple(sorted(groups.values())))
    actions=sorted(actions)
    # Layers track worlds with exactly j disagreements. A reply inconsistent
    # with every still viable panel is dominated by any less damaging reply.
    def step(S,mask):
        return tuple((r&mask)|((S[j-1]&~mask) if j else 0) for j,r in enumerate(S))

    @lru_cache(None)
    def win(S,depth):
        if sum(x.bit_count() for x in S)<=1:
            return True
        if depth==0:
            return False
        # A pair may be forced to disagree on each next trial. Even then
        # they can share a history until their remaining error budgets run out.
        budgets=[e-j for j,b in enumerate(S) for _ in range(min(b.bit_count(),2))]
        if sum(budgets[:2])>=depth:
            return False
        active=sum(S)
        for move in actions:
            parts=[p for p in move if p&active]
            if len(parts)<2:
                continue
            parts.sort(key=lambda p:-(p&active).bit_count())
            if all(win(step(S,p),depth-1) for p in parts):
                return True
        return False
    start=((1<<len(panels))-1,)+(0,)*e
    return next(d for d in range(1,n*(3*e+2)+1) if win(start,d))


if __name__=='__main__':
    for n,maxe in [(1,5),(2,4),(3,3),(4,1)]:
        for e in range(maxe+1):
            answer=game(n,e)
            if n==1:
                assert answer==(3*(e+1)+1)//2+e
            if n>=2:
                assert answer>=(e+1)*(n+1)
            if e<=1:
                assert answer==(e+1)*(n+1)
            print('questions',n,'errors',e,'optimal adaptive',answer,flush=True)
