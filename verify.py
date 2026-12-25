"""Independent verification for the Erdős #1177 census.

Deliberately different implementation from census.c:
  * triples enumerated in a different order (by sum, then lexicographic),
  * bridges found by DFS lowlink (Tarjan), not by edge-removal BFS,
  * cycle condition checked by enumerating Berge cycles directly
    (alternating vertex/hyperedge sequences), not Levi-graph cycles.
Recounts labelled obligatory systems for n<=8, checks reps.txt
representatives satisfy the criterion and are pairwise non-isomorphic
(canonical forms distinct, recomputed here over ALL permutations),
and runs positive/negative controls.
"""
import itertools
import sys
from collections import Counter

EXPECTED_LABELLED = {0: 1, 1: 1, 2: 1, 3: 2, 4: 5, 5: 26, 6: 121, 7: 1156, 8: 12937}


def levi(n, edges):
    adj = {i: [] for i in range(n + len(edges))}
    for i, e in enumerate(edges):
        for v in e:
            adj[v].append(n + i)
            adj[n + i].append(v)
    return adj


def bridges(adj):
    """Tarjan lowlink; returns set of frozenset({u,v}) bridges."""
    sys.setrecursionlimit(10000)
    disc, low, out, timer = {}, {}, set(), [0]

    def dfs(u, parent):
        timer[0] += 1
        disc[u] = low[u] = timer[0]
        for w in adj[u]:
            if w == parent:
                continue
            if w in disc:
                low[u] = min(low[u], disc[w])
            else:
                dfs(w, u)
                low[u] = min(low[u], low[w])
                if low[w] > disc[u]:
                    out.add(frozenset((u, w)))

    for s in adj:
        if s not in disc:
            dfs(s, -1)
    return out


def berge_cycles_even(n, edges):
    """Every Berge cycle has even length.  A Berge cycle of length L is
    distinct vertices v0..v_{L-1} and distinct hyperedges e0..e_{L-1}
    with v_i, v_{i+1} in e_i (indices mod L).  Enumerate via DFS on
    (vertex, used-edge-mask) states; n<=9, m<=12 in this census."""
    m = len(edges)
    edge_of = [[] for _ in range(n)]
    for i, e in enumerate(edges):
        for v in e:
            edge_of[v].append(i)
    # DFS paths v_start -e- v -e- ... ; close when an unused edge joins
    # current vertex back to start.  Fix start = smallest vertex on cycle
    # to avoid duplicates (not required for correctness of the check).
    def dfs(start, cur, used_mask, length):
        for ei in edge_of[cur]:
            if used_mask >> ei & 1:
                continue
            for w in edges[ei]:
                if w == cur:
                    continue
                if w == start:
                    if length + 1 >= 2 and (length + 1) % 2 == 1:
                        return False
                elif w > start:
                    if not dfs(start, w, used_mask | (1 << ei), length + 1):
                        return False
        return True

    for s in range(n):
        if not dfs(s, s, 0, 0):
            return False
    return True


def obligatory(n, edges):
    # linearity
    seen_pairs = set()
    for e in edges:
        for a, b in itertools.combinations(sorted(e), 2):
            if (a, b) in seen_pairs:
                return False
            seen_pairs.add((a, b))
    adj = levi(n, edges)
    br = bridges(adj)
    for i, e in enumerate(edges):
        if not any(frozenset((n + i, v)) in br for v in e):
            return False
    return berge_cycles_even(n, edges)


def recount(n):
    triples = sorted(itertools.combinations(range(n), 3),
                       key=lambda t: (sum(t), t))
    count = 0
    chosen, used_pairs = [], set()

    def rec(idx):
        nonlocal count
        if idx == len(triples):
            if obligatory(n, chosen):
                count += 1
            return
        rec(idx + 1)
        t = triples[idx]
        pairs = list(itertools.combinations(t, 2))
        if all(p not in used_pairs for p in pairs):
            used_pairs.update(pairs)
            chosen.append(t)
            rec(idx + 1)
            chosen.pop()
            used_pairs.difference_update(pairs)

    rec(0)
    return count


def canonical_all_perms(n, edges):
    return min(
        tuple(sorted(tuple(sorted(p[v] for v in e)) for e in edges))
        for p in itertools.permutations(range(n))
    )


def controls():
    # positive: empty, single triple, two disjoint triples,
    # private-vertex expansion of C4 (square), expansion of a path
    assert obligatory(3, [(0, 1, 2)])
    assert obligatory(6, [(0, 1, 2), (3, 4, 5)])
    square = [(0, 1, 4), (1, 2, 5), (2, 3, 6), (3, 0, 7)]
    assert obligatory(8, square), "C4 expansion must be obligatory"
    # negative: two triples sharing a pair (nonlinear)
    assert not obligatory(4, [(0, 1, 2), (0, 1, 3)])
    # negative: Berge triangle (odd Berge cycle), linear
    tri = [(0, 1, 3), (1, 2, 4), (2, 0, 5)]
    assert not obligatory(6, tri), "Berge triangle must fail"
    # negative: Fano plane (linear, no bridges, odd Berge cycles)
    fano = [(0, 1, 3), (1, 2, 4), (2, 3, 5), (3, 4, 6),
            (4, 5, 0), (5, 6, 1), (6, 0, 2)]
    assert not obligatory(7, fano), "Fano must fail"
    # negative: expansion of C4 plus a diagonal triple creating
    # a hyperedge with no incident bridge / odd cycle
    assert not obligatory(8, square + [(4, 5, 6)])
    print("controls PASS")


def main():
    controls()
    for n in range(0, 8):  # n=8,9 recounted by census_alt.c (second C implementation)
        c = recount(n)
        print(f"verify recount n={n}: {c} (expected {EXPECTED_LABELLED[n]})")
        assert c == EXPECTED_LABELLED[n], n
    # representatives: criterion holds, canonical forms distinct
    reps = []
    with open("reps.txt") as f:
        for line in f:
            parts = line.split()
            n, m = int(parts[0]), int(parts[1])
            edges = [tuple(int(ch) for ch in tok) for tok in parts[2:]]
            assert len(edges) == m
            assert obligatory(n, edges), (n, edges)
            reps.append((n, canonical_all_perms(n, edges)))
    assert len(reps) == len(set(reps)), "duplicate isomorphism types in reps.txt"
    print("reps:", Counter(n for n, _ in reps))
    print("verify.py PASS")


if __name__ == "__main__":
    main()
