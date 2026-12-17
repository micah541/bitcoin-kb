---
title: 'Is P2MR a new output type, or still Taproot?'
type: basic
asked_as: 'OK Moore kind of basic question. This new transaction type is not tap. It''s entirely new.'
summary: 'It is a new output type (SegWit version 2, addresses starting bc1z), built mostly from Taproot''s parts. It keeps Taproot''s tree of script leaves, so you can still have as many leaves as you like, and drops the key path. A secp256k1 leaf can sit in the tree, hidden until spent; the Dec 7 design first left it out and then added it back as optional, with a SHRINCS leaf required alongside.'
last_checked: 2026-12-16
confidence: high
sources:
  - https://bips.dev/360/
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
related:
  - ../proposals/waystone.md
  - ../glossary/p2mr.md
  - ../questions/why-p2mr-not-taproot.md
  - how-does-a-script-path-spend-reach-the-root.md
  - taproot-keys-p-P-t-Q.md
  - is-every-taproot-output-exposed.md
  - is-secp256k1-being-taken-away.md
---

# Is P2MR a new output type, or still Taproot?

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design.

**New type, Taproot parts.** Taproot is SegWit version 1 (addresses `bc1p`). P2MR is
SegWit version 2 (addresses `bc1z`), and its output is just `OP_2 <32-byte Merkle root>`
([BIP 360](https://bips.dev/360/)). It reuses Taproot's tree of script leaves, built as
in [BIP 341](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki), and drops
the key path, the part that made a Taproot output an elliptic-curve point. Existing
Taproot coins stay as they are; you opt in by moving coins to a `bc1z` address. Why
the designers didn't just extend Taproot: [Why P2MR, not Taproot?](../questions/why-p2mr-not-taproot.md).

**Can it still have arbitrary leaves?** (asked as "OK, so it can still have arbitrary
mini leaves") Yes. It is the same kind of tree, so you can put in timelocks, hashlocks,
k-of-n and ordinary Tapscript, and only the leaf you spend is revealed. New signature
types (SHRINCS, P-521, hybrids) arrive as new *leaf versions* inside that tree
([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
Two caveats: under the Dec 7 design every tree must include a SHRINCS leaf, and any
leaf that checks a secp256k1 or P-521 signature is only as quantum-safe as that curve.
Whether the new leaf versions lift the 520-byte stack-item limit is covered in
[leaf versions and the 520-byte limit](../glossary/leaf-version-and-520-byte-limit.md).

**Why not just bury a secp256k1 leaf?** (asked as "I'm sort of confused as to the
reasoning why you couldn't bury a [secp256k1] leaf down there somewhere because it's
the whole point of these things I thought was privacy. Nobody even sees that it's
there until you go and spend it right") You can, and the privacy point is right: an
unspent leaf is only a hash in the tree, so nobody can attack a key they've never
seen. The first Dec 7 draft left secp256k1 out, and after pushback it came back as an
optional part of both leaf types
([how that happened](is-secp256k1-being-taken-away.md)). The risks come at spend time:

1. **Spend window:** when you spend, the key shows up in the mempool, and an attacker
   who can break the curve could race you with a forged spend
   ([short vs long exposure](../glossary/exposure-short-vs-long.md)).
2. **Tripwire:** after the tripwire fires, ECC leaves are disabled, so a coin whose
   only leaf is secp256k1 would be stuck. That is why the design requires a SHRINCS
   leaf next to it ([what is the tripwire?](what-is-the-tripwire.md)).
