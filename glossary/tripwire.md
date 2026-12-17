---
title: 'Tripwire'
type: glossary
summary: 'A consensus trigger, usually "someone spent a coin locked to a NUMS point", that marks elliptic-curve spending paths for disabling once EC is shown broken.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
related:
  - ../proposals/waystone.md
  - nums-point.md
  - ../proposals/tripwire-bip.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
  - ../questions/tripwire-controversy.md
---

# Tripwire

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Idea:** put a coin on chain locked to a public key nobody can have a private key
for (a [NUMS point](nums-point.md)). If that coin is ever spent, someone has solved
ECDLP for that curve. Consensus rules can then react automatically.

The word is used for three related things:

1. **The trigger** ([conduition's Tripwire BIP draft, 2026-12-05](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)): defines only the
   activation event, either a spend of the NUMS-locked output or a long BIP-9
   signalling window. It disables nothing itself.
2. **The consequence** ([Wuille's "P2XX-T", June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)): once triggered, EC opcodes
   and EC paths in the new output type are disabled from the next block. Only that
   new output type; old outputs are untouched by the tripwire itself.
3. **The social contract** ([sjors's framing, 2026-12-12](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5)): "by using the new address
   type, I agree to having the spend path removed at some point in the future."
   Using a P2MR output with an EC leaf means you accepted that the EC leaf may go
   away, so a later disabling fork is not confiscation.

In the [Dec 2026 design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) the tripwire uses a **P-521** NUMS point and applies to ECC
leaves; wallets must include a SHRINCS leaf so coins stay spendable. Pieter Wuille:
it "isn't intended as a replacement for the expected future EC-disabling softfork;
instead, it puts an upper bound on that disabling." The design post says it "is not
a security mechanism as it can only be triggered by a benign ECDLP breaker": a
malicious breaker would simply steal quietly.

**Variants floated:** Miner Lockdown (hashrate signalling triggers it), proofs in
OP_RETURN or the coinbase instead of a UTXO spend, a 192-bit "canary" curve (Wuille
opposed), optional or default-on tripwires.

**Objections:** see [tripwire-controversy](../questions/tripwire-controversy.md).
