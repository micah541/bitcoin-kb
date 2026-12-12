---
title: 'Khattar, Zalcman, Ekerå, Babbush and Gidney, "Quantum attacks on elliptic curve cryptography within the block times of most cryptocurrencies" (arXiv 2612.13694, Dec 8, 2026)'
type: source
summary: 'Google Quantum AI authors (plus Martin Ekerå of KTH and the Swedish NCSA) show how to split Shor''s algorithm for secp256k1 across many pre-"primed" quantum computers so that, once a public key appears, the key is recovered in about 21 seconds. With 13 quantum-networked or 37 classically networked machines, the chance of cracking a key before the next Bitcoin block rises from about 61% to about 96%. The model is a race against one block; it does not model how the thief''s own transaction gets mined, and it mentions reorgs only for Ethereum.'
last_checked: 2026-12-12
status: 'preprint; read from the full PDF (dated December 9, 2026) that the maintainer shared'
confidence: medium
sources:
  - https://arxiv.org/abs/2612.13694
  - https://arxiv.org/pdf/2612.13694
related:
  - ../basics/could-a-fast-quantum-attacker-bribe-a-reorg.md
  - ../glossary/exposure-short-vs-long.md
  - ../proposals/bip-360-p2mr.md
  - 2026-12-09-dooms-crypto-primer.md
---

# Distributed Shor: on-spend attacks within one block (arXiv 2612.13694)

**Authors and affiliations (from the PDF's author block):** Tanuj Khattar, Adam Zalcman,
Ryan Babbush and Craig Gidney (Google Quantum AI, Santa Barbara), and Martin Ekerå (KTH
Royal Institute of Technology, and the Swedish NCSA, Swedish Armed Forces). Submitted
8 December 2026 ([arXiv 2612.13694](https://arxiv.org/abs/2612.13694)); the PDF is dated
9 December. The acknowledgements say Ekerå "received funding and support from the Swedish
NCSA, which is part of the Swedish Armed Forces."

## The threat model: "on-spend"

- The paper has no formal definition, but the threat is an attacker who sees a public key
  **revealed in a pending transaction** and recovers the private key "before they are
  recorded onchain." Its success metric (Table I) is "the probability of solving the
  post-key ECDLP before transaction inclusion."
- This is what [BIP 360](https://bips.dev/360/) calls **short exposure**
  ([glossary](../glossary/exposure-short-vs-long.md)). The paper says "Bitcoin users
  cannot thwart on-spend attacks by avoiding at-rest exposure of their public keys," and
  that "hashing public keys at rest cannot substitute for post-quantum digital
  signatures."

## The trick: priming, then splitting the work

- Shor's algorithm here computes a·G + b·P, where G is the fixed generator and P the
  victim's public key. The a·G half needs only G, so the attacker does it **before** any
  key appears ("priming", the pre-key phase). Only the b·P half has to wait for the key
  ("post-key"), and that half sets the attack time.
- The work is counted in **windowed point additions (WPAs)**: w controlled point
  additions merged into one step.
- Prior work needed 14 sequential WPAs after the key appeared, about **292 s**. Spreading
  the post-key work across a fleet cuts it to one WPA, about **21 s**:
  - **Cloned priming:** at most **13 machines linked by quantum networking**, entangled
    before priming.
  - **Independent priming:** at most **37 machines with only classical links**, each
    running independently (629 WPAs across the fleet).
- Hardware assumed: a fast-clock superconducting design with "1 µs surface code cycle
  time, 10 µs reaction time, 15 µs per Toffoli," using a point-addition circuit of about
  1.2 million Toffolis and 1,457 logical qubits. **The paper gives no physical qubit
  count and no estimate of how far this is from existing hardware.** It notes that
  "quantum networking remains an unresolved technological challenge."

## Where 61% and 96% come from

- Block arrival is modelled as a Poisson process, so the chance no block arrives in t
  seconds is e^(−t/T), with T = 600 s for Bitcoin.
- Prior work: e^(−292/600) ≈ **61.4%**. This work: e^(−21/600) ≈ **96.6%**.
- So "success" means **the key is recovered before the victim's transaction is mined in
  the next block.** The figures assume the victim's transaction would go in the very next
  block, and ignore propagation delay, fees, and the race to get the thief's transaction
  included. The paper does not model replace-by-fee,
  fee bidding, or how the thief's competing transaction actually gets mined.

| Coin | Block interval | Prior work | This paper |
|---|---|---|---|
| Bitcoin, Bitcoin Cash | 600 s | 61.4% | 96.6% |
| Litecoin | 150 s | 14.2% | 87.0% |
| Zcash (transparent) | 75 s | 2.0% | 75.7% |
| Dogecoin | 60 s | 0.8% | 70.6% |
| Ethereum | 12 s | 0.0% | 9.8% (from observed inclusion delays, not the Poisson model) |

**Slower machines too.** The paper says a neutral-atom or ion-trap machine assumed to run
the parallelized computation in 2,100 seconds (100 times slower than superconducting)
"would enable on-spend attacks against Bitcoin and Bitcoin Cash to succeed with
probability exceeding 3%" (e^(−2100/600) ≈ 3.0%). Its point: on-spend attacks were thought
to need fast-clock hardware, and parallelizing opens them to slow-clock hardware.

## Reorgs and bribery

- **Bitcoin:** the paper does not discuss reorgs, miner bribery, selfish mining, or
  reversing confirmed transactions.
- **Ethereum:** it names three ways to delay a target transaction: mempool denial of
  service, shallow reorgs by malicious validators, and block builders or other operators
  (MEV) who could leak or hold back transactions. It mentions delaying a target transaction by "two or more slots," for
  example by "indiscriminate denial-of-service attacks on the public mempool" or
  "targeted consensus exploits that utilize malicious validators to induce a shallow
  blockchain reorganization." It notes that "block builders and validators routinely
  reorder, censor, or frontrun transactions" when profitable, and that infrastructure
  operators may be "able and potentially incentivized to facilitate quantum attacks."
- **For Bitcoin (our reasoning):** at 21 s the attacker usually doesn't need a reorg at
  all, only to get a higher-fee conflicting spend mined first. A bribed reorg, as in
  [our page on it](../basics/could-a-fast-quantum-attacker-bribe-a-reorg.md), would be
  the fallback for spends that already confirmed.

## Defences it names

Only one: "Preserving these trustless security guarantees requires migration to
post-quantum cryptography." It says private mempools rely on "low latency or trust rather
than cryptographic hardness." It does not discuss BIP 360/P2MR, commit-reveal schemes, or
waiting for confirmations.
