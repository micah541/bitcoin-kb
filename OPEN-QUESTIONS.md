---
title: 'Open questions and unverified claims'
type: meta
summary: 'Things that are disputed, unverified or unknown as of the last check; answer these before stating them as fact.'
last_checked: 2026-12-12
---

# Open questions

1. **The attack itself:** exponent (N/3?), precomputation size, per-key vs one-time
   cost, and whether secp256k1 is affected. Nothing public. See
   [what-was-the-reported-ec-attack](questions/what-was-the-reported-ec-attack.md).
2. **Does the Dec 2026 design still exclude secp256k1?** The Delving post's own edit
   (2026-12-08) adds hybrids; some press says it drops secp256k1.
3. **Wuille's "P-521 before SHRINCS" position:** reported by Crypto Briefing via a
   TFTC post on X (2026-12-10). Not checked against Wuille's own words.
4. **Exact P-521 encoding in Bitcoin:** key and signature byte counts not yet in any
   BIP text found.
5. **Timeline:** "drafts by late January 2027" and "activation around 2028" come from
   forum shorthand and press, not a BIP.
6. **520-byte stack limit for new leaf versions:** unresolved review on bips PR #2398.
7. **Witness discount changes:** is anyone reviving the P2QRH "quitness" idea?
8. **SHRINCS numbers:** 548 / 5,777 bytes are the Aug-Dec 2026 draft; the spec repo is
   WIP and may change. Earlier figures (324, 580, ~3,900 bytes) used other parameters.
9. **Design thread posts ~20-216** not yet digested.
10. **Hashcover's leaf rules:** whether its P2MR allows secp256k1 leaves alongside
    SHRINCS is not stated on its site.
