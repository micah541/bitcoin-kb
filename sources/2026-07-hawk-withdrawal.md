---
title: 'HAWK attack and withdrawal (Jul 28-30, 2026)'
type: source
summary: 'Digest of Anthropic''s HAWK key-recovery paper, the HAWK team''s withdrawal from NIST, and the pqc-forum replies including the SQIsign isogeny question.'
last_checked: 2026-12-12
confidence: high
sources:
  - https://www.anthropic.com/research/discovering-cryptographic-weaknesses
  - https://www.anthropic.com/document/hawk_key_recovery.pdf
  - https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ
  - https://www.postquantumsecurity.org/publications/ai_pqc_signature.html
related:
  - ../questions/what-happened-to-hawk.md
---

# Digest: HAWK withdrawal

- **2026-07-28, [Anthropic Frontier Red Team](https://www.anthropic.com/research/discovering-cryptographic-weaknesses):**
  Claude Mythos Preview plus one researcher found "a specific, previously unexploited
  symmetry called a nontrivial automorphism in the lattice used by HAWK"; HAWK-256 cost
  2^64 to 2^38; "a faster exponential time attack ... does not run in polynomial time";
  "specific to HAWK."
- **[Paper](https://www.anthropic.com/document/hawk_key_recovery.pdf)** (Straznickas and
  Weis): reduction to SVP in dimension n/2 + 1 via τ: ζ ↦ −ζ; HAWK-512 at most 2^108,
  HAWK-1024 at most 2^182; does not transfer to Falcon.
- **2026-07-29, [pqc-forum](https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/2r2u6SbHun4/m/0_I2KOZ_CQAJ):**
  Léo Ducas for the HAWK team withdraws it. Replies: Manuel Barbosa (machine-checked
  proofs still need human checking), Dustin Moody (NIST page updated), Cong Ling (a
  "Post-AI Cryptography" era; AI overtook his team's dimension-halving work), Daniel Apon
  (should SQIsign withdraw, citing ePrint 2026/1486), Watson Ladd and John Mattsson
  (SQIsign impact unclear).
- **Secondary summary:** [postquantumsecurity.org](https://www.postquantumsecurity.org/publications/ai_pqc_signature.html).
