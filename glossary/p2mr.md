---
title: 'P2MR (Pay-to-Merkle-Root)'
type: glossary
summary: 'A proposed SegWit v2 output type that commits only to a Merkle root of scripts, like Taproot without the key path; the container most upgrade designs build on.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://bips.dev/360/
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
related:
  - ../proposals/waystone.md
  - ../basics/is-p2mr-a-new-output-type.md
  - ../basics/how-does-a-script-path-spend-reach-the-root.md
  - ../basics/does-a-p521-leaf-lose-ecc-features.md
  - ../proposals/bip-360-p2mr.md
  - ../questions/why-p2mr-not-taproot.md
  - leaf-version-and-520-byte-limit.md
---

# P2MR

Defined in [BIP 360](../proposals/bip-360-p2mr.md) ([spec](https://bips.dev/360/)). The output is
`OP_2 <32-byte Merkle root>` (SegWit v2, addresses start `bc1z`). The root commits
to a tree of Tapscript-style leaf scripts, built as in BIP 341. There is no internal
public key and no key-path spend, so every spend reveals one leaf script plus a
control block of 1 + 32m bytes (m = depth).

**Why it matters for the signature debate:**

1. **No exposed public key on chain while unspent.** Taproot outputs embed a
   tweaked public key, so an EC break exposes them immediately. P2MR outputs only
   expose a hash until spent ("long exposure" protection).
2. **Room for big keys.** SegWit witness programs are capped at 40 bytes, so a
   Taproot-style output cannot embed a 48-byte SHRINCS key or a 67-byte P-521 key
   ([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
   P2MR hides any key inside a leaf.
3. **Algorithm agility via leaves.** Each leaf can use a different scheme (SHRINCS,
   P-521, secp256k1, hybrids) and a different leaf version with its own rules.

**What P2MR alone does not do:** it adds no post-quantum signature opcode. With only
secp256k1 leaves, an attacker who can break a key during the spend window (short
exposure) can still steal. It needs a companion like
[SHRINCS](shrincs.md) or [P-521](p-521.md).

**Cost:** a single-sig secp256k1 P2MR spend is about 103 witness bytes vs 66 for a
Taproot key-path spend ([BIP 360](https://bips.dev/360/)).
