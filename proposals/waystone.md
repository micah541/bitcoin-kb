---
title: 'Waystone (Dec 17, 2026): the revised cryptography upgrade proposal'
type: proposal
summary: 'sipa''s Dec 17, 2026 revision of the Dec 7 design, renamed Waystone. One P2MR leaf type with BIP 342 semantics, where each public key carries a prefix byte choosing P-521 Schnorr, SHRINCS, a P-521+SHRINCS hybrid, or any of these with an added secp256k1 key; no standalone secp256k1, so bc1z means "safe against a weakened secp256k1". The tripwire and the expected disabling of elliptic-curve paths are removed after push-back, and SHRINCS backup branches go from required to recommended. P-521 signatures are Schnorr, not ECDSA.'
status: 'proposal posted 2026-12-17; replies read through post 12 (Dec 18)'
last_checked: 2026-12-18
confidence: medium
sources:
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/235
  - https://github.com/bitcoin/bips/pull/2407
  - https://www.anthropic.com/research/ecdsa-curve-origins
related:
  - crypto-upgrade-design-2026-12.md
  - bip-360-p2mr.md
  - shrincs-bip.md
  - tripwire-bip.md
  - ../glossary/p2mr.md
  - ../glossary/p-521.md
  - ../glossary/shrincs.md
  - ../glossary/hybrid-signatures.md
  - ../glossary/tripwire.md
  - ../basics/where-does-the-debate-stand.md
---

# Waystone

**Who and when:** posted by sipa (Pieter Wuille) on Delving Bitcoin on 2026-12-17 as a
revision of the [Dec 7 design](crypto-upgrade-design-2026-12.md), written as "we"
with no author list. sipa's note in the old thread says "We've made some significant
changes to the proposal" and moves discussion to the new thread
([3338/235](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/235);
[Waystone post](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
Whether the same ten people sign it is not stated.

## What it proposes

- **Output type:** P2MR ([BIP 360](bip-360-p2mr.md)) with **one** script leaf type,
  with "the exact same opcodes" and semantics as BIP 342 (`OP_CHECKSIG`,
  `OP_CHECKSIGVERIFY`, `OP_CHECKSIGADD`). The Dec 7 design's separate ECC and PQC leaf
  versions are gone.
- **Key types by prefix byte:** each public key starts with a byte that picks the
  scheme, modelled on the CHECKSIGMUX proposal:
  - **P-521 (secp521r1) Schnorr:** 66-byte keys, 131-byte signatures. ECDSA is left
    out because its validation is much slower and key derivation would be custom anyway.
  - **SHRINCS ([BIP 363 draft](https://github.com/bitcoin/bips/pull/2407)):** 48-byte
    keys; stateless signatures 5,777 bytes, stateful 548 to 4,615 bytes.
  - **Hybrid:** concatenated P-521 and SHRINCS keys and signatures; the SHRINCS
    signature also covers the P-521 one, for non-malleability.
  - **Plus secp256k1:** any of the three can add a BIP 340 secp256k1 key and signature,
    as extra (additive) security. There is no standalone secp256k1 key type, so "any
    address starting with 'bc1z' will mean 'safe against a weakened secp256k1'."
- **Stack limits:** changed for bigger SHRINCS signatures, "but only for certain
  opcodes" (which ones is not stated in the post).

## What changed from the Dec 7 design

- **Tripwire removed:** "The most important change is the removal of Tripwire and
  expected disabling." Reason: "We received a lot of push-back on this approach," and
  "a migration like this cannot go anywhere without consensus and adoption." An opt-in
  tripwire could be discussed separately or added later as a new leaf type; Miner
  Lockdown and SCRAM are named as other opt-in ideas.
- **SHRINCS backup now optional:** "backup SHRINCS branches will no longer be required,
  though they will still be recommended."
- **Schnorr chosen for P-521**, settling what the Dec 7 thread left open
  ([our page](../basics/does-a-p521-leaf-lose-ecc-features.md)).
- **No standalone secp256k1 path** (the Dec 8 addition was a secp256k1 option inside
  the new type; now secp256k1 only rides along with P-521 or SHRINCS).

## Stated rationale

- **P-521:** largest standardized prime-field curve, which eases migration; the post
  cites research that its parameters were unlikely to have been chosen with built-in
  weaknesses. Anthropic's Oct 16, 2026 write-up found the NIST seeds came from a
  clock-seeded `lrand48`, which "makes us more confident the curves were chosen without
  any backdoors" ([Anthropic](https://www.anthropic.com/research/ecdsa-curve-origins);
  [our page](../basics/could-the-curves-be-rigged.md)).
- **Not P-384:** a larger margin to avoid another migration soon.
- **Not ML-DSA:** parameters chosen now may not stay secure, and picking one is
  impractical on "a compressed timeline".
- **SHRINCS:** relies only on SHA-256, which Bitcoin already depends on.
- **P2MR, not Taproot:** 40-byte witness programs, and dropping secp256k1 from the
  output makes a Taproot-style key path infeasible without a hard fork or new
  SegWit-like soft fork ([our page](../questions/why-p2mr-not-taproot.md)).
- **Name:** a waystone marks the road and how far you have come; they don't expect
  this to be the last step.

No timeline or activation plan is given in the post.

## First replies (posts 2 to 12, Dec 17 to 18)

Eleven replies in the first two hours, mostly supportive ([thread](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).

- **Dropping the tripwire is welcomed:** benthecarman (post 2), Kev (post 5),
  darioAnongba (post 8). Specter1 (post 3) still prefers a tripwire but accepts dropping
  it, and expects large holders to push big wallets into offering a SHRINCS fallback.
- **No standalone secp256k1 is the main objection:** zkchesterton (post 6, "annoyingly
  close to perfect"), darioAnongba (post 8, "Please stop trying to enforce it at
  consensus") and CatotheElder (post 9, who also doubts P-521 has been cleared).
- **sipa's clarification (post 10):** "Secp256k1 keys can only be used when hybridized
  with one of the other 3 options." A Taproot-style design would have needed a
  standalone secp256k1 key, which sipa says made the earlier wording confusing.
- **Signature size:** moonsettler (post 4) still calls the 5,777-byte stateless
  SHRINCS signature "a questionable design choice".
- **Simpler key types:** reardencode (post 12) asks to drop the hybrids and keep three
  key types, to make wallets easier to reason about.

## What it means for open questions (our reading)

- Most of the [tripwire controversy](../questions/tripwire-controversy.md) is moot for
  this proposal, though an opt-in tripwire may come back.
- With SHRINCS optional, a P-521-only coin in the new type has no quantum backup unless
  its wallet adds one; the post only recommends it.
- SomberNight's objection that a mandatory SHRINCS leaf breaks xpub watch-only and HD
  multisig wallets no longer applies to wallets that skip SHRINCS.
- The argument that everyone migrating into tripwire outputs changes the fight over
  Satoshi's coins ([our page](../basics/how-does-the-tripwire-relate-to-satoshis-coins.md))
  has no tripwire to rest on in this version.
