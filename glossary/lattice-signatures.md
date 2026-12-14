---
title: 'Lattice signatures (ML-DSA, Falcon)'
type: glossary
summary: 'NIST''s lattice-based post-quantum signatures; smaller than hash-based ones but with newer assumptions, and mostly set aside in the Dec 2026 Bitcoin design.'
last_checked: 2026-12-14
confidence: medium
sources:
  - https://csrc.nist.gov/pubs/fips/204/final
  - https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446
related:
  - ../sources/2026-11-30-anthropic-lattice-papers.md
  - hash-based-signatures.md
---

# Lattice signatures

- **ML-DSA** (Dilithium, [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)). ML-DSA-44: public key 1,312 bytes, signature
  2,420 bytes. ML-DSA-65: 1,952 / 3,309.
- **FN-DSA / Falcon-512:** public key 897 bytes, signature about 666 bytes (variable).
  Smallest NIST option, but signing needs careful floating-point arithmetic.

On-chain ([AntPower, Delving, 2026-12-09](https://delvingbitcoin.org/t/empirical-block-space-latency-benchmarks-for-post-quantum-signatures-under-bip-360-depth-1-p2mr-reproducible-offline-rust-cli/3446), weight model): 1-in-2-out P2MR spend with
ML-DSA-44 is about 3,776 witness bytes, ~925 tx per block; Falcon-512 about 1,607
witness bytes, ~1,855 tx per block.

**Why the Dec 2026 design passed on them:** it considered and rejected ML-DSA partly
over the longevity of lattice parameters, preferring SHRINCS because it adds no
assumption beyond SHA-256. The [AI-lab statement (2026-12-05)](https://www.anthropic.com/news/joint-statement-cryptography) says the new findings
"do not affect NIST's post-quantum standards", and [Filippo Valsorda](https://words.filippo.io/nsa-advisory/) reads an
earlier lattice result as theoretical. [Neil Madden](https://neilmadden.blog/2026/12/04/is-elliptic-curve-crypto-broken/) still warns against rushing to
pure post-quantum schemes because some have seen recent attacks.

**Anthropic's Nov 30 lattice papers:** a "galactic" quantum algorithm for structured
lattices that Anthropic says is "not practical for the parameter sets of ML-KEM and
ML-DSA," plus three results that strengthen unstructured lattices. ML-DSA and Falcon are
both structured, so the good news doesn't carry over to them
([our page](../sources/2026-11-30-anthropic-lattice-papers.md)).

**HAWK** (lattice isomorphism based, smaller than Falcon) was withdrawn from NIST's
additional round on 2026-07-29 after an Anthropic AI-assisted attack halved its
lattice-reduction dimension; see [what-happened-to-hawk](../questions/what-happened-to-hawk.md).

Lattice schemes remain live in other proposals (ML-DSA-65 P2MR leaf draft, bips
PR #2398; Hunter Beast's earlier P2QRH included Falcon).
