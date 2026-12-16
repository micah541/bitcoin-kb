---
title: 'Why do the proposals use P2MR instead of upgrading Taproot?'
type: question
summary: 'Taproot puts a public key in the output (exposed to an EC break) and SegWit''s 40-byte witness program cap rules out embedding larger keys; P2MR hides everything behind a Merkle root.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://bips.dev/360/
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
related:
  - ../basics/is-every-taproot-output-exposed.md
  - ../basics/taproot-keys-p-P-t-Q.md
  - ../glossary/p2mr.md
  - ../proposals/bip-360-p2mr.md
---

# Why P2MR, not Taproot?

1. **Exposure:** a Taproot output is a tweaked secp256k1 public key. If secp256k1
   falls, every Taproot output can be spent through its key path, no matter what
   scripts sit behind it. P2MR outputs show only a hash.
2. **Size:** SegWit witness programs are at most 40 bytes, so a Taproot-like output
   cannot hold a 48-byte SHRINCS key or a 67-byte P-521 key ([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338); [sjors](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5) notes
   taproot keys "can't be bigger than 40 bytes").
3. **Agility:** each P2MR leaf can use its own scheme and leaf version, so EC leaves
   can be disabled later without touching post-quantum leaves.

**Cost:** you lose the cheap key-path spend. A single-sig P2MR spend is about 103
witness bytes vs 66 for Taproot key path ([BIP 360](https://bips.dev/360/)). The design treats a "key path"
as just one more leaf ([roasbeef](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).

An earlier idea, `tr2(A, {shrinc(B)})` with an implied key-path tripwire, was
dropped in favor of `p2mr({tripwire(pk(A)), shrinc(B)})` ([sjors, 2026-12-12](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5)).
