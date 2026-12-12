---
title: 'Short vs long exposure attacks'
type: glossary
summary: 'Long exposure means a public key sits visible on chain for a long time; short exposure means it is only visible between broadcast and confirmation.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://bips.dev/360/
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../questions/do-hashed-addresses-protect-coins.md
  - p2mr.md
---

# Short vs long exposure

- **Long exposure:** the public key is already public: P2PK outputs, Taproot outputs
  (the tweaked key is in the output), any address that has been spent from and
  reused, keys shared in xpubs or multisig setups. An attacker can work on it for
  months.
- **Short exposure:** the key is hidden behind a hash (P2PKH, P2WPKH, P2SH, P2MR)
  until you spend. Then it is in the mempool for minutes before confirming. An
  attacker who can break a key in that window can race you with a conflicting spend.

P2MR ([BIP 360](https://bips.dev/360/)) addresses long exposure for new outputs. Only a new signature scheme
addresses short exposure.

**Why this matters in Dec 2026:** if the reported classical attack costs millions to
billions per key and takes much longer than 10 minutes, short exposure is safe for
now and the danger is long-exposed coins. If it is mainly a one-time precomputation
followed by fast per-key solving, short exposure fails too, and hashed addresses stop
being protection. [Ruffing's post](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) explicitly rebuts "hashed public keys protect
coins". See [do-hashed-addresses-protect-coins](../questions/do-hashed-addresses-protect-coins.md).
