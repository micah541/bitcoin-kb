---
title: 'Do wallets expose public keys when they look up balances?'
type: basic
asked_as: 'Do wallets expose public keys privately when searching for balances'
summary: 'Often. Electrum-style servers are queried by a hash of the output script, which hides the key for older address types but not for Taproot, whose address is the key. Many mobile and watch-only wallets send their whole xpub to a backend, which reveals every key. Your own node or compact block filters reveal nothing. Under P2MR the address is a Merkle root, so a lookup by address reveals no key, but you need the exact keys and script tree to compute it, and a wallet that ships its xpub and descriptor still leaks them.'
last_checked: 2026-12-24
confidence: medium
sources:
  - https://electrum-protocol.readthedocs.io/en/latest/protocol-basics.html
  - https://github.com/bitcoin/bips/blob/master/bip-0158.mediawiki
  - https://delvingbitcoin.org/t/querying-for-balances-without-public-keys/3858
related:
  - why-is-a-standalone-secp256k1-leaf-controversial.md
  - is-every-taproot-output-exposed.md
  - ../proposals/hashstone.md
  - ../sources/2026-12-20-new-pq-threads.md
---

# Do wallets expose public keys when they look up balances?

Often, yes. It depends on what the wallet sends to the server it asks.

- **Electrum-style servers:** the wallet subscribes by a "script hash," "the hash of the
  binary bytes of the locking script (scriptPubKey)" with sha256
  ([Electrum protocol](https://electrum-protocol.readthedocs.io/en/latest/protocol-basics.html)).
  For older types (P2PKH, P2WPKH) the script holds only a hash of the key, so the key stays
  hidden. For Taproot (bc1p) the output is the key, so the server learns it
  ([is every Taproot output exposed?](is-every-taproot-output-exposed.md)).
- **Sending the xpub:** many mobile and watch-only wallets hand their xpub to a backend,
  which then has every public key in the wallet, used or not, and so does anyone who
  breaches or subpoenas that server (our reading of common practice).
- **Your own node or compact block filters:** with BIP 158 filters the wallet downloads
  filters and checks them locally
  ([BIP 158](https://github.com/bitcoin/bips/blob/master/bip-0158.mediawiki)), so nothing
  about its keys goes out.

## Under P2MR

The address commits to the Merkle root of all leaves, so working it out needs each key and
the exact script tree. A wallet can build the root itself and look up the balance by it,
and the server learns only a hash. Two catches: a wallet that sends its xpub plus a
descriptor (the template for the leaves) gives the server everything needed to build
each address and see each key; and spending from a leaf reveals that leaf's key, so a
reused address has its key exposed after the first spend.

shinobi has drafted a watch-only export for Hashstone that uses batches of addresses
instead of xpubs, for exactly this reason
([Delving 3858](https://delvingbitcoin.org/t/querying-for-balances-without-public-keys/3858)).
