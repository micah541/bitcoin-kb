---
title: 'Stateful vs stateless signatures'
type: glossary
summary: 'A stateful scheme needs the signer to remember which one-time keys it already used; a stateless scheme does not, but is much larger.'
last_checked: 2026-12-15
confidence: high
sources:
  - https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/
  - https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8
  - https://mirror.b10c.me/lists/bitcoindev/ec83d322-c7e7-4d12-a1ac-2768db4515a3@murch.one/
  - https://delvingbitcoin.org/t/p2wots-post-quantum-utxo-winternitz-signatures/2530
related:
  - ../sources/2026-12-bitcoin-dev-stateful-debate.md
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

**Why not make every key one-time and send change to a fresh key?** That is how plain
one-time (Winternitz or Lamport) output proposals work, and it gives the smallest
signatures. The objections on the list are about the times you *can't* control how
often a key signs. Murch, replying in the "One Time Signatures as an Advantage?" thread
([bitcoin-dev, 2026-05-28](https://mirror.b10c.me/lists/bitcoindev/ec83d322-c7e7-4d12-a1ac-2768db4515a3@murch.one/)),
lists three: one-time keys "cannot be used to participate in multi-user transaction (as
another participant could fail the process and force a second signature)"; they "incur
lost funds or lost keys upon address reuse", because "the recipient has no say in their
output script being sent to another time"; and they "are incompatible with transaction
replacement", i.e. you can't re-sign a stuck transaction at a higher fee (RBF). Fresh
change keys fix your own spending, not someone else paying an old address. The
[P2WOTS proposal](https://delvingbitcoin.org/t/p2wots-post-quantum-utxo-winternitz-signatures/2530)
(opus lux, Delving, May 2026) answered with fee bumps by CPFP only and wallet guidance
against RBF, then moved to a small tree of 64 keys per address after Murch's replies.
Our reading, not argued in those threads: presigned transactions (Lightning, vaults) and
an accidental second signature after a wallet restore or crash hit the same limit. That
is the gap SHRINCS fills: a cheap stateful signature while the counter is trustworthy,
with the large stateless path as the fallback when it isn't.

Plain-language version: [what-does-stateless-mean](../questions/what-does-stateless-mean.md).
