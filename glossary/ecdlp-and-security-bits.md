---
title: 'ECDLP and "bits of security"'
type: glossary
summary: 'How the cost of breaking an elliptic curve key is measured, and what an N/2 to N/3 drop would mean.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://www.johndcook.com/blog/2026/12/05/dlp-attack/
  - https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../basics/could-an-asic-break-secp256k1.md
  - ../basics/what-is-index-calculus.md
  - secp256k1.md
  - p-521.md
  - ../questions/does-p521-buy-time.md
---

# ECDLP and bits of security

**ECDLP:** given points G and P = kG on a curve, find k. A private key is k.

**Bits of security:** "b bits" means the best known attack costs about 2^b group
operations. For a curve with an N-bit group order, generic attacks (Pollard rho,
baby-step giant-step) cost about 2^(N/2), so secp256k1 and P-256 give about 128 bits.

**The rumored change (Dec 2026):** speculation, attributed to no paper, that a new
classical algorithm runs in roughly the cube root of the group order, about 2^(N/3)
([John D. Cook, 2026-12-05](https://www.johndcook.com/blog/2026/12/05/dlp-attack/); [Neil Madden citing Alfred Menezes, 2026-12-04](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/)). Under
that model (our arithmetic, N/3):

| Curve | Order bits N | Generic (N/2) | Rumored (N/3) |
|---|---|---|---|
| secp256k1, P-256, Curve25519 | 256 | 128 | ~85 |
| P-384 | 384 | 192 | 128 |
| Finney-512 (candidate) | 512 | 256 | ~171 |
| P-521 | 521 | ~260 | ~174 |

Madden notes Bernstein and Lange described a cube-root-style attack in 2013 that
needs impractical precomputation and memory; a practical version would be the
breakthrough. Precomputation figures of 2^170-2^171 appear in [the Delving thread](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588).

**Per-key vs one-time cost:** a central open question. If most of the cost is a
one-time precomputation per curve, then once paid, individual keys are cheap, and
"my coins are too small to bother with" stops being a defense. Reported costs are
"hundreds of millions to billions of dollars" with no clarity on which kind
([Ruffing, Delving, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)).

**Uncertain:** the actual exponent, precomputation size, and whether N/3 is even the
right model. Nothing public confirms it.
