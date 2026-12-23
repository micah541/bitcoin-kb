---
title: 'SPHINCS+ / SLH-DSA'
type: glossary
summary: 'NIST''s standardized stateless hash-based signature (FIPS 205), the large but conservative post-quantum baseline.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://csrc.nist.gov/pubs/fips/205/final
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446
related:
  - ../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
  - hash-based-signatures.md
  - stateful-vs-stateless.md
  - shrincs.md
  - ../questions/witness-expansion-for-sphincs.md
---

# SPHINCS+ / SLH-DSA

SPHINCS+ was a NIST post-quantum competition winner; NIST standardized it as
**SLH-DSA** in FIPS 205 (Aug 2024). Stateless, hash-based, and considered the most
conservative post-quantum signature, because it assumes only hash security.
("Sphinx" in conversation usually means this.)

**Sizes ([FIPS 205](https://csrc.nist.gov/pubs/fips/205/final), SHA2 variants, public key 32 bytes at level 1):**

| Parameter set | Signature bytes | Notes |
|---|---|---|
| SLH-DSA-SHA2-128s | 7,856 | small, slow signing |
| SLH-DSA-SHA2-128f | 17,088 | fast signing, bigger |
| SLH-DSA-SHA2-192s | 16,224 | |
| SLH-DSA-SHA2-256s | 29,792 | |

([Blockstream's OP_CHECKSHRINCS post](https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/) quotes 7,872 bytes for its SLH-DSA baseline,
likely including encoding overhead.)

**On-chain cost:** a 1-in-2-out P2MR spend with SLH-DSA-SHA2-128s is about 7,932
witness bytes, 2,120 vbytes, about 471 such transactions per block ([AntPower, Delving,
2026-12-09](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446), from a weight model, not measurements).

**In Bitcoin proposals:** used as the comparison point and as the template for
SHRINCS's stateless fallback, which uses Bitcoin-specific parameters (fewer
signatures per key, 2^40 instead of NIST's 2^64) to shrink to 5,777 bytes. SHRINCS
claims signing compatibility with FIPS 205 so post-quantum HSMs can sign.
