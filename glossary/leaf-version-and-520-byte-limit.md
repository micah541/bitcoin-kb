---
title: 'Leaf versions and the 520-byte stack limit'
type: glossary
summary: 'Tapscript caps each stack item at 520 bytes, which post-quantum keys and signatures exceed; new leaf versions are how proposals get different rules.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki
  - https://cryptoslate.com/could-a-520-byte-limit-stop-bitcoin-from-checking-a-quantum-resistant-signature/
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
related:
  - ../proposals/waystone.md
  - p2mr.md
---

# Leaf versions and the 520-byte limit

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design.

**Leaf version:** in Taproot and P2MR, each script leaf carries a version byte.
Version 0xc0 means "Tapscript as in BIP 342". Unknown versions are anyone-can-spend
today, so a soft fork can assign a new version entirely new semantics. The [Dec 2026
upgrade design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) uses two new leaf versions: one for post-quantum leaves (SHRINCS,
optionally hybrid with P-521 and secp256k1) and one for ECC-only leaves (P-521,
optionally with secp256k1), so a tripwire can disable one class cleanly.

**520-byte limit:** BIP 342 caps every initial stack element at 520 bytes. A SHRINCS
signature (548 or 5,777 bytes), an SLH-DSA signature (7,856) or an ML-DSA-65 key
(1,952) each exceed it. A new leaf version can lift the cap, but the spec has to say
so. On 2026-12-09 a reviewer argued that a literal reading of BIP 360 applies the cap
before a new verifier runs (bips [PR #2398](https://github.com/bitcoin/bips/pull/2398) on an ML-DSA-65 leaf; [CryptoSlate summary](https://cryptoslate.com/could-a-520-byte-limit-stop-bitcoin-from-checking-a-quantum-resistant-signature/)). Not settled as of
2026-12-12.

Takeaway: "just add an opcode to Tapscript" is not enough for big signatures; the
leaf version, stack limits and weight/sigops accounting all have to be specified.
