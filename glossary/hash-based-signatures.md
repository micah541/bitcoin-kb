---
title: 'Hash-based signatures (WOTS, XMSS, SPHINCS+)'
type: glossary
summary: 'Signature schemes whose security rests only on a hash function; the family SHRINCS and SLH-DSA belong to.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://csrc.nist.gov/pubs/fips/205/final
  - https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/
  - https://eprint.iacr.org/2025/2203
related:
  - ../basics/can-one-key-sign-every-scheme.md
  - ../basics/does-a-p521-leaf-lose-ecc-features.md
  - stateful-vs-stateless.md
  - sphincs-plus-slh-dsa.md
  - shrincs.md
---

# Hash-based signatures

Signatures built from nothing but a hash function (for Bitcoin proposals, SHA-256).
If the hash is preimage and second-preimage resistant, the scheme is secure. No
algebraic structure, so no Shor-style or curve-specific attack applies. The cost is
size.

Building blocks, bottom up:

- **One-time signature (OTS):** Lamport or Winternitz (WOTS, WOTS+, WOTS+C). Sign by
  revealing hash-chain values tied to the message digest. Safe for exactly one
  message: signing two messages with one OTS key leaks enough to forge.
- **Merkle tree of OTS keys (XMSS, LMS):** the public key is the root of a tree whose
  leaves are many OTS public keys. A signature is one OTS plus its authentication
  path. Small, but you must never reuse a leaf, so the signer keeps a counter
  ("state").
- **Few-time signatures (FORS, HORS):** tolerate a few uses per key.
- **Hypertree of these (SPHINCS+ / SLH-DSA, [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)):** pick the leaf pseudorandomly from the
  message, with trees so large that collisions are negligible. No counter needed
  ("stateless"), at the cost of signatures of several kilobytes.

Bitcoin-tuned analysis: [Kudinov and Nick, eprint 2025/2203](https://eprint.iacr.org/2025/2203).
Bitcoin-relevant schemes: [SHRINCS](shrincs.md) (stateful compact path with a
stateless fallback), [SLH-DSA](sphincs-plus-slh-dsa.md) (NIST FIPS 205). See
[stateful-vs-stateless](stateful-vs-stateless.md).

Trade-offs specific to Bitcoin: no key aggregation (MuSig), no BIP32-style public
derivation, no adaptor signatures, big witnesses. Upside: verification is cheap per
byte, and the only new assumption is SHA-256, which Bitcoin already depends on.
