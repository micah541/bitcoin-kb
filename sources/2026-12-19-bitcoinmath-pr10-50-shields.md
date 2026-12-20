---
title: 'bitcoinmath pull request 10: the Lean "50 shields" file on P-521 and secp256k1'
type: source
summary: 'A Lean 4 pull request (by benthecarman, Dec 19, 2026) that adds shields 46 to 50 and folds 50 "shields" into one theorem, p521_and_secp256k1_unconditional_fortress. It proves real arithmetic facts about the curves (prime orders, cofactor 1, a huge embedding degree, CM conductor 1, no small endomorphism), the textbook Weil bound, binomial inequalities labelled as attack widths, and lower bounds in restricted proof and circuit models, plus results conditional on ERH and other hypotheses. None is a hardness result for the real ECDLP, and "no known backdoors" is not something a theorem can state.'
last_checked: 2026-12-20
status: 'read from the pull request branch (head 8f7a6a1) on Dec 20; not built, so kernel acceptance is unconfirmed'
confidence: medium
sources:
  - https://github.com/futurepaul/bitcoinmath/pull/10
related:
  - ../glossary/p-521.md
  - ../glossary/secp256k1.md
  - ../basics/could-the-curves-be-rigged.md
  - ../basics/what-is-index-calculus.md
  - ../glossary/koblitz-curve-endomorphism.md
---

# bitcoinmath pull request 10: the "50 shields" file

[Pull request 10](https://github.com/futurepaul/bitcoinmath/pull/10) in the
futurepaul/bitcoinmath repository. GitHub's page for it couldn't be opened from here, so
this reads the branch itself (head commit 8f7a6a1, "Integrate Shields 46-50 into
50-shield Fortress", by benthecarman, Dec 19, 2026). It adds four files of about 31,000
lines (shields 47 to 50) and updates
`P521AndSecp256k1UnifiedFortress.lean`, whose theorem
`p521_and_secp256k1_unconditional_fortress` bundles all 50.

## What is actually proved, by kind

- **Arithmetic facts about the curves (Shield 1):** P-521's field order, group order
  and twist order are prime; the group has exactly n points (cofactor 1); the embedding
  degree is (n-1)/4, above 2^518 (so pairing-based MOV attacks are hopeless); P-521's
  CM discriminant has conductor 1, while secp256k1's is 3·f². These are standard and
  checkable, here machine-checked.
- **The Weil bound (Shield 2):** the exponential sum over the curve's points is at most
  4√p, the textbook bound on the literal P-521 parameters.
- **Counting inequalities labelled as attack costs (Shield 3):** "Semaev S₃/S₄ Macaulay
  widths > 2^139 ..." is, in the Lean, `2 ^ 139 < Nat.choose 170 46` and three similar
  binomial inequalities. True, but whether that binomial is the size of the matrix a real
  Gröbner-basis attack builds is assumed in the labels, not proved.
- **Lower bounds in restricted models (most shields):** statements that any proof or
  circuit of a particular restricted kind (IPS proofs, roABPs, bounded-depth circuits and
  the like) computing a Semaev polynomial or a curve operation must exceed some size.
  These are genuine restricted-model results and say nothing about general algorithms;
  an unrestricted lower bound of this kind would settle major open problems such as
  P vs NP.
- **Conditional bridges:** some theorems take ERH or other unproved statements as
  explicit hypotheses (for example, ERH implies a class-number bound above 2^254).

The files say "0 sorry, 0 admit, 0 native_decide" and that the axioms stay within Lean's
standard three; a text search found `sorry` only in such comments. The branch was not
built here, so whether Lean's kernel accepts it is unconfirmed.

## How is an "attack" phrased in the Lean?

Not as an algorithm. Each shield fixes a structural object an attack might use (a
proof certificate, a circuit, a matrix) and bounds a size parameter of it, such as a
rank or a gate count. Nothing measures running time. The step from "no small object of
this shape exists" to "no fast attack exists" is made in the prose and the theorem
names, not in the proofs. A break of secp256k1 or P-521 by a new method would
contradict none of these theorems.

## The "no known backdoors" claim

The pull request description is quoted as saying it "Formally proved in Lean 4 that
NIST P-521 has no known cryptographic backdoors and matches or beats secp256k1 across
every major theoretical attack" (description not read directly here; the phrase is not
in the README).

- **It can't be a theorem.** "No known backdoors" is about what people know, not a
  mathematical statement, and "every major theoretical attack" has no formal
  definition. What the Lean contains is "these particular structures are absent."
- **What does favor P-521, narrowly:** no small non-scalar endomorphism (so no GLV
  speed-up), unlike secp256k1's degree-1 endomorphism
  ([Koblitz endomorphism](../glossary/koblitz-curve-endomorphism.md)), and CM conductor
  1 versus secp256k1's large conductor. Real comparisons, but lacking those structures
  is not the same as being "backdoor-free."
- **The actual backdoor worry is provenance:** P-521's coefficients come from an
  unexplained SHA-1 seed ([could the curves be rigged?](../basics/could-the-curves-be-rigged.md)).
  The README lists a kernel check of the FIPS 186-4 seed derivation, which shows the
  published seed gives the published curve, not why that seed was chosen. Anthropic's
  Oct 16, 2026 finding that the NIST seeds look like clock-seeded lrand48 output is
  empirical evidence about provenance, and it is what [Waystone](../proposals/waystone.md)
  cites, not this repository.
