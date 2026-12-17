---
title: 'Could a fast quantum attacker bribe miners to reorg recent spends?'
type: basic
asked_as: 'I''m talking about if the trigger transaction has not happened and the minors have not signal and someone figures out a way to do short time quantum cracking like in 2030 minutes of 20 to 30 minutes of elliptic keys from there if the public keys have to be revealed in order to spend so say a block and N, a whole bunch of public keys are revealed, and the coins are spent then someone with a good enough quantum computer could two blocks later, pay a minor 100 X the block reward to try to double spend those by going back to blocks and if some minors have hash rate at their disposal in order to go after a bribe, they might find that lucrative'
summary: 'Yes, in principle. It combines a "short exposure" quantum attack with known fork-bribery results (Liao and Katz 2017; Daian et al. 2019). BIP 360 defines short exposure as the mempool window only; a bribed reorg stretches it to recently confirmed blocks. We found no Delving or mailing-list post analysing this exact attack. The real defences are turning elliptic-curve spending off (or spending only through hash-based paths) before such a machine exists; confirmations help only against a minority of bribed hashrate.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://bips.dev/360/
  - https://www.cs.umd.edu/~jkatz/papers/whale-txs.pdf
  - https://arxiv.org/abs/1904.05234
  - https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U
  - https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/4
  - https://bips.dev/361/
  - https://arxiv.org/abs/2612.13694
related:
  - ../proposals/waystone.md
  - ../people/neha-narula.md
  - does-the-tripwire-create-reorg-risk.md
  - is-secp256k1-being-taken-away.md
  - could-satoshis-coins-be-drained.md
  - ../proposals/bip-360-p2mr.md
  - ../proposals/bip-361-legacy-sunset.md
  - ../sources/2026-12-08-khattar-et-al-on-spend-attacks.md
---

# Could a fast quantum attacker bribe miners to reorg recent spends?

> **Update, Dec 17, 2026:** sipa's revised proposal, [Waystone](../proposals/waystone.md), removes the tripwire and the expected disabling of elliptic-curve paths after push-back; an opt-in tripwire could come later as a separate leaf type. This page describes the tripwire as proposed in the Dec 7 design and earlier drafts.

**Yes, in principle, and we found no proposal that analyses this exact attack.** It joins
two known ideas: a fast "short exposure" quantum attack, and bribing miners to fork.

## The two pieces

- **Short exposure (BIP 360's term):** an attack that must work "within the relatively
  short time that a transaction is unconfirmed in the mempool." BIP 360 says these
  "cannot be prevented through wallet hygiene," because spending reveals the public key,
  and that P2MR "does not, by itself, protect against short exposure quantum attacks"
  ([BIP 360](https://bips.dev/360/)). Inside the mempool the attacker doesn't even need a
  reorg: they just outbid you. Specter1: "the attacker can just RBF every exit attempt"
  ([Delving](https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527/4)).
- **Paying miners to fork:** Liao and Katz showed that a large fee attached to a
  conflicting transaction (a "whale transaction") can make it rational for miners to fork
  away recent blocks ([Liao and Katz, FC 2017 workshops](https://www.cs.umd.edu/~jkatz/papers/whale-txs.pdf)).
  Daian et al. ("Flash Boys 2.0") showed that value miners can capture by reordering can
  make reorgs profitable and destabilise consensus; the paper calls these "time-bandit"
  attacks ([arXiv 1904.05234](https://arxiv.org/abs/1904.05234); we confirmed the paper,
  not the exact wording).

## Your version

A machine that cracks a key in 20 to 30 minutes reads the keys revealed in block N, then
pays miners from the stolen coins to rebuild the chain from N with its own thefts in place
of the real spends. This stretches BIP 360's "short exposure" from the mempool to any
block shallow enough to bribe a reorg of. (BIP 360 even renamed "long range" to "long
exposure" so the term wouldn't be confused with reorgs; the overlap you spotted is real.)

**How fast is fast?** A Dec 8, 2026 Google Quantum AI paper estimates that a fleet of
13 quantum-networked (or 37 classically linked) machines could recover a secp256k1 key in
about **21 seconds** after it appears, giving a ~96% chance of cracking it before the
next block ([arXiv 2612.13694](https://arxiv.org/abs/2612.13694);
[our summary](../sources/2026-12-08-khattar-et-al-on-spend-attacks.md)). At that speed the
mempool race alone usually wins, so a reorg bribe would mainly matter for spends that
already confirmed.

## What the proposals say

- Neha Narula (MIT DCI) names "miner incentives for reorgs to battle for the coins" as
  the thing that might force elliptic curves to be switched off, with years of warning
  ([roadmap, April 2026](https://nehanarula.org/2026/04/20/bitcoin-and-quantum-a-roadmap.html);
  [our page](../people/neha-narula.md)).
- We found no Delving or mailing-list post analysing a reorg plus short-exposure attack in detail.
  The closest published mention is that paper's Ethereum section, which lists "malicious
  validators" inducing "a shallow blockchain reorganization" to delay a target
  transaction; it says nothing about reorgs on Bitcoin.
- Closest: Sjors noted the 100-block coinbase maturity makes some outputs "more vulnerable
  to short-range attacks," and Wuille said "if thefts are happening, I think it's all too
  late anyway" ([thread, June to July 2026](https://groups.google.com/g/bitcoindev/c/aWYtPLVPZ3U)).
  Riard's reorg argument is about hiding the trigger, not about replacing recent spends
  ([our page](does-the-tripwire-create-reorg-risk.md)).

## What would defend against it (our reasoning)

- **Confirmations help, but only so far.** A bribed minority of hashrate catching up from
  k blocks behind gets less likely as k grows. A bribed majority can reorg as deep as the
  bribe pays for.
- **The tripwire doesn't help once the machine exists** unless it has already fired. Its
  point is to turn elliptic curves off *before* fast attacks are possible.
- **The fix is not revealing a crackable key at spend time:** spend through a hash-based
  path (SHRINCS) with elliptic-curve paths already disabled.
- **Old outputs are the weak spot.** Under the tripwire proposals, classic outputs keep
  elliptic-curve spending, so every spend from them stays exposed to this attack. Only a
  rule like BIP 361's later phases, which restricts elliptic-curve spends from old outputs,
  would cover them ([BIP 361](https://bips.dev/361/)).

## Want more?

- Reorgs around the trigger itself: [does-the-tripwire-create-reorg-risk](does-the-tripwire-create-reorg-risk.md)
- Old coins: [could-satoshis-coins-be-drained](could-satoshis-coins-be-drained.md)
- The 21-second on-spend paper: [summary](../sources/2026-12-08-khattar-et-al-on-spend-attacks.md)
