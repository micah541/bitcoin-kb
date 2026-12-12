---
title: '"Design for a Bitcoin cryptography upgrade" (Delving, Dec 7, 2026)'
type: source
summary: 'Digest of the ten-developer design thread - P2MR, SHRINCS, P-521, tripwire - and its main debates through post 217.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217
related:
  - ../proposals/crypto-upgrade-design-2026-12.md
---

# Digest: the design thread

- **2026-12-07:** AntoineP posts the design for a group (Andrew, Cory, Greg, Jonas,
  Matt, Michael, Murch, Pieter, Tim). See the
  [proposal page](../proposals/crypto-upgrade-design-2026-12.md).
- **2026-12-08:** edit adds optional secp256k1 hybrids to both leaf types.
- **Early debates:** tripwire curve (sipa: P-521; "not intended as a security
  feature"); including secp256k1 (jamesob, Specter1, rijndael for; calle against
  disabling); P-521 pitfalls (roasbeef) vs secp512k1 (benthecarman); SHRINCS
  maturity and HSM support (rijndael); demand for proof of the break (RobinLinus);
  48-byte SHRINCS keys vs 40-byte witness programs (Chris_Stewart_5; roasbeef: key
  path is just another leaf); SHA-256 concentration risk (Polyomino); one leaf per
  signing device (weikengchen).
- **Post 217 (sjors, 2026-12-12):** leaning toward possibly a bigger curve first,
  postponing PQ, only if a bigger curve would last well beyond a year.

Not yet digested: posts between the early replies and 217 (the thread has 200+
posts). Next refresh should read pages 2-11.
