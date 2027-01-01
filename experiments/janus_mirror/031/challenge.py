"""Handle an extra unintended C -> B disturbance on each measurement."""
from design import solve,play,read
from itertools import product


def signature(h):
    return [1,h.count('c'),h.count('e'),h.count('f'),
            sum(h[:j].count('c') for j,t in enumerate(h) if t=='f'),
            sum(h[:j].count('e') for j,t in enumerate(h) if t=='f')]


def search():
    # An idle can only cost more. Unknown additive effects are columns.
    # Delete i globally and drop its column to retain any working formula.
    detected=False
    for n in range(3,14):
        both=[]; first=[]
        for left in product('cef',repeat=n-1):
            if left.count('c')<2 or 'e' not in left or 'f' not in left:
                continue
            tape=''.join(left)+'c'
            seq=[signature(tape[:j]) for j,s in enumerate(tape) if s=='c']
            mat=[list(row)+[int(i==5)] for i,row in enumerate(zip(*seq))]
            a=solve(mat)
            if a is None:
                continue
            first.append((tape,a))
            mat[4][-1],mat[5][-1]=1,0
            s=solve(mat)
            if s is not None:
                both.append((tape,a,s))
        if first and not detected:
            print('shortest robust A',n,'tapes',len(first),'example',first[0][0])
            detected=True
        if both:
            print('shortest joint A and leakage',n,'tapes',len(both))
            return both
    raise AssertionError


def main():
    joint=search()
    tape,a,s=min(joint,key=lambda item:(sum(map(abs,item[1]))+sum(map(abs,item[2])),item[0]))
    print('joint example',tape,'A',','.join(map(str,a)),'leakage',','.join(map(str,s)))
    y=play(tape,11,3,-5,9,dict(c=3,e=3,f=3),5,shared=2)
    print('readings',y,'decoded',read(a,y),read(s,y))
    for i,v in enumerate(product([-2,0,3],repeat=9),1):
        x,A,B,C,kc,ke,kf,private,S=v
        readings=play(tape,x,A,B,C,dict(c=kc,e=ke,f=kf),private,S)
        assert (read(a,readings),read(s,readings))==(A,S)
    print('joint recovery tests',i)
    # A correlated change tied to e is structurally confounded with the target.
    print('if e adds A plus an arbitrary unknown offset, only their sum survives')


if __name__=='__main__':
    main()
