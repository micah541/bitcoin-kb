---
title: 'What was the reported elliptic-curve attack in December 2026?'
type: question
summary: 'Anthropic and OpenAI said (Dec 5) they found weaknesses in deployed cryptography; the NSA advised immediate PQC transition; the method is unpublished and widely read as a classical attack on ~256-bit curves.'
last_checked: 2026-12-17
confidence: low
sources:
  - https://www.anthropic.com/news/joint-statement-cryptography
  - https://openai.com/index/joint-statement-post-quantum-cryptography/
  - https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
  - https://words.filippo.io/nsa-advisory/
  - https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/
  - https://www.johndcook.com/blog/2026/12/05/dlp-attack/
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/
related:
  - ../glossary/ecdlp-and-security-bits.md
  - is-secp256k1-affected.md
  - ../sources/2026-12-05-ai-lab-statement-and-nsa-advisory.md
  - ../sources/2026-12-09-dooms-crypto-primer.md
  - ../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md
---

# What was the reported EC attack?

**What is on the record:**

- **[NSA advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) (dated Dec 1-2, 2026):** urges immediate acceleration to
  post-quantum cryptography; for interim PKI recommends RSA-3072 or P-384.
- **[Anthropic / OpenAI joint statement](https://www.anthropic.com/news/joint-statement-cryptography) (2026-12-05):** "found weaknesses in some of the
  cryptography that protects the internet", weaknesses "in the underlying
  mathematics"; findings "do not affect NIST's post-quantum standards" and "aren't an
  immediate threat to the public." No algorithm, curve, or cost named. Methods
  withheld. Both companies say they will finish their own migrations in the first
  half of 2027.
- **Browser and CDN moves:** Chrome plans to stop trusting ECDSA P-256 CA keys from
  2027-03-15; Cloudflare pulled a PQ timeline from 2029 to 2027 (per [Ruffing's post](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)).

**What is inference:**

- [Filippo Valsorda (2026-12-02)](https://words.filippo.io/nsa-advisory/): advisory points at a classical attack on P-256,
  Ed25519 and X25519; P-384 and RSA look acceptable as interim options.
- Speculation (Menezes via [Madden](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/); [John D. Cook](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)) that the attack runs in about the
  cube root of the group order, making 256-bit curves ~85-bit. Unconfirmed. Ann Dooms's
  [Dec 9 primer](../sources/2026-12-09-dooms-crypto-primer.md#4-the-rumoured-cube-root-attack-on-p-256)
  sets out the same rumour for P-256 with a table (P-384 128, P-521 173.7 bits) and notes it
  is unclear whether the figure includes a large precomputation. Koblitz and Menezes asked
  in 2015 whether the NSA had such an algorithm, after it dropped P-256 for P-384
  ([our summary](../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md#the-n13-question-32-the-part-that-matters-in-2026)).
- NYT reporting (cited by [Ruffing](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588)) says it runs on classical computers. Cost reported
  as hundreds of millions to billions of dollars, per key or one-time unknown.

**Skeptics:** [Neil Madden](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/) notes the AI labs have not solved public challenges
(Certicom) that would prove it; NSA/CISA say no "immediate and widespread threat."
Greg (Tao Effect) [on bitcoin-dev](https://groups.google.com/g/bitcoindev/c/o0fF8tYMU8c): "There is no urgency." [RobinLinus](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) asks for a
zero-knowledge proof. [AdamISZ](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588): we must "accept the discomfort of knowing very little."

**Public preprints:** three 2026 papers claim subexponential ECDLP by index-calculus
methods, but even their authors put the crossover far above deployed curve sizes, and
nobody has tied them to the December statement; see
[what-happened-to-genus-2-and-3-curves](what-happened-to-genus-2-and-3-curves.md#does-any-of-this-bear-on-secp256k1-or-the-2026-attack).

**Dec 16 forum claims:** on Delving, cora posted a preprint on an L-half-time ECDLP
algorithm (attributed to Zhang) and argued the GLV endomorphism makes it work better on
secp256k1 than on P-256; replies agree the cost is still impractically large, and
Specter1 reports Kiltz and Burkett improved its constant to 2
([thread digest](../sources/2026-12-12-delving-move-off-secp256k1.md);
[details](why-p-1-mod-3-matters.md#attack-side-what-the-structure-gives-an-attacker)).
Unverified, and not shown to be the attack behind the December statement.

**For Bitcoin:** see [is-secp256k1-affected](is-secp256k1-affected.md).
