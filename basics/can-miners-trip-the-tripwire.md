---
title: 'Can miners trip the tripwire on purpose? What is the condition?'
type: basic
asked_as: 'So it can be tripped manually by miners? What''s the condition?'
summary: 'Yes, in the proposals, by signalling in block headers the way soft forks are activated. conduition''s draft uses BIP-9 with a 20-year window but leaves the signal bit, start date and threshold unspecified. Wuille''s Miner Lockdown says only "very long or infinite" window. AJ Towns suggested requiring 100% of blocks to signal. Nothing is settled.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki
related:
  - ../proposals/waystone.md
  - would-miners-trip-it-for-fees.md
  - does-the-tripwire-activate-after-20-years.md
  - is-the-tripwire-a-single-transaction.md
  - what-is-the-tripwire.md
  - ../proposals/tripwire-bip.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
  - ../glossary/soft-fork-activation.md
---

# Can miners trip the tripwire on purpose?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Yes, in the proposals.** Miners would vote by setting a bit in the blocks they mine,
the same mechanism used to activate soft forks like SegWit. Once enough blocks signal,
the elliptic-curve paths switch off. This route needs no curve break and no alarm coin.

## What conduition's draft actually says

- Two independent triggers: the alarm-coin spend, or "Tripwire can be activated by miners,
  using BIP-9 with an extended timeout"
  ([draft, 2026-12-05](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).
- Parameters given: name "ECDLP Tripwire", bit **TODO**, start time **TODO**, timeout
  start time **+ 20 years**.
- **Not specified:** the signalling threshold, any minimum activation height, or a delay
  between lock-in and activation. Plain [BIP 9](https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki)
  uses 95% of blocks in a 2,016-block period (1,916 blocks) by default, but the draft
  doesn't commit to that.
- **The 20 years is a voting window, not a countdown:** if the vote never passes, this
  route expires ([details](does-the-tripwire-activate-after-20-years.md)).
- Why 20 years: "to allow Tripwire plenty of time to activate in-advance of a
  cryptanalytic breakthrough," for example if attacks on smaller curves show a break is
  coming.

## What Wuille's Miner Lockdown says

- "Allow a hashrate majority/threshold to trigger the disabling, allowing a faster reaction
  time to urgent CRQC threats," with a "very long or infinite" window
  ([June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
- He gave no numbers ("haven't really thought about what the parameters need to look
  like") and was hesitant because it "may be empowering the (collective of) miners too
  much."

## Safeguards and worries from the same thread

- **AJ Towns:** require **100%** signalling instead of 90-95%, use longer periods such as
  4,032 blocks, and make early signalling invalid before set dates.
- **Sjors Provoost:** leave years between signalling and activation so people who think it
  is premature can move back to ordinary Taproot. He also doubts miners want "such heavy
  burden of responsibility."
- **conduition:** miners might trigger it early to earn more fees, because post-quantum
  signatures are bigger.
- **Boris Nagaev:** a large classical theft could be mistaken for a quantum attack and
  trigger it by accident; he asked for a way to reverse it.
- **Antoine Riard:** miners colluding with an attacker could undo the switch-off with a
  later soft fork.

## Bottom line

Miners tripping it is part of the design, but the threshold, start date and safeguards are
all still open questions. It is as much a political choice as a technical one.

## Want more?

- Would they do it for fees? [would-miners-trip-it-for-fees](would-miners-trip-it-for-fees.md)
- The coin-spend trigger: [is-the-tripwire-a-single-transaction](is-the-tripwire-a-single-transaction.md)
- How soft forks get activated: [soft-fork-activation](../glossary/soft-fork-activation.md)
- Wuille's full proposal and replies: [p2xx-tripwire-miner-lockdown](../proposals/p2xx-tripwire-miner-lockdown.md)
