"""Exact graph tests. Sites use zero-based (i,j) null coordinates."""
from itertools import product
from collections import deque
from heapq import heappush, heappop


def sites(n):
    return list(product(range(n), repeat=2))


def pair(i, j, t):
    return [((i, t), (j, t)), ((t, i), (t, j))]


def local(n):
    return {e for i in range(n-1) for t in range(n) for e in pair(i, i+1, t)}


def nested(n, depth=None):
    assert n >= 2 and n & (n-1) == 0
    levels = range(1, n.bit_length() if depth is None else depth+1)
    return {e for l in levels for i in range(0, n, 2**l) for t in range(n)
            for e in pair(i, i+2**l-1, t)}


def panels(n, a, b):
    out = set()
    for i in range(a, n-1, 2):
        for j in range(b, n-1, 2):
            for t in (0, 1):
                out.add(((i, j+t), (i+1, j+t)))
                out.add(((i+t, j), (i+t, j+1)))
    return out


def graph(n, edges):
    g = {x: [] for x in sites(n)}
    for x, y in edges:
        assert sign(x) != sign(y)
        g[x].append(y)
        g[y].append(x)
    return g


def bfs(g, root):
    q, d = deque([root]), {root: 0}
    while q:
        x = q.popleft()
        for y in g[x]:
            if y not in d:
                d[y] = d[x]+1
                q.append(y)
    return d


def weighted(g):
    q, d = [(0, (0, 0))], {(0, 0): 0}
    while q:
        r, x = heappop(q)
        if r != d[x]:
            continue
        for y in g[x]:
            z = r+abs(sum(x)-sum(y))
            if y not in d or z < d[y]:
                d[y] = z
                heappush(q, (z, y))
    return d


def components(n, edges):
    g = graph(n, edges)
    left = set(g)
    out = []
    while left:
        c = set(bfs(g, left.pop()))
        out.append(c)
        for v in c:
            left.discard(v)
    return out


def sign(x):
    return (-1)**sum(x)


def gray(i):
    return (i ^ (i >> 1)).bit_count()


def cave():
    n = 8
    A, B, C = [panels(n, *offset) for offset in [(0, 0), (0, 1), (1, 0)]]
    assert A | B | C == local(n)
    for name, edges in [('A', A), ('AB', A|B), ('AC', A|C), ('BC', B|C), ('ABC', A|B|C)]:
        parts = components(n, edges)
        print(name, 'reports', len(edges), 'components', len(parts), 'all-one worlds', 2**len(parts))
    def tile(x):
        i, j = x
        return 4*(i//2)+j//2
    counts = [0]*4
    for mask in range(1 << 16):
        x = {v: (sum(v)+(mask >> tile(v) & 1)) % 2 for v in sites(n)}
        assert all(x[u]+x[v] == 1 for u, v in A)
        b = all(x[u]+x[v] == 1 for u, v in B)
        c = all(x[u]+x[v] == 1 for u, v in C)
        counts[0] += b
        counts[1] += c
        counts[2] += b and c
        counts[3] += b and c and x[0, 0] == 0
    assert counts == [16, 16, 2, 1]
    print('enumerated 65536 tile flips, AB AC ABC anchored', *counts)
    for h in range(n+1):
        edges = {e for e in local(n) if max(e[1]) < h}
        count = len(components(n, edges))
        assert count == n*n-h*h+int(h > 0)
        print('deadline', h, '/ 8, free and anchored', count, count-int(h > 0))
    rect = [0, 0]
    for i, j in sites(n):
        for p, q in product(range(i+1, n+1), range(j+1, n+1)):
            blind = sum(sign(x) for x in product(range(i, p), range(j, q))) != 0
            assert blind == ((p-i)*(q-j) % 2 == 1)
            rect[blind] += 1
    print('rectangles determined / ambiguous', *rect)
    region = set(product(range(2, 6), repeat=2))
    # Empty signal vs zero gain. Test pulse applied before or after gain.
    def records(masked, before=0, after=0):
        def read(v):
            target = int(v == (3, 3))
            gain = int(not masked or v not in region)
            signal = int(masked or v not in region)
            return gain*(signal+before*target)+after*target
        return [read((0, 0))]+[read(u)+read(v) for u,v in sorted(local(n)|nested(n))]
    assert records(False) == records(True)
    assert records(False, after=1) == records(True, after=1)
    assert records(False, before=1) != records(True, before=1)
    print('mask twins equal, downstream pulse equal, upstream pulse separates')


def scales():
    print('n edges_each local nested combined span_cost_nested depth_components')
    for k in range(1, 8):
        n = 2**k
        a, b = local(n), nested(n)
        assert len(a) == len(b) == 2*n*(n-1)
        sizes = [len(components(n, nested(n, l))) for l in range(k+1)]
        assert sizes == [4**(k-l) for l in range(k+1)]
        maxima = []
        for edges in (a, b, a|b):
            g = graph(n, edges)
            d = bfs(g, (0, 0))
            assert len(d) == n*n
            for (i, j), r in d.items():
                assert r == (i+j if edges is a else gray(i)+gray(j))
            m = max(d.values())
            maxima.append(m)
            for s in (-1, 1):
                field = {v: m+s*sign(v)*r for v, r in d.items()}
                assert min(field.values()) >= 0 and field[0, 0] == m
                assert max(abs(field[u]+field[v]-2*m) for u,v in edges) == 1
            if n <= 16:
                assert min(max(bfs(g, x).values()) for x in g) == (n if edges is a else 2*k)
        assert maxima == [2*n-2, 2*k, 2*k]
        span = weighted(graph(n, b))
        assert all(r >= sum(x) for x, r in span.items())
        assert max(span.values()) == 2*(2*n-k-2)
        assert weighted(graph(n, a|b)) == {x: sum(x) for x in sites(n)}
        print(n, len(a), *maxima, max(span.values()), *sizes)


if __name__ == '__main__':
    cave()
    scales()
