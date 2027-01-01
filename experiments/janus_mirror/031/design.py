"""Search for a continuous single-reader implementation of the inferred symbol."""
from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
from invent import predict
from language import ALPHABET,train


def solve(rows):
    """Solve A x = b, with b last. Set free variables to zero."""
    m=[list(map(Q,r)) for r in rows]
    n=len(m[0])-1
    pivot={}
    for j in range(n):
        r=len(pivot)
        h=next((i for i in range(r,len(m)) if m[i][j]),None)
        if h is None:
            continue
        m[r],m[h]=m[h],m[r]
        div=m[r][j]
        m[r]=[x/div for x in m[r]]
        for i,row in enumerate(m):
            if i!=r and row[j]:
                m[i]=[x-row[j]*y for x,y in zip(row,m[r])]
        pivot[j]=r
    if any(row[-1] and not any(row[:-1]) for row in m):
        return None
    return tuple(m[pivot[j]][-1] if j in pivot else Q(0) for j in range(n))


def synth(alg):
    basis,rules,features=alg
    token=next(w for w in basis if len(w)==2)
    col=next(j for j,v in enumerate(features[token]) if v)
    probe='abc'[col]
    # Allowed interface: one read channel, the two generators and idle.
    letters=probe+token+'i'
    @lru_cache(None)
    def f(w):
        return predict(alg,w)[col]
    contexts=['']+list(ALPHABET)
    target=[f(h+token)-f(h+token[0])-f(h+token[1])+f(h) for h in contexts]
    for length in range(1,9):
        found=[]
        for prefix in product(letters,repeat=length-1):
            tape=''.join(prefix)+probe
            slots=[tape[:i] for i,key in enumerate(tape) if key==probe]
            if len(slots)<3:
                continue   # 1 and prior probe count already span up to two readings
            # An arbitrary constant per key and an unknown starting level must cancel.
            rows=[[1]*len(slots)+[0]]+[[s.count(c) for s in slots]+[0] for c in letters]
            rows.append([f(s) for s in slots]+[target[0]])
            if solve(rows) is None:
                continue
            for h,y in zip(contexts[1:],target[1:]):
                rows.append([f(h+s) for s in slots]+[y])
            coeff=solve(rows)
            if coeff:
                found.append((tape,coeff))
        if found:
            return found
    raise AssertionError('no implementation')


def play(tape,level,a,b,c,shifts,private,shared=0):
    out=[]
    for k in tape:
        if k=='c':
            out.append(level+c)
            c+=private
            b+=shared
        if k=='e':
            b+=a
        if k=='f':
            c+=b
        level+=shifts[k]
    return out


def read(weights,values):
    return sum(a*b for a,b in zip(weights,values,strict=True))


def main():
    alg,_,_=train(True,ALPHABET)
    answers=synth(alg)
    print('minimum actions',len(answers[0][0]),'implementations',len(answers))
    for tape,w in answers:
        print(tape,','.join(map(str,w)),'noise multiplier',sum(map(abs,w)))
    tests=0
    for values in product([-3,0,4],repeat=8):
        level,a,b,c,pc,pe,pf,private=values
        costs={'c':pc,'e':pe,'f':pf,'i':1}
        for tape,w in answers:
            assert read(w,play(tape,level,a,b,c,costs,private))==a
            tests+=1
    print('changed starting states and disturbances, successful tests',tests)
    for tape,w in answers:
        values=play(tape,11,3,-5,9,{'c':3,'e':3,'f':3,'i':3},5)
        print('example',tape,values,'result',read(w,values))
        spoiled=play(tape,11,3,-5,9,{'c':3,'e':3,'f':3,'i':3},5,shared=2)
        print('C also changes B by two',tape,read(w,spoiled))


if __name__=='__main__':
    main()
