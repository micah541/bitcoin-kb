---
title: '"Why Bitcoin needs to move off secp256k1 quickly" (Delving, Dec 12, 2026)'
type: source
summary: 'Tim Ruffing''s call to make leaving secp256k1 the top priority, and replies through Dec 15 (SHRINCS-only, P-521+SHRINCS+tripwire, hashcover, sjors''s urgent fork, coercion objections, sipa on structure, timeline and hashing disputes).'
last_checked: 2026-12-16
status: 'active thread; read through post 58 (veilgets, Dec 15); last checked 2026-12-16'
confidence: high
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../questions/what-was-the-reported-ec-attack.md
  - ../proposals/sjors-urgent-p2mr-ec-leaves.md
  - ../proposals/hashcover.md
---

# Digest: "Why Bitcoin needs to move off secp256k1 quickly"

**Opening post:** real-or-random (Tim Ruffing), 2026-12-12. Argues the reported
classical EC attack's severity is unknown but a bad outcome is plausible and
catastrophic, so "moving off secp256k1 quickly has to be Bitcoin's top priority."
Rebuts five claims: it is NSA FUD; it is about quantum; cost is per key; hashed public
keys protect coins; secp256k1 is unaffected because no advisory names it. Proposes no
specific design. States it was written with Claude Opus 5.5.

**Replies (same day, in order):**

- seed-cat: will others replicate it; how to migrate if keys break before a fork.
- jamesob: SHRINCS alone, maximally flexible.
- Specter1: P-521 + SHRINCS + tripwire; secp256k1 leaf could be added to P2MR later;
  later puts the bad case at "say, a 5% chance"; denies coercion.
- AdamISZ: precaution has costs too; "accept the discomfort of knowing very little."
- shinobi: objects to tripwire and removal; prefers additive options; "soft coercion";
  suggests bunker mode in hashed outputs.
- Danblitz: wants a soft fork soon.
- pinheadmz: asks about P-521 now, PQ later; "The only entity that knows precisely
  how extensive the break is, recommends P521."
- jla: PQ path is the only way out; favors hashcover as smallest P0 change.
- sjors: doom-clock model ($10B attacker, 37 bits lost to crack one key in a year);
  asks if P-521 buys a decade or months; later proposes dropping tripwires for a
  simple urgent P2MR fork with secp256k1/P-521 leaves.
- shocknet_justin: "just add bits", points to Finney-512 draft.
- xstoicunicornx: small outputs effectively unspendable under a tripwire.

**Later replies (posts 21 to 58, Dec 12 to 15), by theme:**

- **What to ship:** Specter1 asks whether to "drop" a plain secp256k1 leaf and make
  P-521 or the hybrid the minimum (22); shinobi sees little value in a hashed output
  type "without also implementing SHRINCS" (23) and wants secp256k1, P-521 and SHRINCS
  all supported (25); shehzanmaredia argues "secp256k1 needs to be one of" the options
  plus opt-in "Curve Break Protection" (26); KaixuanZ: cost-sensitive users can stay on
  existing ECC addresses (32); JackH warns more schemes add attack surface (21).
- **Structure argument:** sipa says beating the generic bound would imply exploitable
  structure, so "it is time to work on moving away from secp256k1", keeping it only as
  an additive hybrid (29), later adding "We don't know what is up, if anything, with
  elliptic curves" (37). AdamISZ: that is "not an unambiguous rule" (34).
- **Timeline:** sjors: "Everything depends on the timeline" (24); the finding doesn't
  say "whether we have two months or two years", and he supports secp256k1 behind a
  hash for some users (47). real-or-random backs a 2029-style PQ timeline and opposes
  making users migrate twice (48); "We don't need to trust them" (49). Specter1 puts a
  migration at six months to a year (52). Danblitz: "we should soft fork in weeks, give
  people time to move coins" (57). panicfarm thinks an attack on pre-P2MR outputs is
  likely within years: "What would our response be? Nothing?" (56).
- **Hashing as protection:** conicalflask says hashing "does, in fact, offer strong
  protection" (33); real-or-random agrees it is useful defense in depth but needs a
  strong first layer (50). Phlebas: "Stop using addresses with exposed public keys now"
  (35).
- **Other signals:** adssx asks why big tech still uses P-256/secp256k1 (39); jla and
  maaku say that is weak evidence (40, 45); AdamISZ notes the NSA wording changed no
  deadlines (41); shinobi stresses coordination and custodian conflicts (30); Jane
  questions the urgency (27) and asks why not lattices (31).
- **Workaround before a fork:** veilgets says PQSB is the only good pre-fork route to
  quantum-safe spends because "it doesn't rely on secp256k1 hardness for anything"
  (58). PQSB is not yet covered in this knowledge base.

Unverified claims in the thread are not repeated here as fact (for example, a claim
that AI has solved major open math problems).
