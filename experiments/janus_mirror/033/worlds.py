"""Train on lights, then work entirely with the learned tables."""
from collections import Counter
from pathlib import Path
from itertools import permutations,product
import sys,json
from observe import train,ring,mismatch,paired
from common import shared


def uniform_witness(a,b,codes):
    # One source word, tested against every translated target word.
    for n in range(6):
        good=[]
        for letters in product(a.alphabet,repeat=n):
            w=''.join(letters)
            if all(a(w)!=b(w.translate(str.maketrans(a.alphabet,k))) for k in codes):
                good.append(w)
        if good:
            return good
    raise ValueError('none through five')


def main():
    left,L=train(ring(6,2))
    right,R=train(ring(6,3,'nmkl'))
    codes=[''.join(p) for p in permutations(right.alphabet)]
    print('trained key sets',left.alphabet,right.alphabet)
    for m,log in ((left,L),(right,R)):
        print('states',len(m.rows),'queries',log['queries'],'comparisons',log['comparisons'])
    catalog={}
    for title,n,r in [('renaming',6,2),('different',6,3),('partial',4,3),('coprime',5,3)]:
        b=right if title=='different' else train(ring(n,r,'nmkl'))[0]
        table={}
        for code in codes:
            word=mismatch(left,b,code)
            k,_,_=shared(left,b,[code])
            table[code]=dict(witness=word,common=k)
        catalog[title]=table
        print(title,'exact',[c for c in codes if table[c]['witness'] is None],
              'sizes',dict(sorted(Counter(d['common'] for d in table.values()).items())))
    table=catalog['different']
    good=uniform_witness(left,right,codes)
    print('shortest universal witnesses',len(good),'length',len(good[0]),'example',good[0])
    assert len(good)==30 and good[0]=='abcdd' and left(good[0])==1
    assert len({good[0].translate(str.maketrans('abcd',k)) for k in codes})==24
    best=max(codes,key=lambda k:table[k]['common'])
    k,(p,q),rows=shared(left,right,[best])
    assert k==6 and best=='nmkl'
    assert len(paired(left,right,best))==36
    # Independently compare with the simulator's hidden dial after training.
    for i,w in enumerate(L['reps']):
        assert p[i]==p[left.state('a'*(ring(6,2).state(w)//2))]
    for i,w in enumerate(R['reps']):
        assert q[i]==p[left.state('a'*(ring(6,3,'nmkl').state(w)//3))]
    print('best',best,'states',k,'pair states',len(paired(left,right,best)))
    print('lamps after dd versus ll',left('dd'),right('ll'))
    for allowed in ([best],[best,'nlkm'],codes):
        print('maps',len(allowed),'robust common states',shared(left,right,allowed)[0])
    # A third evaluator runs only the new six-state dictionary.
    total=0
    for n in range(9):
        for w in product('abcd',repeat=n):
            x=y=z=0
            for t in w:
                x=left.step(x,t)
                y=right.step(y,best['abcd'.index(t)])
                z=rows[z]['abcd'.index(t)]
            assert p[x]==q[y]==z
            total+=1
    print('all words through depth eight',total,'PASS')
    if len(sys.argv)>1:
        out=dict(A=left,B=right,training=[L,R],catalog=catalog,universal=good,
                 shared=dict(map=best,from_A=p,from_B=q,actions=rows))
        Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
