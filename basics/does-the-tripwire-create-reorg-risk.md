---
title: 'Does tripping the tripwire create reorg risk?'
type: basic
asked_as: 'The biggest concern for me is on spend  attacks create massive re org risk'
summary: 'Yes, this is a known worry. Once the alarm coin is spent in block N, blocks after N follow different rules, so anyone who gains from elliptic curves staying valid is paid to orphan block N. Wuille raised it and suggested a delay of days between the trigger and enforcement; Riard argued a miner coalition working with a quantum attacker could keep reorging the trigger out. conduition''s draft says reorgs may need "special handling" but does not say what.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
related:
  - ../proposals/waystone.md
  - could-a-fast-quantum-attacker-bribe-a-reorg.md
  - is-the-tripwire-a-single-transaction.md
  - can-miners-trip-the-tripwire.md
  - would-miners-trip-it-for-fees.md
  - ../proposals/tripwire-bip.md
  - ../proposals/p2xx-tripwire-miner-lockdown.md
---

# Does tripping the tripwire create reorg risk?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Yes, and the people designing it agree this is a real problem.** The fixes proposed so
far only partly solve it.

## Why a reorg becomes tempting

- In conduition's draft, the block that contains the alarm-coin spend (block N) is the
  "Tripwire Activation Block." New rules apply "to all descendent blocks after" it, and
  not to block N itself ([draft, Dec 5, 2026](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).
- So a chain with block N and a chain without it follow different rules from N+1 on.
  Anyone who profits from elliptic-curve spends staying valid has a reason to orphan N:
  a quantum thief, or miners holding a mempool of elliptic-curve transactions.
- Wuille (July 3, 2026): "a juicy mempool full of ECC spends ... may encourage miners to
  not include the trigger, or if one does, for others to reorg it"
  ([thread](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
- Riard (July 5, 2026): "Any 'flag' transaction can be itself re-orged out of the chain
  to purely disable the effects of the EC disabling threshold." He describes "a competing
  race" between users and "a (majority) coalition of miners in coordination with a CRQC
  adversary" (same thread). He puts the stakes at "1.7 M of coins" and "$107 B," against
  the roughly "$20 B yearly" miners earn.

## Why it is not a permanent chain split (our reasoning)

- Every node runs the same rule, so whichever chain has the most work wins and everyone
  follows it. This is a fight over one block, not two coins.
- Orphaning block N only delays the trigger. The signed spend can be broadcast and mined
  again, and any spend of the alarm coin counts. Keeping it out for good means a hashrate
  majority censoring it, which is Riard's scenario.
- The real danger is the window before block N is buried. Elliptic-curve spends made in
  the new type during that window could be reversed, and exchanges can't yet tell which
  rules will win.

## Proposed fixes

- **A delay before enforcement:** Wuille suggested "something in the order of days between
  activation and actual enforcement (for both tripwire and miner lockdown)." He said this
  only partly helps.
- **Make censoring cost money:** conduition (Aug 19, 2026) suggested the proof could ride in
  any transaction's 32-byte OP_RETURN, so leaving it out means giving up that transaction's
  fee.
- **The proof must be on chain:** Wuille argued it "must be part of the chain or it's not
  available to consensus rules," so an off-chain alarm isn't an option.
- **The draft itself:** "Special handling may be needed in implementations to account for
  reorganizations," with no detail given.
- **Not found:** we found no proposal for a fixed confirmation depth (such as 100 blocks)
  before the trigger counts, and no guidance for exchanges during the window.

## The Dec 2026 design is different

In the Dec 7 design, spending the P-521 tripwire point "enshrines" that elliptic-curve
leaves will be disabled *by a later soft fork*
([design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)).
If that is how it ends up, the next block's rules don't change, so there is less to win
by orphaning block N. Censoring the spend, or fighting the later soft fork, would still be
possible. **Uncertain:** that design is high level, and the details aren't written yet.

## Want more?

- Bribed reorgs to steal recent spends: [could-a-fast-quantum-attacker-bribe-a-reorg](could-a-fast-quantum-attacker-bribe-a-reorg.md)
- What the trigger transaction is: [is-the-tripwire-a-single-transaction](is-the-tripwire-a-single-transaction.md)
- Miner incentives: [would-miners-trip-it-for-fees](would-miners-trip-it-for-fees.md)
