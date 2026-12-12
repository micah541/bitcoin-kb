---
title: 'If old addresses still work, why do people say secp256k1 is being taken away?'
type: basic
asked_as: 'Yeah, I''m pretty confused because people are very like Brandon black reardon code and James obear keep saying that it''s taking away the options of SEC256K1 but you''re telling me that we can still spin to that'
summary: 'Both are true. You can keep sending to old secp256k1 addresses. What Brandon Black (reardencode) and James O''Beirne (jamesob) object to is secp256k1 inside the new, quantum-ready output type: the first Dec 7 draft left it out entirely, and the tripwire would switch elliptic-curve paths in that type off for everyone, with no per-key opt-out. Their fear is that the only safe place to move coins would make secp256k1 missing or temporary.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/6
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/117
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/37
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/45
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/62
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/105
  - https://cryptobriefing.com/jamesob-warns-bitcoin-output-without-secp256k1/
  - https://groups.google.com/g/bitcoindev/c/jDDOx4V9ABo
related:
  - does-the-tripwire-force-everyone-into-the-new-output.md
  - what-is-the-tripwire.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../questions/tripwire-controversy.md
---

# If old addresses still work, why do people say secp256k1 is being taken away?

**Both statements are true, because they are about different places.** Old secp256k1
addresses keep working and you can keep sending to them. The "taking away" complaint is
about secp256k1 *inside the new output type*, which is the only place a coin gets a
quantum-safe backup.

## The two places

| | Old outputs (today's addresses) | New output type (P2MR + SHRINCS) |
|---|---|---|
| secp256k1 allowed? | Yes, unchanged | Dec 7 draft: no. Since the Dec 8 edit: only as an optional hybrid leaf |
| Quantum-safe backup? | No | Yes (SHRINCS path is required) |
| Can secp256k1 be switched off later? | Not by the tripwire | Yes, the tripwire would turn off elliptic-curve paths for everyone in this type |

So "you can still send to secp256k1" means the left column. "secp256k1 is being taken
away" means the right column: if you want protection, the new type either gave you no
secp256k1 (first draft) or gives you secp256k1 with a built-in kill switch you can't opt
out of (current draft with a mandatory tripwire).

## What James O'Beirne (jamesob) actually said

- Dec 8: "A lack of secp256k1 support in this proposed output type is very surprising."
  His point is that keeping it lets you lock coins under a proven scheme *and* a new one,
  and "If ECC is broken, secp256k1 will become a logical OP_TRUE," so it costs little.
  "I would recommend adding secp256k1 as an option, otherwise I think many will be
  (rightfully) wary of migrating"
  ([Delving #6](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/6)).
- Dec 9: "Tripwires, if implemented in this proposal at all, should be optional"
  ([Delving #117](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/117)).
- Press coverage quotes him calling the omission a "huge mistake" and adds that
  institutional or regulatory pressure could make a design without secp256k1 feel
  less than optional ([Crypto Briefing](https://cryptobriefing.com/jamesob-warns-bitcoin-output-without-secp256k1/)).

## What Brandon Black (reardencode, Rearden Code) actually said

- Dec 8: "Dropping secp256k1 entirely from the new output type is likely to slow migration
  substantially." Any disabling should let people "opt out of that disabling at the key or
  leaf level," and "The Tripwire mechanism is particularly hard for me to swallow"
  ([Delving #37](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/37)).
- Dec 8: there is no single moment when a curve "is broken," so Bitcoin needs "suitable
  primitives for a variety of possible futures," and he asks for "a less controversial
  proposal" ([Delving #45](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/45)).
- Dec 9: he would not migrate if the new type "has mandatory tripwire on plain elliptic
  curve signature script types," and "We want options to secure our coins"
  ([Delving #62](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/62)).
- Dec 9: replying "A thousand times this." to the idea that the first soft fork be
  "P2MR with SHRINCS only," with everything else later
  ([Delving #105](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/105)).
- He would rather have a bigger Koblitz curve (384 or 512 bits) as the elliptic-curve
  option than P-521. A similar "bigger curve" idea is on the mailing list from Laolu
  Osuntokun ([bitcoin-dev](https://groups.google.com/g/bitcoindev/c/jDDOx4V9ABo)); Black
  isn't an author in that thread.

## Where things stand

- The Dec 8 edit added secp256k1 back as an optional hybrid leaf, after jamesob and
  others objected ([our design page](../proposals/crypto-upgrade-design-2026-12.md)).
  That answers the first half of the complaint.
- The second half, a mandatory tripwire with no per-key opt-out, is still the open
  dispute. Both of them say they want it optional.

**Uncertain:** "reardencode" is the Delving handle we take to be Brandon Black of Rearden
Code. We read the posts above through Delving's per-author view on 2026-12-12; we did
not find statements from either of them on X or podcasts.

## Want more?

- The "bundle, not a ban" explanation: [does-the-tripwire-force-everyone-into-the-new-output](does-the-tripwire-force-everyone-into-the-new-output.md)
- Every objection in one place: [tripwire-controversy](../questions/tripwire-controversy.md)
