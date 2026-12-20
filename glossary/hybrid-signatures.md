---
title: 'Hybrid signatures'
type: glossary
summary: 'Requiring two or more signatures from different schemes on one spend, so the coin stays safe if any one scheme survives.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
related:
  - ../basics/how-do-waystone-key-types-combine.md
  - ../proposals/waystone.md
  - ../questions/which-proposals-keep-secp256k1.md
---

# Hybrid signatures

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design.

A hybrid spend requires valid signatures under several schemes at once, for example
`SHRINCS AND P-521 AND secp256k1`. A forger has to break all of them, so security is
the maximum of the parts. Cost is the sum of their sizes.

Contrast with **alternatives** (an OR, separate leaves): you can spend with any one
of them, so security is the minimum of the parts. [sjors warns](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5) that
`p2mr({pk(A), shrinc(B)})` with an EC leaf as a plain alternative "will get stolen"
once EC breaks, unless a tripwire removes the EC leaf first.

**In the [Dec 2026 design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338):** post-quantum leaves may be SHRINCS, SHRINCS+P-521, or
SHRINCS+P-521+secp256k1; ECC leaves may be P-521 or P-521+secp256k1 (secp256k1
hybrids added in a 2026-12-08 edit). Arguments for: libsecp256k1 is heavily audited,
so hybridizing with it guards against bugs in new code (Specter1, rijndael). Against:
"If ECC is broken, secp256k1 will become a logical OP_TRUE" (jamesob) so it adds
nothing in the bad case, and conduition argues SHRINCS needs no hybridization.
