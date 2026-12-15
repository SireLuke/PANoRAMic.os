"""MOSAIC-011: bounded dependency invalidation, not a transport benchmark.
Edge u->v means v depends on u; an explicit revocation of u invalidates v.
Graph is fixed, complete and locally available. All edges mandatory.
"""
from collections import deque
import json


def invalidate(graph, root, budget):
    """Expand complete BFS frontiers; discovered nodes are certainly invalid.
    If truncated, quarantine every undiscovered node (conservative baseline).
    Budget counts expanded vertices, not edge reads or CPU time.
    """
    invalid = {root}
    frontier = {root}
    expanded = 0
    depth = 0
    while frontier and expanded + len(frontier) <= budget:
        expanded += len(frontier)
        following = {v for u in frontier for v in graph[u]} - invalid
        invalid |= following
        frontier = following
        if frontier:
            depth += 1
    complete = not frontier
    unknown = set() if complete else set(range(len(graph))) - invalid
    valid = set(range(len(graph))) - invalid - unknown
    return invalid, unknown, valid, expanded, depth, complete


def closure(graph):
    """Independent Warshall transitive closure, including reflexive paths."""
    reach = [(1 << i) | sum(1 << j for j in row) for i, row in enumerate(graph)]
    for k in range(len(graph)):
        for i in range(len(graph)):
            if reach[i] & (1 << k):
                reach[i] |= reach[k]
    return [{j for j in range(len(graph)) if row & (1 << j)} for row in reach]


def exhaustive():
    n = 4
    edges = [(i, j) for i in range(n) for j in range(n) if i != j]
    out = [dict(budget=b, cases=0, complete=0, unsafe_partial_cases=0,
                missed_invalid_nodes=0, quarantine_valid_nodes=0,
                safe_false_valid_nodes=0) for b in range(n+1)]
    for bits in range(1 << len(edges)):
        graph = [set() for _ in range(n)]
        for k,(i,j) in enumerate(edges):
            if bits >> k & 1: graph[i].add(j)
        exact = closure(graph)
        for root in range(n):
            truth = exact[root]
            prior = {root}
            for b, row in enumerate(out):
                inv, unknown, valid, expanded, depth, done = invalidate(graph,root,b)
                assert prior <= inv <= truth and expanded <= b
                assert not (inv & unknown or inv & valid or unknown & valid)
                assert inv | unknown | valid == set(range(n))
                assert not (valid & truth)
                if done: assert inv == truth and not unknown
                if b == n: assert done
                row['cases'] += 1; row['complete'] += int(done)
                row['unsafe_partial_cases'] += int(bool(truth-inv))
                row['missed_invalid_nodes'] += len(truth-inv)
                row['quarantine_valid_nodes'] += len(unknown-truth)
                row['safe_false_valid_nodes'] += len(valid & truth)
                prior = inv
    return out


def examples():
    out=[]
    for n in (4,8,16,32,64):
        for family in ('chain','binary_tree','cycle','shared_dependency'):
            graph=[set() for _ in range(n)]
            for i in range(1,n):
                parent=(i-1)//2 if family=='binary_tree' else i-1
                graph[parent].add(i)
                if family=='shared_dependency' and i>=2: graph[i-2].add(i)
            if family=='cycle': graph[-1].add(0)
            exact=closure(graph)[0]
            inv,_,_,expanded,depth,done=invalidate(graph,0,n)
            assert inv==exact and done
            partial=invalidate(graph,0,n//2)
            out.append(dict(family=family,vertices=n,invalid=len(inv),depth=depth,
                root_notice_ids=1,explicit_notice_ids=len(inv),expanded=expanded,
                half_budget_discovered=len(partial[0]),half_budget_quarantined=len(partial[1]),
                half_budget_complete=partial[-1]))
    return out


if __name__=='__main__':
    print(json.dumps(dict(graphs=4096,roots_per_graph=4,exhaustive=exhaustive(),examples=examples()),indent=2))
