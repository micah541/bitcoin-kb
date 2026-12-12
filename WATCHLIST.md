---
title: 'Watchlist - where to look for updates'
type: meta
summary: 'Sources the weekly refresh reads, with what to look for in each.'
last_checked: 2026-12-12
---

# Watchlist

Primary sources, checked each refresh:

- Delving Bitcoin, Protocol Design category: https://delvingbitcoin.org/c/protocol-design/7
  - Design thread: https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338
  - Move off secp256k1: https://delvingbitcoin.org/t/why-bitcoin-needs-to-move-off-secp256k1-quickly/3588
  - Tripwire thoughts: https://delvingbitcoin.org/t/some-thoughts-on-tripwire/3527
- bitcoin-dev mailing list: https://groups.google.com/g/bitcoindev
- Mirror of both (static HTML, easier to fetch): https://mirror.b10c.me/
- Full bitcoin-dev archive as a public-inbox (old Linux Foundation years plus the
  Google Group), searchable at https://gnusha.org/pi/bitcoindev/ . Bulk copy:
  `git clone --mirror https://gnusha.org/pi/bitcoindev` (instructions:
  https://gnusha.org/pi/bitcoindev/_/text/mirror). Good for grepping old threads.
- BIPs repo pull requests: https://github.com/bitcoin/bips/pulls (watch #2407 SHRINCS,
  #2398 ML-DSA-65 leaf, BIP 360 and 361 changes)
- SHRINCS spec repo: https://github.com/SHRINCS/shrincs-bip
- Hashcover: https://hashcover.org and https://github.com/bitcoin-hashcover
- Bitcoin Optech newsletter (weekly summaries): https://bitcoinops.org/en/newsletters/

Search tools worth trying:

- bitcoinsearch (Chaincode's index of mailing list, Delving, BIPs, transcripts):
  https://github.com/bitcoinsearch/bitcoinsearch-app . Suggested on Delving as the
  backend for an MCP tool; a "bitcoin MCP" that serves the mailing list may exist
  (mentioned to Micah by a colleague), not yet identified.

What to look for: new BIP numbers or drafts, changed sizes, timeline statements,
evidence about the attack, positions changing (especially secp256k1 and tripwire).

## SHRINCS formal verification

- [shrincs-bip issue #169](https://github.com/SHRINCS/shrincs-bip/issues/169): lean-SHRINCS announcement; watch for a maintainer response and ROM/QROM progress.
- [Roasbeef/btclean](https://github.com/Roasbeef/btclean/issues/47): btcd Go code proved against a Lean spec.
- [shrincspl.us challenge](https://www.yukon.org/shrincspl-us) and [Layr-Labs/shrincs.golf](https://github.com/Layr-Labs/shrincs.golf): leaderboard of Lean-certified stateless schemes.
- [shrincs.review](https://shrincs.review): open agent-assisted review; watch accepted findings and any high or critical claims.
- [Tripwire address on mempool.space](https://mempool.space/address/bc1p2zffkaxp5py4fdutfdsrt6t6tcrc5ks09rkfd428hlhf4n5q8tqqwv7ahk): 1,866 sats unspent as of 2026-12-12; any spend is news.
