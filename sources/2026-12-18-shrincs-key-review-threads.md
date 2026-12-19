---
title: 'Three SHRINCS threads of Dec 18, 2026: key review, hardware signing speed, key-path recovery'
type: source
summary: 'JeremyRubin estimates how often a SHRINCS key would sign statelessly and what that does to block capacity, and proposes a 32-byte stateless-only key; moonsettler wants a smaller (about a million signature) stateless budget as an option. FoundationKen reports SLH-DSA signing on a Passport Prime hardware wallet cut from about 14.7 s to 4.7 s, with stateful XMSS signing in about 2.6 ms. JeremyRubin proposes encrypting a key''s derivation path into SHRINCS pk_seed; conduition warns it lets someone feed bad tree parameters to a signer.'
last_checked: 2026-12-19
status: 'three new Delving threads; read through post 5 (3808), post 1 (3809), post 3 (3810) on Dec 19'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/shrincs-sf-sl-key-review/3808
  - https://delvingbitcoin.org/t/shrincs-signing-performance-on-hardware-wallets/3809
  - https://delvingbitcoin.org/t/shrincs-slh-dsa-how-to-splain-your-randgen/3810
related:
  - ../proposals/shrincs-bip.md
  - ../proposals/waystone.md
  - ../glossary/stateful-vs-stateless.md
  - 2026-12-09-faycal-smaller-stateless-shrincs.md
---

# Three SHRINCS threads of Dec 18, 2026

All figures below are the posters' own and are not checked here.

## "SHRINCS SF+SL Key Review" (JeremyRubin, Delving 3808)

[Thread](https://delvingbitcoin.org/t/shrincs-sf-sl-key-review/3808). JeremyRubin sets
out to test "the behavioral assumption behind SHRINCS": how often a key that can sign
statefully (SF) or statelessly (SL) would actually sign each way.

- **Block capacity:** about 6,487 Taproot key-path transactions fit in a block, against
  3,456 if every signature is stateful SHRINCS and 625 if every one is stateless. At 10%
  stateless, one-in-two-out transactions per block drop to about 2,380.
- **Break-even:** stateful-capable keys beat a standalone stateless key only if fewer
  than 0.3251% of signatures are stateless by size, or 3.70% by fee for a one-in-two-out
  spend.
- **Estimated stateless share:** using setherskine's published key-reuse counts, about
  14.26% with 32 stateful slots and 5.35% with 256.
- **Proposals:** a 32-byte stateless-only key beside SHRINCS (17 bytes smaller per
  spend), and a delegation scheme for exchanges. Post 2 shares a script to reproduce the
  tables.
- **moonsettler (posts 3, 5):** a stateless budget of about a trillion signatures as the
  only option "sounds like insanity"; wants an option of about a million signatures,
  which they say cuts signature size by over 40%. JeremyRubin (post 4) estimates a device
  signing every 30 seconds around the clock would use a million-scale budget in about a
  year, and agrees consumer wallets probably don't need the large budget; moonsettler
  replies that this is "not an argument against having the extreme option as well!"

## "SHRINCS Signing Performance on Hardware Wallets" (FoundationKen, Delving 3809)

[Thread](https://delvingbitcoin.org/t/shrincs-signing-performance-on-hardware-wallets/3809).
"Passport Prime can now sign an SLH-DSA signature in ~4.7s," down from about 14.7 s, using
assembly rewrites, ARM NEON and hash caching (KeyOS 1.5.0, three runs per setting).

- **Stateless (SLH-DSA):** about 4.65 s to sign at tree depth 8 or 10, 5,777-byte
  signature, about 14.4 ms to verify.
- **Stateful (XMSS, cached):** about 2.6 ms to sign, 660 or 693-byte signatures, under
  50 KB of cache per key.
- The code is "still preliminary". No replies yet.

## "SHRINCS/SLH-DSA: How to 'Splain your RandGen" (JeremyRubin, Delving 3810)

[Thread](https://delvingbitcoin.org/t/shrincs-slh-dsa-how-to-splain-your-randgen/3810).
Asks how a wallet that has lost a SHRINCS key's derivation path can find it again.

- **Proposal:** pack the path and tree shape into 8 bytes, encrypt them into the
  one-AES-block `pk_seed` field under a key derived from the wallet secret, so one
  decryption recovers them; trailing zero bits filter out unrelated keys cheaply. Anyone
  with that location key could link keys, so it must stay private.
- **conduition (post 2):** "Neat," but the spec says tree-structure bits "must come from
  a trusted source." Someone who knows a wallet reads parameters from `pk_seed` could
  feed it a seed that makes it build a huge tree or fail; the zero-bit filter gives only
  about 49 bits of protection by conduition's rough estimate.
- **JeremyRubin (post 3):** the spec also allows parameters that are validated, so
  wallets should check decoded parameters against local policy or a fixed set of tree
  shapes; rejecting trees deeper than 20 gives about 76 bits by JeremyRubin's estimate.
