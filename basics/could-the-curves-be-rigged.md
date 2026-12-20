---
title: 'Could the curves have been rigged? What would a planted weakness look like?'
type: basic
asked_as: 'OK, so the problem is always going to be what is the isomorphism and there''s almost no way to figure that out so if someone was you know the NSA or whoever was trying to rig this ahead of time is there any idea what they would be looking for about the prime number, which wouldn''t be visible to everybody else'
summary: 'There is one documented NSA precedent for a planted constant in elliptic-curve crypto: Dual_EC_DRBG, a random number generator whose constants let whoever chose them predict its output. It was never a signature curve. For curves, every publicly known weakness (anomalous curves, small embedding degree, group orders with small factors) is easy for anyone to test, so a secret rig would need a large class of weak curves still unknown to outsiders; Koblitz and Menezes called that "highly implausible." The NIST P-curves came from unexplained hash seeds, so their designers had room to search; secp256k1''s parameters leave almost no room (SafeCurves calls it "somewhat rigid"). For the prime itself, hidden trapdoors are known for finite-field Diffie-Hellman primes, not for elliptic curves.'
last_checked: 2026-12-14
confidence: medium
sources:
  - https://www.ethanheilman.com/x/12/index.html
  - https://eprint.iacr.org/2015/1018
  - https://safecurves.cr.yp.to/rigid.html
  - https://safecurves.cr.yp.to/
  - https://eprint.iacr.org/2016/961
related:
  - ../sources/2026-12-19-bitcoinmath-pr10-50-shields.md
  - ../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md
  - ../glossary/secp256k1.md
  - ../glossary/p-521.md
  - ../glossary/nums-point.md
  - ../questions/why-p-1-mod-3-matters.md
  - ../questions/what-was-the-reported-ec-attack.md
---

# Could the curves have been rigged?

**Short answer:** there is a real precedent for the NSA planting a constant, but not in a
signature curve. For curves, the known weaknesses are all things anyone can check, so a
rigger would need a secret class of weak curves, and the experts who looked think that is
unlikely. secp256k1 leaves its designers much less room to have done it than the NIST
curves do.

## The precedent: Dual_EC_DRBG

- Dual_EC_DRBG was an NSA-designed random number generator built from two elliptic-curve
  points. Ethan Heilman's timeline of NSA backdoors says the NSA could predict its output
  "if the NSA selected the internal constants carefully," quotes Bruce Schneier ("If you
  know the secret numbers, you can completely break any instantiation of Dual_EC_DRBG"),
  and reports that the NSA paid RSA $10 million to make it a default
  ([Heilman, "A Brief History of NSA Backdoors," 2013, edited 2024](https://www.ethanheilman.com/x/12/index.html)).
  The same timeline covers older cases: Crypto AG machines, the cut of DES to 56-bit keys,
  the Clipper chip, Lotus Notes and others.
- What made it work: the generator uses two points P and Q, and anyone who knows a
  secret k with Q = kP can predict its output. Koblitz and Menezes explain this, and note
  separately that in two decades "no one has found a way that a back door could be
  inserted in DSA (or ECDSA)," the signature schemes
  ([ePrint 2015/1018](https://eprint.iacr.org/2015/1018), §2;
  [our summary](../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md)).
- Bitcoin uses the same defence for its tripwire point: a "nothing up my sleeve" point
  derived from a hash, so nobody knows its discrete log ([our page](../glossary/nums-point.md)).

## What a rigger would look for

Known weak curve classes, all public and easy to test for (our summary of standard
results, consistent with Koblitz and Menezes §3.1 and the SafeCurves criteria):

- **Group order equal to p ("anomalous" curves):** the discrete log becomes easy.
- **Small embedding degree:** a pairing moves the problem into a finite field, where
  discrete logs are much easier ("transfer" in
  [SafeCurves](https://safecurves.cr.yp.to/)).
- **Group order with only small prime factors:** the problem splits into small pieces.

secp256k1, P-256 and P-384 all pass these checks on SafeCurves (its "rho" and "transfer"
columns). So a rig would need a weakness **outsiders don't know about**. Koblitz and
Menezes estimate that for the NSA to land on such a curve by trying seeds, its secret
class of weak curves would have to be enormous (around 2^209 curves at 256 bits) and
still undiscovered decades later, which they call "highly implausible" (§3.1). Their
Remark 1 records a cleverer route suggested by Bernstein and Lange that needs a smaller
secret class (about 2^61 weak curves) and about 2^70 curves searched; Koblitz and Menezes
still treat it as a hypothetical, not evidence.

**About the prime specifically:** for elliptic curves over prime fields, no attack is
known that uses the special form of p; Koblitz and Menezes note that "no new classes of
weak elliptic curves have been discovered since 1997" for prime fields (§3.1). The place
where a hidden prime trapdoor *is* known is ordinary finite-field Diffie-Hellman: Fried,
Gaudry, Heninger and Thomé built a 1024-bit prime that "looks random" but is "trapdoored
in such a way that the special number field sieve can be used," and argue outsiders
likely can't detect it ([ePrint 2016/961](https://eprint.iacr.org/2016/961), Eurocrypt
2017). Nothing like that is known for elliptic curves.

## How much room did the designers have?

SafeCurves rates curves by how fully their parameters are explained
([rigidity page](https://safecurves.cr.yp.to/rigid.html)):

| Curve | Rating | Why |
|---|---|---|
| secp256k1 (Bitcoin) | "somewhat rigid" | prime and coefficients not fully explained but "might be minimal"; little room to choose |
| NIST P-256, P-384 | "manipulatable" | coefficients "generated by hashing the unexplained seed," so a designer could try many seeds |
| NIST P-521 | not rated by SafeCurves | Koblitz and Menezes say all five NIST prime curves came from hashed seeds (§3.1); its prime 2^521 − 1 is fully explained |

secp256k1 is y² = x³ + 7 over p = 2²⁵⁶ − 2³² − 977
([our page](../questions/why-p-1-mod-3-matters.md)). It fails SafeCurves' "disc" (CM)
check because it has the special structure that gives the fast GLV endomorphism. That
structure is public, not hidden; the known attack gain from it is only about √6, though
some argue it could matter more if the rumoured 2026 attack exploits structure
([our page](../questions/why-p-1-mod-3-matters.md)).

## How this ties to the 2026 debate

- If the rumoured attack is real, the evidence so far points to a new general method,
  not a planted constant ([our page](../questions/what-was-the-reported-ec-attack.md)).
- The P-521 in the Dec 7 design is a seeded NIST curve, so people who distrust NSA-made
  curves have one more reason to want secp256k1 or a hash-based path alongside it
  ([our page](../glossary/p-521.md)). That is our reading; we have not seen it argued
  this way in the December threads.
