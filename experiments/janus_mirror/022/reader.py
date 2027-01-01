"""Read a sealed measurement table and a separately supplied control log."""
import csv
import sys
from fractions import Fraction as F
from mirror import decode, show, verdict, witness


def join(observations, log):
    with open(observations, newline='') as stream:
        header,*data = csv.reader(stream)
    with open(log, newline='') as stream:
        names,*keys = csv.reader(stream)
    if (not data or len(header)<2 or header[0]!='id' or len(set(header))!=len(header)
            or any(len(r)!=len(header) for r in data)):
        raise ValueError('Invalid readings')
    if (names!=['id','a','b','live']+[f'{t}{p}' for t in 'MUV' for p in ('ip','im','op','om')]
            or any(len(r)!=16 for r in keys)):
        raise ValueError('Invalid pilot log')
    index={r[0]:r[1:] for r in data}
    if (len(index)!=len(data) or len(data)!=len(keys) or set(index)!={r[0] for r in keys}
            or '' in index):
        raise ValueError('Require unique matching identifiers')
    cols=[[] for _ in header[1:]]
    for k,a,b,m,*values in keys:
        row=int(a),int(b),int(m)
        if row[0] not in (-1,1) or row[1] not in (-1,1) or row[2] not in (0,1):
            raise ValueError('Invalid control')
        z=list(map(F,values))
        s=witness([z[i:i+4] for i in (0,4,8)])
        for dest,y in zip(cols,index[k]):
            dest.append((*row,s,F(y)))
    return header[1:],cols,[r[0] for r in keys]


def panel(cols,eps,f):
    # Shared omissions across target readers. Project the union of joint fits.
    if not cols or len(set(map(len,cols)))!=1:
        raise ValueError('Nonempty rectangular data required')
    fits=[decode(c,eps,f)[1] for c in cols]
    shared=sorted(set.intersection(*(set(d) for d in fits)))
    results=[]
    for d in fits:
        intervals=[]
        for x,y in sorted(d[k] for k in shared):
            if intervals and x<=intervals[-1][1]:
                intervals[-1]=intervals[-1][0],max(y,intervals[-1][1])
            else:
                intervals.append((x,y))
        results.append(intervals)
    return results,shared


if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('python reader.py blind.csv key.csv 1/10 1')
    names,cols,ids=join(*sys.argv[1:3])
    results,shared=panel(cols,F(sys.argv[3]),int(sys.argv[4]))
    print('compatible omissions by ID', [tuple(ids[i-1] for i in k) for k in shared])
    for name,intervals in zip(names,results):
        print(name,verdict(intervals),show(intervals))
