---
title: 'Hashstone (Dec 19, 2026): Hashcover plus P-521'
type: proposal
summary: 'jamesob''s Dec 19, 2026 proposal: Hashcover (P2MR plus SHRINCS) with P-521 Schnorr added to CHECKSIG. Unlike Waystone it allows a standalone secp256k1 leaf in P2MR and has no hybrid key types; no tripwire. Matt Corallo calls the reliance on keeping public keys secret "snake oil"; several others give concept ACKs; Specter1 asks to leave standalone secp256k1 out for a year.'
status: 'draft BIPs and code posted 2026-12-22 (post 240), deployment TBD; replies read through post 112 plus posts 240 to 249'
last_checked: 2026-12-25
confidence: medium
sources:
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835
  - https://hashstone.org
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/240
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=3
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=4
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=3
related:
  - ../sources/2026-12-23-new-pq-threads.md
  - ../basics/why-is-a-standalone-secp256k1-leaf-controversial.md
  - ../sources/2026-12-22-new-pq-threads.md
  - ../sources/2026-12-20-new-pq-threads.md
  - hashcover.md
  - waystone.md
  - bip-360-p2mr.md
  - shrincs-bip.md
  - ../basics/hashcover-vs-waystone.md
---

# Hashstone

A third proposal, posted by jamesob on Delving on Dec 19, 2026
([thread](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835); site [hashstone.org](https://hashstone.org)). It sits between
[Hashcover](hashcover.md) and [Waystone](waystone.md).

## What it changes

Three things, and "no other major changes":

1. **P2MR** as in [BIP 360](bip-360-p2mr.md).
2. **SHRINCS** verification, with its own opcode so its large witness items stay in one
   place.
3. **P-521 Schnorr** in segwit v2 scripts (66-byte keys, 131-byte signatures), added to
   CHECKSIG and related opcodes. The post says CHECKSIG is "overloaded" by signature
   size; AdamISZ (post 8) asks whether BIP 342 makes it key size instead.

"Hashstone allows standalone secp256k1 usage in P2MR," so wallets and L2s can keep
libsecp256k1 and pair a secp256k1-only leaf with a P-521 or SHRINCS fallback leaf. No
hybrid key types and no tripwire. BIP drafts are being finalized, with binaries planned
for Bitcoin Core, rbitcoin and libbitcoin.

## How it differs from Waystone

The same three building blocks, but Waystone allows secp256k1 only inside a hybrid key,
so that a bc1z coin is safe if secp256k1 weakens. Hashstone leaves that choice to the
wallet. sipa says Waystone leaves out standalone secp256k1 "simply because it is a
proposal to migrate to secp521r1" ([Waystone post 113](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/113)).

## Replies (posts 2 to 16, Dec 19)

- **Support:** FrancisPouliot (3, "as is"), darioAnongba (4, "Hashstone solves both
  problems in one shot"), conicalflask (9, asks the BIP to require safe wallet defaults),
  AdamISZ (12, "maximum optionality").
- **Specter1 (2):** suggests leaving standalone secp256k1 out of P2MR for a year and
  adding it later by soft fork if no weakness appears, since adding it later is easier
  than removing it.
- **Matt Corallo (5, 7, 10, 13, 15):** objects to the stated goal: "I'm incredibly
  concerned about the apparent willingness to sell snake oil." A secp256k1-only leaf is
  safe only while its public key stays secret, which xpubs, multisig, L2s and address
  reuse undermine; multisig and hardware-wallet security assume an attacker must break
  the threshold or the device, not that keys are secret. Also: "There is no reason to
  think that these breakthroughs apply to 521-bit EC," and the proposal doesn't change
  whether a fork could disable secp256k1 paths.
- **conicalflask (11, 14, 16):** replies that BIP 32 works without exporting an xpub,
  watch-only needs only a list of addresses, and people worried about secp256k1 simply
  shouldn't use it; calls Corallo's framing "absurdly dishonest."

## Replies, posts 17 to 34 (Dec 19 to 20)

- **Floor versus ceiling:** jonasschnelli (17, 28, 34) prefers leaving standalone
  secp256k1 out of bc1z for now, so that bc1z sets "a clear minimum baseline"; AdamISZ
  (18, 29) answers that Hashstone is "a superset of functionality over Waystone," so the
  same strength is available, and that calming markets "can't be the direct goal."
  cykros (20) says adding secp256k1 later by soft fork "is anything but
  straightforward."
- **Public-key secrecy:** Matt Corallo (26, 33) says spend-time "optionality" works
  "*only*" if leaf public keys stay secret, and a hash lock over a revealed key protects
  nothing. moonsettler (23, 30: "Hash locks are quantum hard") and ckuemmerle (31, 32:
  leaves can use hashed keys; call them "verification keys") disagree; ekzyis (24) says
  extended public keys "aren't meant to be public."
- **Other designs:** bkeroack (25) proposes four leaf types (secp256k1, Decaf448, a
  transparently derived 521-bit curve, SHRINCS) with each curve charged its measured
  verification cost; oren-z0 (27) asks for a native P-521+secp256k1 hybrid.
- **Hardware support:** jonasschnelli (34) notes the HSM survey's 11 of 13 vendors
  support P-521 ECDSA, not Schnorr.

## Posts 41 to 112 (Dec 20 to 22, skimmed)

The thread grew to 112 posts, nearly all on one question: should a standalone
secp256k1 leaf be allowed in P2MR? Read by page ([3](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=3), [4](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=4),
[5](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=5), [6](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=6)); individual posts are summarized only where noted.

- **Cheap default worry:** Specter1 (46, 62, 68, 95, 99, 101) argues the cheapest leaf in
  the new type becomes the default for ordinary users, and that individual risk becomes
  systemic at scale; post 95 notes that "Taproot accounts for less than 1% of the BTC
  held in the UTXO set" as an example of slow default change. Matt Corallo (103):
  "lots of irrational actors will use 256k1-only outputs."
- **User choice:** gmaxwell (57, 64, 72, 90): making wallets safe for beginners "is the
  task of wallets for those audiences," and "No amount of risk that a user understood and
  voluntarily chose is a systematic risk"; also tells both camps to stop overselling.
  moonsettler, conicalflask, shinobi, darioAnongba, xstoicunicornx, nick, cmd (who also
  wants opt-in tripwires) and andrewtoth ("maximum optionality") argue the same side;
  benthecarman (47) switched to Hashstone as "objectively better."
- **Against Hashstone:** AlanSchaefer (42, 44, 53) opposes it and says Waystone's
  concessions shouldn't be used as leverage; erickcestari (52) asks for an opt-in
  tripwire in Hashstone.
- **Can it be undone?** shafemtol (111) and sipa (112): adding a key type later is
  "technically trivial" but "needs another consensus change of course," while removing
  one once used is "impossible though (without confiscation)."
- **Data:** CornHarvest (108) posts address-type balance changes from Dec 3 to Dec 22
  showing coins with reused (exposed) keys "are being actively moved"; the poster's
  figures, unchecked.

## Draft BIPs and code (post 240, Dec 22)

jamesob posted draft BIPs and a Core-compatible implementation
([post 240](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/240)); posts 113 to 239 are not yet read.

- **One new leaf version, 0xc2:** "BIP342 tapscript with three changes." CHECKSIG,
  CHECKSIGVERIFY and CHECKSIGADD pick the scheme by public-key length: 32 bytes for
  secp256k1 (BIP 340), 48 for SHRINCS (BIP 363), 66 for P-521 Schnorr. No new opcode,
  so the earlier plan of a dedicated SHRINCS opcode is gone. Leaf version 0xc0 is
  unchanged.
- **Bigger stack items in 0xc2 only:** up to 6,000 bytes, to fit 5,777-byte SHRINCS
  signatures, with DoS benchmarks for repeated hashing of large items.
- **Signature-check budget:** 50 for secp256k1, 201 for P-521, 160 for stateful and 750
  for stateless SHRINCS.
- **Code:** draft BIPs and implementation in the bitcoin-hashstone GitHub organization,
  with sister implementations in rbitcoin (and libbitcoin pending).
- **Deployment:** "TBD"; everything "subject to ongoing review and testing."

**Post 241 (erickcestari, Dec 23):** hybrids built by putting two CHECKSIGs in one script
leave the weaker signature replaceable once that scheme breaks, which changes the wtxid;
"tapscript removed third-party malleability, so it'd be a step back." Proposes a hybrid
key type where the stronger signature also signs a hash of the weaker one
([241](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/241)).

## Posts 242 to 249 (Dec 23 to 24)

Read via [page 13](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835?page=13).

- **Hybrids and malleability:** bruno (243) backs a hybrid key type: script-built
  ECC+SHRINCS hybrids avoid txid malleability but, if the ECC scheme breaks, reopen
  "third-party *witness* malleability." 0300dbdd1b (242) prefers prefixes to
  key-length dispatch but gives the 0xc2 design a concept ACK.
- **Other ideas:** ToddB (244) suggests letting a standalone secp256k1 key spend from
  P2MR only once; paz (245) says moving coins off exposed keys is the bigger win, so
  allow it; zkchesterton (247) calls Waystone contradictory for treating reused P-521
  keys as safe while wanting a SHRINCS branch.
- **Would a published attack change anything?** pinheadmz (246) asks. gmaxwell (249):
  "Asymptotic results are irrelevant except in so far as they suggest something about
  future concrete costs," citing Bernstein and Lange's 2013 nonuniform cube-root attack,
  whose machine "would involve 2^170 operations, an infeasible amount of computation."
  Restricting the cryptosystem in fee-sensitive uses would act like a block size cut:
  "Funds lost to fees are real while funds lost to infeasible attacks are not."
