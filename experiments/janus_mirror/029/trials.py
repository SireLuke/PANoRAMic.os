"""Evaluation only. No source rank, window name or target file enters plan()."""
from pathlib import Path
from observer import plan,short,trace,membership,unpack,inspect,legal
import json,sys

base=Path(__file__).resolve().parent.parent


def cases():
    rows=json.loads((base/'027/disputes.json').read_text())
    log=(base/'028/repair.txt').read_text().splitlines()
    assert len(rows)==8
    for d,line in zip(rows,log[:8],strict=True):
        assert int(line.split()[0])==d['start']
        ps=d['tags']
        a,b,c=int(d['original']),int(d['alternative']),int(line.split()[-1])
        assert len(ps)==len(set(ps))==16 and all(legal(x) for x in (a,b,c))
        assert all((a%p==b%p)==(h<13) for h,p in enumerate(ps))
        yield d['start'],(a,b),c,ps


def reads(x,ps):
    return [(p,x%p) for p in ps]



def run():
    results=[]
    for start,pair,c,ps in cases():
        a,b=pair
        opening=reads(c,ps[13:])
        guess,d,sizes,order=plan(pair,opening,ps[:13])
        assert guess==c and c!=d and d not in pair
        assert opening==reads(d,ps[13:])
        assert short(pair,opening)==(a,)
        assert all(x%p!=a%p for x in (c,d) for p in ps[:13])
        assert all(c%p!=d%p for p in ps[:13])
        assert trace(pair,reads(c,ps))==trace(pair,reads(d,ps))=='.'*13+'AA.'
        # Three worlds with the same data, including a genuine A world.
        for x in [c,d,a]:
            rows=opening+reads(x,order)
            assert list(inspect(rows))==[x]
            assert membership(pair,rows[:3])=='unresolved'
            assert membership(pair,rows[:15])==('inside' if x==a else 'outside, conditional on full model')
            if x!=a:
                assert not short(pair,rows[:4])
                assert inspect(rows[:15])=={x:None}
        # Under C or D one altered word anywhere in the 16 slots can
        # mask at most one of the first three disagreements with A.
        for x in [c,d]:
            for j in range(5):
                rows=opening+reads(x,order[:2])
                for candidate in pair:
                    bad=rows.copy()
                    bad[j]=(bad[j][0],candidate%bad[j][0])
                    assert not short(pair,bad)
            first4=opening+reads(x,order[:1])
            first4[-1]=(order[0],a%order[0])
            assert short(pair,first4)==(a,)
        print(start,'marks C D',len(unpack(c)),len(unpack(d)),
              'safe omissions',sizes.count(1),'leave slot',ps.index(order[-1])+1,
              '15-word list sizes',' '.join(map(str,sizes)))
        results.append(dict(start=start,a=str(a),b=str(b),c=str(c),d=str(d),tags=ps,
                            order=[ps.index(p)+1 for p in order],sizes=sizes,
                            marks=[list(unpack(x)) for x in (c,d)]))
    print('13 withheld values per world. First exact rank hits 104/104 in C, 0/104 in D.')
    print('safe omissions',sum(r['sizes'].count(1) for r in results),'of 104')
    common=[j+1 for j in range(13) if all(r['sizes'][j]==1 for r in results)]
    print('safe to omit in all eight',common)
    assert common==[8,12]
    return results


if __name__=='__main__':
    data=run()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(data,indent=1)+'\n')
