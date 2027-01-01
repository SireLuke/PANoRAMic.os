"""Translation limit, hidden error, and an extra intervention."""
from itertools import combinations,combinations_with_replacement,permutations,product
from math import prod
from bench import apparatus, KEYS, MASK, OTHER, HIDDEN
from learn import count, future
from machines import words

TAPE='eccfeffcrfeferrece'


def one_shot():
    for n in (16,17):
        counts=[(sum(prod(t) for t in combinations(m,3)),m)
                for m in combinations_with_replacement(range(n+1),4) if sum(m)==n]
        print(n,'max triple sum',max(counts)[0],'eligible',[m for x,m in counts if x>=276])
    all_words=[''.join(v) for v in permutations(KEYS,3)]
    assert len(TAPE)==18
    # Position triples offer an independent check on the pattern counter.
    subs=[''.join(v) for v in combinations(TAPE,3)]
    values={p:subs.count(p) for p in all_words}
    assert len(set(values.values()))==24
    print('single tape',TAPE)
    print(' '.join(k+'='+str(v) for k,v in sorted(values.items(),key=lambda x:x[1])))
    for p in all_words:
        assert count(TAPE,p)==values[p]
        spare=next(t for t in KEYS if t not in p)
        # A candidate chooses the roles r,e,f and hence also c.
        translated=TAPE.translate(str.maketrans(p+spare,'refc'))
        for gain in (-2,-1,1,2):
            assert apparatus(translated,0,0,gain,MASK)==74+gain*values[p]
    for w in words(KEYS,3):
        assert sum(count(w,p)!=0 for p in all_words)<=1
    print('all 24 translations at four known nonzero gains PASS')
    # Unknown gain invalidates the fixed dictionary of readouts.
    assert 2*values['ref']==values['rfc']
    print('unknown gain collision 2 x ref = 1 x rfc')


def failures():
    a,s,r=3,2,4
    def clean(w):
        return apparatus(w,a,s,r,MASK)
    def delayed(w):
        return clean(w)+int(w.startswith('efre'))
    seen=set()
    def ask(w):
        h=w.translate(str.maketrans(OTHER,HIDDEN))
        seen.add(h)
        assert clean(h)==delayed(h)
        return delayed(h)
    b,_,_=future(OTHER,ask)
    assert all(clean(w)==delayed(w) for w in words(KEYS,3))
    raw='efre'
    x=b(raw.translate(str.maketrans(HIDDEN,OTHER)))
    assert raw not in seen and x==clean(raw)!=delayed(raw)
    print('both training interfaces blind to prefix',raw,'predicted',x,'actual',delayed(raw))
    # Old apparatus, two physically different starting offsets and e biases.
    for i,w in enumerate(words(KEYS,6),1):
        assert apparatus(w,3,s,r,MASK,2)==apparatus(w,5,s,r,MASK,0)
    print('physical twins',i,'through length six PASS')
    # New key d rezeros A, with an arbitrary level kick and a B kick.
    for i,(a,tau,kick,side) in enumerate(product(range(-3,4),repeat=4),1):
        def read(w):
            A=a; B=0; x=20
            for k in w:
                x+=kick if k=='d' else 3
                if k=='d':
                    A=0
                    B+=side
                if k=='e': B+=A+tau
                if k=='f': x+=B
            return x
        def order(h):
            return read(h+'ef')-read(h+'fe')
        assert order('d')==tau and order('')-order('d')==a
    print('trusted zero of A with free level and B changes',i,'PASS')




def two_shot():
    from math import gcd
    from fractions import Fraction as Q
    u,v='cefefrfcerf','rfcferfcrce'
    assert len(u)==len(v)==11
    pairs={''.join(p):(count(u,p),count(v,p)) for p in permutations(KEYS,3)}
    rays={}
    for pattern,(x,y) in pairs.items():
        d=gcd(x,y)
        assert d and (x//d,y//d) not in rays
        rays[x//d,y//d]=pattern
    print('pair',u,v)
    print(' '.join(p+'='+str(x)+','+str(y) for p,(x,y) in pairs.items()))
    for pattern,(x,y) in pairs.items():
        for delta in (Q(-3,7),Q(5,2),1,-4):
            p,q=x*delta,y*delta
            hypotheses=[k for k,(a,b) in pairs.items() if p*b==q*a]
            assert hypotheses==[pattern]
            assert (Q(p,x) if x else Q(q,y))==delta
    costs=[n for n in range(1,25) for k in range(n+1) if gcd(n,k)==1]
    assert sum(costs[:24])==133
    print('24 different rays. Minimum combined mass',sum(costs[:24]))
    print('unknown nonzero gain at four values x 24 translations PASS')


if __name__=="__main__":
    one_shot()
    failures()
    two_shot()
