"""One continuous record. A report is taken immediately before its perturbation."""
from itertools import combinations,product
from fractions import Fraction as Q
from functools import lru_cache

KEYS='ABC'
# Shortest schedules. The dot consumes a time step and produces no report.
CLEAN='CACBCC.BBAABAC'
ROBUST='BABACCABB.CBCACAACB'


def design(word):
    count=[0]*4
    rows=[]
    for letter in word:
        j=(KEYS+'.').index(letter)
        if j<3:
            row=[0]*13
            row[4*j:4*j+4]=[1,*count[:3]]
            row[12]=count[3]
            rows.append(row)
        count[j]+=1
    return rows


def invert(rows):
    n=len(rows[0])
    work=[list(map(Q,row))+[Q(i==j) for j in range(len(rows))] for i,row in enumerate(rows)]
    for j in range(n):
        pivot=next((i for i in range(j,len(work)) if work[i][j]),None)
        if pivot is None:
            return None
        work[j],work[pivot]=work[pivot],work[j]
        v=work[j][j]
        work[j]=[a/v for a in work[j]]
        for i,row in enumerate(work):
            if i!=j and row[j]:
                work[i]=[x-row[j]*y for x,y in zip(row,work[j])]
    return [row[n:] for row in work[:n]]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b) if x)


@lru_cache(None)
def fitters(word,f):
    rows=design(word)
    mats=[]
    for missing in combinations(range(len(rows)),f):
        ids=[i for i in range(len(rows)) if i not in missing]
        mat=invert([rows[i] for i in ids])
        assert mat is not None
        mats.append((ids,mat))
    return mats


def decode(word,y,f=0):
    rows=design(word)
    assert len(y)==len(rows)
    for ids,mat in fitters(word,f):
        obs=[y[i] for i in ids]
        theta=tuple(dot(row,obs) for row in mat)
        if sum(dot(row,theta)!=v for row,v in zip(rows,y))<=f:
            return theta
    raise ValueError('no fit')


def median(values):
    return sorted(values)[1]


def effects(t):
    return tuple(median([t[4*i+1+j] for i in range(3)])-t[-1] for j in range(3))


def initial(t):
    return [t[4*i] for i in range(3)]


def end(word,t):
    return [v+sum(word.count(c)*t[4*i+1+j] for j,c in enumerate(KEYS))+word.count('.')*t[-1]
            for i,v in enumerate(initial(t))]


def trial(word,x,b,d,kick,local):
    b=list(b)
    y=[]
    for c in word:
        if c!='.':
            j=KEYS.index(c)
            y.append(x+b[j])
            i,l=local[j]
            b[i]+=l
            x+=kick[j]
        x+=d
    return y,x,b


def rank_checks():
    for word,f in [(CLEAN,0),(ROBUST,1)]:
        rows=design(word)
        checks=0
        for missing in combinations(range(len(rows)),2*f):
            assert invert([r for j,r in enumerate(rows) if j not in missing]) is not None
            checks+=1
        print(word,'reports',len(rows),'deletions',2*f,'full rank cases',checks)
    assert invert(design(CLEAN.replace('.',''))) is None
    # Test each placement of a single wait for these exact probe orders.
    for word,f in [(CLEAN,0),(ROBUST,1)]:
        seq=word.replace('.','')
        good=[]
        for j in range(len(seq)+1):
            rows=design(seq[:j]+'.'+seq[j:])
            if all(invert([r for i,r in enumerate(rows) if i not in bad]) is not None
                   for bad in combinations(range(len(rows)),2*f)):
                good.append(j)
        print('permitted wait cuts after',good,'for',seq)


def runs():
    kicks=(4,-2,0)
    d=3
    total=0
    for slots in product(range(3),repeat=3):
        loc=list(zip(slots,[7,-6,5]))
        for word,f in ((CLEAN,0),(ROBUST,1)):
            y,x,b=trial(word,11,[3,-5,9],d,kicks,loc)
            for i in (range(len(y)) if f else [-1]):
                vals=y.copy()
                if i>=0:
                    vals[i]+=(-1)**i*(91+i)
                t=decode(word,vals,f)
                assert effects(t)==kicks and t[-1]==d and end(word,t)==[x+v for v in b]
                total+=1
    print('27 nuisance placements, 27 clean and 486 damaged records',total)
    # Reset between two continuous scans. No trusted absolute start value.
    loc=[(0,7),(1,-6),(2,5)]
    y,x,b=trial(ROBUST,11,[3,-5,9],d,kicks,loc)
    y[2]+=10003
    first=decode(ROBUST,y,1)
    for i,rho in product(range(3),[-4,0,7]):
        after=b.copy()
        after[i]=17
        z,_,_=trial(ROBUST,x+d+rho,after,d,kicks,loc)
        z[14]-=101
        second=decode(ROBUST,z,1)
        changes=[p-q-first[-1] for p,q in zip(initial(second),end(ROBUST,first))]
        assert median(changes)==rho
        print('reset',KEYS[i],'display contrasts',*map(int,changes),'inferred body kick',int(median(changes)))
    # An off-model source moves two displays. Exact fit, wrong physical inference.
    a=[0,0,0]; b=[0,0,0]
    for c in ROBUST:
        assert a==b
        if c=='A':
            a[0]+=4; a[1]+=4
            b=[v+4 for v in b]; b[2]-=4
    print('indistinguishable two-channel artifact vs common kick plus one private cancellation',a)


if __name__=='__main__':
    rank_checks()
    runs()
