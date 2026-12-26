---
title: 'SHRINCS draft BIP (PR #2407)'
type: proposal
summary: 'The cryptographic spec for SHRINCS signatures, submitted as a draft BIP on Dec 10, 2026; defines the scheme, not the consensus rules that would use it.'
status: 'draft BIP PR, not merged; no security proof yet'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
  - https://github.com/SHRINCS/shrincs-bip
  - https://cryptobriefing.com/shrincs-sha256-signature-bitcoin-improvement-proposal/
  - https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/
related:
  - ../sources/2026-12-bitcoin-dev-stateful-debate.md
  - ../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
  - ../sources/2026-12-18-shrincs-key-review-threads.md
  - waystone.md
  - ../sources/2026-12-09-faycal-smaller-stateless-shrincs.md
  - ../sources/2026-12-shrincs-review.md
  - ../glossary/shrincs.md
  - ../questions/what-needs-proving-for-shrincs.md
  - crypto-upgrade-design-2026-12.md
  - hashcover.md
---

# SHRINCS draft BIP

**Authors** (per [Crypto Briefing](https://cryptobriefing.com/shrincs-sha256-signature-bitcoin-improvement-proposal/)): conduition, Ethan Heilman, Mikhail Kudinov, Oleksandr Kurbatov, Jonas
Nick, remix7531. Builds on Kudinov and Nick, "Hash-based Signature Schemes for
Bitcoin" (eprint 2025/2203).

## What it changes

Specifies key generation, signing and verification for SHRINCS, like BIP 340 does
for Schnorr. It does **not** define an opcode, output type, weight accounting or
activation; conduition: cost accounting needs a separate consensus BIP. Consensus
integration is proposed elsewhere (OP_CHECKSHRINCS idea, [hashcover](hashcover.md),
the [Dec 2026 design](crypto-upgrade-design-2026-12.md)).

## Sizes

Public key 48 bytes; stateful signature from 548 bytes; stateless 5,777 bytes;
worst-case verify 2,792 SHA-256 compressions. Example: a 2-in-2-out transaction goes
from 840 WU (P2TR + Schnorr) to 12,426 WU (P2MR + stateless SHRINCS), about 14.8x
([conduition, 2026-09-04](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8)).

## Timeline

[Aug 26, 2026 first draft on bitcoin-dev](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8) ("Do NOT use in production"); Dec 10, 2026
draft BIP PR #2407. Spec repo marked WIP.

## Who backs it

Central to the Dec 2026 design and to hashcover. jamesob ([Delving, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588))
favors SHRINCS alone in a maximally flexible way.

## Objections

- No BIP32-style derivation or MuSig; Pieter Wuille [reportedly](https://cryptobriefing.com/pieter-wuille-p521-before-shrincs-bitcoin/) prefers P-521 first
  for that reason.
- State management risk, multi-device signing (weikengchen suggests one leaf per
  device).
- Size and fee cost for Lightning and other off-chain protocols (Antoine Riard,
  2026-08-31, estimated ~90x signature bytes; conduition: ~14.8x in weight).
- Limited independent cryptanalysis so far (rijndael).

**Formal verification:** what is proved in Lean so far and what is open (the security
reduction) is on [what-needs-proving-for-shrincs](../questions/what-needs-proving-for-shrincs.md).

**Open security review:** [shrincs.review](https://shrincs.review) runs public, agent-assisted
review of the spec and implementations; see [2026-12-shrincs-review](../sources/2026-12-shrincs-review.md).
