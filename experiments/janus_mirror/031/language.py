"""Synthetic laboratory, exact algebra check, and unseen long continuations."""
import sys
from pathlib import Path
from random import Random
from functools import lru_cache
from invent import learn,terms,predict,render

ALPHABET='abcdefghi'
START=(11,3,-5,9)


def plant(word,echo,start=START):
    x,*b=start
    for t in word:
        x+=3
        if t in 'abc':
            j='abc'.index(t)
            x+=(4,-2,0)[j]
            b[j]+=(7,-6,5)[j]
        elif t in 'dgh':
            j='dgh'.index(t)
            x+=(7,0,-4)[j]
            b[j]=0
        elif t=='e' and echo:
            b[1]+=b[0]
        elif t=='f' and echo:
            b[2]+=b[1]
        elif t not in 'efi':
            raise ValueError(t)
    return (x,*b)


def endpoint(word,echo):
    x,*b=plant(word,echo)
    return tuple(x+v for v in b)


def verify(language,echo):
    # Affine maps on four coordinates agree everywhere if equal on
    # the origin and four coordinate unit vectors.
    basis,rules,features=language
    for k in range(-1,4):
        origin=tuple(int(j==k) for j in range(4))
        @lru_cache(None)
        def contrast(w):
            v=[0]*5
            for t,n in terms(w).items():
                for j,x in enumerate((1,*plant(t,echo,origin))):
                    v[j]+=x*n
            return v
        for w,c in rules.items():
            assert all(v==sum(a*contrast(t)[j] for t,a in c.items())
                       for j,v in enumerate(contrast(w)))
    return len(rules)-1


def train(echo,order):
    seen=set()
    @lru_cache(None)
    def read(w):
        seen.add(w)
        return endpoint(w,echo)
    language=learn(order,read)
    exact=verify(language,echo)
    return language,seen,exact


def main():
    rng=Random(3101)
    for echo in (False,True):
        language,seen,exact=train(echo,ALPHABET)
        basis,rules,features=language
        print('echo',echo,'basis',len(basis),'definitions',','.join(w or 'I' for w in basis))
        print('training words',len(seen),'max length',max(map(len,seen)),'exact right products',exact)
        assert len(basis)==(11 if echo else 8)
        held=[''.join(rng.choices(ALPHABET,k=13+j%60)) for j in range(512)]
        assert all(w not in seen and predict(language,w)==endpoint(w,echo) for w in held)
        print('512 unseen words of lengths 13..72 PASS')
        # Shuffle generator order to test stability of dimension, not symbol names.
        for _ in range(6):
            order=''.join(rng.sample(ALPHABET,len(ALPHABET)))
            alternative,_,_=train(echo,order)
            assert len(alternative[0])==len(basis)
            assert all(predict(alternative,w)==endpoint(w,echo) for w in held[:8])
        print('six additional generator orders PASS')
        if echo:
            if len(sys.argv)>1:
                Path(sys.argv[1]).write_text(render(language))
            print('new composite symbols',[(w,features[w]) for w in basis if len(w)>1])
            assert 'ef' in basis and not rules['fe']
            for prefix in ('','a','d'):
                p=predict(language,prefix+'ef')
                q=predict(language,prefix+'fe')
                v=tuple(int(x-y) for x,y in zip(p,q))
                assert v==(0,0,plant(prefix,True)[1])
                print('order contrast after',prefix or 'empty',v)
            # An alternative apparatus agrees on the ENTIRE training interface.
            cutoff=max(map(len,seen))+1
            def delayed(w):
                x,y,z=endpoint(w,True)
                return x,y,z+int(w.count('i')>=cutoff)
            assert all(delayed(w)==endpoint(w,True) for w in seen)
            assert delayed('i'*cutoff)!=predict(language,'i'*cutoff)
            print('delayed exception invisible in training, disagrees at',cutoff,'idle commands')


if __name__=='__main__':
    main()
