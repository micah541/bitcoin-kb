---
title: 'Why is the tripwire controversial?'
type: question
summary: 'Supporters see it as a pre-agreed, non-confiscatory way to retire EC paths; critics call it coercive, novel, abusable, and useless against a malicious attacker.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://hashcover.org
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
related:
  - ../proposals/waystone.md
  - ../sources/2026-12-12-ruffing-move-off-secp256k1.md
  - ../basics/does-the-tripwire-force-everyone-into-the-new-output.md
  - ../glossary/tripwire.md
  - ../proposals/tripwire-bip.md
---

# The tripwire controversy

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Latest (2026-12-12):** sjors, an earlier defender, now says that if Tim Ruffing's
analysis holds "we should forget about tripwires," and proposes a plain p2mr() type with
secp256k1, P-521 or both ([post 20](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/20)). Specter1 says he "could be okay with making
the tripwire optional" ([post 19](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588/19)). Full reply list:
[thread digest](../sources/2026-12-12-ruffing-move-off-secp256k1.md).

**For ([Wuille](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U), [Specter1](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588), [design authors](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338)):**

- Users of the new output type know up front that EC leaves can be disabled, so a
  later disabling is not confiscation; it caps how long EC stays enabled.
- Coins stay spendable through the mandatory SHRINCS leaf.
- Specter1: "a tripwire is like any other protocol rule"; a signature proves
  ownership only while EC is secure. Could accept an optional tripwire, on by default.

**Against:**

- **Coercion:** [shinobi](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) calls the binary choice "soft coercion" that "is
  definitionally coercion" and prefers additive options; [calle](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338): planned disabling is
  "too close to confiscation."
- **Novel and abusable:** [hashcover](https://hashcover.org) calls it "a complex, novel design with unclear
  motivations" that "could be abused to disable secp256k1 wholly for P2MR coins."
- **Not a security feature:** only a benign breaker would trip it; a malicious one
  steals quietly (stated by the design itself).
- **Wrong tool for a sudden break:** [sjors (2026-12-12)](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/5): tripwires suit slow
  migrations; "If Tim's analysis is correct, I think we should forget about
  tripwires."
- **Miner games:** [Riard](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U): a flag transaction can be reorged out by miners colluding
  with an attacker.
- **Small outputs:** [xstoicunicornx](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588): small outputs may become effectively unspendable
  under a tripwire (SHRINCS fallback fees exceed their value).
