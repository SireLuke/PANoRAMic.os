"""Worst-case error in integer units. Graph distances checked against closed forms."""
from fractions import Fraction as Q
from heapq import heappush, heappop
from itertools import combinations
from math import inf
from pathlib import Path
import sys
from anchors import support
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'036'))
from network import local, nested, bfs, graph, sign, sites


def distances(n, design):
    g = graph(n, design(n))
    return {p:bfs(g,p) for p in g}


def doubled(n, edges, retained, mode, eps, eta, z):
    # Nodes (variable,sign). Ground has one copy. Bias is a distinct variable.
    g = {}
    def edge(a,b,c):
        g.setdefault(a,[]).append((b,c))
        g.setdefault(b,[]).append((a,c))
    for s in (-1,1):
        for a,b in edges:
            edge((a,s),(b,-s),eps)
        for a in retained:
            dest = 'zero' if mode=='fixed' else ('bias',-s*(sign(a) if mode=='oriented' else 1))
            edge((a,s),dest,eta)
    root = (z,1)
    dist, todo, i = {root:0}, [(0,0,root)], 0
    while todo:
        r,_,v = heappop(todo)
        if dist[v] != r:
            continue
        if v == (z,-1):
            return Q(r,2)
        for u,w in g[v]:
            if r+w < dist.get(u,inf):
                i += 1
                dist[u] = r+w
                heappush(todo,(r+w,i,u))
    return inf


def raw(D, kept, z, eps, eta):
    P = [a for a in kept if sign(a)>0]
    N = [a for a in kept if sign(a)<0]
    if not P or not N:
        return inf
    p,q = [eps*min(D[z][x] for x in group) for group in (P,N)]
    c = eps*min(D[u][v] for u in P for v in N)
    return min(eta+Q(p+q,2), 2*eta+min(p,q)+Q(c,2))


def validate():
    count = checks = 0
    for n in (2,4,8):
        A = [(0,0),(1,1),(n-1,n-1),(0,1),(1,0),(0,n-1)]
        for design in (local,nested):
            D, edges = distances(n,design), design(n)
            for z in ((0,0),(n-1,n-1),(n//2,0)):
                for eps,eta in ((0,1),(1,0),(2,1)):
                    for mode in ('fixed','raw','oriented'):
                        vals = []
                        for kept in combinations(A,len(A)-2):
                            result = doubled(n,edges,kept,mode,eps,eta,z)
                            if mode=='raw':
                                assert result == raw(D,kept,z,eps,eta)
                            if mode=='fixed':
                                assert result == eta+eps*min(D[z][x] for x in kept)
                            if mode=='oriented':
                                assert result==inf
                            vals.append(result)
                            count += 1
                        R = max(vals)
                        if mode=='fixed':
                            assert R==eta+eps*sorted(D[z][x] for x in A)[2]
                        if n==2:
                            # Construct an actual common record from a worst deletion.
                            # Keep four anchors centered. Split the two exceptions
                            # between the two worlds to realize a single fault each.
                            idx = lambda a:a[0]*n+a[1]
                            E = [(idx(a),idx(b),0,eps) for a,b in sorted(edges)]
                            worst = list(combinations(range(6),4))[vals.index(R)]
                            reports = [(idx(A[i]),0,eta,sign(A[i])) for i in worst]
                            U,C = support(n*n,E,reports,idx(z),0,mode,False)
                            assert U==[(-R,R)]
                            if R!=inf:
                                field = C[0][-1]
                                out = sorted(set(range(6))-set(worst))
                                for j,t in zip(out,(-1,1)):
                                    a = A[j]
                                    y = t*(field[idx(a)]+(field[-1] if mode=='raw' else 0))
                                    reports.append((idx(a),y,eta,sign(a)))
                                # Scale by two to retain exact integer inputs.
                                data = [(i,int(2*y),2*e,s) for i,y,e,s in reports]
                                U,_ = support(4,[(i,j,0,2*e) for i,j,y,e in E],data,idx(z),1,mode,False)
                                assert U[0][0]==-2*R and U[-1][1]==2*R
                                checks+=1
    print('doubled graph vs formulas',count,'sharp common records',checks)


def placements():
    n = 8
    A = [(0,0),(0,2),(2,0),(7,6),(6,7),(5,6)]
    for design in (local,nested):
        D = distances(n,design)
        ecc = {a:max(d.values()) for a,d in D.items()}
        best = inf
        number = 0
        for a,b,c in combinations(sites(n),3):
            # f=1. Third-nearest of three equals the farthest.
            r = max(ecc[a],ecc[b],ecc[c])
            if r<best:
                best,number,example = r,1,(a,b,c)
            elif r==best:
                number+=1
        print(design.__name__,'fixed, one fault, 41664 distinct triplets, best worst radius',
              best,'attained by',number,'example',example)
        assert best == max(sorted(D[z][a] for a in example)[2] for z in sites(n))
        vals = {z:max(raw(D,kept,z,1,0) for kept in combinations(A,4)) for z in sites(n)}
        print(design.__name__, 'raw offset, six anchors, one fault, eps 1 eta 0, corner',
              vals[0,0], 'worst',max(vals.values()))
        for z in ((0,0),(5,5)):
            assert vals[z]==max(doubled(n,design(n),kept,'raw',1,0,z) for kept in combinations(A,4))
    D = distances(n,local)
    K = [(0,0),(7,7),(7,6)]
    r = raw(D,K,(0,0),1,0)
    assert r==doubled(n,local(n),K,'raw',1,0,(0,0))==Q(1,2)
    print('remote calibration, no faults, eps 1 eta 0, nearest pair only 13/2, all three',r)


def centers():
    # Extract one row and use the product metric on the full grid.
    for k in range(1,9):
        n=2**k
        for design in (local,nested):
            row={i:[] for i in range(n)}
            for (i,j),(p,q) in design(n):
                if j==q==0:
                    row[i].append(p)
                    row[p].append(i)
            ecc=[max(bfs(row,i).values()) for i in row]
            r=min(ecc)
            mid=[i for i,v in enumerate(ecc) if v==r]
            assert (r,mid)==((n//2,[n//2-1,n//2]) if design==local else (k,[0,n-1]))
            print(design.__name__,n,'axis centers',*mid,'optimal grid radius',2*r)


if __name__=='__main__':
    validate()
    placements()
    centers()
