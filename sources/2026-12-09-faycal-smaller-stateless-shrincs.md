---
title: 'Faycal, "Reducing the stateless SHRINCS signature size: constructions, trade-offs and open research" (Delving 3454, Dec 9, 2026)'
type: source
summary: 'Proposes three changes to stateless SHRINCS: "mixed layers" (5,777 to 5,131 bytes, 646 bytes smaller and cheaper on every measured cost), a shared top certificate that saves about 700 bytes per extra input when several inputs under one key are signed together, and an upgrade hook in the output format so later schemes need no new output type. Classical security accounting only. In replies, moonsettler argues for a smaller 2^20 signature budget (about 3.4 to 3.6 KB decoupled) and conduition explains that smaller few-time schemes were set aside for lack of a robust quantum security proof.'
last_checked: 2026-12-20
status: 'active thread; read through post 17 (Faycal, Dec 19)'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/reducing-the-stateless-shrincs-signature-size-constructions-trade-offs-and-open-research/3454
related:
  - ../proposals/shrincs-bip.md
  - ../questions/what-does-stateless-mean.md
  - ../questions/witness-expansion-for-sphincs.md
  - ../questions/what-needs-proving-for-shrincs.md
  - 2026-12-pq-block-space-benchmarks.md
  - 2026-12-13-faycal-what-survives-an-ec-break.md
---

# Smaller stateless SHRINCS signatures (Faycal, Delving 3454)

Posted Dec 9, 2026
([thread](https://delvingbitcoin.org/t/reducing-the-stateless-shrincs-signature-size-constructions-trade-offs-and-open-research/3454)).
Background: SHRINCS has a small stateful signature (548 bytes) and a large stateless
fallback (5,777 bytes, SLH-DSA-style with a 2^40 lifetime signature budget); see
[what "stateless" means](../questions/what-does-stateless-mean.md). The post's
security analysis is "classical accounting" only; it does not yet address a quantum
attacker.

## The three proposals

1. **Mixed layers (§1.1):** changes the internal parameters of the stateless tree (a
   fixed-sum one-time signature, different radices in lower and upper layers, nine
   FORS trees of height 14). Result: **5,777 to 5,131 bytes**, "646 bytes smaller and
   lower across all measured costs" (verification about 1,571 hash compressions, signing
   and key generation also lower). It departs from FIPS 205 and its full security
   analysis is outstanding.
2. **Shared top certificate (§1.2):** when one key signs several inputs, the signer can
   grind (about 512 tries per extra input, about 0.2% of one signature's work) so the
   signatures share their top layer, 704 identical bytes. 20 inputs under one key save
   13,293 bytes, roughly 700 bytes per extra input (our division). It needs a grouped
   witness format, and the group must be fixed before signing; otherwise the reuse
   margin can drop from about 130 bits to 123.9 bits.
3. **Upgrade hook (§1.3):** the draft encoding uses up all its indicator-byte values.
   The post asks whether to add a version field, upgradeable leaf version or key type
   before deployment, so a better scheme later needs no new output type.

## Replies (through Dec 14)

- **Faycal, Dec 10:** test vectors for the shared certificate pass the draft's reference
  code; mixed layers reproduces the 5,131-byte figure. Trading more signing work for
  size: 4,809 bytes at 2x, 4,505 at 4x. Without SHA hardware, a full block of 1x
  signatures takes 2.8 times as long to verify as a block of Taproot payments.
- **moonsettler, Dec 11:** the stateless cost should be cut at least in half; a 2^20
  budget is a thousand lifetimes for most users, while keeping a 2^40 option.
- **Faycal, Dec 11:** budget table (draft retuned / mixed layers): 2^20 4,001 / 3,607;
  2^30 5,057 / 4,313; 2^40 5,777 / 5,131 bytes. Warns that budgets are hard limits: a
  2^20 key that signs 2^25 times falls to about 95 to 113 bits, and every signature
  counts, including restored backups. Removing the stateful part would make a 2^20 key
  about 3.4 to 3.6 KB.
- **moonsettler, Dec 12:** would not go below 2^20; wallets should pick parameters for
  their use.
- **conduition, Dec 13:** the SHRINCS group considered smaller few-time schemes but none
  has a robust security proof; the group won't submit without a human-readable
  quantum-random-oracle proof, which would add at least six months. Hopes to pursue
  SHRINCS+ and SNARK aggregation over several years.
- **Faycal, Dec 14:** the shared certificate does not depend on that proof; its open
  part is the reuse accounting. Asks what the output type needs so SHRINCS+ can be
  added later without a second migration, and wants to organize work on the proof.
- **moonsettler, Dec 15 (posts 10, 13):** says the group "worked on this proposal way
  too much", worries most about "absolutely bonkers parameter selections", and wants
  parameters decided in "a wider more public discussion"; worries that many
  implementations are already "canonizing" the scheme. Says it is not personal.
- **conduition, Dec 15 (posts 11, 12, 14):** to Faycal, nobody conduition knows is
  working on the security proof; suggests graduate students and asking MikKud. To
  moonsettler, the parameters give "sufficient security for all known bitcoin
  use-cases", better justified alternatives are welcome, the draft has been public
  since August, and others' code is "a compliment".
- **MikKud, Dec 16 (post 15):** not sure anyone is working on the stateless part now,
  since the state of the art has "moved several times"; QROM proofs are still needed,
  and the obstacle is that "the work needs to be done", not a specific barrier.
- **Faycal, Dec 16 (post 16):** changing only the address-selection distribution barely
  moved the FORS reuse term; asks what a FORS replacement would need for the reduction
  to stay tight, and plans a formal, academically led, funded effort on it.

## Post 17 (Faycal, Dec 19)

Faycal shares a research directory with a note on second differences and an early
attempt at accounting for the few-time term, with coverage curves for several
constructions, and asks MikKud and conduition to review it
([17](https://delvingbitcoin.org/t/reducing-the-stateless-shrincs-signature-size-constructions-trade-offs-and-open-research/3454/17)).
Post 18 not yet read.

## Why it matters

Stateless signatures are the size problem in every hash-based plan
([our page](../questions/witness-expansion-for-sphincs.md)). This thread shows about 11%
is available now with no change to assumptions beyond an unfinished analysis, more with
a smaller budget, and that the binding constraint is proofs, not engineering
([our page](../questions/what-needs-proving-for-shrincs.md)).
