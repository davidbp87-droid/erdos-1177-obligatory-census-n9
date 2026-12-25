"""Unlabelled census from systems.txt (labelled obligatory systems, n<=8).

Canonical form: minimum, over all vertex permutations preserving vertex
degree, of the sorted tuple of sorted hyperedges.  Degree restriction is
sound because isomorphic systems have the same degree at corresponding
vertices; the minimum over the restricted set is still a complete
isomorphism invariant (two systems are isomorphic iff some
degree-preserving permutation maps one to the other, and then their
restricted minima coincide).
Writes reps.txt (one canonical representative per isomorphism type) and
prints unlabelled counts by (n, m), checking orbit sizes sum to the
labelled counts.
"""
import itertools
from collections import Counter, defaultdict


def canonical(n, edges):
    deg = [0] * n
    for e in edges:
        for v in e:
            deg[v] += 1
    classes = defaultdict(list)
    for v, d in enumerate(deg):
        classes[d].append(v)
    # permutations within each degree class, combined by product
    # Target labels are assigned in degree blocks: vertices of smallest
    # degree get labels 0.. , etc.  Within a class, all assignments of
    # its block labels to its vertices are tried.
    per_class = []
    start = 0
    for d in sorted(classes):
        vs = classes[d]
        labels = list(range(start, start + len(vs)))
        start += len(vs)
        per_class.append([(vs, p) for p in itertools.permutations(labels)])
    best = None
    for combo in itertools.product(*per_class):
        perm = [0] * n
        for vs, p in combo:
            for old, new in zip(vs, p):
                perm[old] = new
        enc = tuple(sorted(tuple(sorted(perm[v] for v in e)) for e in edges))
        if best is None or enc < best:
            best = enc
    return best


def main():
    labelled = Counter()
    orbit = Counter()          # canonical form -> labelled count
    reps = {}
    with open("systems.txt") as f:
        for line in f:
            parts = line.split()
            n, m = int(parts[0]), int(parts[1])
            edges = [tuple(int(ch) for ch in tok) for tok in parts[2:]]
            assert len(edges) == m
            labelled[n] += 1
            can = canonical(n, edges)
            orbit[(n, can)] += 1
            reps[(n, can)] = can
    unlabelled = Counter()
    unlabelled_by_m = Counter()
    orbit_sum = Counter()
    for (n, can), cnt in orbit.items():
        unlabelled[n] += 1
        unlabelled_by_m[(n, len(can))] += 1
        orbit_sum[n] += cnt
    for n in sorted(labelled):
        assert orbit_sum[n] == labelled[n], (n, orbit_sum[n], labelled[n])
        by_m = {m: c for (nn, m), c in sorted(unlabelled_by_m.items()) if nn == n}
        print(f"n={n} labelled={labelled[n]} unlabelled={unlabelled[n]} by_m={by_m}")
    with open("reps.txt", "w") as f:
        for (n, can) in sorted(reps, key=lambda t: (t[0], len(t[1]), t[1])):
            f.write(f"{n} {len(can)}" + "".join(
                " " + "".join(str(v) for v in e) for e in can) + "\n")
    print("canonical.py PASS")


if __name__ == "__main__":
    main()
