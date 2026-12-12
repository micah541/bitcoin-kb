---
title: 'Is secp256k1 affected by the reported attack?'
type: question
summary: 'Unknown; no statement names it, but it is a 256-bit prime-field curve like the ones implicated, and Ruffing argues its Koblitz structure is no protection.'
last_checked: 2026-12-12
confidence: low
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/
  - https://words.filippo.io/nsa-advisory/
related:
  - ../glossary/secp256k1.md
  - ../glossary/koblitz-curve-endomorphism.md
  - what-was-the-reported-ec-attack.md
---

# Is secp256k1 affected?

**Nobody outside the labs knows.** No advisory or statement names secp256k1.

**Arguments that it is:**

- It is a 256-bit curve over a prime field, the class [Filippo](https://words.filippo.io/nsa-advisory/) and others read the
  advisory as targeting. [Madden](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/) lists secp256k1 alongside P-256, Ed25519 and X25519 as
  affected *if* the attack is real.
- Ruffing ([Delving, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)) rebuts "secp256k1 is unaffected because no advisory
  names it": government advisories cover the curves governments use. He also argues
  secp256k1's special structure (efficient endomorphism) could make a new attack
  easier, not harder.

**Arguments for caution about "it is broken":** the exact attack, exponent and
precomputation are unpublished; the cost may be very high per key; no public key with
known value has been cracked as proof.

**Bitcoin-specific exposure if it is affected:** coins whose public keys are already
visible (P2PK, Taproot outputs, reused addresses) are exposed first; hashed addresses
help only if per-key cracking takes longer than the spend window.
See [do-hashed-addresses-protect-coins](do-hashed-addresses-protect-coins.md).
