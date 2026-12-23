---
title: 'SHRINCS'
type: glossary
summary: 'A SHA-256-only, "semi-stateful" hash-based signature scheme for Bitcoin, with a small stateful path and a large stateless fallback under one public key.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
  - https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/
  - https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/
  - https://github.com/SHRINCS/shrincs-bip
  - https://cryptobriefing.com/shrincs-sha256-signature-bitcoin-improvement-proposal/
related:
  - ../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
  - ../sources/2026-12-18-shrincs-key-review-threads.md
  - ../proposals/waystone.md
  - ../proposals/shrincs-bip.md
  - stateful-vs-stateless.md
  - sphincs-plus-slh-dsa.md
---

# SHRINCS

A post-quantum signature scheme designed for Bitcoin. One public key commits to two
component keys, pk = H(pk1, pk2):

- **pk1, stateful path:** an unbalanced XMSS-style tree (Blockstream calls the
  draft's variant FXMSS) of WOTS+C one-time keys. The q-th signature sits at depth q,
  so the first few signatures are tiny and each reuse adds 16 bytes of authentication
  path. Reuse of an address literally costs more.
- **pk2, stateless path:** an SLH-DSA-like hypertree with Bitcoin-tuned parameters
  (capacity 2^40 signatures). Always safe, even after restoring from seed.

**Sizes (current numbers, Aug-Dec 2026 draft):**

| Item | Bytes | Source |
|---|---|---|
| Public key | 48 | [conduition, bitcoin-dev, 2026-08-26](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8) |
| Stateful signature, minimum | 548 | same |
| Stateless signature | 5,777 | same |
| Worst-case verify | 2,792 SHA-256 compressions | same |

Earlier numbers you may see: 324 bytes ([Dec 2025 blog](https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/), q = 1 with a 16-byte pk2
appended, different parameters), 580 bytes compact and about 3,896-4,336 bytes
fallback ([May 2026 OP_CHECKSHRINCS post](https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/)). Treat 548 / 5,777 as current.

**Security target:** NIST category 1 (about 128-bit classical, 64-bit quantum
collision-style). Verification claimed 4x-16x faster than BIP-340 Schnorr per byte.

**Known limitations (from the authors):** risk of state reuse; expensive key
generation and signing; no rerandomization, so no BIP32-style public derivation and
no MuSig; no security proof or test vectors yet as of the first draft.

**Status:** [draft BIP PR #2407](https://cryptobriefing.com/shrincs-sha256-signature-bitcoin-improvement-proposal/) opened 2026-12-10 by conduition, Ethan Heilman,
Mikhail Kudinov, Oleksandr Kurbatov, Jonas Nick and remix7531. See
[proposals/shrincs-bip](../proposals/shrincs-bip.md).
