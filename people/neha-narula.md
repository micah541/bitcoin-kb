---
title: 'Neha Narula (MIT Digital Currency Initiative)'
type: person
summary: 'Director of the MIT Digital Currency Initiative. In two April 2026 blog posts she argues the quantum risk is worth acting on now, favours P2MR (BIP 360) plus a hash-based signature such as SHRINCS, would delay any decision on freezing coins until a quantum computer looks close, and says miner incentives to reorg over exposed coins are the one thing that might justify switching elliptic curves off. In December 2026 she criticised how the reported attack was disclosed. We found no posts by her on Delving or the bitcoin-dev list.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://nehanarula.org/2026/04/20/bitcoin-and-quantum-a-roadmap.html
  - https://www.dci.mit.edu/posts/bitcoin-and-quantum-computing-a-roadmap
  - https://www.dci.mit.edu/posts/bitcoin-and-quantum-computing
  - https://gazewire.com/technology-innovation/cybersecurity/mit-researcher-questions-disclosure-path-for-bitcoin-cryptography
  - https://www.bloomberg.com/news/videos/2026-12-08/quantum-crypto-risk-is-surmountable-challenge-narula-video
related:
  - ../basics/could-a-fast-quantum-attacker-bribe-a-reorg.md
  - ../basics/could-satoshis-coins-be-drained.md
  - ../proposals/bip-360-p2mr.md
  - ../proposals/shrincs-bip.md
  - ../questions/what-was-the-reported-ec-attack.md
---

# Neha Narula

Director of the [MIT Digital Currency Initiative](https://www.dci.mit.edu/). She writes
on her own blog, and DCI republishes the posts. **We found no posts by her on Delving
Bitcoin or the bitcoin-dev mailing list**; her quantum views are in the pieces below.

## "Bitcoin and Quantum Computing" (blog, April 3, 2026)

[DCI copy, April 9](https://www.dci.mit.edu/posts/bitcoin-and-quantum-computing)

- Risk = chance a quantum computer arrives by a date × chance Bitcoin hasn't upgraded by
  then. Her illustration: 10% × 50% ≈ 5% chance of failure by 2030.
- That is high enough to start on post-quantum signatures and consensus changes now. She
  also says "Bitcoin is not currently broken."
- Pushes back on "they can't even factor 21 yet" as the wrong way to judge progress.

## "Bitcoin and Quantum: A Roadmap" (blog, April 20, 2026)

[Original](https://nehanarula.org/2026/04/20/bitcoin-and-quantum-a-roadmap.html) ·
[DCI copy, April 28](https://www.dci.mit.edu/posts/bitcoin-and-quantum-computing-a-roadmap)

- **Output type:** "The best candidate for this I have seen so far is P2MR (BIP 360)."
- **Signatures:** Jonas Nick's OP_CHECKSHRINCS looks like "the most likely path forward."
  She thinks "a 2-8X block size increase is probably fine" to make room.
- **Order of work:** do the "low-harm, low-risk, high-benefit, safety-critical
  mitigations NOW"; riskier steps wait until "we know with more certainty a CRQC is close."
- **Freezing:** "we do not need to consider whether or not to freeze coins until closer to
  Q-Day," and "I am not advocating for it."
- **Satoshi's coins:** "I honestly just don't know." The options she lists include
  "leave the coins to potentially be taken, freeze them, repurpose them for mining
  rewards."
- **Reorgs (relevant to [your question](../basics/could-a-fast-quantum-attacker-bribe-a-reorg.md)):**
  in a footnote she says turning elliptic curves off might become necessary "due to miner
  incentives for reorgs to battle for the coins." Given a choice between "no Bitcoin" and
  "disable ECC ... with years of warning," she'd take the second, though she isn't sure
  that is the real choice. She does not count coins being dumped on the market as a
  reason, since she thinks the price can recover.

## December 2026: disclosure and outlook

- On Unchained's *Bits + Bips* podcast (Dec 7), as reported by
  [GazeWire](https://gazewire.com/technology-innovation/cybersecurity/mit-researcher-questions-disclosure-path-for-bitcoin-cryptography):
  many developers of affected software hadn't been briefed on the findings US officials
  highlighted; normal responsible disclosure breaks down because "there is no CEO"; and
  limiting what AI models will answer on cryptography hurts defenders. She called her own
  assessment speculation ("I'm totally speculating"). We did not hear the episode.
- Bloomberg video, Dec 8: titled "Quantum Crypto Risk Is 'Surmountable' Challenge"
  ([Bloomberg](https://www.bloomberg.com/news/videos/2026-12-08/quantum-crypto-risk-is-surmountable-challenge-narula-video));
  we couldn't open the page, so we know only the title.

## Not found

No statement from her on the Dec 7 cryptography design, P-521, or the tripwire.

**Uncertain:** we assume "nerula" means Neha Narula; we know of no Bitcoin developer
using that handle.
