---
title: '"SHRINCS: an efficient hash-based signature scheme for Bitcoin (first draft)" (bitcoin-dev, Aug-Sep 2026)'
type: source
summary: 'Digest of conduition''s first SHRINCS draft announcement and the replies on cost accounting and BIP process.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
related:
  - ../proposals/shrincs-bip.md
  - ../glossary/shrincs.md
---

# Digest: SHRINCS first draft thread

- **2026-08-26, conduition:** first draft BIP. 48-byte key, 548-byte minimum stateful
  signature, 5,777-byte stateless, worst case 2,792 SHA-256 compressions, NIST-I.
  Not production-ready: no test vectors, proofs or optimized code.
- **08-31, Antoine Riard:** no cost accounting; off-chain protocols would pay ~90x
  in signature bytes; suggests Falcon or discounting signature fields.
- **09-04, conduition:** cost accounting belongs in a consensus BIP; 2-in-2-out goes
  840 WU to 12,426 WU (~14.8x).
- **Sep, Murch / conduition:** formatting and BIP-process notes only.
