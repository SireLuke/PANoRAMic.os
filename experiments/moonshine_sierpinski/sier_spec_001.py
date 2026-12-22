"""SIER-SPEC-001: isolated finite combinatorial Laplacian controls."""
import json
from collections import Counter
import numpy as np
from sierpinski_graph_spectrum import sierpinski_graph, jacobi_eigenvalues

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def audit(stage, vertices, edges):
    n = (3**(stage+1)+3)//2
    require(len(vertices)==n and len(edges)==3**(stage+1), "counts")
    adj = {v:set() for v in vertices}
    for a,b in edges:
        require(a in adj and b in adj and a<b, "simple canonical edges")
        adj[a].add(b)
        adj[b].add(a)
    d = [len(adj[v]) for v in sorted(vertices)]
    require(Counter(d)==Counter({2:3,4:n-3}), "degrees")
    seen=set()
    todo=[min(vertices)]
    while todo:
        v=todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adj[v]-seen)
    require(len(seen)==n, "connectivity")
    triangles=sum(len(adj[a]&adj[b]) for a,b in edges)//3
    # Only the first subdivision introduces an extra unit triangle.
    expected=1 if stage==0 else 4*3**(stage-1)
    require(triangles==expected, "triangles")
    order=sorted(vertices)
    L=np.array([[len(adj[a]) if a==b else -int(b in adj[a])
                 for b in order] for a in order],dtype=np.int64)
    moments=[sum(d),sum(x*x+x for x in d),
             sum(x**3+3*x*x for x in d)-6*triangles]
    require(moments==[int(np.trace(L)),int(np.trace(L@L)),
                      int(np.trace(L@L@L))], "integer traces")
    eig=np.linalg.eigvalsh(L)
    jac=np.array(jacobi_eigenvalues(L.astype(float).tolist()))
    error=float(np.max(np.abs(eig-jac)))
    require(error<1e-8, "solver agreement")
    for values in (eig,jac):
        require(np.count_nonzero(abs(values)<1e-8)==1 and min(values)>-1e-8, "zero/PSD")
        require(all(abs(sum(values**k)-m)<1e-6 for k,m in enumerate(moments,1)), "spectral moments")
    return dict(stage=stage,vertices=n,edges=len(edges),triangles=triangles,
                moments=moments,max_solver_error=error)

def run():
    rows=[audit(s,*sierpinski_graph(s)) for s in range(5)]
    v,e=sierpinski_graph(1)
    a,b=min(e)
    bad=[(v,e-{(a,b)}),(v,(e-{(a,b)})|{(a,a)})]
    # Preserve counts but alter degree distribution.
    missing=next((x,y) for x in sorted(v) for y in sorted(v) if x<y and (x,y) not in e and x not in (a,b) and y not in (a,b))
    bad.append((v,(e-{(a,b)})|{missing}))
    for vv,ee in bad:
        try:
            audit(1,vv,ee)
        except AssertionError:
            continue
        raise AssertionError("corrupted fixture accepted")
    print(json.dumps(dict(stages=rows,negative_fixtures=len(bad)),sort_keys=True))

if __name__=="__main__":
    run()
