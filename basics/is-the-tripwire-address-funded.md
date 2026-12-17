---
title: 'Is there already money at the tripwire address?'
type: basic
asked_as: 'OK, so there''s a known address are there already funds locked at this address?'
summary: 'Yes, a token amount. As of 2026-12-12 21:26 UTC the address in conduition''s draft holds 5 unspent outputs totalling 1,866 sats (dust-sized), funded between Nov 24 and Dec 11, 2026. The tripwire rule is not in force, so a spend today would prove a break but change no rules.'
last_checked: 2026-12-12
status: 'snapshot; check the explorer for the current balance'
confidence: high
sources:
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://mempool.space/address/bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk
  - https://mempool.space/api/address/bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk/txs
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
related:
  - ../proposals/waystone.md
  - who-sends-the-tripwire-transaction.md
  - is-the-tripwire-a-single-transaction.md
  - what-is-the-tripwire.md
  - ../glossary/nums-point.md
---

# Is there already money at the tripwire address?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Yes, but only a token amount.** As of 2026-12-12 21:26 UTC, the address holds 5 small
outputs totalling **1,866 sats** (a few dollars), and none has been spent
([mempool.space](https://mempool.space/address/bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk)).

## The address

`bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk`

- It is the Taproot address whose key is the BIP-341 NUMS point H, so its script is
  `OP_1 <x(H)>` (`0x5120 || x(H)`), as in
  [conduition's draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c). H comes from
  [BIP 341](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki), where it is
  used as a key nobody can sign for.
- We re-derived the address ourselves from H's x-coordinate
  `50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0` and got the same string.

## What's there (from the [mempool.space API](https://mempool.space/api/address/bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk/txs))

| Block | Time (UTC) | Amount |
|---|---|---|
| 977,418 | 2026-11-24 21:34 | 330 sats |
| 977,428 | 2026-11-24 23:06 | 330 sats |
| 977,597 | 2026-11-26 00:09 | 330 sats |
| 979,473 | 2026-12-09 22:08 | 330 sats |
| 979,723 | 2026-12-11 21:34 | 546 sats |

- 330 and 546 sats are the smallest amounts the network relays for these output types,
  so these look like markers or tests, not a prize. That is our reading; the funders are
  unknown.
- The first three predate the draft's Dec 5 posting. That is unsurprising, because the
  BIP-341 NUMS point has been public for years and anyone could compute the address.

## What a spend would mean today

- The tripwire is a proposal, not a rule in force. If someone spent these coins today,
  that would be public proof of a secp256k1 break, but nodes would change nothing
  automatically.
- If a tripwire soft fork activates later, a spend of any coin at this address, including
  these old ones, would trip it ([draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c):
  "any valid transaction spends an output previously sent to" the address).
- The Dec 2026 design uses a P-521 NUMS point instead, which would mean a different
  address. None is published yet, as far as we found.

## Want more?

- Who sends the alarm transaction: [who-sends-the-tripwire-transaction](who-sends-the-tripwire-transaction.md)
- What a NUMS point is: [nums-point](../glossary/nums-point.md)
