"""One scalar target, one arbitrary round. Rows carry command, pilot sign and value."""
from fractions import Fraction as F

cells=((-1,-1,0),(-1,-1,1),(1,-1,0),(1,-1,1))


def request(cell):
    a,b,m=cell
    return a*(b if m else 1)


def project(groups,eps,left):
    """Project the retained records allowing at most left=0 or 1 omissions."""
    assert left in (0,1) and eps>=0
    pieces=[]
    for omit in [None]+([(i,j) for i,g in enumerate(groups) for j in range(len(g))] if left else []):
        kept=[[v for j,v in enumerate(g) if (i,j)!=omit] for i,g in enumerate(groups)]
        if any(max(z)-min(z)>2*eps for z in kept):
            continue
        pieces.append((F(sum(max(z) for z in kept),4)-eps,F(sum(min(z) for z in kept),4)+eps))
    out=[]
    for lo,hi in sorted(pieces):
        if out and lo<=out[-1][1]:
            out[-1]=out[-1][0],max(out[-1][1],hi)
        else:
            out.append((lo,hi))
    return out


def collect(read,h,eps):
    """read(round_number,cell) returns observed net sign and scalar reading."""
    assert isinstance(h,int) and h>=0 and eps>0
    groups=[[] for _ in cells]
    rows=[]
    misses=0
    for t in range(1,10+h):
        if min(map(len,groups))<2:
            j=min(range(4),key=lambda i:len(groups[i]))
        else:
            j=max(range(4),key=lambda i:max(groups[i])-min(groups[i]))
        cell=cells[j]
        sign,y=read(t,cell)
        rows.append((*cell,sign,y))
        if sign!=request(cell):
            misses+=1
        else:
            groups[j].append(y*sign)
        if misses>h+1:
            return rows,[],None
        left=int(misses<=h)
        if min(map(len,groups))<1+left:
            continue
        out=project(groups,eps,left)
        if not out:
            return rows,[],None
        if out[-1][1]-out[0][0]<=2*eps:
            return rows,out,sum((out[0][0],out[-1][1]),F(0))/2
    raise AssertionError("budget exhausted without decision")
