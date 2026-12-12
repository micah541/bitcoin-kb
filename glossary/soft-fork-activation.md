---
title: 'Soft fork activation'
type: glossary
summary: 'How new consensus rules turn on in Bitcoin (BIP 9 signalling, Speedy Trial, flag days) and why timelines are measured in months to years.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki
  - https://github.com/bitcoin/bips/blob/master/bip-0008.mediawiki
  - https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki
  - https://cryptobriefing.com/pieter-wuille-p521-before-shrincs-bitcoin/
  - https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
related:
  - ../questions/how-fast-could-this-ship.md
---

# Soft fork activation

A **soft fork** tightens the rules: blocks valid under the new rules are still valid
to old nodes. New output types (P2MR) and new leaf semantics are soft forks because
old nodes see them as anyone-can-spend.

**Mechanisms:** BIP 9 (miners signal a version bit; lock-in at 95% of a 2016-block
period, later 90%), Speedy Trial (short signalling window, used for Taproot in 2021),
and flag days (activate at a fixed height regardless of signalling). Taproot took
about 4 years from proposal to activation.

**BIP 9 periods vs. the deployment window:** miners' votes are counted in periods of 2,016
blocks (about two weeks). Lock-in happens if one period reaches the threshold. The
*window* runs from `starttime` to `timeout` and can contain many periods. If no period
reaches the threshold before `timeout`, the deployment moves to FAILED and never
activates ([BIP 9](https://github.com/bitcoin/bips/blob/master/bip-0009.mediawiki)).
Forced activation at the end of the window is a different mechanism: BIP 8 with
`lockinontimeout = true` ([BIP 8](https://github.com/bitcoin/bips/blob/master/bip-0008.mediawiki)).

**Pipeline:** idea, BIP draft, review, reference code, test vectors, merge into
Bitcoin Core, release, activation, then wallets, exchanges and hardware add support.
Users then have to move coins into the new outputs, which takes block space.

**Dec 2026 timeline talk:** BIP drafts and code expected by late January 2027, with
activation "anticipated around 2028" in press reports ([Crypto Briefing, 2026-12-10](https://cryptobriefing.com/pieter-wuille-p521-before-shrincs-bitcoin/);
not a commitment by the authors). jla and sjors [on Delving](https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588) argue for starting the
spec and software now and treating deployment timing separately.
