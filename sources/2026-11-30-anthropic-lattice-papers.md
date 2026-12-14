---
title: 'Anthropic''s four lattice papers and Lean formalization (Nov 30, 2026)'
type: source
summary: 'On Nov 30, 2026 Anthropic posted four theoretical lattice papers, with a Lean 4 formalization, in its formal-math repository. Paper 1 gives a "galactic" quantum algorithm for structured (module and NTRU-type) lattice problems that is fast only asymptotically; Anthropic''s README says it is "not practical for the parameter sets of ML-KEM and ML-DSA". Papers 2 to 4 are reductions that, per the Cryptography Incident Review Group, strengthen the theoretical case for unstructured lattices. For Bitcoin: the candidate lattice signatures (ML-DSA, Falcon) are structured, so the good news in papers 2 to 4 does not apply to them, while hash-based SHRINCS is untouched either way. This is a different event from the Dec 5 AI-lab statement.'
last_checked: 2026-12-14
status: 'papers not read in full; README paper list and CIRG statement checked directly, details of paper 1 from secondary coverage and two follow-up ePrints'
confidence: medium
sources:
  - https://github.com/anthropics/formal-math/tree/main/lattices
  - https://cirg.org/statements/1/
  - https://eprint.iacr.org/2026/3153
  - https://eprint.iacr.org/2026/3212
  - https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/
related:
  - ../glossary/lattice-signatures.md
  - ../basics/where-does-the-debate-stand.md
  - 2026-12-09-dooms-crypto-primer.md
  - 2026-12-05-ai-lab-statement-and-nsa-advisory.md
  - ../questions/what-happened-to-hawk.md
---

# Anthropic's four lattice papers (Nov 30, 2026)

**What came out:** four papers plus a Lean 4 formalization, added to Anthropic's public
[formal-math repository, lattices folder](https://github.com/anthropics/formal-math/tree/main/lattices)
(Apache 2.0). The README lists them as:

1. "Galactic quasi-polynomial quantum algorithms for integral and module lattices"
2. "Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP"
3. "A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates"
4. "Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to
   decision LWE in dimension kn with exponential modulus"

The README says: "The results are asymptotic, and the algorithms are not practical for
the parameter sets of ML-KEM and ML-DSA." The date is from coverage and from CIRG's
statement, both dated Nov 30; the README itself gives none.

**Not the same as the Dec 5 statement.** The [AI-lab joint statement and NSA
advisory](2026-12-05-ai-lab-statement-and-nsa-advisory.md) a few days later concern
widely deployed (elliptic-curve and similar) crypto and an unpublished method. These four
papers are published and are about lattices.

## Paper 1: the "galactic" quantum algorithm (structured lattices)

- **What it attacks:** problems on *structured* lattices, the kind ML-KEM, ML-DSA and
  Falcon use. Coverage lists approximate SVP/SIVP/CVP on module lattices, random search
  Module-LWE with small rank, Module-SIS over Z[x]/(xⁿ+1), and recovering rank-one
  submodules of NTRU-type lattices
  ([Quantum Computing Report, Nov 30](https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/);
  we have not read the paper itself to confirm this list).
- **Why it is "galactic":** the running time is quasi-polynomial in the ring degree n
  but grows very fast in the module rank k. Ann Dooms gives the bound as
  2^{O(k⁸ (log n)²)} ([our summary of her primer](2026-12-09-dooms-crypto-primer.md)).
  The standards fix n = 256 and get their security by raising k, which is exactly the
  direction where the algorithm is worst.
- **First outside follow-ups (ePrint):**
  - Aleksey Komissarov audited the Lean proof graph and tightened the bound to
    2^{c·(k⁴ ⌊log₂ n⌋² + k⁸)}, and explains why the ML-KEM and ML-DSA parameter sets fall
    "well outside" the regime where it applies
    ([ePrint 2026/3153](https://eprint.iacr.org/2026/3153), received Dec 1).
  - Tehrani, Buchanan and Lemoudden (Edinburgh Napier) tried to run the method on the
    paper's own toy LWE example. A classical route recovered the secret, but "the
    prescribed quantum-assisted route remains incomplete"; they name three bottlenecks
    and argue that asymptotic speed and finite-size feasibility are different questions
    ([ePrint 2026/3212](https://eprint.iacr.org/2026/3212), received Dec 4).
- **What Anthropic says about confidence:** several articles report that Anthropic says
  the result slightly lowers long-term confidence in structured lattices. We could not
  find that wording in the README, so treat it as unverified.
- **How it was found:** coverage says an internal Claude research model found the
  algorithm and that the Lean formalization checks the main theorem statements
  (Quantum Computing Report, above). Not checked against Anthropic's own text.

## Papers 2 to 4: support for unstructured lattices

We have only the titles. In plain terms (our reading of the titles):

- **Paper 2:** if you can solve SIS, SIVP or (with a quantum computer) LWE, you can solve
  approximate search SVP. That makes those problems at least as hard as a classic
  worst-case lattice problem.
- **Paper 3:** a converse to the "dual attack," and a quantum equivalence between SIVP
  and LWE at small noise. Equivalences like this mean LWE can't be much easier than the
  underlying lattice problem.
- **Paper 4:** public-key encryption whose security rests classically on GapSVP, a
  worst-case lattice problem, rather than on an average-case assumption.

The [Cryptography Incident Review Group (CIRG), statement 1, Nov 30](https://cirg.org/statements/1/)
says Anthropic shared results with "several of us" on Nov 16, and that "other findings in
its report strengthen the theoretical foundation for cryptography based on unstructured
lattices." It also says: "At present, the reported attack falls far short of
compromising the current NIST standards," and calls its scale "*galactic*." CIRG
recommends "continuing the transition to post-quantum cryptography" and that NIST
"prioritize standardizing additional public-key cryptosystems," plus the highest
security level an application can afford, hybrid schemes and agile designs. The
statement names no individual signatories.

## What this means for Bitcoin

- **The "promising" news is about unstructured lattices.** The Bitcoin lattice
  candidates, ML-DSA (module lattices) and Falcon (NTRU lattices), are both structured,
  so papers 2 to 4 don't speak for them, and paper 1 is aimed at their family, though
  far from their sizes. As far as we know, NIST has no signature standard on unstructured
  lattices; those schemes are larger.
- **Hash-based signatures are untouched.** SHRINCS and other hash-based schemes rest
  only on hash functions, so none of the four papers bears on them. That fits the
  Dec 7 design's choice of SHRINCS over ML-DSA, which it made partly over doubts about
  how long lattice parameters will last
  ([our page](../glossary/lattice-signatures.md)).
- **Pattern worth noting (our reading):** this is the second Anthropic result in 2026
  against structured or isomorphism-based lattices, after the July attack that ended
  HAWK ([our page](../questions/what-happened-to-hawk.md)). Neither breaks a NIST
  standard.
