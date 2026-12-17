---
title: 'Tripwire BIP draft (conduition)'
type: proposal
summary: 'A draft BIP that defines only a one-way trigger - a spend of a NUMS-locked output, or long BIP-9 signalling - that other BIPs can make rules depend on.'
status: 'draft, no BIP number (posted 2026-12-05)'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
related:
  - waystone.md
  - ../glossary/tripwire.md
  - p2xx-tripwire-miner-lockdown.md
  - ../questions/tripwire-controversy.md
---

# Tripwire BIP draft

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Author:** conduition, [bitcoin-dev, 2026-12-05](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c).

## What it changes

Defines a trigger and nothing else; it "stop[s] short of defining any actual changes
to consensus rules." Two activation paths:

1. **Tripwire spend:** any valid transaction spending the output at a fixed address
   derived from the BIP-341 NUMS point H. Only someone able to forge a signature for
   H can do this.
2. **BIP-9 signalling** with a 20-year window (bit and start time TODO).

Rules that depend on Tripwire apply from the block after the first activation
block (avoids look-ahead in parallel validation and invalidating the trigger itself).

## Design choices (from its FAQ)

- No weaker-curve canary: breaking a small curve says nothing certain about secp256k1.
- Not `OP_SHA256 OP_CHECKSIG`: that lets an attacker pick their own target point.
- Schnorr only: Schnorr provably reduces to ECDLP in the random oracle model; ECDSA
  has no comparable proof.

## Note

This draft uses a secp256k1 NUMS point. The Dec 2026 design's tripwire uses a P-521
NUMS point instead, because it guards P-521 leaves.

## Replies

Greg (Tao Effect) replied "There is no urgency" and that "the panic appears to be
entirely manufactured"; no technical objections to the spec on the thread page.
