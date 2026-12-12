---
title: 'Nic Carter (Castle Island Ventures)'
type: person
summary: 'Investor and writer who blogs on the Substack "Murmurations II" and posts long threads on X. Since late 2025 he has argued that Bitcoin developers are too relaxed about quantum and signature risk. On Dec 9, 2026 he called the Dec 7 design roughly what he wants, set out a migration "trilemma" (forgery protection, fixed legacy rules, no action needed: pick two), and published a toy model of when attacking Satoshi''s coins would pay under an assumed classical break. He does not endorse freezing.'
last_checked: 2026-12-12
confidence: medium
sources:
  - https://murmurationstwo.substack.com/archive
  - https://murmurationstwo.substack.com/p/bitcoins-migration-trilemma
  - https://murmurationstwo.substack.com/p/modeling-security-degradation-in
  - https://murmurationstwo.substack.com/p/bitcoin-developers-are-mostly-not
  - https://news.bitcoin.com/nic-carter-says-bitcoin-devs-are-sleepwalking-toward-a-quantum-reckoning/
  - https://news.bitcoin.com/nic-carter-maps-developer-views-on-quantum-threats-to-bitcoin-security/
related:
  - ../basics/could-satoshis-coins-be-drained.md
  - ../questions/what-happened-to-genus-2-and-3-curves.md
  - ../proposals/crypto-upgrade-design-2026-12.md
  - neha-narula.md
  - matt-odell.md
  - ../sources/2026-12-09-dooms-crypto-primer.md
---

# Nic Carter

**Yes, he blogs:** the Substack **Murmurations II**
([archive](https://murmurationstwo.substack.com/archive)), plus long threads on X.

## Quantum and signature-risk writing

| Date | Piece | Argument |
|---|---|---|
| Dec 2025 | X thread ([post](https://x.com/nic_carter/status/2002223319022776605); [coverage](https://news.bitcoin.com/nic-carter-says-bitcoin-devs-are-sleepwalking-toward-a-quantum-reckoning/)) | Developers are "sleepwalking"; Bitcoin culture treats "'not imminent' as 'not urgent'"; preparation must start well before Q-day. |
| Feb 4, 2026 | "Bitcoin developers are mostly not concerned about quantum risk" ([Substack](https://murmurationstwo.substack.com/p/bitcoin-developers-are-mostly-not); [X](https://x.com/nic_carter/status/2019099446131269878)) | An index of about 40 developers' stated views, "in their own words," showing most see the risk as distant. We read press coverage, not the post itself. |
| Dec 9, 2026 | "Bitcoin's Migration Trilemma" ([Substack](https://murmurationstwo.substack.com/p/bitcoins-migration-trilemma)) | See below. |
| Dec 9, 2026 | "Modeling security degradation in ECC256 assuming a major break" ([Substack](https://murmurationstwo.substack.com/p/modeling-security-degradation-in)) | See below. |

## "Bitcoin's Migration Trilemma" (Dec 9, 2026)

- A coin secured only by a failing signature scheme can have at most two of: protection
  against forged spends, legacy spending rules left unchanged, and no action needed from
  the holder. "You can only pick at most two of these qualities."
- Calls the Dec 7 design (P-521 for everyday spends, SHRINCS for cold storage, a P-521
  tripwire) roughly the idea he wants, and says P-521 would need to be retired before
  attacks on it become practical.
- On freezing: "Freeze it in time and the thief loses that opportunity, but so does the
  owner." He presents it as one corner of the trilemma, not as his recommendation.
- Urgency: "Approximately 7.2 million BTC remain vulnerable to attacks on ECC256 today,"
  and he expects 1 to 2 million to stay unmoved after any migration. The new design does
  nothing for those existing coins.

## Toy model of an assumed break (Dec 9, 2026)

- He labels it "A HIGHLY SIMPLIFIED TOY MODEL" and assumes, unconfirmed, a cube-root
  attack bringing secp256k1 to about 85 bits of security. That matches the 85.3-bit
  figure for P-256 in [Ann Dooms's Dec 9 primer](../sources/2026-12-09-dooms-crypto-primer.md),
  since both curves have 256-bit groups.
- With security falling 2.5, 5 or 10 bits a year: about 4 years until the ~1M BTC
  early-P2PK hoard is worth attacking at 2.5 bits a year; about 3 years for a 31k BTC
  wallet at 5 bits a year; about 2.5 years for single 50 BTC coinbase outputs at 10 bits a
  year.
- Assumes at least 6 months to activate hash-based signatures, then 1 to 2 years for most
  coins to move. Uses past breaks as patterns (SHA-1, RSA-1024, BN254, genus-3 curves and
  others; compare [our genus 2 and 3 page](../questions/what-happened-to-genus-2-and-3-curves.md)).
- Leaving old signatures valid lets attackers take unmoved coins; disabling them can
  strand honest holders. He wants infrequent holders to get a fair chance to move, with
  the clock starting when wallets offer somewhere to move to.

## Not found

No post from him specifically on making the tripwire optional, or on sjors's Dec 12 call
to drop tripwires.
