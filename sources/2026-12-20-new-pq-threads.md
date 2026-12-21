---
title: 'Five new Delving threads of Dec 20, 2026: Stonehedge, hybrid-only P2MR, hash-lock drafts, private policy proofs, balances without public keys'
type: source
summary: 'Stonehedge (shafemtol) adds standalone secp256k1 to Waystone behind a tripwire with a hidden override key. Michael18 proposes allowing only hybrid or SHRINCS keys in P2MR. Holedozer1229 posts two BIP drafts (opcode-free hash locks, trifold hash-based one-time signatures) with a disclosed flaw. vnprc demos zero-knowledge proofs that every P2MR withdrawal path needs a quantum-resistant signature. shinobi drafts a watch-only export of address batches instead of xpubs.'
last_checked: 2026-12-21
status: 'opening posts read Dec 21; Stonehedge replies read, the others showed none'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838
  - https://delvingbitcoin.org/t/bitcoin-quantum-upgrade/3867
  - https://delvingbitcoin.org/t/bip-drafts-opcode-free-hash-locks-trifold-hash-based-signatures-running-on-a-live-fork/3863
  - https://delvingbitcoin.org/t/private-proofs-of-p2mr-spending-rules-before-the-first-deposit/3861
  - https://delvingbitcoin.org/t/querying-for-balances-without-public-keys/3858
related:
  - ../proposals/waystone.md
  - ../proposals/hashstone.md
  - ../basics/how-do-waystone-key-types-combine.md
---

# Five new Delving threads of Dec 20, 2026

None of these designs is checked here; each is the poster's own.

## Stonehedge (Delving 3838)

[shafemtol](https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838)
proposes adding standalone secp256k1 as a [Waystone](../proposals/waystone.md) key type,
protected by a tripwire "triggered by any transaction carrying an OP_RETURN" with a
specific preimage and signature. Before a trigger, a normal secp256k1 signature spends;
after it, only a hidden "tripwire override" key K₁ can, by showing K₀ = K₁ + G·SHA256(K₁).
P-521 or SHRINCS can still be added as fallback leaves. moonsettler replies that big
holders shouldn't rely on curve-only keys and that the scheme isn't secure if the xpub
or script details are assumed secret; shafemtol answers that no standalone secp256k1
scheme is secure against that attacker without a tripwire.

## Hybrid-only P2MR keys (Delving 3867)

[Michael18](https://delvingbitcoin.org/t/bitcoin-quantum-upgrade/3867) proposes a
narrower set than Waystone or [Hashstone](../proposals/hashstone.md): secp256k1+P-521,
SHRINCS alone, or SHRINCS with either curve; no standalone secp256k1 and no standalone
P-521. "The primary motivation for a new output type is to reduce systemic reliance on
256-bit ECC," and SHRINCS is "the only scheme whose security reduces cleanly to the
properties of SHA-256." In the
[semilattice picture](../basics/how-do-waystone-key-types-combine.md) that allows 5 of
the 7 subsets.

## Opcode-free hash locks and trifold signatures (Delving 3863)

[Holedozer1229](https://delvingbitcoin.org/t/bip-drafts-opcode-free-hash-locks-trifold-hash-based-signatures-running-on-a-live-fork/3863)
shares two BIP drafts sent to bitcoin-dev: hash locks as a new SegWit witness version,
running on a separate fork, and trifold hash-based one-time signatures, where leaf reuse
enables forgery. The author flags a front-running flaw that "must be fixed before any
Bitcoin deployment."

## Private proofs of P2MR spending rules (Delving 3861)

[vnprc](https://delvingbitcoin.org/t/private-proofs-of-p2mr-spending-rules-before-the-first-deposit/3861)
built p2mr-policy-prover, a demo that lets a custodian prove to an insurer, before any
deposit, that every withdrawal path needs a quantum-resistant signature, while revealing
little about the keys. Experimental network only.

## Balances without public keys (Delving 3858)

[shinobi](https://delvingbitcoin.org/t/querying-for-balances-without-public-keys/3858)
argues P-521 keys carry the same exposure risk as secp256k1 keys, so wallets should be
able to check balances without public keys, and posts a first-draft BIP (stated to be
LLM-generated) for a Hashstone watch-only export using batches of addresses instead of
xpubs or descriptors. It answers the xpub objection Matt Corallo raised on the
[Hashstone](../proposals/hashstone.md) thread.
