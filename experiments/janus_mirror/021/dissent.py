"""One high reading and 23 lows. Compare five pure explanations."""
from itertools import combinations,product
from panel import N,read

NAMES = ('device','route','site','contact','response')


def predictions(r):
    out = []
    for j,(p,q) in enumerate(zip(r['line'],r['site'])):
        out.append((int(j==0),int(p==0),r['sign']*int(q==0),
                    int(j==q==0),r['sign']*int(j==q==0)))
    return dict(zip(NAMES,zip(*out)))


def span(a,b):
    diff = [v-w for v,w in zip(a,b)]
    return max(diff)-min(diff)


def decide(rows,obs,e,bad,amplitude=4):
    # Integer units with a chosen signal amplitude. Unknown baseline per round.
    # Feasibility needs range(y-prediction) <= 2e on every good round.
    return [name for name in NAMES if sum(
        span(y,[amplitude*k for k in row[name]])>2*e for row,y in zip(rows,obs))<=bad]


def main():
    rows = read()
    pred = [predictions(r) for r in rows]
    assert len(set(pred[0].values()))==1
    print('one elevated device for each pure explanation at initial identity')
    ids = [1,2,4,5,7,8]
    trials = [pred[i] for i in ids]
    for t in (0,1,2):
        def label(v):
            return next((('+' if x>0 else '-')+str(i) for i,x in enumerate(v) if x),'flat')
        print(t,*(label(pred[t][n]) for n in NAMES))
    for a,b in combinations(NAMES,2):
        widths = [span(r[a],r[b]) for r in trials]
        assert sum(v>=1 for v in widths)>=3
        print(a,b,'ranges',*widths)
    # Any vector with bounded independent coordinates lies in a continuous box.
    # Check representative endpoint noise on every signal-bearing position
    # plus one ordinary position, for each possible arbitrary replacement.
    count = 0
    for name,broken,wrong in product(NAMES,range(6),NAMES):
        for pattern in product((-1,1),repeat=4):
            obs = []
            for i,r in enumerate(trials):
                chosen = wrong if i==broken else name
                unit = [8*v+37*i for v in r[chosen]]
                active = sorted({k for v in r.values() for k,h in enumerate(v) if h})
                for j in range(N):
                    unit[j] += pattern[active.index(j) if j in active else -1]
                obs.append(unit)
            assert decide(trials,obs,1,1,8)==[name]
            count += 1
    print('unit gap, error 1/8, replacement and corner scenarios',count)
    twins = []
    for r in trials:
        high = r['device']
        if r['contact']==high:
            twins.append([4*v for v in high])
        else:
            twins.append([2*v-1 for v in high])
    accepted = decide(trials,twins,1,0)
    assert 'device' in accepted and 'contact' in accepted
    print('at error 1/4 a common record admits',*accepted)
    assert not decide(trials,[[12,-12]+[0]*(N-2)]*6,1,1)
    print('outside-model control has no candidate')
    # A source-sensitive defect and a real response have the same template.
    for r,p in zip(rows,pred):
        fault = tuple(r['sign']*int(i==0 and q==0) for i,q in enumerate(r['site']))
        assert fault==p['response']
    print('switch-sensitive contact twin matches all',N*len(rows),'readings')


if __name__=='__main__':
    main()
