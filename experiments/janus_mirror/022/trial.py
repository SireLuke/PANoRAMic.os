"""Generate target measurements without control metadata, then release a separate key."""
import csv
import sys
from fractions import Fraction as F
from random import Random
from pathlib import Path
from mirror import design, command, pilot, robust
from observers import taps
from reader import join, panel


def write(out):
    rng=Random(22021)
    plan=design((2,)*4)
    rng.shuffle(plan)
    # One missed reversal, in a setting with B=+1. Round IDs start at 1.
    flip=next(i for i,r in enumerate(plan) if r[1]==1 and i!=6)
    signs=[command(*r)*(-1 if i==flip else 1) for i,r in enumerate(plan)]
    assert robust([(*r,s) for r,s in zip(plan,signs)],1)==1
    values=[F(2),F(-1),F(0),F(1,20)]*6
    blind=[]
    key=[]
    for i,((a,b,m),s) in enumerate(zip(plan,signs)):
        k=f'R{i+1:02}'
        # Each target only gets its baseline, actual signed effect and noise.
        baseline=[(j+1)*a*b+3*j*a-2*b+(j%5)*m for j in range(24)]
        ys=[z+s*x+F(rng.randint(-10,10),100) for z,x in zip(baseline,values)]
        pulses=[]
        for w in range(3):
            # A different bad origin may be present in every good round.
            t=-s if w==i%3 else s
            pulses.extend(v+F(rng.randint(-8,8),10) for v in
                          taps(t,(-1)**w,2*w-i,3*w+i))
        if i==6:
            ys=[300+j for j in range(24)]
            pulses=list(taps(-s))*3
        blind.append([k,*ys])
        key.append([k,a,b,m,*pulses])
    def save(name,header,rows):
        with (out/name).open('w',newline='') as stream:
            csv.writer(stream,lineterminator='\n').writerows([header,*rows])
    rng.shuffle(blind)
    save('blind.csv',['id']+[f'D{i:02}' for i in range(24)],blind)
    save('key.csv',['id','a','b','live']+[f'{t}{p}' for t in 'MUV' for p in ('ip','im','op','om')],key)
    labels,cols,ids=join(out/'blind.csv',out/'key.csv')
    res,shared=panel(cols,F(1,10),1)
    assert shared==[(7,)]
    assert all(any(l<=x<=h for l,h in r) for r,x in zip(res,values))
    assert all(r[3]==s for i,(r,s) in enumerate(zip(cols[0],signs)) if i!=6)
    print('unexpected delivery',ids[flip],'replaced',ids[6],'24 targets covered')
    print('roots wrong on good rounds',*[sum(pilot(row[j:j+4])!=s
          for i,(row,s) in enumerate(zip(key,signs)) if i!=6) for j in (4,8,12)])


if __name__=='__main__':
    write(Path(sys.argv[1]) if len(sys.argv)>1 else Path('.'))
