---
title: 'What happened to HAWK, and was it an isogeny attack?'
type: question
summary: 'HAWK, a lattice signature in NIST''s extra signature round, was withdrawn on July 29, 2026 after an Anthropic AI-assisted attack using a lattice automorphism (not isogenies) halved its effective security; the isogeny news that same week was a separate result on SQIsign''s hard problem.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://www.anthropic.com/research/discovering-cryptographic-weaknesses
  - https://www.anthropic.com/document/hawk_key_recovery.pdf
  - https://github.com/anthropics/cryptography-research-demo
  - https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ
  - https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures
  - https://hawk-sign.info/
  - https://eprint.iacr.org/2026/1486
  - https://eprint.iacr.org/2022/975
related:
  - ../glossary/lattice-signatures.md
  - ../sources/2026-07-hawk-withdrawal.md
  - what-was-the-reported-ec-attack.md
---

# What happened to HAWK?

**Short answer:** HAWK was a **lattice** signature scheme (security from the Lattice
Isomorphism Problem), not an isogeny scheme. On 2026-07-28 Anthropic published an
AI-assisted key-recovery attack; on 2026-07-29 the HAWK team withdrew it from NIST's
additional-signatures process
([withdrawal post](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ),
[NIST round 3 page](https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures)).
The isogeny piece you may be remembering is a separate paper the same month on the
problem behind **SQIsign**, which was not withdrawn (see below).

## Timeline (2026)

- **May 14:** NIST advances nine candidates, HAWK among them, to round 3
  ([NIST](https://csrc.nist.gov/projects/pqc-dig-sig/round-3-additional-signatures)).
- **June:** Anthropic shares the attack privately with HAWK's authors and with US
  government and industry partners
  ([Anthropic](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)).
- **July 28:** Anthropic publishes the write-up, the paper and demo code
  ([paper PDF](https://www.anthropic.com/document/hawk_key_recovery.pdf),
  [code](https://github.com/anthropics/cryptography-research-demo)).
- **July 29:** Léo Ducas, for the HAWK team, withdraws it: the attack "approximately
  halves the block size required in lattice reduction," and bigger parameters or
  higher-rank modules would make HAWK uncompetitive. NIST's Dustin Moody marks it
  withdrawn the same day
  ([pqc-forum](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ),
  [hawk-sign.info](https://hawk-sign.info/)).

## Who and how

- **Who:** Anthropic's Frontier Red Team, with Claude Mythos Preview working with one
  researcher, about 60 hours and about $100,000 of API usage (Anthropic's own figures,
  [write-up](https://www.anthropic.com/research/discovering-cryptographic-weaknesses)).
  The paper is by Zygimantas Straznickas and Stephen A. Weis (Anthropic),
  "HAWK-n Key Recovery Reduces to SVP in Dimension n/2 + 1"
  ([PDF](https://www.anthropic.com/document/hawk_key_recovery.pdf)).
- **Math:** HAWK works over K = Q(ζ), ζ a primitive 2^ℓ-th root of unity. The public key
  is a Gram matrix Q of a secret basis B. Using the Galois involution τ: ζ ↦ −ζ, the
  cocycle B⁻¹τ(B) is a shortest vector of a public lattice that, after rescaling, is
  isometric to Z^(n/2+1) ⊕ √2·Z^(n/2−1). So key recovery reduces, deterministically and
  in polynomial time, to poly(n) exact SVP calls in dimension n/2 + 1 instead of n.
  Still exponential time overall, just with half the dimension.

## Revised security (paper, gate-count model)

| Parameter set | Claimed before | After |
|---|---|---|
| HAWK-256 | ~2^64 | ~2^38; keys recovered in a few hours on one server |
| HAWK-512 | 2^150 | at most 2^108 (heuristic ~2^80.8) |
| HAWK-1024 | 2^288 | at most 2^182 (heuristic ~2^146.5) |

## What it does not affect

- **Falcon:** "The construction does not transfer to Falcon" (paper, Appendix F):
  Falcon publishes h = g/f mod q, not a Gram matrix, and its basis has determinant q.
- **ML-DSA, ML-KEM, SLH-DSA:** not affected per NIST and the write-up; the attack is
  "specific to HAWK."

## The isogeny confusion

- **SQIsign** (isogeny signature, still in round 3): Benjamin Wesolowski posted
  "The supersingular isogeny problem in time and memory p^(1/3+o(1))" on 2026-07-20
  ([ePrint 2026/1486](https://eprint.iacr.org/2026/1486)), improving on p^(1/2), under a
  heuristic, with large memory and superpolynomial hidden factors. On the pqc-forum
  thread, Daniel Apon asked whether SQIsign should withdraw too; Watson Ladd and John
  Mattsson replied that the concrete impact is unclear
  ([thread](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ)).
  No AI involvement is stated for that paper.
- **SIKE (2022):** the famous isogeny break, by Wouter Castryck and Thomas Decru,
  which killed the SIKE key exchange
  ([ePrint 2022/975](https://eprint.iacr.org/2022/975)).

## Why it matters for Bitcoin

It is the public precedent for AI-assisted cryptanalysis finding unexploited algebraic
structure, months before the December elliptic-curve reports. It also supports the
Dec 2026 design's preference for hash-based SHRINCS over structured lattice schemes
([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)),
and HAWK had been floated in early P2QRH discussions as a Falcon successor
([bitcoin-dev](https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s)).
