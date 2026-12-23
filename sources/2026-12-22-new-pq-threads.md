---
title: 'Seven new Delving threads of Dec 22, 2026: Freestone, Waycover, Washstone, Quantum Parachute, migration blockspace, SIGHASH_NOFEE, hybrid PQ BOLT 8'
type: source
summary: 'Freestone (Hashstone plus an opt-in tripwire per leaf), Waycover (a stricter wallet default requiring two curves until 2029), Washstone (deliberately weak canary curves with a bounty), the Bitcoin Quantum Parachute (a dormant emergency rule set), exact blockspace bounds for migrating exposed outputs (about 500 days at 10% of blockspace), SIGHASH_NOFEE (JeremyRubin), and a hybrid post-quantum Lightning transport (roasbeef).'
last_checked: 2026-12-23
status: 'opening posts and visible replies read Dec 23; the reader''s-map thread (3972) not read'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/freestone-opt-in-tripwire-per-leaf-on-top-of-hashstone/3953
  - https://delvingbitcoin.org/t/waycover-a-stricter-p2mr-wallet-default-for-the-next-few-years/3967
  - https://delvingbitcoin.org/t/washstone-secp160k1-192k1-canary-wallets-for-pre-quantum-alignment/3942
  - https://delvingbitcoin.org/t/bitcoin-quantum-parachute-bqp-a-dormant-emergency-plan-for-the-quantum-transition/3958
  - https://delvingbitcoin.org/t/exact-blockspace-lower-bounds-for-mainnet-p2mr-migration-block-961-000-census/3951
  - https://delvingbitcoin.org/t/sighash-nofee-safer-signatures-in-a-pqai-world/3916
  - https://delvingbitcoin.org/t/hybrid-post-quantum-bolt-8/3921
related:
  - ../proposals/hashstone.md
  - ../proposals/waystone.md
  - ../questions/tripwire-controversy.md
  - 2026-12-20-new-pq-threads.md
---

# Seven new Delving threads of Dec 22, 2026

Each design and figure is the poster's own, unchecked here.

- **[Freestone](https://delvingbitcoin.org/t/freestone-opt-in-tripwire-per-leaf-on-top-of-hashstone/3953)
  (MiguelMedeiros):** "basically Hashstone plus an optional Tripwire per leaf." A leaf
  opts in when the output is made; "If that curve's trigger fires, only the leaves that
  opted in are disabled," and SHRINCS leaves are untouched. ChiliChilton asks what fires
  it and how a reserved bit avoids becoming confiscatory.
- **[Waycover](https://delvingbitcoin.org/t/waycover-a-stricter-p2mr-wallet-default-for-the-next-few-years/3967)
  (oren-z0):** a wallet default, not a fork, until Dec 31, 2029: the everyday leaf needs
  both a secp256k1 and a P-521 signature, the other leaf SHRINCS plus a curve; weaker
  setups get a warning.
- **[Washstone](https://delvingbitcoin.org/t/washstone-secp160k1-192k1-canary-wallets-for-pre-quantum-alignment/3942)
  (polus-arcticus):** add two deliberately weak curves (secp160k1, secp192k1) to tapscript
  as canaries, with a public bounty, as an early warning of a curve break. The poster says
  the drafts were AI-written and unreviewed.
- **[Bitcoin Quantum Parachute](https://delvingbitcoin.org/t/bitcoin-quantum-parachute-bqp-a-dormant-emergency-plan-for-the-quantum-transition/3958)
  (Ali.Mizani):** "a pre-written emergency rule set that stays switched off unless it
  happens." Holders pre-register a post-quantum key; after a demonstrated break,
  registered coins need it, and exposed unregistered coins are locked, not confiscated.
  First draft.
- **[Migration blockspace bounds](https://delvingbitcoin.org/t/exact-blockspace-lower-bounds-for-mainnet-p2mr-migration-block-961-000-census/3951)
  (BlockSavvy):** from the UTXO set at block 961,000, migrating exposed outputs at 10% of
  blockspace with full fee sponsorship takes at least 72,083 blocks (about 500 days);
  without sponsorship, "full unsponsored migration is infeasible."
- **[SIGHASH_NOFEE](https://delvingbitcoin.org/t/sighash-nofee-safer-signatures-in-a-pqai-world/3916)
  (JeremyRubin):** new signature types could include a flag that doesn't commit to the
  exact fee; JeremyRubin notes sipa proposed NOFEE earlier.
- **[Hybrid post-quantum BOLT 8](https://delvingbitcoin.org/t/hybrid-post-quantum-bolt-8/3921)
  (roasbeef):** Lightning's transport can use an existing post-quantum Noise design, with
  nodes identified by a hash of their hybrid key; the handshake grows from about 166 bytes
  to about 7.3 KB. ahmet-kurt points to the PQLN proposal.
