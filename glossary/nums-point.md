---
title: 'NUMS point'
type: glossary
summary: 'A "nothing up my sleeve" curve point derived transparently from a hash, so nobody knows its discrete log; used for tripwires and unspendable keys.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
related:
  - ../basics/taproot-keys-p-P-t-Q.md
  - tripwire.md
---

# NUMS point

"Nothing up my sleeve." A point H on a curve chosen by a public, verifiable
procedure, typically hashing a fixed string to an x-coordinate. Because the process
is deterministic and transparent, nobody plausibly knows k with H = kG.

**Uses in Bitcoin:**

- BIP 341 (Taproot) defines a standard NUMS point so a Taproot output can provably
  have no usable key path.
- Tripwire proposals lock a coin to a NUMS point. Spending it requires solving ECDLP
  for that point, so a spend is public proof of a break. [conduition's draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c) uses the
  BIP-341 NUMS point on secp256k1; the Dec 2026 design proposes a P-521 NUMS point.

**Caveat raised:** [Antoine Riard](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U) questioned how trustworthy NUMS points are in
practice; conduition's draft ships a small program (`nums.rs`) so anyone can
re-derive the point.
