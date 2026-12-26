---
title: 'Delving threads of Dec 23, 2026: OP_UTXOEXISTS tripwire, satp521d1, Waystone in the Fog of War, Freestone signet tests, what an ECC break involves'
type: source
summary: 'JeremyRubin proposes an opt-in tripwire built from a canary coin and an OP_UTXOEXISTS check; bkeroack proposes satp521d1, a P-521 replacement with transparently derived parameters, plus Decaf448 as a middle step; 7d5x9 lays out Waystone''s premises and about 30 replies argue over secp256k1''s margin; MiguelMedeiros reports 80 signet spends across 31 Freestone leaf combinations.'
last_checked: 2026-12-26
status: 'opening posts read Dec 24; Fog of War replies skimmed; SatsScholar thread (3994) and single new posts in 3575 and 3809 not read; a reported Raspberry Pi 5 benchmark post in 3446 not found'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/implementing-opt-in-tripwire-via-utxo-existence-op-utxoexists-canary-outpoints/3995
  - https://delvingbitcoin.org/t/satp521d1-a-transparently-generated-replacement-for-p-521-in-hashstone-and-waystone/3997
  - https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980
  - https://delvingbitcoin.org/t/freestone-opt-in-tripwire-per-leaf-on-top-of-hashstone/3953
  - https://delvingbitcoin.org/t/what-does-an-ecc-break-involve-in-engineering-terms/3975
related:
  - ../proposals/hashstone.md
  - ../proposals/waystone.md
  - ../glossary/p-521.md
  - ../basics/could-the-curves-be-rigged.md
  - 2026-12-22-new-pq-threads.md
---

# Delving threads of Dec 23, 2026

Each design and figure is the poster's own, unchecked here.

- **[Opt-in tripwire via UTXO existence](https://delvingbitcoin.org/t/implementing-opt-in-tripwire-via-utxo-existence-op-utxoexists-canary-outpoints/3995)
  (JeremyRubin):** a public "canary" coin locked to a key nobody knows the private key of
  (a NUMS point). A leaf that wants a tripwire checks, with a new OP_UTXOEXISTS opcode,
  that the canary is still unspent before its normal signature check. If someone breaks
  the curve and sweeps the canary, those leaves stop working and the owner falls back to a
  post-quantum leaf. No extra consensus state beyond the UTXO set. Replies (Dec 24 to 26):
  ajtowns prefers his SCRAM design, which puts the reference in an OP_RETURN;
  jonathanbulkeley notes an opt-in check can't protect coins that already exist;
  moonsettler prefers a targeted unvault flow with clawback to a post-quantum vault,
  since it "doesn't rely on weird assumptions about what the attacker does"; josh
  suggests a version-bit rule; 0300dbdd1b worries that validity which can flip back is
  non-monotonic and prefers spending a revocation token.
- **[satp521d1](https://delvingbitcoin.org/t/satp521d1-a-transparently-generated-replacement-for-p-521-in-hashstone-and-waystone/3997)
  (bkeroack):** y² = x³ − 3x + 167884 over p = 2^521 − 1, keeping P-521's field and a = −3,
  with b the smallest positive integer for which "both the curve and its quadratic twist
  have prime order" (anyone can rerun the search; it matches the Bos–Costello–Longa–Naehrig
  NUMS method). Aimed at the seed-provenance worry about NIST curves
  ([could the curves be rigged?](../basics/could-the-curves-be-rigged.md)). Also proposes
  Decaf448 as a middle step: about 2^223 security, 56-byte keys, 112-byte signatures.
- **[Waystone in the Fog of War](https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980)
  (7d5x9):** Waystone assumes "a sudden and significant reduction in secp256k1's security is
  sufficiently plausible"; grant that and its design is coherent. Replies (skimmed) argue
  over new-code risk versus libsecp256k1's track record (AdamISZ), consensus limits on
  script (moonsettler), and what counts as a break (shinobi: a definitive break below 80
  bits would end the case for keeping secp256k1). Posts 21 to 41 (Dec 23 to 24, skimmed
  via [page 2](https://delvingbitcoin.org/t/waystone-in-the-fog-of-war/3980?page=2)): dplusplus1024 counts anything under 112 bits as broken;
  AntoineP (37) frames the migration as "a bet between the security of secp256k1 versus
  that of secp521r1"; Specter1 (38) doubts requiring secp256k1 alongside P-521 adds much
  and floats a "manual tripwire," a fully specified soft fork activated only on conclusive
  evidence of a practical break.
- **[Freestone signet tests](https://delvingbitcoin.org/t/freestone-opt-in-tripwire-per-leaf-on-top-of-hashstone/3953)
  (MiguelMedeiros):** on a signet running Hashstone, five leaf types (secp256k1 and P-521,
  each with or without a tripwire marker, and SHRINCS) give 31 nonempty sets; "80 spends,
  all confirmed," and all eight altered spends were rejected. The tripwire itself wasn't
  tested ("nothing here shows a leaf being closed"), and if both triggers fired, three of
  the sets would have no spendable leaf, which consensus can't detect from the address.
- **[What does an ECC break involve in engineering terms?](https://delvingbitcoin.org/t/what-does-an-ecc-break-involve-in-engineering-terms/3975)
  (ajtowns):** treats 2^128 operations as "good enough" and below about 2^96.5 (roughly
  the sha256d hashes Bitcoin has done) as "completely useless." A classical break to 2^85
  might take about a year on a million 256-core, 5 GHz machines, with storage a possible
  limit; for quantum it cites about 1,450 logical qubits and 40M Toffoli gates for
  secp256k1, roughly 700k physical qubits. Conclusion: 256-bit ECC is "far below the
  security threshold we would want," while 384- and 521-bit curves stay fine classically.
  Replies: noego doubts P-256 itself was broken and suggests the reported "weaker" curves
  may be pairing-friendly or binary-field ones.
