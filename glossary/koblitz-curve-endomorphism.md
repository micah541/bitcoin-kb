---
title: 'Koblitz curve and the GLV endomorphism'
type: glossary
summary: 'secp256k1 is a Koblitz-style curve with an efficiently computable endomorphism, which speeds up signing and verification and may help some attacks.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://www.secg.org/sec2-v2.pdf
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - secp256k1.md
  - ecdlp-and-security-bits.md
---

# Koblitz curve and endomorphism

SEC 2 labels secp256k1 a "Koblitz" curve (the "k" in the name). Its equation
y² = x³ + 7 has j-invariant 0, so the field has a cube root of unity β and the
map (x, y) → (βx, y) acts on the group as multiplication by a cube root of unity λ
mod n. This is the GLV endomorphism. libsecp256k1 uses it to split scalars and
speed up point multiplication (GLV method,
[Gallant, Lambert and Vanstone 2001](https://doi.org/10.1007/3-540-44647-8_11); on by default in
libsecp256k1 since the patent expired in 2020, [PR #826](https://github.com/bitcoin-core/secp256k1/pull/826)).
The cube root of unity β exists because p ≡ 1 (mod 3); details in
[why-p-1-mod-3-matters](../questions/why-p-1-mod-3-matters.md).

**Why it matters for attacks:** an efficient endomorphism of order 6 (with negation)
lets Pollard rho work on equivalence classes, cutting generic attack cost by a
factor of about √6 ([Duursma, Gaudry and Morain 1999](https://doi.org/10.1007/978-3-540-48000-6_10);
about 1 bit in practice per [Bos, Costello and Miele](https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/644.pdf)). That is a known, small, already-priced-in effect.

**The December 2026 worry:** [Ruffing argues](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) the extra structure "may give a new
attack more to work with", so secp256k1 should not be assumed safer than P-256 just
because no advisory names it. This is an argument from caution, not a demonstrated
weakness.

**P-521 by contrast** is a random-looking curve over a Mersenne prime field with no
such endomorphism, one reason it comes up as the conservative EC choice.
