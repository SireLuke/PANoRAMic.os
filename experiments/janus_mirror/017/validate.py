"""Cross-check the elimination in clocks.py with a separate linear program per cell pair."""
from itertools import combinations_with_replacement, product
from scipy.optimize import linprog
from clocks import cells, critical, ALL, G,U

if __name__=='__main__':
    checked=0
    for key,S in [((2000,120),ALL),((2000,117),(90,98)),((2000,123),ALL)]:
        for miss,B in product((0,1),(0,10000000)):
            q,attained,_=critical(key,S,miss,B)
            assert attained
            # Optimize the closed cells. The integer interval test separately checks attainment.
            best=1.
            for (a,b,P),(c,d,Q) in combinations_with_replacement(cells(key,S,miss),2):
                if d-a<G: continue
                for (_,x),(_,y) in product(P,Q):
                    M=[[1,-1,0,0]]
                    h=[-G/U]
                    for r,s in zip(x,y):
                        M.extend([[-1,1,1,-2],[1,-1,-1,-2]])
                        h.extend([(s-r)/U,(r-s)/U])
                    result=linprog([0,0,0,1],M,h,bounds=[(a/U,b/U),(c/U,d/U),(-2*B/U,2*B/U),(0,None)],method='highs')
                    assert result.success
                    best=min(best,result.fun)
                    checked+=1
            assert abs(best-q/(4*U))<1e-9
            print(key,S,miss,B,'%.10f'%best)
    print('LP subproblems',checked)
