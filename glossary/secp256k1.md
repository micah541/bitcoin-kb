---
title: 'secp256k1'
type: glossary
summary: 'The 256-bit Koblitz elliptic curve behind every Bitcoin signature today (ECDSA and BIP-340 Schnorr).'
last_checked: 2026-12-12
confidence: high
sources:
  - https://www.secg.org/sec2-v2.pdf
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../basics/does-chrome-dropping-p256-say-anything-about-secp256k1.md
  - ../basics/could-the-curves-be-rigged.md
  - koblitz-curve-endomorphism.md
  - ecdlp-and-security-bits.md
  - p-521.md
---

# secp256k1

The elliptic curve y² = x³ + 7 over a 256-bit prime field, standardized by SECG
(SEC 2). Bitcoin uses it for ECDSA (legacy and SegWit v0 outputs) and BIP-340
Schnorr (Taproot). Public keys are 33 bytes compressed (32 bytes x-only in
Taproot). Signatures are about 71-72 bytes for DER-encoded ECDSA and 64 bytes for
Schnorr.

Its security rests on the elliptic curve discrete logarithm problem (ECDLP). With
the best known generic attack (Pollard rho) a 256-bit curve gives about 128 bits of
security. See [ecdlp-and-security-bits](ecdlp-and-security-bits.md) for why the
December 2026 debate is about that number dropping.

**Why it is in the news (Dec 2026):** reports of a classical attack on 256-bit
prime-field curves, see [what-was-the-reported-ec-attack](../questions/what-was-the-reported-ec-attack.md).
No public statement names secp256k1 specifically. [Tim Ruffing (real-or-random)](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)
argues it is likely affected and that its special Koblitz structure gives an attacker
more to work with, see [is-secp256k1-affected](../questions/is-secp256k1-affected.md).
