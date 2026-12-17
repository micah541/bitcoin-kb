---
title: 'BIP 360, Pay-to-Merkle-Root (P2MR)'
type: proposal
summary: 'Draft soft fork adding SegWit v2 outputs that commit to a script tree with no key path; protects against long-exposure attacks but adds no new signature scheme.'
status: 'draft (v0.13.0, 2026-12-04)'
last_checked: 2026-12-12
confidence: high
sources:
  - https://bips.dev/360/
  - https://raw.githubusercontent.com/bitcoin/bips/master/bip-0360.mediawiki
related:
  - waystone.md
  - ../glossary/p2mr.md
  - crypto-upgrade-design-2026-12.md
  - p2qrh-quitness-discount.md
---

# BIP 360: P2MR

**Authors:** Hunter Beast, Ethan Heilman, Isabel Foxen Duke ([BIP text](https://bips.dev/360/)).

## What it changes

Adds witness version 2 outputs `OP_2 <32-byte root>` (`bc1z...`). The root is a
BIP 341-style Merkle tree of leaf scripts. No internal key, no key-path spend.
Control block is 1 + 32m bytes.

## Sizes

Single-sig secp256k1 spend at depth 0: 103 witness bytes vs 66 for a P2TR key-path
spend. Versus a P2TR script-path spend, P2MR saves 32 bytes.

## What it does not do

No post-quantum signature opcode; "can be mitigated by future activation of
post-quantum signatures." Protects only against long exposure.

## History

Earlier named P2QRH (Pay to Quantum Resistant Hash) and included post-quantum
schemes and an extra witness discount; see the [P2QRH thread](https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s) and
[p2qrh-quitness-discount](p2qrh-quitness-discount.md). Narrowed to P2MR later.
v0.13.0 (2026-12-04) restored normal execution of depth-zero leaves after v0.12.0
briefly made them anyone-can-spend.

## Who backs it

Its authors; the Dec 2026 design and hashcover both build on a P2MR-style output.

## Open issues

Whether new leaf versions escape the 520-byte stack limit (review on [bips PR #2398](https://github.com/bitcoin/bips/pull/2398),
2026-12-09). See [leaf versions](../glossary/leaf-version-and-520-byte-limit.md).
