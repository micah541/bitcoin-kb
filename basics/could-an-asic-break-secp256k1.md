---
title: 'Could someone build an ASIC for elliptic-curve computations?'
type: basic
asked_as: 'Is it possible to design an ASIC that does elliptic curve computations?'
summary: 'Yes, and such hardware exists both for using curves (secure elements, smart cards, HSMs) and for attacking them: Pollard rho has been run on FPGAs, GPUs and game consoles, and a 112-bit prime-field ECDLP fell to a PlayStation 3 cluster in 2009. For secp256k1 the generic attack needs about 2^128 group operations, so even hardware doing 2^70 operations a second would need around 9 billion years. If the rumored cube-root attack were real, the same hardware math would look very different.'
last_checked: 2026-12-25
confidence: medium
sources:
  - https://www.microsoft.com/en-us/research/?p=186889
  - https://eprint.iacr.org/2009/541
  - https://www.johndcook.com/blog/2026/12/05/dlp-attack/
  - https://delvingbitcoin.org/t/what-does-an-ecc-break-involve-in-engineering-terms/3975
related:
  - ../glossary/ecdlp-and-security-bits.md
  - ../questions/what-was-the-reported-ec-attack.md
  - what-is-index-calculus.md
---

# Could someone build an ASIC for elliptic-curve computations?

Yes. It already exists, for using curves and for attacking them.

**For signing:** hardware-wallet and phone secure elements, smart cards, TPMs and HSMs
have fixed circuits for point multiplication and modular arithmetic.

**For attacking:** Pollard rho parallelizes well. Many small cores do point additions and
report "distinguished points," and a server finds collisions. "Breaking ECC2K-130"
describes implementations on CPUs, Cell processors, GPUs, FPGAs and an ASIC design
([ePrint 2009/541](https://eprint.iacr.org/2009/541)), and a 112-bit prime-field ECDLP
was solved "using a cluster of PlayStation 3 game consoles in 2009"
([Bos et al.](https://www.microsoft.com/en-us/research/?p=186889)).

**Why that doesn't threaten secp256k1 (our arithmetic):** rho on a 256-bit group needs
about 2^128 point additions ([security bits](../glossary/ecdlp-and-security-bits.md)).
At 2^70 operations a second, about the scale of the whole Bitcoin mining network's hash
rate (and a point addition costs far more than a hash), that is 2^58 seconds, around 9
billion years.

**The caveat:** if the rumored Dec 2026 classical attack runs in about the cube root of
the group order, a 256-bit curve drops to about 85 bits
([John D. Cook](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)), and 2^85
operations at the same rate would take hours, not eons. That rate of point operations is
generous: ajtowns estimates a 2^85 attack at about a year on a million 256-core, 5 GHz
machines, while P-384 and P-521 would stay far out of reach, and notes storage could be
the real limit ([Delving 3975](https://delvingbitcoin.org/t/what-does-an-ecc-break-involve-in-engineering-terms/3975)). The cube-root claim itself is unconfirmed
([the reported attack](../questions/what-was-the-reported-ec-attack.md)). Quantum
attacks (Shor) are a separate threat that no classical ASIC changes.
