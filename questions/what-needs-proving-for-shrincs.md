---
title: 'What needs to be proved in Lean for SHRINCS, and what is done?'
type: question
summary: 'Six layers: spec correctness, code matching spec, cost bounds, never reusing a stateful leaf, a forgery reduction in the (quantum) random oracle model, and concrete bit security. Spec correctness, codecs, cost bounds and wallet-state safety are claimed proved in Lean (lean-SHRINCS, Dec 12, 2026); btcd Go code is being proved against a Lean spec (btclean); the full ROM/QROM forgery reduction is still open. The shrincspl.us challenge asks for new Lean-certified stateless schemes.'
last_checked: 2026-12-12
status: 'active; claims are the authors'' own, not independently checked'
confidence: medium
sources:
  - https://github.com/SHRINCS/shrincs-bip/issues/169
  - https://github.com/Roasbeef/btclean/issues/47
  - https://github.com/Layr-Labs/shrincs.golf
  - https://www.yukon.org/shrincspl-us
  - https://groups.google.com/g/bitcoindev/c/IE697Bd0zks
  - https://eprint.iacr.org/2026/2626
  - https://hackmd.io/@goatresearch/HkOe6kduGl
  - https://blog.blockstream.com/op_checkshrincs-a-hash-based-signature-opcode-for-post-quantum-bitcoin/
related:
  - ../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md
  - ../sources/2026-12-shrincs-review.md
  - ../proposals/shrincs-bip.md
  - ../glossary/shrincs.md
  - ../glossary/stateful-vs-stateless.md
  - ../glossary/sphincs-plus-slh-dsa.md
  - what-does-stateless-mean.md
---

# What needs to be proved for SHRINCS security?

> **Update, Dec 22, 2026:** Anthropic's crypto-notes include a Lean-checked random-oracle and quantum-random-oracle proof of multi-key strong unforgeability for SHRINCS (about 2^127 classical and 2^61.7 quantum queries over 2^27 keys), with deterministic signing and no one-time-key reuse assumed, and nothing proved about SHA-256 itself; see [our page](../sources/2026-12-22-anthropic-crypto-notes-bitcoin-upgrade.md). This partly fills the forgery-reduction layer below.

**Short answer:** "SHRINCS is secure" splits into six separate claims. Most of the
engineering layers now have Lean proofs claimed by their authors. The core cryptographic
claim, that forging a signature is as hard as breaking SHA-256 in a stated model, is still
open in Lean and is listed as TODO in the draft BIP itself
([HackMD walkthrough](https://hackmd.io/@goatresearch/HkOe6kduGl)).

## The six layers

| Layer | What it means | Status (Dec 12, 2026) |
|---|---|---|
| 1. Spec correctness | Anything honestly signed verifies, on both paths (stateful FXMSS, stateless SLH-DSA) | Claimed proved ([lean-SHRINCS](https://github.com/SHRINCS/shrincs-bip/issues/169)) |
| 2. Code matches spec | A real implementation computes exactly what the spec says | Python verifier: claimed proved (lean-SHRINCS). btcd Go code: verify proved, keygen/sign/leaf selection marked done ([btclean #47](https://github.com/Roasbeef/btclean/issues/47)) |
| 3. Cost bounds | Verification never exceeds the SHA-256 compression budget the BIP states, which matters for consensus | Claimed proved, matching the BIP's ranges (lean-SHRINCS) |
| 4. State safety | A wallet never signs twice with the same one-time leaf, even across crashes | Claimed proved for a wallet model and a monotonic-counter TPM adapter (lean-SHRINCS) |
| 5. Forgery reduction | Forging is as hard as finding collisions or preimages for the hash, in the random oracle model (ROM) and the quantum ROM (QROM) | **Open.** Partial ROM progress; the full adaptive multi-key QROM reduction is not done |
| 6. Concrete bit security | Plugging the BIP's parameters into layer 5 gives about 128 bits | Pen-and-paper and Lean work exists for standard XMSS and SLH-DSA-128s, not yet SHRINCS's exact parameters ([Kudinov–Wagner–Wambsgans](https://eprint.iacr.org/2026/2626)) |

What Lean can never prove: that SHA-256 itself behaves like a random function. That stays
an explicit assumption, and lean-SHRINCS keeps "the concrete SHA-256 step" as a stated
premise ([issue #169](https://github.com/SHRINCS/shrincs-bip/issues/169)).

## The efforts

- **lean-SHRINCS** (GitHub user bitccoli), announced in
  [shrincs-bip issue #169](https://github.com/SHRINCS/shrincs-bip/issues/169) on
  2026-12-12; code at [bitccoli/lean-SHRINCS](https://github.com/bitccoli/lean-SHRINCS).
  The author says: core Lean 4.36.0, no Mathlib, "0 sorry, 0 custom axioms," about 44k
  lines and 1,940+ theorems. Claimed done: byte-level keygen, both signing paths and the
  combined sign/verify; exact round-trips of both wire formats; cost bounds including 240
  WOTS+C chain steps; leaf reservation across crash and restart; collision/preimage
  binding of hash inputs and a WOTS+C grinding failure bound below 2^-1450; Python
  conformance. Open, per its coverage tracker: two remaining ROM phases to close all 14
  classical profiles, and the full adaptive multi-key QROM forgery reduction.
  Status on the BIP repo: backlog, no maintainer response yet. **We have not checked the
  build**, and could not read the repository README (fetch limit).
- **btclean** (Roasbeef; a fork of ProofOfKeags/btc-verified) proves btcd's Go code
  against a Lean spec. [Issue #47](https://github.com/Roasbeef/btclean/issues/47)
  (2026-12-08) asked for keygen, signing and leaf selection after verify was proved in
  PR #45. It was closed as done via PR #52 the same day, but the issue noted signing was
  blocked on HMAC-based functions missing from the Go snapshot, and we have not seen PR
  #52's contents.
- **Kudinov, Wagner, Wambsgans, "The Exact Bit Security of Hash-Based Signatures"**
  ([ePrint 2026/2626](https://eprint.iacr.org/2026/2626), Oct 2026). Kudinov is a SHRINCS
  BIP author. ROM strong-unforgeability bounds for two 128-bit XMSS instances and
  SLH-DSA-128s: about 127 bits, 122 under the most conservative accounting, with the
  analysis done in Lean 4. This is the closest thing to layers 5 and 6, but it does not
  cover SHRINCS's custom parameters.

## Spec problems the Lean work turned up

From [issue #169](https://github.com/SHRINCS/shrincs-bip/issues/169), the author's claims:

- The grinding hash's byte framing differs between the Rocq/C spec (4 zero bytes before
  the counter) and the BIP draft (8), so the two sets of test vectors disagree.
- A public seed of all zeros creates a domain-separation edge case, worth a formal 2^-128
  term.

This is the practical payoff of formalization: mismatches between documents surface
before any code ships.

## The shrincspl.us challenge

Also called shrincs.golf. Not to be confused with
[shrincs.review](../sources/2026-12-shrincs-review.md), the open review that asks people to
bring their agents to review SHRINCS itself.

- It is hosted on the Yukon platform (copyright Eigen Labs), with Blockstream listed as a
  collaborator ([challenge page](https://www.yukon.org/shrincspl-us)).
- The goal: "Minimize signature bytes, breaking ties by total program bytes" for a
  "Lean-certified stateless post-quantum signature scheme designed for Bitcoin," within
  keygen/signing and verification cost ceilings.
- Submissions are three RISC-V (RV64IM) programs (keygen, sign, verify) plus Lean exports
  proving "security and resource bounds." The repo includes instructions for coding agents
  ([Layr-Labs/shrincs.golf](https://github.com/Layr-Labs/shrincs.golf)).
- We could not read its RULES.md, so the exact theorems required (which security model,
  which bound) are **not confirmed here**.
- This is **not** SHRINCS itself. Jonas Nick says the BIP authors "are not planning to
  replace its stateless path with an entirely new scheme"; the challenge explores future
  designs. One entrant's scheme reportedly has signatures of about 2.8 KB, about 36% of
  SLH-DSA's size ([bitcoin-dev, 2026-12-06](https://groups.google.com/g/bitcoindev/c/IE697Bd0zks)).

## How someone can contribute

0. **Review, not proofs:** [shrincs.review](https://shrincs.review) is a separate, open,
   agent-assisted review that files findings as public PRs; see
   [2026-12-shrincs-review](../sources/2026-12-shrincs-review.md).

1. **Close layer 5:** the open ROM phases and the QROM reduction in lean-SHRINCS's
   coverage tracker. This is the mathematically hardest piece.
2. **Close layer 6:** carry the Kudinov–Wagner–Wambsgans bounds over to SHRINCS's
   parameters (FXMSS with WOTS+C, and the custom SLH-DSA set).
3. **Independent review:** rebuild lean-SHRINCS and audit its axioms, and get the BIP
   authors to answer issue #169 and settle the grinding-hash framing.
4. **Code against spec:** extend btclean, or do the same for Bitcoin Core's C++ once
   SHRINCS code lands there.
5. **The golf challenge:** submit a stateless scheme with proofs through Yukon.

The BIP authors are asking for security review on the
[bitcoin-dev thread](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8) and the
[shrincs-bip repo](https://github.com/SHRINCS/shrincs-bip)
([HackMD](https://hackmd.io/@goatresearch/HkOe6kduGl)).
