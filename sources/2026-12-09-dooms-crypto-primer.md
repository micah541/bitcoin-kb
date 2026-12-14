---
title: 'Ann Dooms, "De wiskunde achter onze huidige cryptografie" (Dec 9, 2026): a recommended primer'
type: source
summary: 'An 11-page Dutch-language primer by Ann Dooms (Vrije Universiteit Brussel), dated 2026-12-09, recommended by the maintainer as a clear explainer. It covers lattices and Module-LWE, Anthropic''s quantum Search Module-LWE algorithm (which does not apply to ML-KEM or ML-DSA parameters), the rumoured cube-root classical attack on P-256 (P-256 would drop to about 85 bits), older work on precomputation attacks, a new 38-step SHA-256 collision, and a closing worry about AI companies restricting cryptanalysis. This page is our English summary; the PDF is not in the repo because it states no licence.'
last_checked: 2026-12-12
status: 'summary of the PDF as shared; three of its eight footnoted links verified by us so far'
confidence: medium
sources:
  - https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
  - https://arxiv.org/abs/2612.13694
  - https://eprint.iacr.org/2026/2913
  - https://www.anthropic.com/legal/aup
related:
  - 2026-11-30-anthropic-lattice-papers.md
  - ../questions/what-was-the-reported-ec-attack.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../glossary/lattice-signatures.md
  - ../glossary/shrincs.md
  - ../questions/what-happened-to-hawk.md
  - ../people/nic-carter.md
  - 2026-12-08-khattar-et-al-on-spend-attacks.md
  - 2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md
---

# Ann Dooms's crypto primer (Dec 9, 2026)

**What it is:** "De wiskunde achter onze huidige cryptografie" ("The mathematics behind
our current cryptography") by Ann Dooms, Vrije Universiteit Brussel, dated 9 December
2026. It runs 11 pages and is written in Dutch for a general audience. The maintainer
shared it as a recommended explainer. It states no licence, so the PDF itself is not in
this repo; everything below is our paraphrase and translation. Where we add our own
reasoning, we say so.

## 1. Lattices and Module-LWE, and why n and k behave differently

- The post-quantum standards ML-KEM (key exchange) and ML-DSA (signatures) rest on
  **Module-LWE**. The arithmetic happens in the ring Z_q[X]/(X^n + 1). A secret is a
  short vector of k such polynomials, so the lattice has dimension k·n.
- **n is the ring degree; k is the module rank.** Both standards fix n = 256 and raise
  security by raising k:

| Scheme | n | k (and ℓ) | Dimension in the primer | q |
|---|---|---|---|---|
| ML-KEM-512 / 768 / 1024 | 256 | 2 / 3 / 4 | 512 / 768 / 1024 (k·n) | 3329 |
| ML-DSA-44 / 65 / 87 | 256 | (4,4) / (6,5) / (8,7) | 2048 / 2816 / 3840 ((k+ℓ)·n) | 8380417 |

- A 256×256 matrix over this ring is fully determined by 256 numbers. That structure
  makes the schemes compact, and it is also what an attacker might exploit.

## 2. Anthropic's quantum Search Module-LWE algorithm ("galactic")

- Dooms describes a recent quantum algorithm from Anthropic for **Search Module-LWE**
  (recovering the secret s). It works only under conditions on the ratio of n to k, the
  modulus q, and the size of the secret and error coefficients. Under those conditions
  its running time is bounded by **T ≤ 2^{O(k^8 (log n)^2)}**.
- With k fixed this is quasi-polynomial in n. The dependence on k is far stronger. Her
  illustration, starting from n = 256: doubling n multiplies k^8 (log2 n)^2 by
  81/64 ≈ 1.27, while doubling k multiplies it by 2^8 = 256. Same dimension, very
  different effect.
- **Her caveats:** the hidden constants may be huge, so this gives no concrete security
  level; and **the theorem's conditions do not hold for the current ML-KEM and ML-DSA
  parameters.** The lesson she draws is that lattice security can't be judged by total
  dimension alone; the algebraic structure matters too.
- Her footnote links Anthropic's formal-math repository (lattices folder). Verified
  2026-12-14; see [our summary of the four papers](2026-11-30-anthropic-lattice-papers.md). For the July 2026 Anthropic attack that ended HAWK, a different
  result, see [what-happened-to-hawk](../questions/what-happened-to-hawk.md).

## 3. Why the rush? The December statements

- She notes the NSA's call to speed up the move to post-quantum cryptography, backed by
  big tech firms. The firms' statement she links is verified:
  [Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
  (Dec 2, 2026; signed by Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft,
  OpenAI and Oracle). Her other footnote here, a CISA joint statement, **was not verified
  by us**.
- She offers two explanations. The first is a cheaper quantum attack: she cites a new
  paper as "Google and the Swedish security services" proposing a distributed quantum
  attack on cryptocurrencies. The paper is real:
  [Khattar, Zalcman, Ekerå, Babbush and Gidney, arXiv 2612.13694](https://arxiv.org/abs/2612.13694)
  (Dec 8, 2026), "Quantum attacks on elliptic curve cryptography within the block times
  of most cryptocurrencies"; it estimates about 21 seconds per secp256k1 key. Her
  attribution checks out against the PDF's author block: four authors are at Google
  Quantum AI, and Martin Ekerå is listed at KTH and the Swedish NCSA (Swedish Armed
  Forces). See [our summary of the paper](2026-12-08-khattar-et-al-on-spend-attacks.md).
- The second is a new **classical** attack on elliptic curves. She says New York Times
  reporting points that way; **we could not open the NYT article.**

## 4. The rumoured cube-root attack on P-256

- Background: the best generic classical attack on a curve group of prime order N
  (Pollard rho) takes about N^{1/2} steps, so a 256-bit curve gives 128-bit security.
- **Precomputation is an old worry.** She cites Daniel J. Bernstein and Tanja Lange,
  "Non-uniform cracks in the concrete security of some cryptographic systems" (2013):
  a large one-off computation on a specific curve can make later attacks on that curve
  cheaper, and millions of users share the same curves. She also cites Neal Koblitz and
  Alfred Menezes, "A Riddle Wrapped in an Enigma" (2015), which speculated that the NSA
  might hold such an advantage ([ePrint 2015/1018](https://eprint.iacr.org/2015/1018);
  [our summary](2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md)). (The Bernstein and
  Lange paper is named in the primer; we have not linked it.)
- **The rumour:** a classical attack on the standard curve P-256 running in about
  N^{1/3}. She says **it is unclear whether that is total cost or cost after a large
  precomputation**; a true total cost of N^{1/3} would be a fundamental breakthrough.
  Her table:

| Curve | Group order (bits) | log2 N^{1/2} | log2 N^{1/3} |
|---|---|---|---|
| P-256 | 256 | 128 | 85.3 |
| P-384 | 384 | 192 | 128 |
| P-521 | 521 | 260.5 | 173.7 |

- That explains calls to move from P-256 to P-384 as a stopgap, back to 128 bits, on the
  way to full post-quantum migration. A bigger curve does nothing against Shor's
  algorithm on a large quantum computer.
- **For Bitcoin (our note, not hers):** the primer is about P-256 and doesn't mention
  secp256k1. secp256k1 also has a 256-bit group order, so if the same scaling applied it
  would land at the same ~85 bits. That is the assumption in
  [Nic Carter's Dec 9 toy model](../people/nic-carter.md#toy-model-of-an-assumed-break-dec-9-2026),
  and P-521's 173.7 figure shows why P-521, the elliptic curve in the
  [Dec 7 design](../proposals/crypto-upgrade-design-2026-12.md), keeps a wide margin even
  under that rumour. See
  [what-was-the-reported-ec-attack](../questions/what-was-the-reported-ec-attack.md) and
  [ecdlp-and-security-bits](../glossary/ecdlp-and-security-bits.md).

## 5. A reduced-round SHA-256 collision

- She points to a result she says got little press coverage (her footnote is a column in
  De Tijd, **which we could not open**): on 16 November 2026 Omer Goldzweig published a
  collision for SHA-256 cut down to fewer than its 64 rounds, found without a quantum
  computer and, she says, with commercially available AI.
- Verified: [Omer Goldzweig, "A Collision for 38-Step SHA-256", IACR ePrint 2026/2913](https://eprint.iacr.org/2026/2913)
  (received Nov 16, approved Nov 21, 2026). It is a full collision from the standard
  initial value, which the paper calls a first for 38 steps; estimated cost about 2^54.8
  compression calls plus 2^57.5 table lookups; found after 53 GPU-hours. **The paper
  page doesn't mention AI**, so that part rests on her account.
- She notes no practical collision attack on full SHA-256 is known, and asks what closed
  AI models might already do with this weakness.
- **Relevance to SHRINCS (our reasoning, not hers):** [SHRINCS](../glossary/shrincs.md)
  is built only on SHA-256, so any SHA-256 news matters to it. But this is 38 of 64
  steps, and hash-based signatures mainly depend on it being hard to find a preimage or
  second preimage, which a collision of a reduced-round version does not give. Bitcoin's
  proof of work and transaction ids use full double SHA-256 and are likewise not
  directly affected. Worth watching, not a break.

## 6. Her closing worry

- The migration won't make systems unsafe overnight, but it needs time and care; rushed
  work creates new holes.
- The attacks show AI is now a powerful tool for cryptanalysis, which brings money and
  power. She calls Anthropic's recent decision to ban use of its systems for
  cryptanalysis "particularly worrying", because trust in global standards depends on
  open, independent scrutiny with comparable tools. If Europe loses access to the most
  powerful AI, she writes, that may be more worrying than a crack in the standards.
- Verified: [Anthropic's Usage Policy](https://www.anthropic.com/legal/aup) (effective
  Dec 8, 2026) has a section "Do Not Develop Cryptographic Attacks", which bars
  developing "novel or improved methods to break widely used cryptography deployed in
  real-world systems" or new techniques for the underlying math problems. It adds that
  the section "does not prohibit learning about, teaching, or explaining published
  work."

## Footnote check (2026-12-12)

| Her footnote | Status |
|---|---|
| Anthropic formal-math repository, lattices | verified (README) |
| CISA joint statement | not verified |
| Anthropic joint statement on PQ transition | verified |
| arXiv 2612.13694 | verified (affiliations confirmed in the PDF) |
| NYT, Dec 9, 2026 | not verified (could not open) |
| De Tijd column | not verified (could not open) |
| ePrint 2026/2913 | verified (no mention of AI on the page) |
| Anthropic Usage Policy | verified |
