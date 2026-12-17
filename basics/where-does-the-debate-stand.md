---
title: 'Where does the cryptography upgrade debate stand? (as of 2026-12-12)'
type: basic
asked_as: 'Is there some kind of summary of the debate as it stands right now around the cryptography upgrade/transition proposed that you could recommend to me? I''m slowly starting to understand what''s going on but don''t yet understand the finer debate that is going on'
summary: 'A one-page map for someone who knows the basics. Why now: AI labs reported a weakness in deployed elliptic-curve crypto (Dec 5), and Tim Ruffing argues Bitcoin must move off secp256k1 fast. The main plan (Dec 7) is a new output type with a mandatory hash-based SHRINCS path, optional P-521 (and since Dec 8 secp256k1) paths, and a tripwire that can later switch the elliptic-curve paths off. The fights: bigger curve now vs post-quantum only; whether the tripwire should be mandatory, optional or dropped; what to do about old coins like Satoshi''s; miner, reorg and 21-second on-spend risks; and how well-reviewed SHRINCS is. Ends with five sources to read first.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://www.anthropic.com/news/joint-statement-cryptography
  - https://hashcover.org
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://bips.dev/360/
  - https://bips.dev/361/
  - https://murmurationstwo.substack.com/p/bitcoins-migration-trilemma
  - https://arxiv.org/abs/2612.13694
  - https://shrincs.review
related:
  - ../proposals/waystone.md
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
  - ../sources/2026-11-30-anthropic-lattice-papers.md
  - ../questions/tripwire-controversy.md
  - ../questions/compare-proposals.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../sources/2026-12-12-ruffing-move-off-secp256k1.md
  - ../sources/2026-12-09-dooms-crypto-primer.md
  - ../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md
---

# Where does the debate stand? (as of 2026-12-12)

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design.

**Short version:** almost everyone now agrees Bitcoin needs a new output type that can be
spent with a hash-based signature (SHRINCS). The fight is over what else goes in it:
whether elliptic curves stay and on what terms, whether they can be switched off later
for everyone (the "tripwire"), and what happens to old coins. This changes daily.

## Why now

- On Dec 5, AI labs including Anthropic and OpenAI said they had found weaknesses in
  widely deployed cryptography, and the NSA advised moving to post-quantum crypto at once
  ([statement](https://www.anthropic.com/news/joint-statement-cryptography);
  [our page](../questions/what-was-the-reported-ec-attack.md)). The method is
  unpublished; the leading rumour is a classical attack that cuts 256-bit curves to about
  85 bits (unconfirmed). Koblitz and Menezes raised the same possibility about the NSA
  in 2015 ([our summary](../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md)).
- On Dec 12, Tim Ruffing wrote that "a very bad attack is well within the realm of
  possibility" and that moving off secp256k1 "has to be Bitcoin's top priority"
  ([Delving 3588](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588);
  [our digest](../sources/2026-12-12-ruffing-move-off-secp256k1.md)).
- Before that, on Nov 30, Anthropic published four lattice papers: a "galactic" quantum
  algorithm against structured lattices (the family of ML-DSA and Falcon) that is not
  practical at real sizes, and three results that strengthen unstructured lattices.
  Neither half touches hash-based SHRINCS
  ([our summary](../sources/2026-11-30-anthropic-lattice-papers.md)).
- Separately, a Dec 8 Google Quantum AI paper estimates a future quantum fleet could
  crack a key in about 21 seconds, inside one block
  ([arXiv 2612.13694](https://arxiv.org/abs/2612.13694);
  [our summary](../sources/2026-12-08-khattar-et-al-on-spend-attacks.md)).

## The main proposals

- **Dec 7 design** (AntoineP and nine others): new output type with a mandatory SHRINCS
  path, optional P-521 paths, and a tripwire that can later disable the elliptic-curve
  paths; a Dec 8 edit added secp256k1 as an optional hybrid with P-521
  ([Delving 3338](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338);
  [our page](../proposals/crypto-upgrade-design-2026-12.md)).
- **hashcover:** the minimal version, P2MR plus SHRINCS only, no P-521 and no tripwire
  ([hashcover.org](https://hashcover.org); [our page](../proposals/hashcover.md)).
- **Tripwire BIP** (conduition): defines only the trigger, which other rules can hook into
  ([bitcoin-dev](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c);
  [our page](../proposals/tripwire-bip.md)).
- **BIP 360 (P2MR):** the script-tree output type everyone builds on; protects keys at
  rest, not keys revealed when spending ([BIP 360](https://bips.dev/360/);
  [our page](../proposals/bip-360-p2mr.md)).
- **BIP 361 and Hourglass:** what to do about old outputs. BIP 361 phases out old-style
  spends, which in practice freezes coins that can't use its rescue path; Hourglass
  rate-limits old pay-to-public-key spends instead
  ([BIP 361](https://bips.dev/361/); [our page](../basics/could-satoshis-coins-be-drained.md)).
- **sjors's p2mr() idea (Dec 12):** "forget about tripwires," ship a simple type with
  secp256k1, P-521 or both now, add SHRINCS separately
  ([post 20](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/20);
  [our page](../proposals/sjors-urgent-p2mr-ec-leaves.md)).

## The live fault lines

1. **Bigger curve now, or post-quantum only?** P-521 would survive the rumoured attack
   with room to spare but is never quantum-safe; sjors says it is only worth it if it
   lasts more than about a year ([post 217](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217);
   [our page](../questions/does-p521-buy-time.md)).
2. **Tripwire: mandatory, optional or dropped?** Critics call a mandatory switch coercive:
   shinobi says the choice "is definitionally coercion" (Delving 3588), Brandon Black wants
   to "opt out of that disabling at the key or leaf level"
   ([#37](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/37)),
   and James O'Beirne says tripwires "should be optional"
   ([#117](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/117)).
   Supporters say users agree up front, so it isn't confiscation. On Dec 12 Specter1 said
   he could accept an optional one and sjors suggested dropping it
   ([our page](../questions/tripwire-controversy.md)).
3. **Old coins and Satoshi's.** No tripwire touches old outputs, so about 1.1 million BTC
   in early pay-to-public-key outputs stay exposed unless a freeze (BIP 361) or rate limit
   (Hourglass) is adopted ([our page](../basics/could-satoshis-coins-be-drained.md)).
   Faycal's Dec 13 survey maps which holders could still prove ownership and finds
   that coins whose only credential is an exposed key remain unsolved
   ([our summary](../sources/2026-12-13-faycal-what-survives-an-ec-break.md)).
   Nic Carter frames this as a trilemma: protect against forgery, keep old rules fixed,
   or require no action from holders, and pick two
   ([Murmurations II](https://murmurationstwo.substack.com/p/bitcoins-migration-trilemma)).
4. **Miners, reorgs and fast attacks.** Could miners trip a signalled tripwire for fees
   ([our page](would-miners-trip-it-for-fees.md))? Could the trigger be reorged out
   ([our page](does-the-tripwire-create-reorg-risk.md))? And with 21-second key
   recovery, spends could be stolen from the mempool, with a bribed reorg as the fallback
   ([our page](could-a-fast-quantum-attacker-bribe-a-reorg.md)).
5. **Is SHRINCS ready?** Parts are claimed proved in Lean, but the full security
   reduction is still open ([our page](../questions/what-needs-proving-for-shrincs.md)),
   and a public review is under way ([shrincs.review](https://shrincs.review);
   [our page](../sources/2026-12-shrincs-review.md)).

## Read these first

1. Tim Ruffing's thread, for why people think this is urgent:
   [Delving 3588](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588).
2. The Dec 7 design and its replies, for the main proposal and the objections:
   [Delving 3338](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338).
3. Nic Carter, "Bitcoin's Migration Trilemma," for the old-coins dilemma:
   [Murmurations II](https://murmurationstwo.substack.com/p/bitcoins-migration-trilemma).
4. hashcover.org, for the minimal alternative: [hashcover.org](https://hashcover.org).
5. Ann Dooms's primer (in Dutch) for the underlying maths, via
   [our English summary](../sources/2026-12-09-dooms-crypto-primer.md).

For more on any point, the [FAQ](../FAQ.md) lists every beginner question by its wording.
