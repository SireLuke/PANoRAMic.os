"""Connect local acquisitions to the public schedule and the separate reader."""
from hashlib import sha256
from pathlib import Path
import sys
from itertools import product
from panel import simulate,windows
from witness import agree,read_sector,store,Reader,inverse
from alternatives import changes

parent=Path(__file__).resolve().parents[1]/'025'
assert sha256((parent/'observers.py').read_bytes()).hexdigest()=='1f71f763195a7730c77b9d4160c13c7ced6dd77c22a554ba93e1a0dcbab4eba0'
sys.path.insert(0,str(parent))
from observers import queue


def ingest(local_signs,team):
    correct=read_sector(local_signs)
    streams=[correct]*3
    # The bad origin reports spurious transitions throughout its entire sector.
    streams[(team+1)%3]^=(1<<96)-1
    sector,flags=agree(streams)
    assert sum(bool(x) for x in flags)==1
    return sector,flags


def piece(sector):
    # No absolute starting polarity. Every team can pick a local plus.
    p=['+']
    for k in range(96):
        p.append(('-' if p[-1]=='+' else '+') if (sector>>k)&1 else p[-1])
    return p


def main():
    checks=0
    for w,(t,s,n) in enumerate(windows()):
        # Check q=0 and q=6 against 025 at every tie orientation.
        for phase in range(48):
            for q,k in ((0,1),(6,8)):
                ids,curve=queue(s,k,phase)
                trial=simulate(s,q,phase)
                assert (trial['points'],trial['score'])==(ids,curve[-1])
                checks+=1
        sector_data=[ingest(s[j:j+97],j//96) for j in range(0,768,96)]
        sectors=[x for x,_ in sector_data]
        stored,_=store(sectors,n)
        # Each sector has a separate orientation. Only relative edge signs
        # matter for the local decisions. Compare all submitted bids.
        logged=simulate(s,5)
        for i,bits in enumerate(sectors):
            local=piece(bits)
            for step in logged['log']:
                d,width,_,a,b=step['bids'][i]
                assert int(local[a-i*96]!=local[b-i*96])==d and b-a==-width
        # Here all three possible bad
        # acquisition origins are exercised per sector, with a drifting error.
        options=[]
        for j in range(8):
            local=[]
            for bad in range(3):
                streams=[sectors[j]]*3
                streams[bad]^=(1<<((3*j+bad)%96))
                val,flags=agree(streams)
                assert flags[bad] and val==sectors[j]
                local.append(val)
            options.append(local)
        assert all(list(xs)==sectors for xs in product(*options))
        # Recover without consulting the source or the bids.
        reader=Reader(n,tuple((t+j)%3 for j in range(8)))
        words=[stored[i] for i in reader.ids]
        words[2*w]^=1
        x,wrong=reader.read(words)
        recovered=inverse(n,x)
        assert wrong==reader.ids[2*w] and recovered==changes(s)
        # Reverse direction: sectors can be rebuilt from the recovered list.
        rebuilt=[sum(1<<(i%96) for i in recovered if i//96==j) for j in range(8)]
        assert rebuilt==sectors and store(rebuilt,n)[0]==stored
        print(t,'q5',logged['score'],'erased 8, corrected slot',wrong,
              'rebuilt',len(recovered),'occupied bins, re-encoded 24 words')
    print('025 schedule checks',checks,'single-bit origin patterns',8*3**8)


if __name__=='__main__':
    main()
