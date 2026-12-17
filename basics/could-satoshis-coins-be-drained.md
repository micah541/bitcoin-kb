---
title: 'If someone cracks keys and some miners take bribes, could Satoshi''s coins be drained?'
type: basic
asked_as: 'So if 10% of miners wanted to accept bribes for spending ECC sealed coins (say cracked by one rogue adversary) and no body else has ability to move the trip Satoshi''s coin could drained'
summary: 'Yes, but the tripwire is not the reason and bribes are not needed. The tripwire only covers the new address type, and Satoshi''s coins sit in old pay-to-public-key outputs that it never touches. A thief''s spends are valid under today''s rules, so any miner will mine them. Only a separate freeze or rate-limit rule (BIP 361, Hourglass) would protect old coins.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c
  - https://cointelegraph.com/explained/what-happens-to-satoshi-s-1m-bitcoin-if-quantum-computers-go-live
  - https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork
  - https://stephanlivera.com/episode/719/
  - https://groups.google.com/g/bitcoindev/c/zmg3U117aNc
  - https://bips.dev/361/
  - https://mirror.b10c.me/lists/bitcoindev/CALZpt+HRNFdtWUpg4v2aj9CRMamS7eG9Nem3mdxJq4sZEtOL6w@mail.gmail.com/t/
related:
  - ../proposals/waystone.md
  - how-does-the-tripwire-relate-to-satoshis-coins.md
  - ../sources/2026-12-13-faycal-what-survives-an-ec-break.md
  - what-is-the-tripwire.md
  - can-miners-trip-the-tripwire.md
  - who-sends-the-tripwire-transaction.md
  - ../proposals/bip-361-legacy-sunset.md
  - ../questions/do-hashed-addresses-protect-coins.md
  - ../glossary/exposure-short-vs-long.md
---

# Could Satoshi's coins be drained?

> **Update, Dec 17, 2026:** in sipa's revised proposal, [Waystone](../proposals/waystone.md), the tripwire is removed and SHRINCS backup leaves are recommended rather than required, so the parts of this page that rely on either describe the Dec 7 design.

**Yes, if someone can crack the keys. But the tripwire doesn't change that either way, and
no miner bribes are needed.**

## 1. The tripwire doesn't cover Satoshi's coins

- The tripwire only switches off elliptic-curve spending **inside the new output type**.
  Old outputs are untouched ([Wuille, June 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U):
  EC paths are disabled "within the new output type").
- Satoshi's coins, estimated at about 1.1 million BTC, sit in old pay-to-public-key (P2PK)
  outputs, where the public key is visible on chain
  ([Cointelegraph explainer](https://cointelegraph.com/explained/what-happens-to-satoshi-s-1m-bitcoin-if-quantum-computers-go-live)).
  One count puts all P2PK outputs at about 1.70 million BTC as of 2026-12-06
  ([TFTC, 2026-12-07](https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork)).
  Faycal's census at block 978,959 gets 1,702,869 BTC in P2PK, 99.28% of it created
  2009 to 2011, and counts 35.7% of all unspent value as having its key or script
  public ([our summary](../sources/2026-12-13-faycal-what-survives-an-ec-break.md)).
- So even if the tripwire went off, those coins would follow the same rules as today.

## 2. No bribes needed

- A thief with the private key makes a perfectly valid transaction under today's rules.
  To every node and miner it looks like Satoshi moving their own coins. Any miner will
  include it for the normal fee.
- Your 10% of miners doesn't change anything: honest miners would mine the theft too,
  because nothing marks it as theft.

## 3. Where miners do matter

- **The alarm coin:** in your scenario the rogue adversary just doesn't spend it, so
  nothing trips. If someone else spends it, 10% of miners can refuse to include it, but the
  other 90% will. Erasing it after the fact takes a hashrate majority reorging the chain
  ([Riard's August 2026 thread](https://mirror.b10c.me/lists/bitcoindev/CALZpt+HRNFdtWUpg4v2aj9CRMamS7eG9Nem3mdxJq4sZEtOL6w@mail.gmail.com/t/)).
- **The miner vote:** 10% can't trip it, since the threshold is likely 95% or higher
  (still unspecified in the [draft](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c)).
  10% could **block** it, though: at 95%, any 5% can veto; at AJ Towns' suggested 100%, a
  single miner can. See [can-miners-trip-the-tripwire](can-miners-trip-the-tripwire.md).

## 4. What would actually protect old coins

Separate proposals, each controversial:

- **BIP 361** (Lopp et al.): after a flag day, old-style elliptic-curve spends must pass a
  quantum-safe rescue protocol. P2PK coins can't use it, so in practice they would be
  frozen ([BIP 361](https://bips.dev/361/); [our page](../proposals/bip-361-legacy-sunset.md)).
- **Hourglass** (Hunter Beast, April 2025; V2 with Michael Casey, Feb 2026): no freeze,
  but only one P2PK spend per block, and V2 caps it at 1 BTC net per block, so a thief
  could drain at most about 144 BTC a day
  ([original thread](https://groups.google.com/g/bitcoindev/c/zmg3U117aNc);
  [TFTC summary](https://www.tftc.io/hourglass-v2-p2pk-rate-limit-bitcoin-post-quantum-soft-fork)).

The hard part is the same either way: the network cannot tell Satoshi from someone who
cracked Satoshi's key. Every protection for old coins also restricts their rightful owner.

**Why some expect a freeze anyway:** Matt Corallo argues a future soft fork will "almost
without question" burn coins left on insecure spend paths: someone will write it, a split
leaves two coins, and the market will back the one that doesn't let a thief dump
stolen supply ([SLP719](https://stephanlivera.com/episode/719/);
[our page](../people/matt-corallo.md)).

## Want more?

- Why hashed addresses are safer until spent: [do-hashed-addresses-protect-coins](../questions/do-hashed-addresses-protect-coins.md)
- Short vs long exposure: [exposure-short-vs-long](../glossary/exposure-short-vs-long.md)
- The case that a freeze is likely: [Matt Corallo](../people/matt-corallo.md)
