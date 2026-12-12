---
title: 'SegWit v3 512-bit curve, "Finney-512" (shocknet_justin)'
type: proposal
summary: 'A draft BIP for a SegWit v3 output using a 512-bit secp512k1-style curve with 64-byte keys and 128-byte Schnorr signatures; the curve itself is unreviewed.'
status: 'draft BIP v0.4.0 on Delving (posted 2026-12-11)'
last_checked: 2026-12-12
confidence: low
sources:
  - https://delvingbitcoin.org/t/draft-bip-segwit-v3-512-bit-curve-upgrade-the-big-beautiful-curve-finney-512/3557
  - https://github.com/Roasbeef/finneycurves
related:
  - ../glossary/p-521.md
  - ../questions/does-p521-buy-time.md
---

# Finney-512 SegWit v3

**Author:** shocknet_justin, [Delving Bitcoin, 2026-12-11](https://delvingbitcoin.org/t/draft-bip-segwit-v3-512-bit-curve-upgrade-the-big-beautiful-curve-finney-512/3557) ("The Big Beautiful Curve").

## What it changes

New SegWit v3 output, single 32-byte script hash (`bc1r...`, leaves v2 for BIP 360).
Reuses BIP 342 Tapscript with 512-bit keys. Curve: Finney-512, a candidate from
Olaoluwa Osuntokun's (roasbeef) finneycurves repo, described as unfinalized with no
outside cryptographic review.

## Sizes

64-byte public keys; 128-byte Schnorr signatures; single-key spend 197 witness
bytes (361 WU). Pure-Go verification ~5.8x libsecp256k1; ~21,050 checks per block.

## Motivation

Rumored N to N/3 bit-security drop; a 512-bit curve would keep ~171 bits under that
model. Not post-quantum.

## Objections

deuteragenie pointed to curve-selection criteria (SafeCurves; cora's list in the
design thread). Unreviewed curve is the obvious risk; P-521 is the standardized
alternative, benthecarman floated a custom secp512k1 too.
