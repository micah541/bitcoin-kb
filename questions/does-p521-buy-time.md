---
title: 'Does moving to P-521 buy a decade, or only months?'
type: question
summary: 'Depends entirely on the unpublished attack; under the rumored N/3 model P-521 keeps ~174 bits (comfortable), but if the attack scales worse than that, nobody can say, and it is never quantum safe.'
last_checked: 2026-12-12
confidence: low
sources:
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217
  - https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/
  - https://www.johndcook.com/blog/2026/12/05/dlp-attack/
related:
  - ../basics/does-chrome-dropping-p256-say-anything-about-secp256k1.md
  - ../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md
  - ../glossary/p-521.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../proposals/sjors-urgent-p2mr-ec-leaves.md
---

# Does P-521 buy time?

**This is the question sjors [asked on Delving (2026-12-12)](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588), and it is open.**

**If the attack is the rumored ~N/3:** P-521 drops from ~260 to ~174 bits; P-384 to
128 bits. Both would be safe for a long time against classical attackers (our
arithmetic from the N/3 model; [Madden](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/) says the same for P-384 and Ed448).

**If the attack is a structural break of EC discrete log that gets worse with size
more slowly than N/3**, bigger curves could fall soon after. Nobody outside the labs
can rule this out. [sjors](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338/217): if a bigger curve only lasts about a year, "it isn't worth
the engineering effort" and Bitcoin should go straight to SHRINCS.

**Signals people read:** the [NSA](https://words.filippo.io/nsa-advisory/) recommends P-384 for interim PKI; [pinheadmz](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588): "The
only entity that knows precisely how extensive the break is, recommends P521" (his
reading). Neil Madden recommends P-384 or Ed448 over P-521 for speed.

**Always true:** P-521 is not post-quantum. Proposals that use it pair it with a
SHRINCS path or plan a later post-quantum fork. [shinobi](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588): an output type without a
real PQ scheme adds little beyond a higher attack cost.

**Background:** the same n^(1/3) logic is why the NSA's 2015 move from P-256 to P-384
looked suspicious to Koblitz and Menezes ([our summary](../sources/2015-koblitz-menezes-riddle-wrapped-in-an-enigma.md)).
