---
title: 'What does "stateless" mean?'
type: question
summary: 'A stateless signature scheme needs no memory of past signatures, so restoring a wallet from its seed is safe; stateful ones must never reuse a one-time key.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
related:
  - ../glossary/stateful-vs-stateless.md
  - ../glossary/shrincs.md
---

# What does "stateless" mean?

**Stateless:** the signer needs no memory beyond its secret key. Sign the same way
every time, from any copy of the seed, on any device. Schnorr, ECDSA and SLH-DSA are
stateless.

**Stateful:** the secret key is really a big pile of one-time keys, and the signer
must remember which ones it has used (the "state", a counter). Use one twice and an
attacker may be able to forge. XMSS, LMS and the compact path of SHRINCS are stateful.

**Why it matters for Bitcoin:** Bitcoin users restore wallets from seed phrases, run
the same seed on a phone and a hardware wallet, and sign transactions that sometimes
never confirm. Each of those can make a stateful signer reuse a one-time key.

**Why not just go stateless?** Size. Stateless hash-based signatures are several
kilobytes (SLH-DSA-SHA2-128s: 7,856 bytes). Stateful ones can be a few hundred bytes.

**SHRINCS splits the difference:** one public key, two ways to sign. Normally sign
statefully (548 bytes in the [current draft](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8), growing 16 bytes per reuse). After a
restore from seed, or when unsure, sign statelessly (5,777 bytes). A restored wallet
marks its state as LOST ([Blockstream](https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/)) and only uses the stateless path.

One-liner for a model: "stateless = safe to sign from a restored backup without
tracking anything; the cost is a much larger signature."
