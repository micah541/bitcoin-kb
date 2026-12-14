---
title: 'Koblitz and Menezes, "A Riddle Wrapped in an Enigma" (2015, revised 2018)'
type: source
summary: 'Neal Koblitz and Alfred Menezes weigh theories about the NSA''s August 2015 statement telling vendors not to spend money moving to elliptic-curve Suite B and to prepare for post-quantum crypto instead, while quietly dropping P-256 and keeping P-384. They doubt the NSA can break ECC or rigged the NIST curves. They take seriously that the NSA might know an n^(1/3) classical ECDLP algorithm without Bernstein and Lange''s impractical precomputation, which would explain dropping P-256 for P-384. Their favoured explanation is political: after the Dual EC scandal the NSA wanted a clean break from promoting ECC. The 2026 rumour of a cube-root attack on 256-bit curves revives exactly their section 3.2.'
last_checked: 2026-12-13
status: 'IACR ePrint 2015/1018, CC BY; version dated 20 Oct 2015, updated 19 May 2018'
confidence: high
sources:
  - https://eprint.iacr.org/2015/1018
related:
  - ../basics/could-the-curves-be-rigged.md
  - ../questions/what-was-the-reported-ec-attack.md
  - ../questions/does-p521-buy-time.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../glossary/p-521.md
  - 2026-12-09-dooms-crypto-primer.md
  - ../basics/where-does-the-debate-stand.md
---

# "A Riddle Wrapped in an Enigma" (Koblitz and Menezes)

**What it is:** a 22-page essay by Neal Koblitz (co-inventor of elliptic-curve
cryptography) and Alfred Menezes, posted as
[IACR ePrint 2015/1018](https://eprint.iacr.org/2015/1018) (CC BY; dated 20 October
2015, updated 19 May 2018). They say it "is not an academic paper" and sometimes uses
unnamed sources. The maintainer shared the PDF; all section numbers below are the
paper's.

## The puzzle

- In August 2015 the NSA announced a push to post-quantum cryptography and told
  partners that had not yet moved to its elliptic-curve "Suite B" algorithms: "we
  recommend not making a significant expenditure to do so at this point but instead to
  prepare for the upcoming quantum resistant algorithm transition." A revised version
  said ECC "is not the long term solution many once hoped it would be" (§1).
- At the same time **P-256 "had mysteriously vanished from Suite B, leaving just
  P-384,"** with RSA allowed at 3072 bits or more (§2.3).
- Odd timing: the release came without the usual advance notice to contractors, and
  NIST and the NSA's own defensive researchers were reportedly caught by surprise
  (§5.6).

## Can the NSA break ECC? (§3) Probably not, they argue

- The Snowden documents show no sign the NSA is ahead of outside researchers on
  factoring or the elliptic-curve discrete log problem (ECDLP).
- ECC has been attacked publicly for 30 years; a secret general-purpose ECDLP algorithm
  known since the early 1990s "strains credulity."
- Promoting a system you know is weak is against the NSA's interest, since others would
  find the weakness and attack US users. Dual EC DRBG was different: only the NSA held
  the secret.
- **Are the NIST curves rigged? (§3.1)** Unlikely. The curves came from hashed seeds in
  1997. To pick a weak one the NSA would have needed a huge class of weak curves (they
  estimate about 2^209 at 256 bits) that outsiders still haven't found. In a 2018 remark
  they accept Bernstein and Lange's point that they overstated the difficulty, but
  estimate the alternative method at about 2^86 bit operations, "almost certainly"
  beyond the NSA in 1997. They still suggest newer curves (Edwards curves and others)
  for public trust and speed.

## The n^(1/3) question (§3.2), the part that matters in 2026

- Why ask: dropping P-256 but keeping P-384 makes sense if ECDLP on a group of order n
  takes about n^(1/3) steps, because then P-256 gives about 85 bits and you need P-384
  for 128 bits.
- **Bernstein and Lange (Asiacrypt 2013, "Non-uniform cracks in the concrete") already
  had an n^(1/3) algorithm,** but it needs a precomputation taking time about n^(2/3),
  so "from a practical standpoint ... it is worthless." Koblitz and Menezes write that
  "it is conceivable that the NSA has found (or believes that there might exist) a
  similar algorithm that requires far less precomputation."
- Supporting precedent: the NSA changed SHA-0 to SHA-1 in 1995 without explanation, and
  a decade later outsiders found collision attacks on SHA-0 that SHA-1 resists.
- Alternative they offer: P-256 might simply fall to ordinary Pollard rho, or small
  improvements of it, "in the next few decades," while P-384 stays safe.
- They also note no new class of weak prime-field curves has been found since 1997, and
  "for the ECDLP on a random prime-field curve there has been no significant progress
  in the entire 30-year history of ECC" (§5.2).

## Theories about the NSA's motives (§5)

| Theory | Their verdict |
|---|---|
| Carelessness | Rejected: such statements are drafted carefully, and the revision kept the tone. |
| NSA can break post-quantum schemes and wants a rushed standard (§5.1) | Unlikely, for the same reasons it probably can't break ECC. |
| NSA can break RSA and wants people to stay on it (§5.2) | More plausible than an ECC break, since factoring has seen big advances; note the oddity of allowing 128-bit RSA-3072 but only 192-bit P-384. Still speculative. |
| It was aimed at government agencies with tight budgets (§5.3) | The NSA's own explanation; makes little sense for companies and gives them an excuse to delay. |
| RSA-3072 resists quantum attack much longer than ECC (§5.4) | Rejected: once P-384 falls, "it's just a matter of money" before RSA-3072 does. |
| Diversion to push Russia and China into an expensive quantum race (§5.5) | Offered as a possibility, not endorsed. |
| Political need to distance itself from ECC after Dual EC (§5.6) | Their leading explanation, which they criticise: timing should follow technical knowledge, "not the bureaucratic self-interest of a government agency." |

Two other points: they judge the NSA no closer to a quantum computer than outside
researchers (§4), and they cite Bitcoin and PlayStation as the main early users of
ECDSA (§5.3).

## Why it matters for Bitcoin now

- The December 2026 rumour (unconfirmed) is a classical attack running in about the cube
  root of the group order, which would put 256-bit curves, secp256k1 included, near 85
  bits ([our page](../questions/what-was-the-reported-ec-attack.md)). That is the
  scenario of §3.2, and Ann Dooms's primer cites this paper for it
  ([our summary](2026-12-09-dooms-crypto-primer.md)).
- Whether the 2026 attack still needs a huge precomputation is the open question; under
  Bernstein and Lange's version, one precomputation per curve would serve for every key
  on that curve.
- Under an n^(1/3) model, P-384 gets back to 128 bits and P-521 to about 174 bits, which
  is the case for a bigger curve as a stopgap
  ([does P-521 buy time?](../questions/does-p521-buy-time.md)). Like the paper, that
  reasoning only holds if the attack scales as n^(1/3) and no better.
- The paper's appendix also notes that hash-based signatures keep their security
  against quantum computers, which is the basis for SHRINCS.
