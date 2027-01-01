"""Train first, then compare against hidden machines and shortest experiments."""
import csv,sys
from pathlib import Path
from learn import history,future,align,coordinate
from machine import make,oracle,period,compare,classes,seeds,run


def ignore_m(graph):
    return [(v[0],v[1],i) for i,v in enumerate(graph)]


def beacon(graph,site):
    return [(int(v==site),x,m) for v,x,m in graph]


def relocate(learned):
    # Search single-site sensors against a learned no-effect control.
    candidates=[]
    for site in sorted(set(v[0] for v in learned)):
        test=beacon(learned,site)
        word=compare(test,ignore_m(test))
        if word is not None:
            candidates.append((len(word),site,word))
    return min(candidates) if candidates else None


def profile(learned):
    # Infer direction of X on each recovered phase in the chosen position labels.
    d,c=coordinate(learned)
    if d==1:
        return '0'
    signs=[set() for _ in range(d)]
    n=len(set(v[0] for v in learned))
    for s,(q,x,m) in enumerate(learned):
        signs[c[s]].add((learned[x][0]-q)%n)
    assert all(v in ({1},{n-1}) for v in signs)
    return ''.join('0' if v=={1} else '1' for v in signs)


def case(label,n,g,w,B):
    physical=make(n,g,w)
    lamp=make(n,g,w,'1'+'0'*(n-1))
    a,ac,ex=history(oracle(physical),B)
    b,bc=future(oracle(lamp),B)
    proposed=relocate(a)
    # No hidden number of states or equivalence oracle during training.
    assert compare(a,physical) is None and classes(a)==len(a)
    assert compare(b,lamp) is None and classes(b)==len(b)
    d=period(w)
    blind=d>1 and (2*g)%n==0
    assert align(a,b)==(not blind)
    assert len(a)==n*d and len(b)==(n if blind else n*d)
    assert coordinate(b)[0]==(1 if blind else d)
    assert profile(a)==w[:d]
    assert bool(ex)==(d>1)
    out=dict(case=label,n=n,gate=g,schedule=w,period=d,alpha=len(a),beta=len(b),
             alpha_reads=ac,beta_reads=bc,blind=int(blind),repair_reads=0,site='',challenge='')
    if d==1:
        assert proposed is None
    else:
        length,site,word=proposed
        out.update(site=site,challenge=word)
        assert length==g+w.index('1')+1
        if blind:
            moved=make(n,g,w,''.join(str(int(i==site)) for i in range(n)))
            repaired,rc=future(oracle(moved),B)
            assert compare(repaired,moved) is None and align(a,repaired)
            assert run(moved,word)!=run(ignore_m(moved),word)
            out['repair_reads']=rc
    return out


def main():
    data=[]
    for n in range(3,9):
        for g in range(n):
            for r in range(1,6):
                data.append(case('grid',n,g,'0' if r==1 else '0'*(r-1)+'1',8))
    for label,n,g,w in seeds():
        data.append(case(label,n,g,w,12))
    for name,chunk in [('grid',data[:165]),('029',data[165:]),('total',data)]:
        print(name,'cases',len(chunk),'nontrivial',sum(r['period']>1 for r in chunk),
              'initial alignments',sum(not r['blind'] for r in chunk),'rescued',sum(r['blind'] for r in chunk))
        print('distinct reset words per call summed, history / future / relocation',
              *(sum(r[k] for r in chunk) for k in ('alpha_reads','beta_reads','repair_reads')))
    for r in data[165:]:
        print(r['case'],r['schedule'],'period',r['period'],'states',r['alpha'],r['beta'])
    if len(sys.argv)>1:
        with Path(sys.argv[1]).open('w',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=data[0],lineterminator='\n')
            writer.writeheader()
            writer.writerows(data)


if __name__=='__main__':
    main()
