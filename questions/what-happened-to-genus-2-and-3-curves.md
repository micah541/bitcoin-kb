---
title: 'What happened to genus 2 and genus 3 curve cryptography?'
type: question
summary: 'Koblitz proposed hyperelliptic Jacobians in 1989. Index calculus broke high genus (Gaudry 2000), double large prime methods made genus 3 weaker than its size suggests (Õ(q^{4/3}) vs q^{3/2}), Diem and Smith pushed many genus 3 curves to Õ(q), and Weil descent broke some binary-field elliptic curves by moving them to higher genus. Genus 2 still stands. None of this transfers to secp256k1, though three 2026 index-calculus preprints claim to cover both elliptic and fixed-genus hyperelliptic curves, at sizes far above practical.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://link.springer.com/doi/10.1007/BF02252872
  - https://unpaywall.org/10.1007%2F3-540-58691-1_39
  - https://link.springer.com/doi/10.1007/3-540-45539-6_2
  - https://link.springer.com/doi/10.1007/978-3-540-40061-5_5
  - https://eprint.iacr.org/2004/153
  - https://pdf.arxiv.org/abs/math/0606607
  - https://doi.org/10.1007/11792086_38
  - https://ar5iv.arxiv.org/html/0806.2995
  - https://nigelsmart.github.io/weil_descent.html
  - https://eprint.iacr.org/2012/670
  - https://research.tue.nl/en/publications/kummer-strikes-back-new-dh-speed-records/
  - https://arxiv.org/pdf/1709.03358
  - https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/644.pdf
  - https://eprint.iacr.org/2026/3187
  - https://eprint.iacr.org/2026/3145
  - https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/
related:
  - ../basics/what-is-index-calculus.md
  - ../glossary/ecdlp-and-security-bits.md
  - ../glossary/koblitz-curve-endomorphism.md
  - what-was-the-reported-ec-attack.md
  - why-p-1-mod-3-matters.md
  - is-secp256k1-affected.md
---

# What happened to genus 2 and genus 3 curve cryptography?

**Short version:** higher genus looked like a way to get the same security with a smaller
base field. Each step up in genus gives index calculus more room to work. Genus ≥ 4 fell
clearly, genus 3 lost a real fraction of its security, and genus 2 is the highest genus
still considered sound. Elliptic curves over prime fields (genus 1, including secp256k1)
were never touched by these attacks.

## Setup in one paragraph

A curve C of genus g over F_q has a Jacobian, an abelian group of size about q^g. You do
discrete-log crypto in that group, as with elliptic curves (g = 1, where the Jacobian is
the curve). Generic attacks like Pollard rho cost about the square root of the group size,
so √(q^g) = q^{g/2}. The promise was that a genus 2 curve over a 128-bit field gives a
256-bit group, so field arithmetic stays small. The catch: Jacobians have extra structure
(divisors that factor into points), and index calculus can use it.

## Timeline

1. **1989: the proposal.** Neal Koblitz suggests Jacobians of hyperelliptic curves for
   discrete-log crypto ([Hyperelliptic cryptosystems, J. Cryptology](https://link.springer.com/doi/10.1007/BF02252872)).
2. **1994: large genus falls.** Adleman, DeMarrais and Huang give a subexponential
   algorithm when the genus is large compared with log q
   ([ANTS 1994](https://unpaywall.org/10.1007%2F3-540-58691-1_39)). Enge later made a
   version of this provably subexponential (Math. Comp. 2002). This rules out large genus,
   but says little about g = 2, 3, 4.
3. **2000: Gaudry's index calculus for fixed genus.** Runs in Õ(q²) for any fixed g
   ([EUROCRYPT 2000](https://link.springer.com/doi/10.1007/3-540-45539-6_2)). Rho costs
   q^{g/2}, so index calculus wins once g > 4. Genus ≥ 5 is out.
4. **2003: Thériault's large prime variant.** Lowers the cost to Õ(q^{2−4/(2g+1)}),
   which beats rho for genus 4 and, slightly, genus 3 (q^{10/7} vs q^{3/2})
   ([ASIACRYPT 2003](https://link.springer.com/doi/10.1007/978-3-540-40061-5_5)).
5. **2004-2007: double large primes.** Gaudry, Thomé, Thériault and Diem get Õ(q^{2−2/g})
   ([ePrint 2004/153](https://eprint.iacr.org/2004/153), Math. Comp. 2007). For genus 3
   this is q^{4/3} against rho's q^{3/2}. For a group of about 2^256 (q ≈ 2^85), that is
   roughly 2^114 work instead of 2^128, ignoring log factors (our arithmetic). To keep
   128-bit security you
   need a bigger field, which erases the efficiency argument. Diem later proved the same
   bound rigorously for curves with a plane model and cyclic class group
   ([arXiv math/0606607](https://pdf.arxiv.org/abs/math/0606607)). For **genus 2** the same
   formula gives q^{1}, no better than rho, which is why genus 2 survived.
6. **2006: non-hyperelliptic genus 3 is worse.** Diem's index calculus for plane curves of
   small degree solves the problem on plane quartics (non-hyperelliptic genus 3) in Õ(q)
   ([ANTS 2006](https://doi.org/10.1007/11792086_38)). On a 2^256 group that is about 2^85
   instead of 2^128 (our arithmetic): a third of the security bits gone.
7. **2008: Smith moves hyperelliptic curves onto quartics.** Ben Smith builds explicit
   isogenies that carry the discrete log from a hyperelliptic genus 3 Jacobian to a
   non-hyperelliptic one, where Diem's Õ(q) attack applies. Under reasonable assumptions
   this works for about 18.57% of hyperelliptic genus 3 curves over a given field
   ([EUROCRYPT 2008 / J. Cryptology 2009](https://ar5iv.arxiv.org/html/0806.2995)).
   So you cannot even pick a random hyperelliptic genus 3 curve and assume Õ(q^{4/3}).
8. **1998-2004: Weil descent, the same idea used against elliptic curves.** Frey's idea,
   made concrete by Gaudry, Hess and Smart (GHS, J. Cryptology 2002): an elliptic curve over
   F_{q^n} can be mapped to a higher-genus curve over the subfield F_q, where index
   calculus may be cheaper. It breaks some curves over **binary fields of composite degree**
   and leaves prime-degree binary fields and prime fields alone. Nigel Smart's
   [Weil descent page](https://nigelsmart.github.io/weil_descent.html) lists the papers
   (Menezes–Qu, Jacobson–Menezes–Stein, Maurer–Menezes–Teske and others).

## Where genus 2 stands

- Still considered sound. Index calculus gives no asymptotic gain (see item 5), and rho
  gets only the usual small constant speedups. Bos, Costello and Miele estimate genus 2
  security alongside elliptic curves
  ([paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2014/01/644.pdf)).
- It came close to being practical for speed: Bos, Costello, Hisil and Lauter,
  "Fast cryptography in genus 2" ([ePrint 2012/670](https://eprint.iacr.org/2012/670)),
  and Bernstein, Chuengsatiansup, Lange and Schwabe, "Kummer strikes back"
  ([TU/e record](https://research.tue.nl/en/publications/kummer-strikes-back-new-dh-speed-records/)),
  set Diffie-Hellman speed records on Kummer surfaces.
- Signatures: Renes and Smith's qDSA (ASIACRYPT 2017) signs using only x-only or Kummer
  arithmetic, with a genus 2 Kummer instance
  ([arXiv 1709.03358](https://arxiv.org/pdf/1709.03358)).
- It never displaced elliptic curves in deployment: generating secure curves needs genus 2
  point counting, and it is harder to implement safely. Treat this last point as our
  summary, not a cited consensus.
- Genus 2 is also the home of the SIKE break (Castryck–Decru, ePrint 2022/975), but that
  used genus 2 isogenies as a tool against an isogeny scheme, not an attack on genus 2
  discrete logs.

## Does any of this bear on secp256k1 or the 2026 attack?

- **The classical results above: no.** secp256k1 is genus 1 over a prime field. Weil
  descent needs an extension field; the higher-genus index calculus results only beat rho
  from genus 3 up. For prime-field elliptic curves, about a decade of work
  on Semaev's summation polynomials never gave a subexponential attack
  ([postquantum.com summary, 2026-11-26](https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/)).
- **2026 preprints: unverified, not practical.** From October 2026 three groups posted
  index-calculus-style claims of subexponential ECDLP over prime fields (Ruhr University
  Bochum with Max Planck, Kaarelson, and Zhejiang University), summarized in the same
  [postquantum.com piece](https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/).
  - The Bochum paper ([ePrint 2026/3187](https://eprint.iacr.org/2026/3187), received
    2026-12-03) claims time 2^{O(b/(log b)^{1/4})} for b-bit prime fields and says the
    method also covers fixed-genus hyperelliptic Jacobians. The authors themselves say the
    crossover with rho is far above P-256 and Ed25519 sizes.
  - A critique of the Zhejiang claim ([ePrint 2026/3145](https://eprint.iacr.org/2026/3145))
    finds it slower than exhaustive search as specified and says "none of this affects any
    curve used in practice."
  - Nobody has publicly linked these preprints to the attack behind the December
    Anthropic/OpenAI statement and NSA advisory
    ([what-was-the-reported-ec-attack](what-was-the-reported-ec-attack.md)).
- **The lesson people draw**, which is opinion: every curve family above genus 2 fell to
  structure that the original proposers did not exploit. Ruffing makes the same kind of
  argument about secp256k1's endomorphism ([why-p-1-mod-3-matters](why-p-1-mod-3-matters.md)),
  and it is unverified.
