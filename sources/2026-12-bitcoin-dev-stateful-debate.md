---
title: '"Stateful signatures are the wrong tradeoff for Bitcoin" (bitcoin-dev, Dec 18 to 22, 2026)'
type: source
summary: 'Dustin Ray argues stateful hash-based signatures should not be a consensus spending path, because wallets copy and restore state silently and one reuse is unrecoverable; he points to isogeny signatures as a stateless alternative. Jonas Nick replies that stateful SHRINCS is the smallest practical post-quantum option (362 vB vs 1,562 vB for a stateless spend), that an explicit BIP spells out its state rules better than ad hoc scripts would, and that Bitcoin will not work well with SHRINCS alone.'
last_checked: 2026-12-26
status: 'read Dec 26 through Jonas Nick''s Dec 22 reply'
confidence: medium
sources:
  - https://groups.google.com/g/bitcoindev/c/4jDUWQndNT8/m/unObU3eGAAAJ
  - https://groups.google.com/g/bitcoindev
related:
  - ../glossary/stateful-vs-stateless.md
  - ../proposals/shrincs-bip.md
  - ../glossary/shrincs.md
  - 2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
---

# "Stateful signatures are the wrong tradeoff for Bitcoin"

A bitcoin-dev thread ([Google Groups](https://groups.google.com/g/bitcoindev/c/4jDUWQndNT8/m/unObU3eGAAAJ)).

- **Dustin Ray (Dec 18):** wallets routinely copy, restore or roll back state (cloned
  VMs, cloud backups), and the resulting one-time-key reuse is silent and irreversible,
  like ECDSA nonce reuse before deterministic nonces. So stateful signing shouldn't be a
  consensus spending path, even at a block-space cost; the worry is "the users who can't,
  and who won't know they needed to." (Dec 20) the objection is to a stateful path that
  becomes the cheap default; ML-DSA and Falcon are much smaller than SHRINCS, and isogeny
  signatures are a stateless option; (Dec 22) shares a paper claiming a subexponential
  quantum attack on the supersingular endomorphism ring problem, which would make
  isogeny signatures bigger.
- **Jonas Nick (Dec 19, 22):** stateful hash-based signatures are the smallest practical
  post-quantum option, so the fee pull is "inherent in the size difference": a SHRINCS
  spend is 362 vB stateful versus 1,562 vB stateless. Leaving state to Script could be less
  safe than a BIP that states its requirements. SHRINCS adds no assumption beyond SHA-256.
  ML-DSA-65 saves under 10% over stateless SHRINCS. A SHRINCS-MPC prototype made a stateless
  threshold signature in 152 seconds. Isogenies deserve attention, but not SQIsign yet.
  "I have a hard time imagining Bitcoin working well with SHRINCS alone."

## Other bitcoin-dev threads of Dec 22 to 25 (titles only, not yet read)

From the [list page](https://groups.google.com/g/bitcoindev): "Proving all post-quantum
signatures in a block with one proof"; "Hashstone - SHRINCS + P521 signatures in P2MR and
P2TR"; "Flag, Don't Freeze: A Market-Priced Taint for Quantum-Vulnerable Bitcoin";
"36- and 48-word Bitcoin wallet backups and ambiguous restores"; "Unaudited regtest
prototype: P2MR + post-quantum signature opcodes"; "The Squeezing Effect of Post-Quantum
Signatures on Bitcoin Block Capacity"; "on freezing coins and qday"; "Draft BIPs: P2QOP".
