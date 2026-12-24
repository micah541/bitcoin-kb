---
title: 'Is a standalone secp256k1 leaf only a problem if people use it, it breaks, and their key is exposed?'
type: basic
asked_as: 'having the bear raw dog SECP256K1 option is only bad if one people use it and two – it is compromised and three – they either have used bad public key hygiene and exposed it or have failed to correctly include a PQC option right?'
summary: 'For the user who chose it, yes, roughly. Waystone''s side adds three things: spending from that leaf exposes the key in the mempool however careful the user was; keys leak in normal use (xpubs, co-signers, Lightning peers); and a large theft or a freeze fight hits every holder, while a key type can''t be removed once used. Hashstone''s side answers that no sensible wallet would ship a secp256k1-only P2MR output, that the risk is the user''s to take, and that coins that never move are the old problem, not a new one.'
last_checked: 2026-12-24
confidence: medium
sources:
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/95
  - https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/112
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/123
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/167
related:
  - ../proposals/waystone.md
  - ../proposals/hashstone.md
  - hashcover-vs-waystone.md
  - do-wallets-leak-public-keys-when-checking-balances.md
---

# Is a standalone secp256k1 leaf only a problem if people use it, it breaks, and their key is exposed?

For the person who picks it, those three conditions are about right. The debate is over
what happens beyond that person.

## What Waystone's side adds

- **Spending exposes the key anyway:** a spend from that leaf puts the public key in
  the mempool, so a fast enough attacker could steal the coins before confirmation,
  however careful the owner was until then (our reading).
- **Keys leak in normal use:** xpubs given to watch-only wallets, multisig co-signers and
  Lightning peers all see public keys. Matt Corallo argues the safety of such a leaf
  "*only works*" if those keys stay secret ([Hashstone thread](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835)).
- **The cost spreads:** if many coins sit in secp256k1-only leaves when a break comes, a
  large theft hurts every holder and revives the fight over freezing coins. sipa: "the
  Bitcoin ecosystem needs to move off secp256k1, as a whole," and hidden plain-secp256k1
  use has "a high probability of not achieving that" ([Waystone post 123](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/123)).
  Adding a key type later is easy, removing one once used is "impossible though (without
  confiscation)" ([sipa, Hashstone post 112](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/112)).
- **The cheapest leaf becomes the default:** Specter1 warns that wallets and custodians
  optimize fees and most users never pick a leaf; post 95 notes Taproot holds under 1% of
  BTC ([Hashstone post 95](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835/95)). Custodians hold much of the supply, so their choices
  affect everyone.

## What Hashstone's side answers

- **No rational wallet ships it alone:** a P2MR output with only a secp256k1 leaf gives no
  extra security and costs more than a Taproot output, so its use would be paired with a
  P-521 or SHRINCS fallback, which is Hashstone's suggested setup.
- **A secret attacker reveals themselves:** the first large theft from such leaves is
  public, and everyone else then spends through their fallback leaves.
- **Non-movers are the old problem:** lost and dormant coins won't move whatever the new
  output allows; a secp256k1 leaf doesn't create them, and may get more people to migrate.
- **Restrictions bind others:** benthecarman says users can already restrict themselves
  without a consensus change, so the rule "is purely for restricting it on other bitcoin
  users" ([Waystone post 167](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/167)). gmaxwell: "No amount of risk that a user
  understood and voluntarily chose is a systematic risk."

Whether a consensus-level guarantee is worth the lost flexibility is the open
disagreement.
