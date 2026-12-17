---
title: 'Who sends the tripwire transaction, and where does it come from?'
type: basic
asked_as: 'OK, who sends this transaction? Where does it come from?'
summary: 'Two steps. Anyone can put coins at the fixed alarm address (the drafts do not say who or offer a bounty). Only someone who has broken the curve can then spend them, and they would broadcast that spend like any other transaction. Nobody is assigned the job, and only an attacker who wants the break known has a reason to do it.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://mirror.b10c.me/lists/bitcoindev/CALZpt+HRNFdtWUpg4v2aj9CRMamS7eG9Nem3mdxJq4sZEtOL6w@mail.gmail.com/t/
  - https://gnusha.org/pi/bitcoindev/20130913060758.GC4242@savin/T
related:
  - ../proposals/waystone.md
  - is-the-tripwire-address-funded.md
  - what-is-the-tripwire.md
  - is-the-tripwire-a-single-transaction.md
  - ../proposals/tripwire-bip.md
  - ../questions/tripwire-controversy.md
---

# Who sends the tripwire transaction?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Short answer:** nobody is assigned to. It comes from whoever breaks the curve, if they
choose to announce it.

## Step 1: putting a coin at the alarm address

- The address is fixed in the rule, and anyone can send coins to it, the same way you'd pay
  any address ([conduition's draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).
- The drafts don't say who should fund it and offer no bounty. Coins sent there act like
  a public prize for anyone who can break the key (our reading).
- If nobody has funded it, the breaker can send a few sats there first and then spend
  them (our reading of the draft's "any output previously sent to" the address).
- A precedent for public prizes like this: in 2013 Peter Todd set up Bitcoin addresses that
  pay out to anyone who finds a collision in SHA1, SHA256 or RIPEMD160, and others added
  funds ([bitcoin-dev, 2013-09-13](https://gnusha.org/pi/bitcoindev/20130913060758.GC4242@savin/T)).

## Step 2: spending it (this is the trip)

- Spending the coin needs a valid signature for a key whose private key nobody knows. Only
  someone who can solve the discrete log problem on that curve can make one.
- They broadcast that transaction to the network like any other. Any miner who includes it
  in a block trips the switch for everyone from the next block on.

## Why would anyone do it?

- Only a breaker who **wants** the world to know has a reason: a researcher, a government
  giving fair warning, or an attacker who has finished stealing. The design post says this
  outright: it "can only be triggered by a benign ECDLP breaker"
  ([Dec 2026 design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
- A thief keeping the break secret would leave the alarm alone and quietly steal from
  ordinary addresses instead.
- Miners could try to ignore or reorg out the alarm transaction. In August 2026 Antoine
  Riard proposed giving the chain that includes it extra chain-work weight, and conduition
  worked out that censoring miners would then need about twice the honest hashrate, but
  called that a hard fork
  ([thread](https://mirror.b10c.me/lists/bitcoindev/CALZpt+HRNFdtWUpg4v2aj9CRMamS7eG9Nem3mdxJq4sZEtOL6w@mail.gmail.com/t/)).

## Want more?

- Is the address funded now? [is-the-tripwire-address-funded](is-the-tripwire-address-funded.md)
- What the tripwire is: [what-is-the-tripwire](what-is-the-tripwire.md)
- One transaction or more: [is-the-tripwire-a-single-transaction](is-the-tripwire-a-single-transaction.md)
- Why people object: [tripwire-controversy](../questions/tripwire-controversy.md)
