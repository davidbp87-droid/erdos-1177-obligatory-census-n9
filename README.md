# Erdős #1177 — exact census of obligatory triple systems on ≤9 vertices

**Outcome: PARTIAL finite result.** An exact census of the finite triple
systems satisfying the Li/Petkov obligatory criterion, labelled for
$n\le 9$ and unlabelled for $n\le 8$. This does not solve Erdős Problem
#1177, does not reprove the classification it uses, and is not a prize
claim (no prize is attached to #1177).

## Problem

For a finite 3-uniform hypergraph $G$, let $F_G(\kappa)$ be the collection
of 3-uniform hypergraphs with chromatic number $\kappa$ not containing
$G$. Erdős, Galvin and Hajnal asked: (i) if $F_G(\aleph_1)\ne\emptyset$,
does it contain a hypergraph on at most $2^{2^{\aleph_0}}$ vertices?
(ii) if $F_G(\aleph_1)$ and $F_H(\aleph_1)$ are nonempty, is their
intersection nonempty? (iii) if $F_G(\kappa)\ne\emptyset$ for one
uncountable $\kappa$, is $F_G(\lambda)\ne\emptyset$ for every uncountable
$\lambda$? A finite triple system $F$ is *obligatory* if it embeds in
every triple system of uncountable chromatic number (Erdős #593);
$F_G(\aleph_1)=\emptyset$ iff $G$ is obligatory.

## Prior work and honest status of this front (25 December 2026)

This problem is **not untouched in substance**. Eric Li (arXiv:2606.24882,
23 June 2026) claims a complete resolution of #593 and #1177 (answers
yes, no, yes), with a Lean formalisation; Samuil Petkov (24 October 2026)
gives an independent classification proof and determines which numerical
parameters occur. Formal Conjectures marked #593 solved on 23 December
2026. None of this is refereed in the sources we read, and
erdosproblems.com still lists #1177 open (database updated 23 January
2026). What this front satisfies is only the literal screen used to
select it: on 25 December 2026 the Erdős Problem a Day page for #1177
said "NOBODY HAS SENT US AN ATTEMPT YET", the board showed it OPEN with
no working-report/SKIPPED mark, and searches for a December-2026 Zenodo
record on #1177 (Zenodo/DataCite-style queries) located none. OEIS
A000665/A092337 give total counts of 3-uniform hypergraphs; no census of
the obligatory subclass was located in those searches. That is a search
result, not a priority proof; recheck before relying on novelty.

## Criterion used

Li's classification (also Petkov, Theorem A): $F$ is obligatory iff,
after deleting isolated vertices, $F$ is linear, every hyperedge-node of
its Levi (point–hyperedge incidence) graph is incident with a bridge,
and every Berge cycle has even length (equivalently every Levi-graph
cycle has length divisible by 4). **We do not reprove this.** The census
below is unconditional as a census of systems satisfying the criterion;
its interpretation as "obligatory", and hence the spectrum conclusion
(empty spectrum vs. every uncountable cardinal, by Li's dichotomy), is
conditional on that cited classification.

## Result

Labelled counts on vertex set $\{0,\dots,n-1\}$ (all systems, isolated
vertices allowed), with $m$ = number of hyperedges:

| n | linear labelled | obligatory labelled | by m |
|---:|---:|---:|---|
| 0 | 1 | 1 | m0=1 |
| 1 | 1 | 1 | m0=1 |
| 2 | 1 | 1 | m0=1 |
| 3 | 2 | 2 | m0=1, m1=1 |
| 4 | 5 | 5 | m0=1, m1=4 |
| 5 | 26 | 26 | m0=1, m1=10, m2=15 |
| 6 | 271 | 121 | m0=1, m1=20, m2=100 |
| 7 | 5,596 | 1,156 | m0=1, m1=35, m2=385, m3=735 |
| 8 | 231,577 | 12,937 | m0=1, m1=56, m2=1,120, m3=6,720, m4=5,040 |
| 9 | 21,286,940 | 159,020 | m0=1, m1=84, m2=2,730, m3=34,300, m4=121,905 |

Unlabelled (isomorphism types), $n\le 8$: 1, 1, 1, 2, 2, 3, 4, 6, 8 for
$n=0,\dots,8$. Representatives are in `reps.txt`; e.g. the unique
8-vertex, 4-hyperedge type is the private-vertex expansion of $C_4$.
All labelled obligatory systems for $n\le 8$ are listed in
`systems.txt` (14,250 lines).

Conditional corollary: for every $G$ on $n\le 9$ vertices, the census
decides which side of Li's dichotomy $G$ lies on — exactly the
159,020 labelled systems at $n=9$ (etc.) have empty avoidance spectrum;
all others occur at every uncountable cardinal.

## Method and verification

- `census.c`: backtracking over triples in lexicographic order with
  pair-disjointness pruning (enumerates exactly the linear systems);
  bridge test by edge-removal BFS; cycle test by explicit simple-cycle
  enumeration in the Levi graph. Run with `nice -n 10`.
- `census_alt.c`: second implementation — reverse triple order, Tarjan
  lowlink bridges, Berge cycles enumerated directly. Output identical
  (`diff` clean), including $n=9$.
- `canonical.py`: unlabelled counts via degree-block canonical forms;
  orbit sizes sum to the labelled counts for every $n\le 8$.
- `verify.py`: third implementation in Python (different triple order,
  lowlink bridges, direct Berge-cycle DFS), recounts $n\le 7$, checks
  every representative in `reps.txt` satisfies the criterion and that
  canonical forms over *all* permutations are distinct. Controls:
  single triple, disjoint triples and the $C_4$ expansion pass;
  pair-sharing triples, the Berge triangle, the Fano plane, and
  $C_4$-expansion plus a diagonal triple fail.
- `alt_verify.py`: brute force over all subsets of triples (no pruning)
  for $n\le 6$ recounts the labelled numbers; canonical-form machinery
  validated against OEIS A000665 total counts for $n\le 5$
  (1, 1, 1, 2, 5, 34).
- `run.sh` reruns everything and diffs against the committed logs.

## Limitations

The classification and the spectrum dichotomy are cited, not proved
here; if they fail, what remains is the exact census of the criterion
class. Novelty is a dated search result only. No claim about $n\ge10$
unlabelled types, and no priority claim over Li/Petkov.
