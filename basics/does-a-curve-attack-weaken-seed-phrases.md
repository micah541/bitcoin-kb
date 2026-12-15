---
title: 'Does an elliptic-curve attack weaken my seed phrase? Do 12 words still do for P-521?'
type: basic
asked_as: 'If there is an attack on elliptic curves say that could weaken the security of you say what today is 128 down to 80 something that security this doesn''t mean that the key generation is any weaker ... trying to crack I mean, there''s no way it seems very unlikely any advances in cracking the private key based on some like Math is not going to become stronger if you know that you came from like a 12 word secret phrase versus say a 24 phrase right so one question which is worth considering is whether say a 521 elliptical curve seed phrase does that need to be 24 or can it still be 12 words?'
summary: 'Mostly right. A curve attack goes after the public key directly and gives no shortcut back through the hashing that turns words into keys; one real caveat is that BIP32 makes one cracked child key plus a leaked xpub equal to the whole account. A 12-word phrase is 128 bits of entropy, more than a rumoured ~85-bit secp256k1, so the seed is not the weak link. For P-521 the seed becomes the weakest link at 128 bits, which is still the standard target. Against a quantum computer seed length doesn''t matter for P-521 (Shor reads the key off the public key); for hash-based paths like SHRINCS, naive Grover gives a 12-word seed ~64 bits, but NIST rates 128-bit key search as Category 1, the same level SHRINCS itself targets. 24 words costs nothing and removes the doubt. No standard yet says how to derive P-521 or SHRINCS keys from today''s seed phrases.'
last_checked: 2026-12-13
confidence: medium
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki
  - https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki
  - https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/evaluation-criteria/security-(evaluation-criteria)
  - https://github.com/satoshilabs/slips/blob/master/slip-0010.md
  - https://groups.google.com/g/bitcoindev/c/5tLKm8RsrZ0
  - https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase
  - https://stephanlivera.com/episode/719/
related:
  - can-one-key-sign-every-scheme.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../glossary/p-521.md
  - ../glossary/shrincs.md
  - ../questions/what-was-the-reported-ec-attack.md
  - ../people/matt-corallo.md
---

# Does a curve attack weaken my seed phrase? Do 12 words still do for P-521?

**Short answer: you're right that a curve attack doesn't make the seed easier to
guess; it just goes around it. For P-521, 12 words is fine against classical attacks.
The case for 24 words is a quantum one, and even that is weaker than it first looks.**

## How words become keys

- **BIP39:** 12 words carry 128 bits of entropy plus a 4-bit checksum; 24 words carry
  256 bits plus 8. The words go through PBKDF2 with HMAC-SHA512, 2,048 iterations,
  salted with "mnemonic" plus any passphrase, giving a 512-bit seed
  ([BIP39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki)).
- **BIP32:** the seed goes through HMAC-SHA512 (key "Bitcoin seed") to make the master
  key, and a tree of child keys hangs off it. BIP32 allows 128 to 512-bit seeds and says
  "256 bits is advised"
  ([BIP32](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki)).

## Classical curve attack (the rumoured ~85 bits)

- **No shortcut to the seed.** The attack (if real) solves the discrete log of a
  *public key*. It learns nothing about which seed produced it, because the path from
  seed to key is all hashing. The attacker simply skips the seed and attacks the public
  key, which is cheaper (~85 bits under the rumour, versus 128 bits to guess a 12-word
  seed). Our reasoning; see [the rumoured attack](../questions/what-was-the-reported-ec-attack.md).
- **One real caveat:** BIP32 says "knowledge of a parent extended public key plus any
  non-hardened private key descending from it is equivalent to knowing the parent
  extended private key"
  ([BIP32](https://github.com/bitcoin/bips/blob/master/bip-0032.mediawiki)). So if an
  attacker cracks one address's key *and* holds your account xpub (shared with a
  watch-only app, accountant or server), they get every key in that account. The seed is
  still safe; the account isn't.
- **For P-521:** the curve is ~260 bits today, or ~174 under the rumoured cube-root
  attack ([P-521](../glossary/p-521.md)). Then the 128-bit seed is the weakest link, but
  128 bits is the standard security target, and PBKDF2's 2,048 rounds add roughly 11
  bits of work on top for anyone guessing seeds (our arithmetic: 2^11 = 2,048). So
  classically, **12 words is enough for a P-521 wallet.**

## Quantum attacker

- **P-521 paths:** Shor's algorithm reads the private key straight off the public key,
  whatever the seed length. Seed length doesn't help at all.
- **Hash-based paths (SHRINCS, SLH-DSA):** Shor doesn't apply, so the best generic attack
  is Grover's search over seeds. The naive count is 2^64 steps for 12 words and 2^128 for
  24. Some writers use this to recommend 24 words; Project Eleven's PQ wallet example
  uses 24 words and notes Grover "only halves their effective key length"
  ([Project Eleven, 2025](https://www.projecteleven.com/blog/generating-post-quantum-keypairs-from-a-single-24word-seed-phrase)).
- **Why 2^64 overstates the danger:** NIST's lowest post-quantum level, **Category 1**, is
  defined as "key search on a block cipher with a 128-bit key (e.g. AES128)". NIST argues
  Grover "requires a long-running serial computation, which is difficult to implement in
  practice," and estimates AES-128 key search at 2^170/MAXDEPTH quantum gates
  ([NIST criteria](https://csrc.nist.gov/projects/post-quantum-cryptography/post-quantum-cryptography-standardization/evaluation-criteria/security-(evaluation-criteria))).
  Guessing a 12-word seed is a 128-bit key search, and each guess would have to run
  2,048 PBKDF2 rounds plus key derivation inside the quantum computer.
- **SHRINCS targets the same level:** NIST Category 1 ([our page](../glossary/shrincs.md)).
  So a 12-word seed is no weaker than the signature scheme it would protect, by NIST's
  measure. 24 words gives a margin above it.
- **Our bottom line:** 12 words is not the weak point for P-521, and is at the same NIST
  level as SHRINCS. For a new wallet meant to last decades, 24 words costs nothing and
  ends the argument. This is our reading, not a published recommendation from the
  proposal authors.

## Can today's seed phrases make the new keys?

- **No standard yet.** conduition proposed (Mar 28, 2026) an HD wallet scheme that
  derives a SPHINCS key alongside each secp256k1 key, and said it could be "easily
  integrated with existing seed phrase standards like BIP39, SLIP39, or Aezeed"; how
  exactly is left open ([bitcoin-dev](https://groups.google.com/g/bitcoindev/c/5tLKm8RsrZ0)).
  Project Eleven derives PQ keys from a BIP39 seed through BIP85 branches.
- **P-521 has no HD-wallet standard we found.** BIP32 is defined for secp256k1, and
  SLIP-10 extends it only to secp256k1, NIST P-256, ed25519 and curve25519
  ([SLIP-10](https://github.com/satoshilabs/slips/blob/master/slip-0010.md)). Our notes on
  the [Dec 7 design](../proposals/crypto-upgrade-design-2026-12.md) record nothing on how
  wallets would derive P-521 or SHRINCS keys from a seed.
- **Why existing seeds matter for old coins:** Matt Corallo argues that wallets built from
  a seed phrase can later prove ownership with a hash-based proof even if elliptic-curve
  spending is switched off, so "quantum isn't a risk for any wallet that uses a secret
  phrase" ([SLP719](https://stephanlivera.com/episode/719/);
  [our page](../people/matt-corallo.md)). That idea relies on the seed being strong, so it
  is another place where 12 vs 24 words could matter. No such proof scheme is in any
  current proposal we have read.
