---
title: 'P2XX-T / -ML, "giving teeth to expected EC disabling" (Wuille)'
type: proposal
summary: 'Pieter Wuille''s June 2026 framework - a new output type whose EC paths are disabled by a NUMS tripwire (-T) and/or miner signalling (-ML) - the origin of the tripwire idea.'
status: 'mailing-list design discussion (Jun-Aug 2026)'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
related:
  - waystone.md
  - ../glossary/tripwire.md
  - tripwire-bip.md
  - crypto-upgrade-design-2026-12.md
---

# P2XX-T / -ML

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Author:** Pieter Wuille, [bitcoin-dev, 2026-06-25](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U). Discussion ran into August 2026.

## What it proposes

- **P2XX:** placeholder for the new post-quantum-ready output type (P2TRv2 or P2MR).
- **-T, Tripwire:** a NUMS point fixed in the soft fork; once a valid spend of
  `<NUMS> OP_CHECKSIG` is mined, "EC opcodes/paths are disabled within the new output
  type, as of the next block."
- **-ML, Miner Lockdown:** hashrate signalling triggers the same disabling, with a
  very long or infinite activation window.
- **-T-ML:** either trigger.

Argument: because users know EC can be disabled at any time, they must prepare, so a
later disabling is not confiscatory. The tripwire "puts an upper bound on that
disabling."

## Main replies

- Nagaev Boris: false positives from big classical thefts; asks for reactivation.
- Sjors Provoost: long signalling window; doubts miners want the job; built a
  prototype with a P2P proof message and coinbase OP_RETURN.
- conduition: proof need not be a UTXO spend; fail scripts that use EC checksig
  without a PQ checksig.
- AJ Towns: proof in the coinbase witness commitment; Miner Lockdown safeguards
  (100% signalling, longer windows).
- Antoine Riard: miners colluding with an attacker can reorg out the flag
  transaction; "I do not see how a EC 'forever' disable path can be implemented
  robustly."
- waxwing / conduition: 192-bit canary curve; Wuille opposed (too much engineering).
