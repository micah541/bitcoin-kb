---
title: 'What is index calculus, and can it solve elliptic curves "all at once"?'
type: basic
asked_as: 'I heard there''s this thing called index calculus in which you could basically solve an elliptic curve all at once'
summary: 'Index calculus is a discrete-log method for finite-field groups: build a factor base of "small" elements, collect relations, solve for their logs once, then reuse that work for every later log in the group (how Logjam broke many 512-bit Diffie-Hellman connections from one precomputation). For elliptic curves over prime fields like secp256k1 and P-521 there is no accepted index calculus attack; it works only for some curves over extension fields. A 2012 Bernstein-Lange precomputation trick and several unverified 2026 preprints are the nearest things.'
last_checked: 2026-12-19
confidence: medium
sources:
  - https://weakdh.org/
  - https://ia.cr/2015/1022
  - https://eprint.iacr.org/2012/458
  - https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/
related:
  - ../questions/what-happened-to-genus-2-and-3-curves.md
  - ../questions/what-was-the-reported-ec-attack.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../glossary/secp256k1.md
---

# What is index calculus?

The "all at once" idea is real, but for finite-field groups, not for the curves Bitcoin
uses.

## How it works

Pick a "factor base" of small elements, collect relations by factoring, and solve for
the logs of the base with linear algebra. That precomputation depends only on the group,
so it can be reused for every later discrete log in it. The Logjam attack used this: the
first step "is dependent only on this prime," and "after this first step, an attacker
can quickly break individual connections"; the authors did it for the most common
512-bit TLS prime ([weakdh.org](https://weakdh.org/)).

## Why it doesn't carry over to secp256k1

On a curve over a prime field there is no good notion of a "small" point, so no factor
base. Galbraith and Gaudry's survey: "elliptic curves over prime fields remain
unaffected by index calculus algorithms"; Semaev's summation-polynomial method works
only for "some elliptic curves over extension fields," and Pollard rho, at about the
square root of the group order, "is the method used to solve all large-scale ECDLP
computations" ([Galbraith and Gaudry](https://ia.cr/2015/1022), sections 5 and 6.3).
secp256k1 and P-521 are prime-field curves.

## The nearest things

- **Precomputation for rho:** Bernstein and Lange show a table built with about
  l^(2/3) work lets each later log in a group of order l take about l^(1/3)
  ([ePrint 2012/458](https://eprint.iacr.org/2012/458)). For a 256-bit group that table
  costs more than breaking one key directly, so it is not a shortcut for one attacker,
  though it is a kind of "all at once."
- **2026 preprints:** three groups have posted unverified index-calculus-style claims of
  subexponential ECDLP over prime fields, with crossovers their own authors put far
  above deployed sizes, and a Dec 16 Delving post adds an L-half-time claim
  ([genus 2 and 3 page](../questions/what-happened-to-genus-2-and-3-curves.md#does-any-of-this-bear-on-secp256k1-or-the-2026-attack);
  [reported attack](../questions/what-was-the-reported-ec-attack.md)).
- **Quantum:** none of this bears on Shor's algorithm, which breaks any curve of this
  size and is what drives Waystone and Hashcover.
