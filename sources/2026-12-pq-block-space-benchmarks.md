---
title: 'Post-quantum block space benchmarks (Delving, Dec 9-12, 2026)'
type: source
summary: 'Digest of AntPower''s P2MR benchmark thread and ohyijia''s "squeezing effect" paper, with gmaxwell''s rebuttal.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446
  - https://delvingbitcoin.org/t/the-squeezing-effect-of-post-quantum-signatures-on-bitcoin-block-capacity/3574
related:
  - ../questions/pq-transactions-per-block.md
---

# Digest: block space benchmarks

- **AntPower (2026-12-09):** Rust CLI weight model for 1-in-2-out depth-1 P2MR
  spends. Table in [pq-transactions-per-block](../questions/pq-transactions-per-block.md).
  Asks which discount ratios (1/4, 1/8, 1/16) to model. Faycal suggests a
  shared-certificate witness format.
- **ohyijia (2026-12-12):** "squeezing effect" paper (Zenodo DOI
  10.5281/zenodo.25103584). Falcon keeps ~29-34% of current capacity, ML-DSA-44
  ~14-17%, SLH-DSA under 9%; calls the witness discount "a key policy lever."
- **gmaxwell:** called the post "unprofessional, impolite, and harmful to the public
  discourse" for ignoring SHRINCS (548 / 5,777 bytes). ohyijia apologized.
