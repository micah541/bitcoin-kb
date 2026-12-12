---
title: '"Why Bitcoin needs to move off secp256k1 quickly" (Delving, Dec 12, 2026)'
type: source
summary: 'Tim Ruffing''s call to make leaving secp256k1 the top priority, and the first day of replies (SHRINCS-only, P-521+SHRINCS+tripwire, hashcover, sjors''s urgent fork, coercion objections).'
last_checked: 2026-12-12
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

Unverified claims in the thread are not repeated here as fact (for example, a claim
that AI has solved major open math problems).
