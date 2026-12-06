"""Exact orbit count for a finite set with a free involution."""
def count_invariant(partner, generators):
    n = len(partner)
    domain = set(range(n))
    if set(partner) != domain or any(partner[i] == i or partner[partner[i]] != i for i in range(n)):
        raise ValueError("partner must be a fixed-point-free involution")
    generators = tuple(tuple(g) for g in generators)
    for g in generators:
        if len(g) != n or set(g) != domain or any(g[partner[i]] != partner[g[i]] for i in range(n)):
            raise ValueError("generator must be a commuting permutation")
    orbit = [-1]*n
    k = 0
    for i in range(n):
        if orbit[i] >= 0:
            continue
        orbit[i] = k
        todo = [i]
        while todo:
            x = todo.pop()
            for g in generators:
                y = g[x]
                if orbit[y] < 0:
                    orbit[y] = k
                    todo.append(y)
        k += 1
    if any(orbit[i] == orbit[partner[i]] for i in range(n)):
        return 0
    return 1 << (k//2)

def self_test():
    roots = [(i,j) for i in range(4) for j in range(4) if i != j]
    ix = {r:i for i,r in enumerate(roots)}
    neg = [ix[j,i] for i,j in roots]
    nebe = [ix[3-j,3-i] for i,j in roots]
    p = (1,0,2,3)
    reflection = [ix[p[i],p[j]] for i,j in roots]
    assert count_invariant(neg,[]) == 64
    assert count_invariant(neg,[nebe]) == 16
    assert count_invariant(neg,[reflection]) == 0
    assert count_invariant([],[]) == 1
    for partner,gens in [([0],[]),([1,0],[[0,0]]),([1,0,3,2],[[0,2,1,3]])]:
        try:
            count_invariant(partner,gens)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid action accepted")
    print("PASS: A3 controls, empty case, malformed actions")

if __name__ == "__main__":
    self_test()
