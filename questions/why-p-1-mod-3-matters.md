---
title: 'Why does it matter that secp256k1''s prime is 1 mod 3?'
type: question
summary: 'Because p ≡ 1 (mod 3), F_p has a cube root of unity β, so (x,y) ↦ (βx,y) is a cheap endomorphism (scalar λ); GLV uses it to make signature verification about 20-25% faster, and it gives attackers only a known √6 (~1-1.3 bit) Pollard rho speedup.'
last_checked: 2026-12-17
confidence: high
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588?page=4
  - https://www.secg.org/sec2-v2.pdf
  - https://doi.org/10.1007/3-540-44647-8_11
  - https://bitcointalk.org/index.php?topic=3238.0
  - https://bitcoinops.org/en/newsletters/2020/09/30/
  - https://github.com/bitcoin-core/secp256k1/pull/826
  - https://doi.org/10.1007/978-3-540-48000-6_10
  - https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/644.pdf
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../glossary/koblitz-curve-endomorphism.md
  - ../glossary/secp256k1.md
  - is-secp256k1-affected.md
---

# Why p ≡ 1 (mod 3) matters

**Short answer:** it makes signatures faster to *verify* (and sign), not easier to forge,
at least as far as anything public shows. The speedup for honest users is about 20-25%;
the known speedup for attackers is a constant factor of about √6.

## The algebra

- secp256k1 is y² = x³ + 7 over p = 2²⁵⁶ − 2³² − 977
  ([SEC 2](https://www.secg.org/sec2-v2.pdf)). p ≡ 1 (mod 3), and the group order n is
  also ≡ 1 (mod 3) (our check).
- p ≡ 1 (mod 3) means 3 | p − 1, so F_p* (cyclic) contains a primitive cube root of
  unity β. Because the curve has no x-term (j-invariant 0), φ(x, y) = (βx, y) maps the
  curve to itself: (βx)³ = x³.
- φ is a group endomorphism with φ³ = 1, so on the prime-order group it acts as
  multiplication by some λ with λ³ ≡ 1 (mod n). Computing λ·P costs one field
  multiplication instead of a full scalar multiplication.
- Values (our computation, matching libsecp256k1 and [Hal Finney's 2011 post](https://bitcointalk.org/index.php?topic=3238.0)):
  β = 0x7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee,
  λ = 0x5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72.
  We verified λ·G = (β·G_x, G_y) numerically.
- With negation, the automorphism group has order 6: {±1, ±φ, ±φ²}.

(If p ≡ 2 mod 3, x ↦ x³ is a bijection on F_p and the curve y² = x³ + 7 would be
supersingular with p + 1 points, which is bad for discrete logs. So p ≡ 1 mod 3 is also
what keeps a j = 0 curve ordinary.)

## Honest use: GLV speedup

Gallant, Lambert and Vanstone
([CRYPTO 2001](https://doi.org/10.1007/3-540-44647-8_11)) showed how to split a 256-bit
scalar k into two ~128-bit pieces, k ≡ k₁ + k₂λ (mod n), and compute
kP = k₁P + k₂φ(P) with a shared double-and-add, roughly halving the doublings.

- Hal Finney prototyped it for Bitcoin in Feb 2011, reporting "about a 25% speedup on raw
  signature verifications" ([bitcointalk](https://bitcointalk.org/index.php?topic=3238.0));
  Pieter Wuille later cited about 20% in the same thread.
- libsecp256k1 kept it off by default because of US Patent 7,110,538; after the patent
  expired on 2020-09-25, [PR #826](https://github.com/bitcoin-core/secp256k1/pull/826)
  made it always on ([Optech, 2020-09-30](https://bitcoinops.org/en/newsletters/2020/09/30/)).

## Attack side: what the structure gives an attacker

- **Known, small:** Pollard rho can walk on equivalence classes under the order-6
  automorphism group, a theoretical √6 ≈ 2.45x speedup, about 1.3 bits
  ([Duursma, Gaudry and Morain, ASIACRYPT 1999](https://doi.org/10.1007/978-3-540-48000-6_10)).
  Bos, Costello and Miele measured 0.790·√6 in practice on a curve with the same
  automorphism group, about 1 bit, estimating ~125.9 bits for such a curve vs 128 for P-256
  ([paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/644.pdf)).
  This is priced into the usual "~128-bit" figure.
- **Speculative, 2026:** Tim Ruffing argues secp256k1's extra structure "may give a new
  attack more to work with," so it should not be assumed safer than P-256 under the
  reported classical attack
  ([Delving, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)).
  **Unverified:** no public result shows the endomorphism helping that attack.
- **Forum claim, Dec 16, 2026:** cora posted a preprint and a script claiming that
  against Zhang's L-half-time ECDLP algorithm the GLV endomorphism cuts the constant
  in the exponent from √12 to √6 for secp256k1 and other Koblitz curves, while "None of
  the NIST P-curves ... are vulnerable to this GLV speedup", and urged P-521
  ([posts 61, 64, 66](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588?page=3)). The script's "45.9 bits weaker" figure rests on
  assumed overhead constants. Replies: the cost stays "galactic" (bruce-104, post 70);
  AdamISZ says the √12 to √6 step "was seen almost immediately" and disputes that the
  huge cost can be avoided (post 77). Specter1 reports that Eike Kiltz, and
  independently David Burkett, improved the constant from 3.464 (√12) to 2 (post 76).
  **Unverified here:** none of this is peer reviewed, and nothing ties Zhang's algorithm
  to the December statement.
- A suggestive precedent, not evidence: the 2026 HAWK break exploited a previously unused
  automorphism of HAWK's lattice ([what-happened-to-hawk](what-happened-to-hawk.md)).
  Different math, same lesson that extra symmetry is worth scrutinizing.
