---
title: 'Urgent minimal fork with P2MR EC leaves (sjors, Dec 12)'
type: proposal
summary: 'Sjors Provoost''s Dec 12 suggestion - drop tripwires, ship a simple urgent soft fork with p2mr() leaves using secp256k1, P-521 or both, and add SHRINCS later.'
status: 'forum suggestion (2026-12-12)'
last_checked: 2026-12-12
confidence: low
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217
related:
  - crypto-upgrade-design-2026-12.md
  - ../questions/does-p521-buy-time.md
---

# Urgent P2MR fork with EC leaves (sjors)

**Who / when:** sjors (Sjors Provoost), [Delving Bitcoin, 2026-12-12](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588), replying to
Ruffing's "move off secp256k1 quickly" thread.

## What it changes

- A simple, urgent soft fork with `p2mr()` leaves that can use secp256k1, P-521, or
  both (hybrid).
- No tripwire: "If Tim's analysis is correct, I think we should forget about
  tripwires." ([post](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/20); [tripwire thread](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5)) Tripwires suit slow migrations and "can't really deal with sudden
  surprises."
- Estimates about 10 lines of wallet code for a Taproot-like wallet; suggests a
  `libsecp521r1` with libsecp256k1's API and a `p2mt({big_pk(B)})` descriptor.
- SHRINCS needs more design work and could follow later.
- Start spec and software now, decide deployment timing separately.

## Caveats

His own condition ([post 217](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217)): a bigger curve is only worth it if it lasts well beyond
about a year. His doom-clock model: a $10B attacker needs 37 bits of security lost
to crack one key within a year ([doom-clock tool](https://git.sprovoost.nl/bitcoin-doom-clock)).

## Objections (from the same thread)

shinobi: an output type without a true post-quantum scheme adds little beyond raising
attack cost; suggests "bunker mode" in existing hashed outputs instead.
