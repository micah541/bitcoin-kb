---
title: 'Is every Taproot output as exposed to a quantum computer as old pay-to-public-key?'
type: basic
asked_as: 'If I understand correctly, every single tap transaction is as vulnerable to Q day as a 2009 pay to public key transaction'
summary: 'Yes. Every Taproot output puts a curve point Q on chain from the day it is created, as 2009 P2PK did, so an attacker with a large quantum computer has unlimited time. Shor finds the private key of Q directly, so even script-only outputs built on a NUMS key can be stolen through the key path. That makes Taproot as it stands no post-quantum answer, though it is safe until such a computer exists. One rescue idea (Corallo, Dec 2024): put a post-quantum check in a Tapscript leaf now and soft-fork away key-path spends later. The current designs chose a new output type instead.'
last_checked: 2026-12-16
confidence: high
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
  - https://groups.google.com/g/bitcoindev/c/8O857bRSVV8
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/what-survives-an-elliptic-curve-break-ownership-recovery-and-migration-of-existing-coins/3637
related:
  - taproot-keys-p-P-t-Q.md
  - ../questions/do-hashed-addresses-protect-coins.md
  - ../glossary/exposure-short-vs-long.md
  - ../questions/why-p2mr-not-taproot.md
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
---

# Is every Taproot output as exposed as old pay-to-public-key?

**Yes.** A Taproot output stores the curve point Q itself, not a hash, so its key is
public from the moment the output exists, just like 2009 pay-to-public-key. A quantum
attacker gets unlimited time ("long exposure",
[our page](../glossary/exposure-short-vs-long.md)).

**Even script-only outputs.** Hiding the key path behind a NUMS internal key doesn't
help: Shor solves for the private key of Q directly, without needing P, and that key
signs a valid key-path spend whatever scripts sit in the tree
([p, P, t, Q](taproot-keys-p-P-t-Q.md)). BIP 341 itself says hash-based protection
against "ECDLP breaks or quantum computers" is "very weak at best" and that real
resistance needs "different cryptographic assumptions"
([BIP 341, rationale](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki)).

**Contrast with hashed addresses:** P2PKH or P2WPKH addresses that were never spent
from show only a hash; the key appears briefly in the mempool when you spend
([do hashed addresses protect coins?](../questions/do-hashed-addresses-protect-coins.md)).
That's part of why Faycal's census found about 35.7% of unspent value with its key or
script already public ([Delving 3637](../sources/2026-12-13-faycal-what-survives-an-ec-break.md)).

**So is Taproot dead?** (asked as "Ok so obviously tap root is DOA as far as workable
solution") As a post-quantum design, Taproot as it stands can't be the answer. It isn't
broken today; it is safe until someone has a large enough quantum computer (or a
classical curve break). One rescue idea is on the mailing list: Matt Corallo proposed
adding "an OP_SPHINCS (or equivalent ...)" so "wallets simply need to construct their
taproot outputs to always contain a script-path alternative", and later "key-path
taproot spends could be disabled via soft-fork"
([bitcoin-dev, Dec 15, 2024](https://groups.google.com/g/bitcoindev/c/8O857bRSVV8)).
Coins whose trees already hold a safe leaf could then still move. Most effort has gone
to a fresh output type instead. The Dec 7 design considered a Taproot-style key path
and rejected it, because a witness program is at most 40 bytes, too short for a big
key plus a Merkle root
([design post](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338);
[why P2MR](../questions/why-p2mr-not-taproot.md)).
