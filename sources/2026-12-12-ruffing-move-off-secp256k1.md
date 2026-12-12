---
title: 'Delving thread: "Why Bitcoin needs to move off secp256k1 quickly" (Ruffing, Dec 12, 2026)'
type: source
summary: 'Tim Ruffing (real-or-random) argues a very bad attack on secp256k1 is "well within the realm of possibility," so moving off it must be the top priority. 19 replies on the first day. The biggest turn: sjors (post 20) says that if Tim is right "we should forget about tripwires" and proposes a simple p2mr() type with secp256k1, P-521 or both, written now and deployed separately. Specter1 says he could accept an optional tripwire.'
last_checked: 2026-12-12
status: 'active; read through post 20 at about 22:30 UTC'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../questions/tripwire-controversy.md
  - ../basics/is-secp256k1-being-taken-away.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../proposals/crypto-upgrade-design-2026-12.md
---

# "Why Bitcoin needs to move off secp256k1 quickly"

Posted by **real-or-random** (Tim Ruffing) on 2026-12-12 at 12:30
([post 1](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)). He says he is "seriously concerned about the recently discovered attack
on elliptic curves," that "a very bad attack is well within the realm of possibility,"
and that "moving off secp256k1 quickly has to be Bitcoin's top priority."

## Replies (all 2026-12-12, Delving times)

| # | Who | Gist |
|---|---|---|
| [2](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/2) | seed-cat | Will other labs replicate it? "If all public keys become vulnerable then how do we migrate?" |
| [3](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/3) | jamesob | Agrees it's top priority; "proceeding with SHRINCS alone in a maximally flexible way seems appealing." |
| [4](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/4) | Specter1 | Backs P-521 + SHRINCS with a tripwire; with major firms moving, "survival instinct should kick in." |
| [5](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/5) | AdamISZ | Precaution ignores the costs of acting; "we have to accept the discomfort of knowing very little indeed." |
| [6](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/6) | shinobi | Accepts the risk framing; wants to "additively provide maximal optionality, not subtractively remove options." |
| [7](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/7) | Danblitz | Assume the worst case: "we need a soft fork now." |
| [8](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/8) | pinheadmz | Asks about "moving forward quickly with P521 and leaving open a future soft fork for PQ?" |
| [9](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/9) | jla | Only a post-quantum spending path removes the existential risk; favours hashcover. |
| [10](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/10) | pinheadmz | "The only entity that knows precisely how extensive the break is, recommends P521." |
| [11](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/11) | Specter1 | Insurance analogy, "Not knowing for sure doesn't mean ignoring the signs"; wary of a standalone secp256k1 leaf. |
| [12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/12) | sjors | Rough model of an attacker with a $10 billion budget; asks "whether P-521 buys us at least a decade of EC." |
| [13](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/13) | shinobi | A new type without real post-quantum signatures "isn't really adding much beyond an increased attack cost." |
| [14](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/14) | shinobi | The tripwire's binary choice: "That is a choice made under coercion." |
| [15](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/15) | shocknet_justin | Supports a quick fix and points to his draft BIP for a 512-bit curve. |
| [16](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/16) | xstoicunicornx | Small outputs under a tripwire are "effectively unspendable"; calls the tripwire "an entirely different and unprecedented type of spending rule." |
| [17](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/17) | Specter1 | Not coercion: coins stay yours, and "Once ECC is broken, an ECC signature doesn't prove that anymore." |
| [18](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/18) | shinobi | Compares it to a vaccine mandate: "a form of soft coercion." |
| [19](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/19) | Specter1 | "I could be okay with making the tripwire optional," hoping it is on by default. |
| [20](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/20) | sjors | "I think we should forget about tripwires" if Tim's analysis holds; proposes a simple p2mr() type. |

## sjors's proposal (post 20)

- A new **p2mr()** output type whose leaves can use secp256k1, P-521, or both. A wallet
  that only wants secp256k1 uses `p2mr({pk(A)})`; this "adds no security, but is trivial
  to support." P-521 would come from a `libsecp521r1` clone with the same API; he expects
  higher fees but no change to how wallets feel.
- Stateful SHRINCS "fits in this design right away," or can come in a later soft fork.
- Write it now, decide deployment later: "the information so far justifies getting a spec
  and software written as quickly as possible," which he keeps separate from whether to
  activate before more is known.
- **Why drop tripwires:** the threat has moved from a quantum risk a decade or more away to
  a possible classical break within months. Even a paper showing a decade of margin would
  erode trust in secp256k1, so the plan of keeping a Taproot-like experience and firing a
  tripwire a few years before quantum risk no longer fits. He'd revisit only if the paper
  turns out to be a non-event. Without tripwires, wallets choose which schemes to support,
  and users can stay on Taproot, SegWit or legacy outputs.

This is a shift from his earlier defence of the tripwire as an up-front agreement
([tripwire thread, post 5](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5)).
