---
title: 'Which proposals keep secp256k1, and how?'
type: question
summary: 'Hashcover keeps all existing outputs and adds SHRINCS; the Dec 2026 design allows secp256k1 only as a hybrid component inside new leaves (since a Dec 8 edit); sjors''s urgent fork allows secp256k1 leaves; BIP 361 sunsets it.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://hashcover.org
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://bips.dev/361/
related:
  - ../proposals/waystone.md
  - compare-proposals.md
  - ../glossary/hybrid-signatures.md
---

# Which proposals keep secp256k1?

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design. Waystone also allows secp256k1 keys only inside hybrids; sipa confirmed this in [post 10](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/10), and the lack of a standalone secp256k1 option is the main objection in the first replies.

| Proposal | Old secp256k1 outputs | secp256k1 inside new output |
|---|---|---|
| [Dec 2026 design](../proposals/crypto-upgrade-design-2026-12.md) | untouched by this fork | only as hybrid (P-521+secp256k1, or with SHRINCS); added 2026-12-08 |
| [Hashcover](../proposals/hashcover.md) | untouched | new output is P2MR; whether secp256k1 leaves allowed not spelled out on the site |
| [sjors urgent fork](../proposals/sjors-urgent-p2mr-ec-leaves.md) | untouched | secp256k1, P-521, or both, as leaves |
| [Finney-512](../proposals/finney-512-segwit-v3.md) | untouched | replaced by 512-bit curve |
| [BIP 361](../proposals/bip-361-legacy-sunset.md) | sends to them banned, then spends restricted to rescue protocol | n/a |

No proposal in this set disables existing secp256k1 outputs directly except BIP 361.
The tripwire disables EC leaves only in the new output type.
Uncertain: press summaries disagree on whether the design still excludes secp256k1;
the Delving post's own edit says hybrids are in.
