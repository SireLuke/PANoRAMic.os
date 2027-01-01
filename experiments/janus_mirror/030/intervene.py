"""Experiment design, selective interventions and controls that must fail."""
from bench import profile,relocate,ignore_m
from learn import history,future
from machine import make,run,classes,oracle,compare,seeds,period


def predict(graph):
    # S either leaves everything alone or returns to the passive state
    # with the same current display. Infer that reference by X alone.
    at={}
    node=0
    while graph[node][0] not in at:
        at[graph[node][0]]=node
        node=graph[node][1]
    fixed=[(*row,i) for i,row in enumerate(graph)]
    clear=[(*row,at[row[0]]) for row in graph]
    return fixed,clear,compare(fixed,clear)


def device(n,g,w,word,source):
    # Physical position q, instrument offset b, phase h.
    q=b=h=0
    for key in word:
        if key=='X':
            delta=2*int(w[h])
            if source=='body':
                q=(q+1-delta)%n
            else:
                q=(q+1)%n
                b=(b-delta)%n
        elif key=='M':
            h=(h+int((q+b)%n==g))%len(w)
        elif key=='S':
            if source=='reader':
                h=0
        else:
            raise ValueError(key)
    return (q+b)%n,q


def scan():
    cases=[(n,g,'0'*(k-1)+'1') for n in range(3,9) for g in range(n) for k in range(2,6)]
    cases+= [(n,g,w) for name,n,g,w in seeds()]
    tests=identified=silent=0
    for n,g,w in cases:
        full=make(n,g,w)
        learned,_,_=history(oracle(full),8 if n!=7 or len(w)<7 else 12)
        fixed,clear,query=predict(learned)
        if period(w)==1:
            assert query is None
            silent+=1
            continue
        # Hidden evaluator checks both predictions for all finite words.
        actual1=[(*row,i) for i,row in enumerate(full)]
        actual2=[(*row,(i//len(w))*len(w)) for i,row in enumerate(full)]
        assert compare(actual1,fixed) is None and compare(actual2,clear) is None
        assert len(query)==g+w.index('1')+2 and query.count('S')==1
        measured=[]
        for world,model in [('body',fixed),('reader',clear)]:
            y,_=device(n,g,w,query,world)
            assert y==run(model,query)
            measured.append(y)
            tests+=1
        assert len(set(measured))==2
        identified+=1
    print('shortest selective probes',identified,'predicted endpoints',tests,'constant controls',silent)


def controls():
    n,g,w=8,4,'0001'
    plant=make(n,g,w)
    a,ac,proof=history(oracle(plant),8)
    print('first contradiction',*proof[0],'states',len(a),'schedule',profile(a))
    print('relocation length, site and query',*relocate(a))
    coarse,_,_=history(oracle(plant),8,interior_only=True)
    fail=compare(coarse,plant)
    assert len(coarse)==18 and fail is not None
    print('interior-only ablation',len(coarse),'states, shortest miss',fail,run(coarse,fail),run(plant,fail))
    original=make(n,g,w,'10000000')
    moved=make(n,g,w,'00010000')
    assert compare(original,ignore_m(original)) is None
    print('beacon at 0 never separates, moved to 3',compare(moved,ignore_m(moved)))
    fixed,clear,query=predict(a)
    q='XXXXMMMX'
    assert device(n,g,w,q,'body')==(3,3) and device(n,g,w,q,'reader')==(3,5)
    print('ordinary',q,'body and reader (display, physical)',device(n,g,w,q,'body'),device(n,g,w,q,'reader'))
    print('selective',query,'body and reader displays',run(fixed,query),run(clear,query))
    # An unintended reset of the body phase mimics the reader response.
    assert run(clear,query)==device(n,g,w,query,'reader')[0]
    print('off-target reset of body phase reproduces reader answer',run(clear,query))
    # Fixed memoryless relabeling cannot explain equal readings splitting on X.
    renamed=[((3*v+1)%n,x,m) for v,x,m in make(n,g,'0')]
    static,_,_=history(oracle(renamed),8)
    assert len(static)==n and compare(renamed,static) is None and relocate(static) is None
    print('static bijective relabeling',len(static),'states, no hidden cycle')
    # Merging displayed positions can require memory even in a passive system.
    projected=make(n,g,'0','10000000')
    model,_,_=history(oracle(projected),8)
    assert len(model)==n and compare(model,projected) is None
    print('coarse passive control',2,'symbols',len(model),'states, M inert')


def late():
    n,g=8,4
    long=make(n,g,'0'*33+'1')
    for label,learn in [('history',history),('future',future)]:
        budget=[]
        def measure(word):
            budget.append(word.count('M'))
            return run(long,word)
        guess=learn(measure,8)[0]
        late=compare(guess,long)
        assert max(budget)<33 and len(guess)==8 and len(late)==38
        print(label,'max M used',max(budget),'guessed',len(guess),'true',classes(long),
              'shortest missed length',len(late))
    # No gate or delay supplied to the search. Increase pulse lengths first.
    for pulses in range(1,65):
        for location in range(n):
            word='X'*location+'M'*pulses+'X'
            if run(long,word)!=run(guess,word):
                print('extending repeated-action sweep detects at',pulses,'pulses after',location,'steps')
                assert (pulses,location)==(33,4)
                return
    raise AssertionError


if __name__=='__main__':
    controls()
    late()
    scan()
