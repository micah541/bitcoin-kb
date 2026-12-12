---
title: 'AI-lab joint statement and NSA advisory (Dec 1-5, 2026)'
type: source
summary: 'What the Anthropic/OpenAI statement and the NSA advisory actually say, versus how commentators (Valsorda, Madden, Cook) interpret them.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://www.anthropic.com/news/joint-statement-cryptography
  - https://openai.com/index/joint-statement-post-quantum-cryptography/
  - https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
  - https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF
  - https://words.filippo.io/nsa-advisory/
  - https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/
  - https://www.johndcook.com/blog/2026/12/05/dlp-attack/
related:
  - ../questions/what-was-the-reported-ec-attack.md
---

# Digest: the statements

**NSA advisory (dated 2026-12-01, press release 12-02):** accelerate PQC; inventory
algorithms not approved under CNSA 1.0/2.0; ML-KEM and ML-DSA at the largest
parameter sets; X25519MLKEM768 for hybrid key exchange; RSA-3072 or P-384 for PKI
roots, RSA-2048 legacy.

**Anthropic / OpenAI (2026-12-05):** "found weaknesses in some of the cryptography
that protects the internet"; "do not affect NIST's post-quantum standards"; "aren't
an immediate threat to the public." Commit to migrating their own systems by H1 2027;
restricting access to the findings and not publishing methods. No curve, algorithm or
cost named.

**Interpretations:**

- Filippo Valsorda (12-02, reaffirmed 12-04): classical attack on 256-bit curves
  (P-256, Ed25519, X25519); P-384 and RSA OK as interim.
- Neil Madden (12-04): evidence thin; Menezes suggests a cube-root attack; raise to
  384+ bits as a stopgap; continue PQ migration with hybrids.
- John D. Cook (12-05): N/2 to N/3 speculation; 256-bit ECC ~85 bits; cost guesses
  $10M-$1B.
