---
title: '"Design for a Bitcoin cryptography upgrade" (P2MR + SHRINCS + P-521 + tripwire)'
type: proposal
summary: 'The Dec 7, 2026 design from ten Core-adjacent developers - a P2MR output with SHRINCS leaves, optional P-521 (and secp256k1) hybrids, and a P-521 tripwire.'
status: 'superseded by Waystone (2026-12-17)'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217
  - https://cointelegraph.com/news/bitcoin-devs-pitch-high-level-design-for-upgrading-bitcoins-cryptography
  - https://cryptobriefing.com/pieter-wuille-p521-before-shrincs-bitcoin/
related:
  - waystone.md
  - ../basics/does-a-p521-leaf-lose-ecc-features.md
  - ../people/antoine-poinsot.md
  - ../glossary/p2mr.md
  - ../glossary/shrincs.md
  - ../glossary/p-521.md
  - ../glossary/tripwire.md
  - hashcover.md
  - ../basics/is-secp256k1-being-taken-away.md
---

# The Dec 2026 cryptography upgrade design

> **Superseded, Dec 17, 2026:** sipa posted a revision, [Waystone](waystone.md): one leaf type with prefix-byte key types (P-521 Schnorr, SHRINCS, hybrid, each optionally plus secp256k1), no standalone secp256k1, no tripwire or expected ECC disabling, and SHRINCS backups recommended rather than required. This page records the Dec 7 version.

**Who:** posted by AntoineP (Antoine Poinsot) [on Delving Bitcoin, 2026-12-07](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338), for a
group named as Andrew, Cory, Greg, Jonas, Matt, Michael, Murch, Pieter, Tim and the
author. [Press coverage](https://cointelegraph.com/news/bitcoin-devs-pitch-high-level-design-for-upgrading-bitcoins-cryptography) names Pieter Wuille among them.

## What it changes

- **New output type:** P2MR-style commitment to a Merkle tree of Tapscript-like
  leaves (builds on [BIP 360](bip-360-p2mr.md)).
- **Post-quantum leaf version:** SHRINCS, SHRINCS+P-521, or SHRINCS+P-521+secp256k1.
- **ECC leaf version:** P-521, or P-521+secp256k1.
- **Wallet rule:** wallets must include a SHRINCS path, so funds stay spendable if
  ECC leaves are disabled.
- **Tripwire:** a P-521 NUMS point. Spending it signals an ECDLP break and enshrines
  that ECC leaves will be disabled (by a later soft fork). "Not a security
  mechanism as it can only be triggered by a benign ECDLP breaker."
- **Rejected:** ML-DSA (lattice parameter longevity); Taproot-style key path
  (40-byte witness program cap).

**Edit 2026-12-08:** secp256k1 added as an optional hybrid component in both leaf
types, after pushback (jamesob and others). The original "Why no secp256k1?" section
was left in place, so the text is internally inconsistent. Some press reports still
describe the design as dropping secp256k1.

## Sizes

SHRINCS 548 bytes (stateful) to 5,777 bytes (stateless); SLH-DSA-SHA2-128s 7,856 for
comparison. P-521 sizes not stated in the post (standard encodings: 67-byte key,
~132-byte signature).

## Status and timeline

BIP drafts with code "in progress" on a "compressed timeline". [Press](https://cryptobriefing.com/pieter-wuille-p521-before-shrincs-bitcoin/): drafts by late
January 2027, activation around 2028 (not confirmed by the authors). [sjors
(2026-12-12, post 217)](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217): leaning toward possibly doing the bigger curve first and
postponing post-quantum work, but only if a bigger curve would last more than about
a year; otherwise go straight to SHRINCS.

## Objections

- secp256k1 exclusion and tripwire "too close to confiscation" (calle) or coercive
  (shinobi); see [tripwire-controversy](../questions/tripwire-controversy.md).
- Over-engineered; want a simple opt-in PQ path ([hashcover](hashcover.md), cmd, Jane).
- P-521 hashing and nonce-bias pitfalls, speed (roasbeef, Madden).
- SHRINCS maturity, no shipping HSM support for its parameters (rijndael).
- No verifiable evidence of the break (RobinLinus).
- Concentrating risk on SHA-256 (Polyomino).
- Mandatory SHRINCS leaf breaks HD multisig and xpub address derivation; SomberNight
  proposes "k/n ECC + 1/n PQ" leaves, which the separate leaf versions don't allow
  (post 81); see [does a P-521 leaf lose ECC features?](../basics/does-a-p521-leaf-lose-ecc-features.md).
