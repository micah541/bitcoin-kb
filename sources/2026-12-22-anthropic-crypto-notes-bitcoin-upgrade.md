---
title: 'Anthropic crypto-notes 000011: notes on the Dec 7 Bitcoin upgrade design, including a SHRINCS security proof (Dec 22, 2026)'
type: source
summary: 'A set of rough research notes "By Claude" in Anthropic''s crypto-notes repository (latest commit Dec 22, 2026) reviewing the Dec 7 design (P-521 leaves, SHRINCS backup, tripwire). Its security chapter gives a Lean-checked proof that SHRINCS is strongly unforgeable across 2^27 keys in the random-oracle model (about 2^127 classical and 2^61.7 quantum queries), assuming deterministic signing and no one-time-key reuse, and proves a 2019 SPHINCS+ conjecture that Kudinov''s analysis relies on. It says nothing about SHA-256 itself. SHRINCS gets the same bound as SLH-DSA-128s, but as a separate proof, not a reduction.'
last_checked: 2026-12-23
status: 'read from the repository (commit a9d52cd, Dec 22); Lean not built here'
confidence: medium
sources:
  - https://github.com/anthropics/crypto-notes/tree/main/notes/000011-bitcoin-upgrade
  - https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/12-security.md
  - https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/appendices/g-many-keys.md
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/161
related:
  - ../proposals/shrincs-bip.md
  - ../glossary/shrincs.md
  - ../glossary/sphincs-plus-slh-dsa.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - ../proposals/waystone.md
  - ../questions/what-needs-proving-for-shrincs.md
---

# Anthropic crypto-notes 000011

[Note 000011](https://github.com/anthropics/crypto-notes/tree/main/notes/000011-bitcoin-upgrade), "Notes on a design for a Bitcoin cryptography upgrade," is one of
about twenty rough research notes in Anthropic's public crypto-notes repository, headed
"By Claude." It reviews the [Dec 7 design](../proposals/crypto-upgrade-design-2026-12.md)
(P-521 everyday leaves, a SHRINCS backup leaf, hybrids, and a tripwire) and asks what its
mechanisms need to work. It doesn't mention [Waystone](../proposals/waystone.md) or
[Hashstone](../proposals/hashstone.md); on Delving, erickcestari (post 160) and
LearnBitcoin.com (post 161) note that its tripwire chapter is partly out of date but
that its chapters on contracts, backups, validation cost and block space apply to any
P2MR output with a curve leaf and a SHRINCS backup ([Waystone thread](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789/161)).

## Is "a formal security proof for SHRINCS" accurate?

Mostly, if the model is stated. The [security chapter](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/12-security.md):

- **What is proved:** "a short, direct proof that treats the hash functions as random
  oracles," extended to quantum attackers with a theorem of Ambainis, Hamburg and Unruh.
  It shows strong unforgeability (no new signature even on an already signed message)
  across many keys: with "roughly 2^27 keys" (one per unspent output), forging under
  any of them costs about 2^127 classical or 2^61.7 quantum queries, against brute force
  of 2^127 and about 2^64 on one key. The proof is "also proved in Lean."
- **A side result:** it proves, for any list length, the decisional second-preimage
  bound that the SPHINCS+ designers conjectured in 2019 and that Kudinov's earlier SHRINCS
  analysis depends on ("This theorem too is proved in Lean").
- **Conditions:** signing must be deterministic; each stateful one-time key used at most
  once and within the signature limit; keys need distinct public seeds and independent
  secret seeds. With 12-word seed phrases the bounds drop to 2^101 and 2^49.5.
- **Limits:** "A random oracle says nothing about which properties a real hash function
  needs," so nothing here is about SHA-256 itself; Kudinov's analysis covers that side
  (121 classical and 58 quantum bits). The proof is about the scheme, not any code. It is
  also not the first SHRINCS security argument.

The Lean files were not built here.

## Is SHRINCS "no weaker than SPHINCS+"?

Only in a qualified sense. [Appendix G](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/appendices/g-many-keys.md) gives SHRINCS (limit 2^40 signatures) 127.0
classical and 61.7 quantum bits over 2^27 keys, and says "Deterministic SLH-DSA-128s with
2^64 signatures also gets 127.0," the figure Kudinov, Wagner and Wambsgans prove tight.
So the bounds match, but they are two separate proofs, not a theorem that a SHRINCS
forgery yields a SPHINCS+ forgery. There can't be a simple reduction: stateless SHRINCS
uses SLH-DSA's algorithms with different parameters, which is how it gets 5,777-byte
signatures instead of SLH-DSA-128s's 7,856. Two further differences (our reading):

- SHRINCS's matching bound holds up to 2^40 signatures per key; SLH-DSA-128s is rated
  for 2^64.
- SHRINCS adds a stateful mode, and reusing a one-time key there breaks security.
  SPHINCS+ has no state to get wrong.

A precise version: with ideal hashes, deterministic signing, correct state handling and
at most 2^40 signatures per key, SHRINCS has the same proven bound as SLH-DSA-128s.
