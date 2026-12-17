---
title: 'What is the tripwire, in plain terms?'
type: basic
asked_as: 'Can you explain to me tripwire'
summary: 'A coin is locked so that no one should ever be able to spend it. If it moves, elliptic-curve keys are proven broken, and Bitcoin automatically switches off the elliptic-curve way of spending coins in the new address type, leaving only the hash-based way.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
related:
  - ../proposals/waystone.md
  - how-does-the-tripwire-relate-to-satoshis-coins.md
  - who-sends-the-tripwire-transaction.md
  - is-the-tripwire-a-single-transaction.md
  - ../glossary/tripwire.md
  - ../glossary/nums-point.md
  - ../questions/tripwire-controversy.md
  - ../proposals/tripwire-bip.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
---

# What is the tripwire, in plain terms?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**One sentence:** it is a burglar alarm for elliptic-curve cryptography, wired so that when
it goes off, Bitcoin stops accepting elliptic-curve signatures on the new kind of address.

## The alarm

- Someone puts a coin on chain locked to a public key that **nobody has the private key
  for**. The key is made by hashing a public string (a
  ["nothing up my sleeve" point](../glossary/nums-point.md)), so everyone can check that no
  one chose it with a key in hand.
- The only way to spend that coin is to solve the discrete log problem for that key, which
  means breaking the curve.
- So if that coin ever moves, everyone sees public proof that elliptic-curve keys can be
  broken ([conduition's draft, 2026-12-05](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).

## What happens when it goes off

- The proposals pair this with new addresses that carry **two ways to spend**: a normal
  elliptic-curve signature (small and cheap) and a hash-based backup like SHRINCS (bigger,
  but quantum-safe).
- Once the alarm fires, from the next block the elliptic-curve way stops working for those
  addresses. Coins are still spendable through the hash-based backup
  ([Wuille, June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U);
  [Dec 2026 design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
- Old addresses are **not** affected by the tripwire itself. Only people who chose the new
  address type agreed to this rule in advance ([sjors](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5):
  "by using the new address type, I agree to having the spend path removed at some point in the future").

## Why bother

- It sets an automatic deadline for elliptic curves without needing a rushed, contested
  soft fork after a break. Pieter Wuille's words: it "puts an upper bound on that disabling."
- Users get cheap elliptic-curve signatures today and a guaranteed safe fallback later.

## The catch everyone agrees on

It only fires if the attacker **chooses** to spend the alarm coin. A thief who can break
keys would more likely steal quietly. The design post itself says the tripwire "is not a
security mechanism as it can only be triggered by a benign ECDLP breaker"
([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).

## Want more?

- Who sends it: [who-sends-the-tripwire-transaction](who-sends-the-tripwire-transaction.md)
- Is it just one transaction? [is-the-tripwire-a-single-transaction](is-the-tripwire-a-single-transaction.md)

- Full definition and variants: [glossary/tripwire](../glossary/tripwire.md)
- Why people fight about it: [tripwire-controversy](../questions/tripwire-controversy.md)
- The trigger-only draft BIP: [tripwire-bip](../proposals/tripwire-bip.md)
