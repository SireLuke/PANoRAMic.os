"""Offline Vera proposal. Binary sites, exact reports, optional trusted site values."""
import json
import sys
from itertools import product
from pathlib import Path
from network import local, nested, sites, components, graph, sign


def review(n, reports, anchors, question):
    """Return all possible totals, preserving a full witness for each."""
    V = set(sites(n))
    if not (set(question) | set(anchors)) <= V or not set(reports) <= local(n)|nested(n):
        raise ValueError('outside design')
    g = graph(n, reports)
    totals = {0: {}}
    for part in sorted(components(n, reports), key=min):
        root = min(part)
        nxt = {}
        for bit in (0,1):
            x, stack = {root: bit}, [root]
            while stack:
                u = stack.pop()
                for v in g[u]:
                    if v not in x:
                        x[v] = reports[tuple(sorted((u,v)))]-x[u]
                        stack.append(v)
            if any(x[u] not in (0,1) or anchors.get(u,x[u]) != x[u] for u in part):
                continue
            if any(x[u]+x[v] != reports[u,v] for u,v in reports if u in part):
                continue
            subtotal = sum(x[u] for u in part & question)
            for t, w in totals.items():
                nxt[t+subtotal] = w|x
        totals = nxt
    verdict = 'INCONSISTENT' if not totals else 'DETERMINED' if len(totals)==1 else 'UNRESOLVED'
    for t, x in totals.items():
        assert sum(x[u] for u in question) == t
        assert all(x[u]+x[v] == z for (u,v),z in reports.items())
        assert all(x[u] == z for u,z in anchors.items())
    return dict(status=verdict, possible=sorted(totals),
                witnesses={str(t): [''.join(str(x[i,j]) for j in range(n)) for i in range(n)]
                           for t,x in sorted(totals.items())})


def crosscheck():
    n = 2
    edges = sorted(local(n))
    fields = [dict(zip(sites(n), r)) for r in product((0,1),repeat=4)]
    count = 0
    for r in product((None,0,1,2), repeat=4):
        reports = {e:z for e,z in zip(edges,r) if z is not None}
        for anchors in ({}, {(0,0):0}, {(0,0):1}):
            matches = [x for x in fields if all(x[u]+x[v] == z for (u,v),z in reports.items())
                       and all(x[u] == z for u,z in anchors.items())]
            for mask in range(16):
                q = {v for i,v in enumerate(sites(n)) if mask >> i & 1}
                assert review(n,reports,anchors,q)['possible'] == sorted({sum(x[v] for v in q) for x in matches})
                count += 1
    print('2x2 exhaustive comparisons',count)


def main():
    crosscheck()
    out = []
    for name,h,anchor,size in [('late',4,0,1), ('blind',8,None,1), ('balanced',8,None,2),
                               ('anchored',8,0,1), ('conflict',8,0,1)]:
        r = {e:1 for e in local(8)|nested(8) if max(e[1]) < h}
        a = {} if anchor is None else {(0,0):anchor}
        if name == 'conflict':
            a[0,1] = 0
        q = set(product(range(5,5+size),repeat=2))
        result = review(8,r,a,q)
        print(name,result['status'],result['possible'])
        out.append(dict(case=name, deadline_eighths=h, sample_constraints=sorted(a.items()),
                        region=sorted(q), count=len(r), **result))
    assert [o['possible'] for o in out] == [[0,1],[0,1],[2],[0],[]]
    Path(sys.argv[1]).write_text(json.dumps(dict(model='8x8 binary, all available local and nested sums equal one',
        scope='sensor values under exact trusted constraints only', cases=out),indent=2)+'\n')


if __name__ == '__main__':
    main()
