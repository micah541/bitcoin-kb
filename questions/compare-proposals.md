---
title: 'How do the main proposals compare?'
type: question
summary: 'One table comparing the Dec 2026 design, hashcover, sjors''s urgent fork, Finney-512, BIP 360 and BIP 361 on scheme, quantum safety, tripwire and status.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://hashcover.org
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://bips.dev/360/
  - https://bips.dev/361/
related:
  - ../sources/2026-12-20-new-pq-threads.md
  - ../proposals/waystone.md
  - ../proposals/hashstone.md
  - which-proposals-keep-secp256k1.md
---

# Comparing the proposals

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design. On Dec 19 jamesob posted a third option, [Hashstone](../proposals/hashstone.md): Hashcover plus P-521, with standalone secp256k1 allowed.

| Proposal | Output | Signatures | Quantum safe path | Tripwire | Status (2026-12-12) |
|---|---|---|---|---|---|
| [Dec 2026 design](../proposals/crypto-upgrade-design-2026-12.md) | P2MR-style | SHRINCS; P-521; secp256k1 hybrids | yes (SHRINCS) | yes (P-521 NUMS) | BIP drafts in progress |
| [Hashcover](../proposals/hashcover.md) | P2MR | SHRINCS | yes | no | BIPs and code underway |
| [sjors urgent fork](../proposals/sjors-urgent-p2mr-ec-leaves.md) | P2MR | secp256k1, P-521 | later | no | forum suggestion |
| [Finney-512](../proposals/finney-512-segwit-v3.md) | SegWit v3 | 512-bit Schnorr | no | no | draft, curve unreviewed |
| [BIP 360](../proposals/bip-360-p2mr.md) | P2MR | existing Tapscript | no (container only) | no | draft v0.13.0 |
| [SHRINCS BIP](../proposals/shrincs-bip.md) | n/a (scheme spec) | SHRINCS | yes | n/a | draft PR #2407 |
| [Tripwire BIP](../proposals/tripwire-bip.md) | n/a (trigger only) | n/a | n/a | defines it | draft |
| [BIP 361](../proposals/bip-361-legacy-sunset.md) | n/a | requires a PQ BIP | depends | no | draft |

Signature sizes: secp256k1 Schnorr 64 B; P-521 ~132 B; Finney-512 128 B; SHRINCS
548 B / 5,777 B; SLH-DSA-128s 7,856 B.
