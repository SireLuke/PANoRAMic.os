"""Finest agreement for local states and, optionally, future commands."""
from observe import paired


def number(values):
    ids={}
    return tuple(ids.setdefault(x,len(ids)) for x in values)


def close(devices,mappings,links,dynamic=True):
    sizes=[len(d.rows) for d in devices]
    base=[sum(sizes[:i]) for i in range(len(sizes))]
    parent=list(range(sum(sizes)))

    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i

    def union(x,y):
        x,y=root(x),root(y)
        if x!=y:
            parent[max(x,y)]=min(x,y)
            return True
        return False

    for i,u,j,v in links:
        union(base[i]+u,base[j]+v)
    while True:
        moved=False
        moves={}
        if dynamic:
            for i,d in enumerate(devices):
                for code in mappings[i]:
                    for s,row in enumerate(d.rows):
                        for k,t in enumerate(code):
                            key=(root(base[i]+s),k)
                            dest=base[i]+row[d.alphabet.index(t)]
                            moved |= union(moves.setdefault(key,dest),dest)
        if not moved:
            break
    labels=number(root(i) for i in range(len(parent)))
    proj=[labels[b:b+n] for b,n in zip(base,sizes)]
    count=len(set(labels))
    assert all(len(set(p))==count for p in proj)
    rows=None
    if dynamic:
        rows=tuple(tuple(labels[moves[i,k]] for k in range(len(devices[0].alphabet)))
                   for i in sorted(set(map(root,range(len(parent))))))
        for i,d in enumerate(devices):
            for code in mappings[i]:
                for s in range(sizes[i]):
                    assert tuple(proj[i][d.step(s,t)] for t in code)==rows[proj[i][s]]
    return count,proj,rows


def shared(a,b,codes,dynamic=True):
    links=((0,i,1,j) for code in codes for i,j in paired(a,b,code))
    return close([a,b],[[a.alphabet],codes],links,dynamic)
