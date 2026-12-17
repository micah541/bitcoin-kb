---
title: 'Does the tripwire automatically go into effect after 20 years?'
type: basic
asked_as: 'OK now I''m more confused.  Does it automatically go into effect after 20 years?'
summary: 'No. The 20 years is how long miners have to vote. Under BIP 9, if the vote never reaches the threshold, the miner route simply expires. The draft adds no forced activation. The alarm-coin route has no stated expiry.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki
  - https://github.com/bitcoin/bips/blob/master/bip-0008.mediawiki
related:
  - ../proposals/waystone.md
  - can-miners-trip-the-tripwire.md
  - is-the-tripwire-a-single-transaction.md
  - ../glossary/soft-fork-activation.md
  - ../proposals/tripwire-bip.md
---

# Does the tripwire go into effect after 20 years?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**No.** The 20 years is the voting window, not a countdown.

## The two routes and their clocks

1. **Miners vote (BIP 9).** Votes are counted every 2,016 blocks, about two weeks. If any
   two-week period reaches the threshold, the tripwire locks in and then activates. If
   20 years pass without that happening, this route **expires** and does nothing
   ([BIP 9](https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki): the
   deployment goes to FAILED).
2. **Someone spends the alarm coin.** That activates it at any time. The draft puts no
   deadline on this route
   ([draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).

So after 20 years with no vote and no break, you are left with only the alarm-coin route.

## Why it's easy to misread

- The draft lists only "`timeout` = `starttime` + 20 years" and says the long timeout gives
  "plenty of time to activate in-advance of a cryptanalytic breakthrough." It says nothing
  about what happens at the timeout. We checked for any mention of forced activation,
  BIP 8 or `lockinontimeout`, and found none.
- Forcing activation when the window ends is a different mechanism: BIP 8 with
  `lockinontimeout = true` ([BIP 8](https://github.com/bitcoin/bips/blob/master/bip-0008.mediawiki)).
  The draft doesn't use it.
- In any case, the bit, start date and threshold are still TODO, so the 20 years has not
  started for anything.

## Want more?

- Miners' route in detail: [can-miners-trip-the-tripwire](can-miners-trip-the-tripwire.md)
- Periods vs. window, BIP 9 vs. BIP 8: [soft-fork-activation](../glossary/soft-fork-activation.md)
