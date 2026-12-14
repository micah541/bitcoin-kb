---
title: 'Would any proposal expand witness space enough to make SPHINCS+-size signatures reasonable?'
type: question
summary: 'No current proposal does; the Dec 2026 designs shrink the signature (SHRINCS) instead, and the one real witness-discount proposal (P2QRH "quitness", 2024) is dormant.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://groups.google.com/g/bitcoindev/c/Aee8xKuIC2s
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
  - https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446
  - https://delvingbitcoin.org/t/the-squeezing-effect-of-post-quantum-signatures-on-bitcoin-block-capacity/3574
related:
  - ../glossary/witness-discount-and-weight.md
  - ../glossary/sphincs-plus-slh-dsa.md
  - ../proposals/p2qrh-quitness-discount.md
  - pq-transactions-per-block.md
---

# Witness expansion for SPHINCS+-size signatures?

**Short answer: no, not as of 2026-12-12.** None of the proposals in the December
debate changes the witness discount or adds block space for post-quantum signatures.
The mainstream approach is to make the signature smaller rather than the block
bigger: SHRINCS is 548 bytes when its state is intact and 5,777 bytes stateless,
versus 7,856 for SLH-DSA-SHA2-128s ([SHRINCS draft](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8), [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)).

**What exists:**

- **P2QRH "quitness" (Hunter Beast, 2024):** a separate witness area with an extra 4x
  discount (16x total vs non-witness bytes), only for valid post-quantum signatures.
  Would make an SLH-DSA-128s signature cost about 491 vB instead of 1,964 (our
  arithmetic). Not in current BIP 360, not in the Dec 2026 design; status of any
  revival unknown. [Details](../proposals/p2qrh-quitness-discount.md).
- **Discount ratios as a research knob:** AntPower's benchmark asks which ratios
  (1/4, 1/8, 1/16) to model ([Delving, 2026-12-09](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446)). No proposal attached.
- **Discounting signature fields:** Antoine Riard floated it ([bitcoin-dev, 2026-08-31](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8))
  as a trade-off against DoS surface; conduition replied that cost accounting belongs
  in a separate consensus BIP, not the SHRINCS spec.
- **Shared certificate for many inputs under one key** ([Faycal, Delving 3454, Dec 9](https://delvingbitcoin.org/t/reducing-the-stateless-shrincs-signature-size-constructions-trade-offs-and-open-research/3454);
  [our summary](../sources/2026-12-09-faycal-smaller-stateless-shrincs.md)): saves about 700
  bytes per extra input rather than discounting them. The same thread's "mixed layers"
  cuts a stateless signature from 5,777 to 5,131 bytes.

**What "reasonable" looks like in numbers** (1-in-2-out P2MR spends, today's 4x
discount, [AntPower's weight model](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446)):

| Signature | Witness bytes | Tx per block |
|---|---|---|
| SLH-DSA-SHA2-128s | 7,932 | ~471 |
| SHRINCS stateless | ~5,853 | ~624 |
| SHRINCS stateful | ~624 | ~3,400 |
| Taproot Schnorr (baseline, our arithmetic) | ~66 | ~6,500 |

So an extra 4x discount would bring SLH-DSA to roughly SHRINCS-stateless territory,
not to Schnorr territory. Making SPHINCS+-size signatures the everyday path would need
something like 16x more effective space.

**Why it is not on the table now:** discount changes are politically separate
fights (block size history, storage growth), Hunter himself wanted them "considered
separately", and the current push is for the smallest change that can ship fast.

**Watch for:** any BIP or Delving post proposing a PQ-specific weight budget or
annex-based per-scheme discounts.
