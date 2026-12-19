---
title: 'Chrome is dropping P-256 CA keys. Does leaving secp256k1 out mean it is fine?'
type: basic
asked_as: 'Google made an announcement a couple weeks ago that they were deprecating P 256 and moving forward March 2027 to be their target date for eliminating it ... the fact that they didn''t mention the SCCP25K1 curve is that because they don''t use it or mention it because maybe it shouldn''t be hinted it''s fine'
summary: 'No. Chrome never trusted secp256k1 for website certificates (the CA/Browser Forum rules list only RSA and the NIST curves P-256, P-384 and P-521), so there was nothing to switch off. Google gives no technical reason beyond "increased urgency" and post-quantum plans, and asks for CNSA 1.0 CAs, which means P-384 or RSA-3072. Whatever the reason, it is a move away from 256-bit curves, and secp256k1 is a 256-bit curve.'
last_checked: 2026-12-19
confidence: medium
sources:
  - https://blog.google/security/keeping-https-connections-safe-in-chrome/
  - https://www.privacyguides.org/news/2026/12/04/chrome-announces-it-will-no-longer-trust-p-256-ca-keys-by-march-2027/
  - https://cabforum.org/working-groups/server/baseline-requirements/certificate-contents/
  - https://googlechrome.github.io/chromerootprogram/crp/policy
related:
  - ../glossary/secp256k1.md
  - ../glossary/p-521.md
  - ../questions/does-p521-buy-time.md
  - ../questions/what-was-the-reported-ec-attack.md
  - ../sources/2026-12-05-ai-lab-statement-and-nsa-advisory.md
---

# Chrome is dropping P-256 CA keys. Does leaving secp256k1 out mean it is fine?

No. Google doesn't mention secp256k1 because web certificates never used it, so there
was nothing to drop.

## What Google announced

On Dec 3, 2026 Google said Chrome will "stop trusting Certification Authority (CA) keys
using ECDSA P-256 (secp256r1)" that chain to its root store, with full-page warnings from
March 15, 2027 ([Google](https://blog.google/security/keeping-https-connections-safe-in-chrome/)).
Replacement certificates should come from a CA that is "ideally" CNSA 1.0 compliant.
The post names no other curve. Its stated reasons are to "reflect increased urgency" and
its post-quantum plans; it doesn't say what the urgency is. Coverage notes that it
followed the NSA's Dec 2 advisory, which cited AI labs' disclosed findings
([Privacy Guides](https://www.privacyguides.org/news/2026/12/04/chrome-announces-it-will-no-longer-trust-p-256-ca-keys-by-march-2027/)).

## Why secp256k1 isn't mentioned

The CA/Browser Forum rules that Chrome's root program builds on list RSA and "Elliptic
Curve using NIST P-256, P-384, or P-521" for CA keys
([CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/certificate-contents/);
[Chrome Root Program policy](https://googlechrome.github.io/chromerootprogram/crp/policy)
defers to those rules). secp256k1 is not on the list, so no trusted website certificate
uses it. Its absence from the announcement says nothing about its safety.

## Does the move hint at anything for secp256k1? (our reading)

- CNSA 1.0 public-key algorithms are RSA-3072 and P-384, and the NSA advisory points PKI
  roots to the same ([digest](../sources/2026-12-05-ai-lab-statement-and-nsa-advisory.md)).
  So in practice Google is moving from a 256-bit curve to a 384-bit curve or RSA.
- If the worry were only quantum computers, P-384 wouldn't help much, since Shor's
  algorithm breaks it about as easily. Keeping P-384 fits better with a worry about a
  classical attack that hurts 256-bit curves most, which is how Filippo Valsorda read
  the NSA advisory ([digest](../sources/2026-12-05-ai-lab-statement-and-nsa-advisory.md);
  see [the reported attack](../questions/what-was-the-reported-ec-attack.md)). Google
  doesn't say this, so treat it as inference.
- Either way, secp256k1 is a 256-bit curve, so it falls in the same group as P-256. The
  one known difference, its GLV endomorphism, gives an attacker a small speed-up, not
  protection ([Koblitz endomorphism](../glossary/koblitz-curve-endomorphism.md)).
