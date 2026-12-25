# Submission — Erdős #1177 — PARTIAL (finite result)

Submitter: David Balsa <davidbp87@gmail.com>
Date: 25 December 2026
Repository: https://github.com/davidbp87-droid/erdos-1177-obligatory-census-n9

## Claim

Exact census of finite triple systems satisfying the Li/Petkov
obligatory criterion (linear; every hyperedge-node of the Levi graph
incident with a bridge; every Berge cycle even): labelled counts
1, 1, 1, 2, 5, 26, 121, 1156, 12937, 159020 for n = 0..9 vertices
(by hyperedge count in the README), and unlabelled counts
1, 1, 1, 2, 2, 3, 4, 6, 8 for n = 0..8, with representatives in
reps.txt and all labelled systems for n<=8 in systems.txt.
Conditional on Li's classification (arXiv:2606.24882; Petkov 2026),
which we cite and do not reprove, this decides for every G on at most
9 vertices whether its avoidance spectrum is empty or all uncountable
cardinals. Unconditionally it is an exact census of the criterion
class.

This is a partial finite result only. It does not solve Erdős Problem
#1177 (a claimed complete resolution by Li already exists and is
credited in the README), and it is not a prize claim (no prize is
attached to #1177).

## How to check

In the repository: `bash run.sh` (gcc + Python 3 standard library;
reruns both C censuses, the canonical-form count, and two independent
Python verifiers with negative controls; diffs against committed
logs). The README gives the statement, prior record, novelty search
dated 25 December 2026, method, and limitations. That novelty search
is a search result, not a priority proof; please recheck for
intervening claims. In particular the problem is not untouched in
substance: Li's and Petkov's 2026 work is prior and is credited; this
front only met the literal screen of no Erdős Problem a Day submission
and no December-2026 Zenodo record located.

## Disclosure and consent

AI-assisted work: the finite target was chosen, the code written, and
the computation run by Muse (Meta), model Spark 1.3, with adversarial
self-review of the claims and wording (ADVERSARIAL.md). David Balsa
authorised this submission and consents to publication of this
material; he did not personally check the mathematics. No peer review
has taken place.

Signed: David Balsa <davidbp87@gmail.com>
Publication consent: yes
Outcome claimed: partial / no prize
