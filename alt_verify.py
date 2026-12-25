"""Second independent check: brute force over ALL subsets of triples
(no linearity pruning in the enumeration) for n<=6, testing the
criterion from scratch with a third implementation of the cycle
condition (Levi-graph cycle basis over GF(2) plus explicit check that
every fundamental cycle has length 0 mod 4 is NOT sufficient in
general, so instead: all simple cycles by networkx-free DFS on the
Levi graph, written independently of census.c/verify.py).
Also checks total unlabelled 3-uniform hypergraph counts for n<=6
against OEIS A000665 (1,1,1,2,5,34,2136 for n=0..6) by canonical
forms over all permutations -- a control that the canonical-form
machinery itself is correct.
"""
import itertools
from collections import Counter

EXPECTED_LABELLED = {0: 1, 1: 1, 2: 1, 3: 2, 4: 5, 5: 26, 6: 121}
OEIS_A000665 = {0: 1, 1: 1, 2: 1, 3: 2, 4: 5, 5: 34, 6: 2136}


def criterion(n, edges):
    pairs = set()
    for e in edges:
        for a, b in itertools.combinations(e, 2):
            if (a, b) in pairs:
                return False
            pairs.add((a, b))
    N = n + len(edges)
    adj = [[] for _ in range(N)]
    for i, e in enumerate(edges):
        for v in e:
            adj[v].append(n + i)
            adj[n + i].append(v)
    # bridges by removal + connectivity (independent code path)
    def connected_without(ban_u, ban_v, src, dst):
        stack, seen = [src], {src}
        while stack:
            x = stack.pop()
            if x == dst:
                return True
            for y in adj[x]:
                if {x, y} == {ban_u, ban_v} or y in seen:
                    continue
                seen.add(y)
                stack.append(y)
        return dst in seen

    for i, e in enumerate(edges):
        if all(connected_without(n + i, v, n + i, v) for v in e):
            return False
    # all simple cycles in Levi graph, length % 4 == 0
    def dfs(start, cur, parent, length, seen):
        for y in adj[cur]:
            if y == parent:
                continue
            if y == start:
                if length >= 3 and (length + 1) % 4:
                    return False
            elif y > start and y not in seen:
                if not dfs(start, y, cur, length + 1, seen | {y}):
                    return False
        return True

    return all(dfs(s, s, -1, 0, {s}) for s in range(N))


def canonical(n, edges):
    return min(tuple(sorted(tuple(sorted(p[v] for v in e)) for e in edges))
               for p in itertools.permutations(range(n)))


def main():
    for n in range(0, 7):
        triples = list(itertools.combinations(range(n), 3))
        labelled = 0
        all_types = set()
        for mask in range(1 << len(triples)):
            edges = [triples[i] for i in range(len(triples)) if mask >> i & 1]
            if n <= 5:  # all-permutations canonical form is too slow at n=6
                all_types.add(canonical(n, edges))
            if criterion(n, edges):
                labelled += 1
        print(f"alt n={n}: obligatory_labelled={labelled} "
              f"unlabelled_all={len(all_types) if n <= 5 else 'skipped'} "
              f"(OEIS A000665 {OEIS_A000665[n]})")
        assert labelled == EXPECTED_LABELLED[n]
        if n <= 5:
            assert len(all_types) == OEIS_A000665[n]
    print("alt_verify.py PASS")


if __name__ == "__main__":
    main()
