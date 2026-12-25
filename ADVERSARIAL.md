# Adversarial self-review — #1177

- **Not untouched.** Li (arXiv:2606.24882, Jun 2026) claims to resolve
  #593/#1177 with Lean; Petkov (Oct 2026) independently classifies and
  determines occurring parameters; Formal Conjectures marked #593
  solved 23 Dec 2026. README/SUBMISSION credit this and claim only the
  literal screen (no EPAD submission, no Dec-2026 Zenodo located,
  25 Dec 2026 searches). No priority claim.
- **Conditional interpretation.** Census is exact for the criterion
  class unconditionally; "obligatory"/spectrum reading depends on the
  cited classification, not reproved here. Stated in both files.
- **Enumeration completeness.** Backtracking enumerates exactly linear
  systems (pair-disjointness pruning only removes nonlinear ones);
  linear labelled totals cross-checked by second C implementation
  (reverse order) and Python recount n<=7, brute-force subsets n<=6.
- **Criterion implementation.** Three implementations: Levi simple
  cycles + removal-BFS bridges (census.c); Berge cycles + Tarjan
  (census_alt.c); Berge DFS + lowlink (verify.py). All agree.
  Controls: C4 expansion passes; Berge triangle, Fano, pair-sharing,
  C4+diagonal fail.
- **Canonical forms.** Degree-block restriction argued sound in
  canonical.py docstring; orbit sums match labelled counts; reps
  pairwise distinct under all-permutations canonical forms
  (verify.py); machinery validated against OEIS A000665 n<=5.
  (An earlier canonical.py bug — permuting within original labels
  instead of assigning degree-block labels — was caught because
  m=1 unlabelled count came out 56 instead of 1, fixed, rerun.)
- **Isolated vertices.** Criterion applied to full system; isolated
  vertices do not affect linearity/bridges/cycles, matching the
  classification's delete-isolated-vertices formulation.
- **Scope.** No claim n>=10, no unlabelled n=9, no prize, no solution.
