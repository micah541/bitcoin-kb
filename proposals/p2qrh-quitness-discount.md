---
title: 'P2QRH and the "quitness" extra witness discount (Hunter Beast, 2024)'
type: proposal
summary: 'The 2024 predecessor of BIP 360, which proposed a separate witness area giving valid post-quantum signatures an additional 4x discount; the clearest past witness-expansion proposal.'
status: 'historical; BIP 360 was later narrowed to P2MR without post-quantum schemes'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s
  - https://bips.dev/360/
related:
  - ../glossary/witness-discount-and-weight.md
  - ../questions/witness-expansion-for-sphincs.md
  - bip-360-p2mr.md
---

# P2QRH and the quitness discount

**Author:** Hunter Beast, [bitcoin-dev, 2024-06-09](https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s) with updates Aug-Sep 2024.

## What it proposed

P2QRH outputs with post-quantum schemes (SQIsign first, later FALCON, SPHINCS+ as a
hash-based backup, hybrids). On 2024-08-06: "introduce a 4x additional QuBit witness
discount, maybe we call it the quitness, which is only available to valid P2QRH
signatures." By 2024-09-25: "a separate witness, I call the quitness, that will
solely receive the additional 4x discount." Schnorr signatures stay in the normal
witness. Argument against abuse: the discounted data must be a valid signature for
the key, so it cannot carry arbitrary inscriptions.

## Numbers

A 4x extra discount means post-quantum signature bytes cost 1/16 of non-witness
bytes. Hunter noted FALCON would need 16x extra to match, "far too much for the
community to accept."

## Objections

Storage and bandwidth growth (Antoine Riard: "it's a bit naive to assume that SSD
technology advances will stay linear"). Hunter himself suggested discount changes be
"considered separately" from activation. Riard floated typed annex fields with
per-scheme discounts.

## Status

Not in current BIP 360 (which excludes post-quantum schemes). Not part of the Dec 2026
design. Uncertain whether anyone is actively pushing it now.
