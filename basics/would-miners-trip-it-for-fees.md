---
title: 'Could miners trip the tripwire just to earn more fees?'
type: basic
asked_as: 'OK, so if 95% of minors, decide they want more fees they could do that – but only if most users had moved to the new output type.   If people were still using classical output types, and these are not forbidden yet people would use those right'
summary: 'Roughly yes. Under the miner-signalling versions of the tripwire, a fee grab only pays on coins already in the new output type, because classic outputs are untouched and nothing we found stops people moving back to them. conduition raised the fee incentive with no numbers; Sjors and Wuille note users could move back to Taproot. A BIP 361-style ban on sending to classic outputs would remove that escape.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://bips.dev/361/
related:
  - ../proposals/waystone.md
  - does-the-tripwire-create-reorg-risk.md
  - can-miners-trip-the-tripwire.md
  - does-the-tripwire-force-everyone-into-the-new-output.md
  - is-secp256k1-being-taken-away.md
  - ../proposals/bip-361-legacy-sunset.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
---

# Could miners trip the tripwire just to earn more fees?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Roughly yes, and your reasoning is right: the payoff only comes from coins already in
the new output type.** Classic outputs are not touched by the tripwire, so people still
using them pay normal fees either way.

## Which proposals let miners trip it at all

- Miner signalling is in conduition's tripwire draft (BIP-9 style, threshold not yet
  chosen; plain BIP 9's default is 95%) and in Wuille's "Miner Lockdown" idea
  ([draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c);
  [Wuille, June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U);
  [our page](can-miners-trip-the-tripwire.md)).
- The Dec 2026 design's tripwire is different: a P-521 point that only a real curve breaker
  can spend, followed by a later soft fork to disable the elliptic-curve leaves
  ([design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
  So the fee worry applies to the miner-vote versions, not to that one.

## Who has made the fee argument

- conduition (June 26, 2026): "miners may actually be incentivized to trigger this
  activation early if given the chance," because post-quantum spends pay more fees. No
  numbers were given ([thread](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
- Wuille (July 3, 2026) raised the reverse worry: with "a juicy mempool full of ECC
  spends," miners might *delay* including a trigger.
- Antoine Riard gave dollar figures (miners earn about "$20 B yearly"; "1.7 M of coins"
  at stake), but for miners colluding with a quantum attacker, not for fee grabs.
- We found no one who has put numbers on the fee-grab incentive.

## The escape hatch

- Sjors: during a long signalling period, "users who consider it premature can mass
  migrate back to P2TR." Wuille agreed it's possible "to move back to P2TR temporarily,"
  noting this "goes counter to the CRQC-protection goal"
  ([thread](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
- We found nothing in the drafts that blocks sending from the new type to classic outputs
  after a trip. A holder caught by it could pay for one large SHRINCS spend and move to a
  classic output.
- A **BIP 361-style rule** that stops new sends to quantum-vulnerable outputs would close
  that escape, and so would raise the incentive
  ([BIP 361](https://bips.dev/361/); [our page](../proposals/bip-361-legacy-sunset.md)).

## Our own caveats (not from the sources)

- Fees are paid per unit of weight, and signature bytes count at a quarter weight, so a
  signature 4 to 40 times larger does not mean 4 to 40 times the fee.
- Block space is fixed. Bigger signatures mean fewer transactions per block, so whether
  miners' *total* fee income rises depends on how much users want to transact, not just on
  signature size. Nobody has modelled this publicly that we found.

## Want more?

- Reorg risk around the trigger: [does-the-tripwire-create-reorg-risk](does-the-tripwire-create-reorg-risk.md)
- How miners would vote: [can-miners-trip-the-tripwire](can-miners-trip-the-tripwire.md)
- What happens to old coins: [could-satoshis-coins-be-drained](could-satoshis-coins-be-drained.md)
