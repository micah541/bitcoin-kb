---
title: 'How many transactions per block with post-quantum signatures?'
type: question
summary: 'Roughly 6,500 simple Taproot spends fit per block today vs about 3,400 with stateful SHRINCS, 620 with stateless SHRINCS and 470 with SLH-DSA (weight models, not measurements).'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446
  - https://delvingbitcoin.org/t/the-squeezing-effect-of-post-quantum-signatures-on-bitcoin-block-capacity/3574
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
related:
  - ../glossary/witness-discount-and-weight.md
  - witness-expansion-for-sphincs.md
---

# Transactions per block with PQ signatures

1-in-2-out spends at depth 1 in P2MR, current 4x witness discount ([AntPower, Delving,
2026-12-09](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446); SHRINCS rows added by AntPower and mansonz; sizes differ by a few bytes
between them):

| Scheme | Witness bytes | vbytes | Tx per block | Tx/s (our arithmetic, 600 s blocks) |
|---|---|---|---|---|
| Taproot Schnorr, key path (baseline, our arithmetic) | ~66 | ~154 | ~6,500 | ~10.8 |
| SHRINCS stateful (548-byte sig) | 624 | 293 | 3,412 | 5.7 |
| FN-DSA-512 (Falcon) | 1,607 | 539 | 1,855 | 3.1 |
| ML-DSA-44 | 3,776 | 1,081 | 925 | 1.5 |
| SHRINCS stateless (5,777-byte sig) | 5,853 | 1,601 | 624 | 1.0 |
| SLH-DSA-SHA2-128s | 7,932 | 2,120 | 471 | 0.8 |

Other data points: [conduition's](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8) 2-in-2-out example rises from 840 WU to 12,426 WU with
stateless SHRINCS (~14.8x). [Blockstream's May 2026 post](https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/) gives Schnorr 6.5 TPS vs
SLH-DSA 0.36 TPS under its own assumptions. The ["squeezing effect" paper](https://delvingbitcoin.org/t/the-squeezing-effect-of-post-quantum-signatures-on-bitcoin-block-capacity/3574) (ohyijia,
2026-12-12) omitted SHRINCS and drew a sharp reply from gmaxwell.

Real capacity depends on transaction mix, how often wallets hit the stateless path,
and whether verification budgets bind before weight does.
