---
title: 'Stateful vs stateless signatures'
type: glossary
summary: 'A stateful scheme needs the signer to remember which one-time keys it already used; a stateless scheme does not, but is much larger.'
last_checked: 2026-12-15
confidence: high
sources:
  - https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
related:
  - ../sources/2026-12-09-faycal-smaller-stateless-shrincs.md
  - hash-based-signatures.md
  - shrincs.md
  - ../questions/what-does-stateless-mean.md
---

# Stateful vs stateless

**State** is a counter the signer must keep: "I have used one-time keys 0..q−1;
next is q." In a stateful hash-based scheme (XMSS, LMS, SHRINCS's compact path),
reusing a one-time key for two different messages can let anyone forge, so the
counter must never go backwards.

**Stateless** schemes (SPHINCS+/SLH-DSA) choose the one-time key pseudorandomly from
the message, inside a hypertree big enough that accidental reuse is negligible.
Nothing to remember, so restoring from a seed is safe. The price is size:
7,856 bytes for SLH-DSA-SHA2-128s versus a few hundred bytes for a stateful
signature.

**Why state is hard for Bitcoin wallets:** restoring from a seed phrase, cloning a VM,
two devices sharing one seed, a crash between signing and saving the counter, or
a signed transaction that never confirms can all rewind or fork the counter.

**SHRINCS's answer ("semi-stateful"):** one public key, two signing paths. Use the
small stateful path while the state is trustworthy; if in doubt (restore, second
device), fall back to the stateless path, which is always safe but large
(5,777 bytes in the [Aug 2026 draft](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8)). See [SHRINCS](shrincs.md).

**Does stateless mean reusing the same key?** The *public* key, yes: you can sign many
times under one public key (one address) without tracking anything. The *one-time*
keys underneath, no: each signature picks a leaf pseudorandomly from the message and a
secret, in a tree so large that a repeat is negligibly unlikely within the signature
budget (2^40 signatures in the SHRINCS draft). That budget is a hard limit; Faycal shows
the security margin falling once a key signs well beyond it
([Delving 3454](../sources/2026-12-09-faycal-smaller-stateless-shrincs.md)). Stateful
signing reuses the public key too, but walks through the leaves with a counter.

Plain-language version: [what-does-stateless-mean](../questions/what-does-stateless-mean.md).
