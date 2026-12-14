---
title: 'BIP 361, post-quantum migration and legacy signature sunset (Lopp et al.)'
type: proposal
summary: 'A phased plan that first bans sending to quantum-vulnerable outputs, then after a flag day restricts ECDSA/Schnorr spends to a rescue protocol.'
status: 'draft (assigned 2026-02-11, updated 2026-12-11)'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://bips.dev/361/
  - https://groups.google.com/g/bitcoindev/c/uEaf4bj07rE
related:
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
  - ../basics/could-satoshis-coins-be-drained.md
  - ../glossary/exposure-short-vs-long.md
  - ../people/matt-corallo.md
---

# BIP 361

**Authors** ([BIP text](https://bips.dev/361/)): Jameson Lopp, Christian Papathanasiou, Ian Smith, Joe Ross, Steve Vaile,
Pierre-Luc Dallaire-Demers.

## What it changes

- **Phase A** (about 3 years / 160,000 blocks): no new sends to quantum-vulnerable
  output types; old outputs can still spend to post-quantum outputs.
- **Phase B** (flag day ~5 years after activation): legacy ECDSA/Schnorr spends must
  satisfy a quantum-safe "rescue protocol", otherwise they are invalid.
- Requires an unnamed post-quantum signature BIP. Compatible with an "Hourglass"
  approach for P2PK coins.

## Stance

Takes the "no one may steal vulnerable coins" side of the redistribution dilemma.
Written for the quantum threat; its multi-year timeline predates the Dec 2026
classical-attack reports, which argue for much faster action.

## Objections

Freezing coins is seen by many as confiscation; rescue-protocol coverage of supply
is unknown; P2PK coins cannot use a rescue protocol.

**Related view:** Matt Corallo expects the market to back a fork that burns unmigrated
coins ([our page](../people/matt-corallo.md)).
