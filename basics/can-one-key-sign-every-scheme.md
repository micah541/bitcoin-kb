---
title: 'Can one elliptic-curve private key be used for ECDSA, Schnorr, P-521 and hash-based signatures?'
type: basic
asked_as: 'Very basic question if I have a single private key for an elliptical curve, can I also use that for all these types of signatures, including the hash based and snore'
summary: 'For ECDSA and Schnorr on secp256k1, technically yes: both use the same kind of 32-byte secret number, though BIP 340 advises against reusing one key across schemes and wallets use separate paths. For P-521, no: it is a different curve with a different group, so it needs its own key. For hash-based signatures (SHRINCS, SLH-DSA), no: the secret is a set of random seeds and the public key is the root of a hash tree. All of them can come from one seed phrase along separate paths, but the hash-based secret must not be derivable from an elliptic-curve key, since Shor would expose that key. No standard for doing this exists yet.'
last_checked: 2026-12-15
confidence: medium
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
  - https://github.com/bitcoin/bips/blob/master/bip-0086.mediawiki
  - https://groups.google.com/g/bitcoindev/c/5tLKm8RsrZ0
  - https://github.com/satoshilabs/slips/blob/master/slip-0010.md
  - https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase
related:
  - does-a-curve-attack-weaken-seed-phrases.md
  - ../glossary/secp256k1.md
  - ../glossary/p-521.md
  - ../glossary/hash-based-signatures.md
  - ../glossary/shrincs.md
  - does-a-p521-leaf-lose-ecc-features.md
---

# Can one private key sign with every scheme?

**Short answer:** it works across ECDSA and Schnorr, but not for P-521 or hash-based
signatures. One *seed phrase* can feed all of them, along separate paths.

| Scheme | Same key works? | Why |
|---|---|---|
| ECDSA (secp256k1) | yes | a secret key is a number mod the curve's group order |
| Schnorr / BIP 340 (secp256k1) | yes, technically | same curve, same 32-byte secret format |
| P-521 | no | different curve and group; needs its own key |
| SHRINCS, SLH-DSA (hash-based) | no | the secret is random seed bytes, not a number on a curve |

## ECDSA and Schnorr: the same kind of key, kept apart in practice

- BIP 340 uses the same secret-key format as ECDSA, so keys from existing generators,
  BIP32 included, "can be used as *sk* directly." The public key is the ECDSA compressed
  key with its first (parity) byte dropped
  ([BIP 340](https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki)).
- But BIP 340 also says "It is good cryptographic practice to use a key pair only for a
  single purpose," and gives a concrete failure: mixing deterministic ECDSA nonces
  (RFC 6979) with a careless Schnorr nonce choice can reuse a nonce and leak the key.
  Its advice is "not reusing the same private key across different signing schemes."
- Wallets follow this: single-key Taproot uses its own derivation purpose (86′) and
  tweaks the key before it goes on chain
  ([BIP 86](https://github.com/bitcoin/bips/blob/master/bip-0086.mediawiki)).

## P-521: a different curve, a different key

A secp256k1 secret is a number below secp256k1's group order; P-521's group has a
521-bit order, so the key spaces don't match (our summary). You could feed the same
256-bit number in, but that would throw away P-521's extra size. A wallet needs its own
P-521 key, and there is no HD-wallet standard for P-521 yet: SLIP-10 extends BIP32 only
to secp256k1, NIST P-256, ed25519 and curve25519
([SLIP-10](https://github.com/satoshilabs/slips/blob/master/slip-0010.md);
[our seed page](does-a-curve-attack-weaken-seed-phrases.md)).

## Hash-based: not a curve key at all

A hash-based private key is a pile of random secret values (in practice, a short seed
that expands into them), and the public key is the root of a hash tree built over the
one-time keys ([our page](../glossary/hash-based-signatures.md)). There is no curve
number to share.

## One seed, separate paths, and the one thing not to do

- **Fine:** derive every key from the same BIP39 seed along separate paths. Project
  Eleven's example derives post-quantum keys from one 24-word seed through BIP85
  branches ([Project Eleven](https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase)).
- **Not fine:** derive the hash-based secret from an elliptic-curve private key or
  xpriv alone. Shor's algorithm recovers the curve key from its public key, and the
  "quantum-safe" key would follow. conduition's HD proposal (bitcoin-dev, Mar 28, 2026)
  names exactly this risk for hardware wallets: an attacker could "ask the airgapped
  wallet for its BIP32 master xpub, crack its secp256k1 public key to get the
  corresponding BIP32 master xpriv," and from that the SPHINCS master key, if the
  SPHINCS key were made as an offshoot of the xpriv. conduition calls this "the more
  significant concern"; the alternative in the same post is hashing the seed itself
  ([bitcoin-dev](https://groups.google.com/g/bitcoindev/c/5tLKm8RsrZ0)).
- **No standard yet.** conduition's scheme is a proposal; the Dec 7 design and the
  SHRINCS draft don't say how wallets should derive SHRINCS or P-521 keys from a seed
  (as of our last check).
