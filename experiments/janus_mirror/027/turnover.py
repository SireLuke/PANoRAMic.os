"""Independent downstream handoffs, simulated in isolation from the evaluator."""
from collections import Counter
from relay import boot,roll,inspect,tags
from event import windows,pack,canonical,unpack


def experiment(first,batch,steps):
    # The state entering a step contains only current tags and words.
    current=first
    origin={t for t,_ in current}
    del first
    retired=None
    stats=Counter()
    sequence=[]
    for step in range(1,steps+1):
        current,used=roll(current,step,batch)
        assert len(current)==len({p for p,w in current})==24
        remaining=len(origin.intersection(p for p,w in current))
        assert remaining==max(0,24-batch*step)
        if retired is None and remaining==0:
            retired=step
        stats.update(used)
        sequence.append((step,remaining,used.count(15),used.count(16)))
    assert retired==((24+batch-1)//batch)
    return current,stats,sequence



def main():
    print('registered tags',len(tags()),'range',min(tags()),max(tags()))
    totals=Counter()
    csv=['window,batch,step,founders_remaining,at_15,at_16']
    for t,ids in windows():
        start=boot(ids)
        ref=pack(ids)
        for batch,steps in ((24,256),(8,96),(3,96),(1,96)):
            last,stats,trace=experiment(start,batch,steps)
            # Reference answer stays outside the handoff API.
            assert all(w==ref%p for p,w in last)
            assert set(p for p,w in start).isdisjoint(p for p,w in last)
            assert inspect(last[:16])=={ref:None}
            assert unpack(next(iter(inspect(last[:16]))))==canonical(ids)
            assert stats[15]+stats[16]==steps*batch
            totals.update(stats)
            print(t,'batch',batch,'steps',steps,'finished at 15 / 16',stats[15],stats[16])
            if t==10000:
                csv.extend(','.join(map(str,(t,batch,*r))) for r in trace)
    print('total',sum(totals.values()),'at 15',totals[15],'at 16',totals[16])
    print('words requested',15*totals[15]+16*totals[16],'full baseline',16*sum(totals.values()))
    return '\n'.join(csv)+'\n'


if __name__=='__main__':
    from pathlib import Path
    import sys
    trace=main()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(trace)
