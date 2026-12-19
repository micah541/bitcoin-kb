---
title: 'Does putting P-521 inside a P2MR leaf lose what elliptic curves give you (multisig, MuSig, xpubs)?'
type: basic
asked_as: 'there are many reasons to use lots of expressiveness different kind of flexibility that ECDSA provides and switching to a hash based kills that – so including P 512 or 521P 521 in the new proposal does the fact that that''s inside of a root script a script inside of a route a tree that is does that also kill all of the multi Sigue and other things which ECDSA offers'
summary: 'Mostly no, for the P-521 leaf by itself: script multisig works in any leaf, and MuSig2-style key aggregation, threshold signing and BIP32 derivation can in principle be carried over to P-521 if its signatures are Schnorr-style, which the design has not yet decided. Three things are lost or weakened. With no key path, every spend shows a leaf and its Merkle path, so a cooperative spend no longer looks like a plain payment. Tricks that need the output itself to be a curve point (silent payments, pay-to-contract) do not fit a Merkle-root output. And the mandatory SHRINCS leaf has no public derivation, so, as SomberNight argued on Delving, xpub-based watch-only and HD multisig wallets can no longer derive full addresses. All of it lasts only until the tripwire disables ECC leaves.'
last_checked: 2026-12-15
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338?page=5
  - https://bips.dev/360/
related:
  - ../proposals/waystone.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../glossary/p-521.md
  - ../glossary/p2mr.md
  - ../glossary/hash-based-signatures.md
  - ../glossary/shrincs.md
  - ../questions/why-p2mr-not-taproot.md
  - what-is-the-tripwire.md
---

# Does a P-521 leaf lose the flexibility of elliptic curves?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), settles two points below: P-521 signatures are Schnorr (not ECDSA), and SHRINCS backup leaves are recommended rather than required, so the xpub and HD-multisig loss applies only to wallets that add one. It also drops the tripwire and merges the ECC and PQC leaf versions into one leaf type.

**Short answer:** mostly no, as long as the P-521 leaf exists. Being inside a script
tree doesn't stop a curve signature from doing what it does today. What you lose comes
from three other parts of the design: there is no key path, every address must also
contain a SHRINCS leaf, and the tripwire can switch the ECC leaves off.

## What still works inside a leaf

- **Script multisig (k-of-n):** a leaf script can require several signatures, as
  Tapscript does today. That works with any signature type, P-521 or SHRINCS.
- **MuSig2, FROST, adaptor signatures:** these all end in one public key and one
  signature, so they fit in a single leaf. roasbeef (post 7 of the design thread)
  expects "the existing scheme we know and love like BIP-32, Musig2, etc" to carry over
  to P-521, with a larger hash because of the 521-bit group order
  ([Delving 3338](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
- **The catch: Schnorr or ECDSA is still open.** The design post says only that ECC
  leaf signatures "are P-521 or P-521+secp256k1." SomberNight argues for Schnorr only
  ("complete overkill to allow ECDSA in the new output type," post 84), noting that
  "Unlike ECDSA, Schnorr has a security proof assuming the hardness of ECDLP" (post 88)
  ([page 5](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338?page=5)).
  Key aggregation and adaptor signatures are simple with Schnorr and much harder with
  ECDSA (our summary of standard results).
- **BIP32 derivation for the P-521 key:** the design post counts "homomorphic key
  derivation (BIP32 xpubs and related schemes)" among the reasons to keep a curve.

## Which key types allow the more complex operations?

Asked as "Which types allow for more complicated operations". Under
[Waystone](../proposals/waystone.md) (our reading):

- **secp256k1 and P-521 Schnorr:** key aggregation (MuSig), threshold signing (FROST),
  adaptor signatures and xpub-style derivation all work with Schnorr on any curve. For
  P-521 the protocols would still need versions written and reviewed.
- **SHRINCS:** none of these. No key aggregation, no adaptor signatures, no public
  derivation, and in stateful mode the wallet must track what it has signed.
- **All types:** plain script operations still work, such as multisig with
  OP_CHECKSIGADD, timelocks and hashlocks. A 2-of-3 with SHRINCS keys works, with much
  bigger witnesses.

## What is lost because there is no key path

- In Taproot, a cooperative spend (all parties sign) looks like any single-key payment,
  and the scripts stay hidden. In P2MR every spend reveals one leaf plus its Merkle path
  ([BIP 360](https://bips.dev/360/); [why P2MR, not Taproot](../questions/why-p2mr-not-taproot.md)).
  That costs extra bytes and shows that a script tree was used, so, for example, a
  MuSig channel close is no longer indistinguishable from a normal payment (our reading).
- Schemes that need the output itself to be a curve point, such as silent payments and
  pay-to-contract tweaks, don't fit an output that is a hash of scripts (our reading;
  nobody in the thread has discussed silent payments).

## What is lost because SHRINCS is mandatory

- The design says "wallets must provide a SHRINCS spending path," so every address's
  Merkle root includes a SHRINCS public key.
- SHRINCS, like other hash-based schemes, has no public (unhardened) derivation
  ([our page](../glossary/hash-based-signatures.md)). SomberNight (post 81, Dec 9):
  "it is not possible to derive addresses without having all the secret keys," so "HD
  multisig wallets are not possible when using SHRINCS." The scheme ends up "true
  multisig for the ECC part but is actually singlesig for the SHRINCS part."
- Our extension of the same point: a watch-only wallet holding only an xpub can derive
  the P-521 key but not the SHRINCS key, so it can't compute new receive addresses on
  its own. Workarounds would be handing it a batch of pre-generated SHRINCS keys or
  reusing one SHRINCS key across addresses, which links them.
- SomberNight's proposed fix, "k/n ECC + 1/n PQ" (k cosigners sign with the curve, any
  one signs with SHRINCS), needs ECC and post-quantum signatures in the same leaf. The
  current draft keeps them in separate leaf versions, so it doesn't allow this.

## Everything above ends at the tripwire

P-521 falls to Shor's algorithm like secp256k1 ([our page](../glossary/p-521.md)). If
the tripwire fires and a later soft fork disables ECC leaves, only SHRINCS spends remain,
with none of the curve features ([what the tripwire is](what-is-the-tripwire.md);
[the design](../proposals/crypto-upgrade-design-2026-12.md)).
