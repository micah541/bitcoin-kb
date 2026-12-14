---
title: 'Do hashed addresses (P2PKH, P2WPKH) protect my coins?'
type: question
summary: 'Only while the public key stays hidden and only if cracking one key takes longer than the time between broadcast and confirmation; Ruffing argues this is not a safe assumption under the reported attack.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://bips.dev/360/
related:
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
  - ../glossary/exposure-short-vs-long.md
  - is-secp256k1-affected.md
---

# Do hashed addresses protect coins?

**Partly, and conditionally.** A hashed address (P2PKH, P2WPKH, P2SH-wrapped) shows
only a hash of the public key until you spend. While unspent and never reused, an
attacker has nothing to attack. Taproot (P2TR) outputs and old P2PK outputs show the
key directly, so they get no such protection.

**When it fails:**

1. Reuse: once you spend from an address, its key is public; any coins left at or
   sent again to that address are exposed.
2. Keys shared elsewhere: xpubs given to services, multisig cosigners, watch-only
   wallets.
3. The spend itself: your key sits in the mempool until confirmation. If a key can
   be cracked in minutes after a one-time precomputation, an attacker can race you.

**The December 2026 twist:** if the reported attack's cost is mostly one-time, small
coins are not protected by being small, and the mempool window may not be enough
([Ruffing's rebuttal list; Specter1](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)). If the cost is per key and slow, hashed
addresses are a reasonable stopgap. [shinobi](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) suggested "bunker mode" in existing hashed
output types as an alternative to a rushed new output type.

Not advice; read the current state of the debate before acting.

**How much is already exposed:** Faycal's census at block 978,959 finds 26.3% of unspent
value sits in hashed outputs whose key or script was already published (mostly by address
reuse), and 86.9% of that value arrived after the key was public
([our summary](../sources/2026-12-13-faycal-what-survives-an-ec-break.md)).
