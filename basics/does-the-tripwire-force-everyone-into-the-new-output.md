---
title: 'Does the tripwire force everyone into one kind of output?'
type: basic
asked_as: 'OK, so the trip wire only affects future outputs.  The biggest thing I''ve heard about tripwire is it forces everybody into a certain type of output now can you explain the discrepancy of the two things I''m here here. Does every future effort have to be a triple type output, not effort.'
summary: 'No rule in the tripwire proposals forces anyone to use the new output type; old addresses keep working. The "forced" complaint is about a bundle: the new, quantum-ready output type comes with the tripwire attached, so anyone who wants protection has to accept it. Rules that actually stop people sending to old outputs come from separate proposals such as BIP 361.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://bips.dev/361/
related:
  - ../proposals/waystone.md
  - is-secp256k1-being-taken-away.md
  - what-is-the-tripwire.md
  - could-satoshis-coins-be-drained.md
  - ../questions/tripwire-controversy.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../proposals/bip-361-legacy-sunset.md
---

# Does the tripwire force everyone into one kind of output?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**No rule forces you, but the choice is bundled, and that bundle is what people call
coercive.** Three things get mixed together:

## 1. What the tripwire rule itself does

- It applies only to the new output type (P2MR-style). Old addresses keep working exactly
  as they do today, and you can keep sending to them
  ([Wuille, June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
  A supporter puts it this way: "Current addresses stay as they are, and P2MR is opt-in,"
  and "Current secp256k1 addresses never go away"
  (Specter1, [Delving](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)).
- We found no tripwire draft or discussion post that bans creating old-type outputs.

## 2. The "forced" complaint: a bundle, not a ban

- The new output type is the only one with a quantum-safe backup. In the
  [Dec 2026 design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)
  its elliptic-curve paths come with the tripwire attached, and wallets must include a
  SHRINCS path.
- So if you want protection, you have to accept that your elliptic-curve path can be
  switched off later. If you refuse, you stay in old outputs with no protection at all.
- shinobi's objection: "You can do that, but only if you also do this other thing," a
  "binary zero-sum choice" that is "definitionally coercion." shinobi wants options added, not
  taken away ([Delving](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)).
- Supporters reply that this advance agreement is the whole point: "by using the new
  address type, I agree to having the spend path removed at some point in the future"
  ([sjors](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5)). Specter1 has
  offered to make the tripwire optional, "on by default."

## 3. Rules that really would push everyone (separate proposals)

- **BIP 361** (Lopp et al.): Phase A stops new sends to quantum-vulnerable output types
  (about 3 years after activation). Phase B, about 5 years in, requires old-style
  elliptic-curve spends to pass a quantum-safe rescue protocol
  ([BIP 361](https://bips.dev/361/); [our page](../proposals/bip-361-legacy-sunset.md)).
  This is the proposal that would make the new type mandatory, and it has nothing to do with
  the tripwire.

## So, to your question

No. Under the tripwire proposals, future outputs can still be old types. The new type is
just the only one that stays safe after a break, and it comes with the tripwire. People
often mix up the tripwire with BIP 361-style sunsets, which is probably the source of
the "forces everybody" line you heard.

## Want more?

- Why Brandon Black and James O'Beirne say secp256k1 is being taken away: [is-secp256k1-being-taken-away](is-secp256k1-being-taken-away.md)
- Full list of objections: [tripwire-controversy](../questions/tripwire-controversy.md)
- What happens to old coins: [could-satoshis-coins-be-drained](could-satoshis-coins-be-drained.md)
