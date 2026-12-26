---
title: 'Waystone (Dec 17, 2026): the revised cryptography upgrade proposal'
type: proposal
summary: 'sipa''s Dec 17, 2026 revision of the Dec 7 design, renamed Waystone. One P2MR leaf type with BIP 342 semantics, where each public key carries a prefix byte choosing P-521 Schnorr, SHRINCS, a P-521+SHRINCS hybrid, or any of these with an added secp256k1 key; no standalone secp256k1, so bc1z means "safe against a weakened secp256k1". The tripwire and the expected disabling of elliptic-curve paths are removed after push-back, and SHRINCS backup branches go from required to recommended. P-521 signatures are Schnorr, not ECDSA.'
status: 'proposal posted 2026-12-17; replies read through post 124, plus 136, 145 to 161, 163, 166, 167, 186 to 237 and 240 to 250; others not read'
last_checked: 2026-12-26
confidence: medium
sources:
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/235
  - https://github.com/bitcoin/bips/pull/2407
  - https://www.anthropic.com/research/ecdsa-curve-origins
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=3
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=4
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=5
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=6
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=8
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=10
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=11
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=12
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=13
related:
  - ../sources/2026-12-bitcoin-dev-stateful-debate.md
  - ../sources/2026-12-23-new-pq-threads.md
  - ../basics/why-is-a-standalone-secp256k1-leaf-controversial.md
  - ../sources/2026-12-22-new-pq-threads.md
  - ../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
  - ../sources/2026-12-20-new-pq-threads.md
  - ../basics/how-do-waystone-key-types-combine.md
  - hashstone.md
  - ../basics/hashcover-vs-waystone.md
  - ../sources/2026-12-18-shrincs-key-review-threads.md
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

## The Dec 18 debate (posts 13 to 80)

The thread grew to 80 posts in a day. Most of it is about one question: should bc1z
allow a standalone secp256k1 leaf, or only hybrids? Posts are read via the thread's
[page 2](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=2), [page 3](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=3) and [page 4](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=4).

- **sipa's stated aim (post 66):** "It is not about any individual user's coins." The
  goal is "preventing an erosion of the confidence in Bitcoin's security as a whole."
  The feared case is many coins moving to the new type but still relying on standalone
  secp256k1 when it breaks: "A migration to a new output type where many keep using
  standalone secp256k1 does not address this."
- **For a standalone secp256k1 leaf:** gmaxwell (post 59) says "Unrevealed scripts
  cannot just be 'guessed'" without private information such as an xpub, so an unspent,
  unrevealed secp256k1 leaf is not an open attack path, and an owner can move coins
  through a safe leaf once worried. gmaxwell (posts 63, 67, 69) also argues it hedges
  against a fork that freezes coins: holders keep a SHRINCS path a freezing fork "wouldn't
  credibly" disable, and secp256k1-only leaves suit fee-sensitive uses like payment
  channels. joostjager (37), AdamISZ (35, 73, 74), Jonny1000 (62, 64), moonsettler (18,
  21, 24: choose the algorithm at spend time) and neha (75, 76: a hybrid gives the same
  security as bare secp256k1 at higher fees) argue the same side. optout (56) argued
  against, then accepted gmaxwell's point (61).
- **Against, or keep it elsewhere:** friendsofbitcoin (14, 20) says bc1z should signal
  protection against a weakened secp256k1; vukolic (15) suggests a separate bc1k type for
  standalone secp256k1; shafemtol (26) and jla (29) back leaving it out; Specter1 (65, 71)
  doesn't want the protocol to offer it to the general public, citing Faycal's key-reuse
  figures; edil.medeiros (77) wants a consensus baseline.
- **A loophole noted:** sorpaas (30) points out that a P-521 key with private key 1 in a
  hybrid makes the hybrid effectively a standalone secp256k1 key.
- **Is P-521 safe?** CatotheElder (50) says the burden of proof is on P-521's backers and
  urges a pause; dplusplus1024 (17) says "30 years of scrutiny have revealed no way to
  'backdoor' a (prime-order) elliptic curve."
- **Measurements:** bruce-104 (44) restored one Waystone output (P-521 leaf plus
  stateless SHRINCS fallback) on regtest with two independent wallets, which produced
  byte-identical transactions without the P-521 key; the node accepted the 1,562-vB
  spend. LearnBitcoin.com (48) re-weighed a one-in-ten sample of 2026 blocks as if every
  input spent from a P2MR leaf. Ordinary payments would use about 50% of the block weight
  limit with P-521, 57% with the P-521+secp256k1 hybrid, 78% with 548-byte stateful
  SHRINCS and 448% with 5,777-byte stateless SHRINCS (38% as they were). Both posts are
  the posters' own results, unchecked here.
- **Other points:** ACken2 (13) regrets losing the mandatory SHRINCS backup and the
  tripwire; show1225 (45) asks to deploy both designs and let users choose; josh (70)
  asks about public-key recovery for P-521 spends, and gmaxwell (72) says recovery-based
  signatures are under a possibly invalid former Certicom patent (130 bytes vs 198);
  oren-z0 (32, 36, 80) asks how many derivation paths a restore must search and proposes
  two compromises with [Hashcover](hashcover.md); shafemtol (33) says unbalanced FXMSS
  trees are the only sensible SHRINCS standard.

## Dec 19 (posts 84 to 115)

Read via [page 5](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=5) and [page 6](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=6); posts 81 to 83 not read.

- **sipa on what Waystone is (post 113):** "Waystone doesn't include a standalone
  secp256k1 option simply because it is a proposal to migrate to secp521r1," and
  "Waystone isn't a PQC migration to begin with." sipa also doesn't expect the
  ecosystem to agree to outlaw sends to old addresses.
- **sipa on privacy (post 115):** Taproot aimed to make spends look alike, but "There is
  literally no way to maintain that goal while moving to new and separate
  cryptosystems," so Waystone gives it up: a spend shows which scheme it used.
- **sipa on sizes (posts 88, 107):** the P-521 key plus (R, s) signature is 197 bytes;
  an (e, s) form would be 164 and public-key recovery 163, but both verify slower and
  can't be batch-verified, for at most about 10% more weight. A P-521+SHRINCS hybrid
  spend comes to "6029 or 6030 WU altogether," most of it the 5,777-byte SHRINCS
  signature. On how P-521's generator was chosen (suhailsaqan, 98): "The choice of the
  generator is not relevant for security."
- **Opt-in tripwire:** ThomasV (104) wants one in this soft fork, as a per-leaf opcode
  such as OP_TRIPWIRE_<curve>.
- **Standalone secp256k1, continued:** sjors (84) says nobody should spend from
  secp256k1-only leaves while the uncertainty lasts; Specter1 (86) asks to leave it out
  for now; gmaxwell (90) says "It shouldn't be the network's business," and
  darioAnongba (91) agrees. mtnk2005 (105, 108, 110) argues standalone secp256k1 would
  make phase A of [BIP 361](bip-361-legacy-sunset.md), which blocks sends to vulnerable
  addresses, unworkable, because a sender can't see what a bc1z address contains;
  moonsettler (106, 109, 111) and conicalflask (112) dispute it. ekzyis (114) wants
  observers unable to tell whether an output is vulnerable.
- **Fees:** oren-z0 (85) says the fee gap pushes wallets toward P-521-only and suggests
  requiring both curves.
- **A related proposal, [Hashstone](hashstone.md) (Dec 19):** the same building blocks
  but with standalone secp256k1 allowed and no hybrid keys.
- **Hardware security modules:** arbedout's survey of 13 HSM vendors
  ([Delving 3833](https://delvingbitcoin.org/t/sok-waystone-hashcover-and-hsm-support/3833))
  finds 2 with native BIP 340 Schnorr, none with P-521 Schnorr, 6 with SLH-DSA and none
  with stateless SHRINCS; the poster's own table, unchecked.

## Dec 20 (posts 116 to 124)

Read via [page 6](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=6).

- **Opt-in key disabling:** ThomasV (119) suggests reserving one bit of the key-type
  prefix byte so a key can opt in to a later disabling (a tripwire), at no extra bytes;
  wallets "should set it only when the tree has a SHRINCS leaf." esneider (120), as a
  wallet provider, backs an opt-in tripwire in this soft fork. sipa (121): "I don't
  think that's realistic," since people could set the bit for other reasons and a later
  disabling would then confiscate; instead "any unknown prefix makes the pubkey
  anyonecanspend," leaving room for later meanings. "My preference would still be a
  separate leaf type instead," so users needn't reveal post-quantum keys early.
- **Why sipa wants secp256k1 visible (123):** "I believe the Bitcoin ecosystem needs to
  move off secp256k1, as a whole, to the extent possible," and options that use plain
  secp256k1 "while hiding that fact have a high probability of not achieving that."
  Watching migration also shows whether a freeze would achieve anything.
- **Against:** ekzyis (122) backs [Hashstone](hashstone.md) and calls using bc1z to mark
  vulnerable coins "antithetical to bitcoin"; conicalflask (124) says spends reveal the
  scheme anyway, as exchange withdrawals already do.
- **Other:** Faycal (116) asks what adoption the exclusion assumes for wallets that
  can't use a standalone secp256k1 leaf; shafemtol (117) points to
  [Stonehedge](../sources/2026-12-20-new-pq-threads.md#stonehedge-delving-3838), standalone secp256k1 with an optional
  tripwire.
- **Post 136 (erickcestari, Dec 21):** answers sipa that an opt-in bit can work if its
  meaning is fixed now and kept narrow: "A future soft fork may only make spends that use
  a key with bit X set invalid," with wallets setting it only where another spend path
  exists ([136](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/136)).

## Dec 21 to 22 (posts 145 to 161)

Read via [page 8](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=8).

- **Who restricts whom:** shinobi (150) calls the proposal "a prescriptive set of
  preferences"; AntoineP (151): "This proposal is for Bitcoin users to impose
  restrictions on themselves." ajtowns (146) says reasonable disagreement should be left
  to users, not consensus; Franky (156): "Forbidding is a choice, not a system
  constraint."
- **Wallet policy profiles (dplusplus1024, 157):** six numbered profiles that wallets
  could advertise, from "any combination" (500) and "no bare secp256k1" (501) to "public
  keys treated as secrets" (502) and "post-quantum only" (504), offered as a compromise;
  the poster still prefers the original Waystone with a leaf-level tripwire.
- **The Anthropic note:** jonasschnelli (158) links Anthropic's design note;
  erickcestari (160) and LearnBitcoin.com (161) point out it reviews the Dec 7 design,
  not Waystone ([our page](../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md)).
- **Other:** moonsettler (148) notes most coins sit with custodians who aren't
  fee-sensitive; mda (154) would keep larger amounts in secp256k1 with a SHRINCS rescue
  leaf and smaller in P-521; Franky (149) doubts urgency.
- **Dec 23 (posts 163, 166, 167):** benthecarman says users can already restrict
  themselves without a consensus change, so the rule "is purely for restricting it on
  other bitcoin users"; conicalflask (166) prefers Hashstone plus non-binding advisory
  BIPs nudging wallets toward Waystone's spend paths; AntoineP (163) replies to ajtowns
  on governance. Posts 162, 164 and 165 not read.

## Dec 24 (posts 186 to 230)

Read via [page 10](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=10), [page 11](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=11) and [page 12](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=12);
posts 168 to 185 not read.

- **Adam Back (adam3us):** deprecating weaker cryptography is "an established principle
  dating back decades," citing NIST SP 800-131A's grades (acceptable, deprecated, legacy,
  disallowed) (186). "Deprecated does not imply disabled, or unavailable"; under that
  standard "the user must accept some security risk," and a tripwire is a separate
  question (204). Since SHRINCS has no public key derivation yet, "most people should be
  using 521r1" (198).
- **gmaxwell (216, 229):** other people's usage is generally not anyone's business;
  compares the push to BIP-110 but prefers Waystone's authors' position to it. Lightning,
  timelocks and hot wallets already trade some security for cost, and education beats new
  consensus rules; gmaxwell would use a secp256k1 leaf for low-value outputs, like
  pocket cash versus a safe.
- **The rest of the debate:** Specter1 (188, 191, 196, 202, 205, 218) argues a break
  would be a systemic confidence risk and doubts wallets can be policed in time;
  shinobi (189, 190, 193, 199) prefers wallet-level handling and says a SHRINCS backup
  removes the need for mass migration; zkchesterton (192, 195) cites a 60 to 120% longer
  migration under Waystone; Danblitz (212, 214, 223, 225) calls the downside
  catastrophic; xstoicunicornx (210, 211, 213, 221, 224, 226) and Franky (220, 227)
  compare Waystone's restriction to BIP-110.

## Dec 25 to 26 (posts 231 to 250)

Read via [page 12](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=12) and [page 13](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789?page=13); posts 238 and 239 not read.

- **harding (244):** compares sipa's case (limit user choice to protect public confidence)
  with gmaxwell's 2017 argument that Confidential Transactions need "unconditional
  soundness where you know for absolute certainty" there is no hidden inflation; both
  trade some user freedom for systemic confidence.
- **gmaxwell's reply (245):** the cases differ because "inflation is a theft from
  everyone," while a theft from a weak key "is theft from the person who got robbed";
  secp256k1 risk already exists for today's coins, and the same logic would restrict
  scripting and Lightning. On non-NIST curves (246): Microsoft's w-521-mers is an option
  but less reviewed, and real benefit would need many curves, which dilutes review and
  privacy; effort is better spent making stateful SHRINCS usable and hybridizing it with
  one large curve.
- **Wallet design:** hugomofn (235, 243, 249) describes Nunchuk's revised mockup with
  "Single, Double, and Triple Protection" tiers and a recommended hybrid, and argues
  defaults drive behavior ("Less than 1% of BTC sits in Taproot today"); Specter1 (240,
  247) objects to a "lower fee" label and wants any secp256k1 branch buried in advanced
  settings; mda (236) suggests blocking payments to standalone secp256k1 but never
  spends from it; Adam Back (232) says wallets can't robustly avoid address reuse in
  general.
- **Other:** Franky (231): "Your transaction fee is a security fee"; hugomofn (237, 248)
  asks about non-NIST curves since attack hardware for a standard curve could be reused.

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
