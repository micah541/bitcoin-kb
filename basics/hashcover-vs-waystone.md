---
title: 'Hashcover vs Waystone: what is the difference?'
type: basic
asked_as: 'Ok hashcover vs waystone give me summary'
summary: 'Both add the P2MR output type and SHRINCS hash-based signatures; Waystone also adds P-521 Schnorr and hybrid keys, and allows secp256k1 only inside a hybrid, while Hashcover adds nothing else and leaves secp256k1 as it is. Since Waystone dropped the tripwire, the main difference is whether to add a bigger curve now. In both, P2MR and SHRINCS come as one package, a post-quantum signature is needed only when the revealed leaf asks for one, and Hashcover has not yet fixed its opcode format (an unused tapscript opcode is the usual route, our reading).'
last_checked: 2026-12-19
confidence: medium
sources:
  - https://hashcover.org
  - https://github.com/bitcoin-hashcover
  - https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789
  - https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki
related:
  - ../proposals/hashstone.md
  - ../proposals/hashcover.md
  - ../proposals/waystone.md
  - is-p2mr-a-new-output-type.md
  - how-does-a-script-path-spend-reach-the-root.md
  - ../questions/compare-proposals.md
---

# Hashcover vs Waystone

> **Update, Dec 19, 2026:** a third proposal, [Hashstone](../proposals/hashstone.md), adds P-521 Schnorr to Hashcover and allows standalone secp256k1 leaves, with no hybrid keys. It sits between the two.

Hashcover is the smaller fork: P2MR plus SHRINCS and nothing else. Waystone adds the
same two pieces plus P-521 and hybrid keys.

## Side by side

| | [Hashcover](../proposals/hashcover.md) | [Waystone](../proposals/waystone.md) |
|---|---|---|
| New output type | P2MR | P2MR (bc1z) |
| Signature types in it | secp256k1 as today, plus SHRINCS | P-521 Schnorr, SHRINCS, P-521+SHRINCS hybrid; secp256k1 only added to one of these |
| Tripwire | none | none (dropped Dec 17) |
| Who wrote it | "Hashcover contributors" ([hashcover.org](https://hashcover.org), updated Dec 10) | sipa and co-authors ([Delving 3789](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789), Dec 17) |

- **Hashcover's case:** "a softfork proposal that minimally protects bitcoin from ECC
  breaks"; P-521 is "unnecessary at this time" ([hashcover.org](https://hashcover.org)).
- **Waystone's case:** a bigger curve keeps today's wallet features (Schnorr, MuSig-style
  aggregation, xpubs) with more security margin than secp256k1, and leaving out a
  standalone secp256k1 key keeps a bc1z coin "safe against a weakened secp256k1".
- **Main objection to Hashcover:** SHRINCS signatures are large and have no xpub-style
  derivation, so people may never move. **Main objection to Waystone** (Dec 18 debate):
  no standalone secp256k1 leaf, and doubts about P-521; see
  [Waystone](../proposals/waystone.md#the-dec-18-debate-posts-13-to-80).
- oren-z0 floated two compromises between the two (Waystone post 80).

## Does Hashcover add P2MR and SHRINCS separately?

No, one package. The site says Hashcover "implements two changes": pay-to-merkle-root
and SHRINCS signature verification ([hashcover.org](https://hashcover.org)). P2MR is the
output type; SHRINCS is a signature check used inside one of its script leaves. Its BIPs
branch is named `p2mr-checkshrincs` ([GitHub](https://github.com/bitcoin-hashcover)).
Whether SHRINCS could ever be used outside P2MR isn't stated.

## Does it use an unused opcode?

Not decided: "The specific opcode format and execution semantics are TBD"
([hashcover.org](https://hashcover.org)). The usual route (our reading): P2MR leaves
follow tapscript rules, and tapscript reserves codes called OP_SUCCESSx. Today any
script containing one simply succeeds; BIP 342 calls this "a mechanism to upgrade the
Script system", and a soft fork can give one a real meaning, such as "check a SHRINCS
signature", so old nodes still accept the spend while new nodes enforce the check
([BIP 342](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki)).

## Does every transaction need a post-quantum signature?

No. A P2MR coin sits under a tree of possible scripts, and the spender reveals one and
meets its conditions ([how a script-path spend works](how-does-a-script-path-spend-reach-the-root.md)).
If that leaf checks a SHRINCS signature, the spend needs one; if it checks an ordinary
secp256k1 signature, there is no post-quantum signature at all. Hashcover calls SHRINCS
"opt-in" and "additive security" ([hashcover.org](https://hashcover.org)). Every input
still needs some signature, as today, and old output types are unchanged.

**Can you tell whether a coin has a SHRINCS fallback?** Only after it is spent, and only
for the leaf that was revealed. Before that, the tree is hidden under its hash.
