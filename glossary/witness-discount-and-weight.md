---
title: 'Witness discount and block weight'
type: glossary
summary: 'Since SegWit, witness bytes count 1 weight unit and other bytes 4, inside a 4,000,000 WU block limit; this is what makes big post-quantum signatures cheaper but still costly.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0141.mediawiki
  - https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s
  - https://delvingbitcoin.org/t/the-squeezing-effect-of-post-quantum-signatures-on-bitcoin-block-capacity/3574
related:
  - ../questions/witness-expansion-for-sphincs.md
  - ../questions/pq-transactions-per-block.md
  - ../proposals/p2qrh-quitness-discount.md
---

# Witness discount and weight

BIP 141 (SegWit) defines **weight** = 4 × (non-witness bytes) + 1 × (witness bytes),
with a block limit of 4,000,000 weight units (WU). **vbytes** = weight / 4. Witness
data (signatures, keys, scripts revealed at spend) is effectively discounted 4x.

Consequence for signatures: every post-quantum signature lives in the witness, so it
already gets the discount. A 7,856-byte SLH-DSA signature costs 7,856 WU = 1,964 vB.
If a block held only such signatures, about 509 would fit (our arithmetic).

**"Witness expansion" proposals** mean one of:

- a bigger discount for some witness data (for example [Hunter Beast's 2024
  "quitness"](https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s): an extra 4x discount only for valid post-quantum signatures, see
  [p2qrh-quitness-discount](../proposals/p2qrh-quitness-discount.md));
- a separate weight budget for post-quantum signatures, so they do not crowd out
  ordinary transactions;
- raising the block weight limit (a hard fork if done directly);
- reducing bytes instead: signature aggregation or a shared-certificate format for
  several inputs under one key ([Faycal, Delving 3454, Dec 9](../sources/2026-12-09-faycal-smaller-stateless-shrincs.md); also raised in [3446](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446)).

Status Dec 2026: none of these is part of the main upgrade design. See
[witness-expansion-for-sphincs](../questions/witness-expansion-for-sphincs.md).

Related validation limit: Bitcoin also budgets signature-check cost per block (the
Tapscript sigops budget scales with witness size). Large-but-cheap-to-verify hash
signatures interact with that budget differently than Schnorr.
