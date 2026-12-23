---
title: '"Why Bitcoin needs to move off secp256k1 quickly" (Delving, Dec 12, 2026)'
type: source
summary: 'Tim Ruffing''s call to make leaving secp256k1 the top priority, and replies through Dec 15 (SHRINCS-only, P-521+SHRINCS+tripwire, hashcover, sjors''s urgent fork, coercion objections, sipa on structure, timeline and hashing disputes).'
last_checked: 2026-12-23
status: 'active thread; read through post 77 (AdamISZ, Dec 16), plus posts 82, 84, 85 and 86; last checked 2026-12-23'
confidence: high
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588?page=4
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

**Dec 16 (posts 59 to 77):**

- **GLV claim:** cora posted a [preprint](https://github.com/kzoacn/math/tree/main/preprints/Elliptic-Curve-Discrete-Logarithms-in-L-half-Time-December-16-2026)
  on an L-half-time ECDLP algorithm (Zhang's), still "galactic", plus a script arguing
  "secp256k1 is more vulnerable and worse to this class of attack than P-256" because
  GLV cuts the exponent constant from √12 to √6; urges P-521 (61, 64, 66). bruce-104
  asks for a like-for-like, checkable comparison (62) and says "This doesn't show a
  practical break" (70). AdamISZ: the √12 to √6 step "was seen almost immediately" and
  the huge cost looks unavoidable in this approach (77). Specter1 reports Eike Kiltz,
  and independently David Burkett, improved the constant from 3.464 to 2: "nothing to
  worry about yet" (76). [Details](../questions/why-p-1-mod-3-matters.md#attack-side-what-the-structure-gives-an-attacker).
- **moonsettler:** first argues Bitcoin should move off secp256k1 "**only**, without
  fallback" and stay optimistic about ECC (60); after cora's posts, "might be that we
  indeed need to let secp256k1 go" (67), would back a new curve if secp256k1 proves much
  weaker, calls the practical impact "a nothing burger" so far (69), and wants
  incentives to move users to the new output type (65, 72).
- **Specter1:** a standalone secp256k1 path carries over reuse risk, prefers P-521 or
  a P-521 + secp256k1 hybrid (63, 68), and "it's much easier to add secp256k1 later
  than to remove it" (71).
- **Migration speed:** bruce-104 simulated about 91.9 million synthetic inputs and got
  a 65 to 68 day window (73); Specter1 compares Presidio's estimate of about 3.35 days
  for 90% of value using 25% of block space (74); bruce-104 then revised: outputs over
  1 BTC (about 211,500, 95% of value) take about one day of block space, value moved
  and outputs moved must be reported separately, and if big holders aren't ready
  before day 14 only 3.5 to 4.0% of value moves by day 7 (75).
- **Recovery testing:** bruce-104 asks how to test that a wallet restored from backup
  can actually make a SHRINCS fallback spend, not just find its coins (59).

**Dec 17 to 18 (posts 82 and 84; 78 to 81 and 83 not read):** Danblitz backs the
tripwire, calls its critics a loud minority and says standalone-secp256k1 arguments are
unconvincing ([84](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/84)).
Commentary only; the design debate moved to the [Waystone](../proposals/waystone.md) thread.

**Dec 19 (post 85):** sjors finds a bigger curve plausible given the NSA's stance but
doubts the "quickly": "nothing in the public statements I've read so far suggests
that this is the case." sjors reads the NSA advisory as about long-term risks and says
the $100M to $1B cost figure attributed to Anthropic needs independent reproduction
([85](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/85)).
ChiliChilton (86, Dec 22) grants that the cost figure doesn't prove a forgery is near,
but says the case rests on lead time: "If we wait until a reproducible attack is public,
lead time collapses to zero" ([86](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/86)).

Unverified claims in the thread are not repeated here as fact (for example, a claim
that AI has solved major open math problems).
