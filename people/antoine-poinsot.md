---
title: 'Antoine Poinsot (darosior, AntoineP; Chaincode Labs)'
type: person
summary: 'Bitcoin Core developer at Chaincode Labs who blogs at antoinep.com. In June 2026 he argued for a Taproot clone with post-quantum leaves (P2TRv2) and against P2MR and freezing. In December 2026 he co-signed the joint statement making post-quantum signatures a top priority, then posted the Dec 7 design (P2MR, SHRINCS, P-521, tripwire), adding secp256k1 hybrids after pushback.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://antoinep.com/posts/
  - https://antoinep.com/posts/quantum_risk_mitigation/
  - https://antoinep.com/posts/pq_joint_statement/
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/65
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/200
related:
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../proposals/bip-360-p2mr.md
  - ../basics/is-secp256k1-being-taken-away.md
  - neha-narula.md
---

# Antoine Poinsot

Bitcoin Core developer at Chaincode Labs, working mostly on security; handle
**darosior** on GitHub and **AntoineP** on Delving. **Yes, he has a blog:**
[antoinep.com/posts](https://antoinep.com/posts/) (RSS at
[antoinep.com/posts/index.xml](https://antoinep.com/posts/index.xml)).

## Quantum posts on his blog

- **"Quantum threat: let's not turn Bitcoin into an altcoin" (June 5, 2026)**
  ([post](https://antoinep.com/posts/quantum_risk_mitigation/)):
  - Favours **P2TRv2**, "a Taproot clone with a PQ signature scheme available in leaf
    scripts," so wallets move users over by default at no extra cost. EC operations in
    that type would be disabled later by a separate consensus change.
  - Against **P2MR** then: dropping the key path "makes migration more expensive by about
    15%." Against P2QR as the main path, because it leaves the costly choice to each user.
  - Against freezing other people's coins: trust in Bitcoin rests on confiscation being
    impractical.
  - Says "we simply do not have a good replacement for EC-based signatures," and that
    hiding public keys until spend matters little because keys are already widely exposed.
  - Expects migration during uncertainty, with the long tail moving "over the next
    ~decade." No mention of a tripwire or Satoshi's coins.
- **"Joint statement regarding Bitcoin's PQ migration" (Dec 3, 2026)**
  ([post](https://antoinep.com/posts/pq_joint_statement/)): signed with Cory Fields, Greg
  Sanders, Jonas Nick, Matt Corallo, Michael Ford, Murch, Pieter Wuille and Tim Ruffing as
  individuals. "We are making the availability of post-quantum signatures in Bitcoin our
  top priority"; proposals by the end of January 2027, including "at least one new output
  type." They say they are "not aware of any concrete attacks."

## On Delving (as AntoineP)

- **Dec 7, 2026:** posted the cryptography upgrade design for the group
  ([#1](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338);
  [our page](../proposals/crypto-upgrade-design-2026-12.md)). The tripwire is "a
  game-theoretical mechanism to incentivize usage that makes future upgrades easy" and
  "not a security mechanism"; P-521 is "the largest standardized prime-field elliptic
  curve," chosen over P-384 to "err on the side of safety."
- **Dec 9:** called leaving out secp256k1 "an oversight"; a P-521 + secp256k1 hybrid is
  "a far more practical way to continue using secp256k1," and SHRINCS alone is
  "impractical for usage at scale due to size and lack of BIP32 xpubs"
  ([#65](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/65)).
- **Dec 11:** naively swapping P-521 into Tapscript would push worst-case block validation
  from "roughly 3s to roughly 20s"; a signature cache might bring it to about 2s, "Maybe
  not a silver bullet actually"
  ([#200](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/200)).

## Change of view

In June he argued against P2MR; the December design he posted builds on it. We found no
post where he explains the switch.

**Not found:** anything from him on reorg risk around the tripwire, or on making it
optional.
