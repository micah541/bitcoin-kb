---
title: 'Hashcover (P2MR + SHRINCS only)'
type: proposal
summary: 'A minimal soft fork - P2MR plus a SHRINCS verification opcode, opt-in, with no P-521 and no tripwire - pitched as the smallest change that protects against an EC break.'
status: 'BIPs and implementation underway (site updated 2026-12-10)'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://hashcover.org
  - https://github.com/bitcoin-hashcover
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - hashstone.md
  - ../basics/hashcover-vs-waystone.md
  - crypto-upgrade-design-2026-12.md
  - shrincs-bip.md
  - bip-360-p2mr.md
---

# Hashcover

"A softfork proposal that minimally protects bitcoin from ECC breaks." Credited to
"Hashcover contributors" ([hashcover.org](https://hashcover.org), [GitHub org](https://github.com/bitcoin-hashcover)).

## What it changes

Exactly two things: P2MR ("a way to efficiently hide script trees under a hash") and
SHRINCS signature verification. Opt-in, "additive security": existing outputs and
spending paths are untouched. Opcode format and execution semantics "TBD".

## What it leaves out, and why

- **Tripwire:** "a complex, novel design with unclear motivations" that "could be
  abused to disable secp256k1 wholly for P2MR coins."
- **P-521:** "unnecessary at this time."

## Sizes

Not stated on the site, which says only "the witness size for SHRINCS is very large,
making it expensive to use." Use SHRINCS numbers: 548 / 5,777 bytes.

## Who backs it

jla ([Delving, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)) calls the post-quantum path the only way out and favors
hashcover as the smallest P0 change; questions waiting until end of January for
complex proposals. jamesob's "SHRINCS alone, maximally flexible" is close in spirit.
shinobi prefers additive optionality over removal.

## Objections

Raised against SHRINCS-only approaches: SHRINCS is large and lacks HD derivation,
so users may not migrate; a bigger curve keeps today's wallet UX (Wuille, as
reported). Without a tripwire, there is no pre-agreed path to retire EC leaves.

## Code

BIPs branch `p2mr-checkshrincs` in github.com/bitcoin-hashcover/bips; implementation
branch in github.com/bitcoin-hashcover/bitcoin.
