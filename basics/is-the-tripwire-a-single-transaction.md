---
title: 'Is the tripwire a single transaction?'
type: basic
asked_as: 'OK, so this is a transaction a single a single transaction'
summary: 'Yes, in the main drafts: one valid transaction, mined in a block, that spends any coin sent to a fixed alarm address trips it, and the rules change from the next block. The address is fixed in the rule, anyone can send coins to it, and other proposals add a slow miner-signalling trigger or a proof without a coin.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
related:
  - ../proposals/waystone.md
  - does-the-tripwire-create-reorg-risk.md
  - can-miners-trip-the-tripwire.md
  - who-sends-the-tripwire-transaction.md
  - what-is-the-tripwire.md
  - ../proposals/tripwire-bip.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
  - ../questions/tripwire-controversy.md
---

# Is the tripwire a single transaction?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Yes.** In conduition's draft, Bitcoin flips the switch once "any valid transaction spends
an output previously sent to the" fixed tripwire address. The block that includes it is
the activation block, and the new rules apply to every block after it
([draft, 2026-12-05](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)). Wuille's
version says the same: once a valid spend is mined, elliptic-curve paths are disabled "as of
the next block" ([June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).

## Follow-up details

- **It has to be mined.** A transaction just floating around unconfirmed doesn't count;
  it has to be in a block.
- **The address is fixed in the rule.** "The NUMS point in Tripwire is a fixed constant,"
  so every node knows the one alarm address in advance.
- **Any coin at that address works, not one special coin.** Anyone can send coins there.
  The draft doesn't say who funds it or offer a bounty. Our reading: if nobody has funded
  it, someone who can break keys could send a few sats there and then spend them.
- **Reorgs are a weak spot.** If miners rewrite recent blocks to remove the alarm
  transaction, the draft only says implementations "may" need special handling. Antoine
  Riard argued that miners colluding with an attacker could do exactly that
  ([thread](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).

## Other ways it could be triggered

- **A slow vote:** conduition's draft also activates after a BIP-9 miner-signalling period
  with a 20-year window (exact bit and start date still TODO), so it doesn't depend on an
  attacker at all.
- **Miner Lockdown:** Wuille's variant where enough hashrate signalling triggers the same
  switch-off.
- **A proof instead of a coin spend:** floated in the same thread. Examples are a
  signature for the NUMS key placed in an OP_RETURN, in the coinbase, or sent as a P2P
  message (conduition, AJ Towns, Sjors Provoost).

## Want more?

- Reorg risk around the trigger: [does-the-tripwire-create-reorg-risk](does-the-tripwire-create-reorg-risk.md)
- Miners tripping it on purpose: [can-miners-trip-the-tripwire](can-miners-trip-the-tripwire.md)
- Who sends it: [who-sends-the-tripwire-transaction](who-sends-the-tripwire-transaction.md)
- The basic idea: [what-is-the-tripwire](what-is-the-tripwire.md)
- The trigger-only BIP: [tripwire-bip](../proposals/tripwire-bip.md)
- The variants: [p2xx-tripwire-miner-lockdown](../proposals/p2xx-tripwire-miner-lockdown.md)
