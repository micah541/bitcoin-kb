---
title: 'Taproot keys from scratch: p, P, t and Q (and how anyone knows there is a key path)'
type: basic
asked_as: 'Where do you? What do you generate first Q or P or little P which one?'
summary: 'Little p comes first: a random secret. P = p·G is its public key. Hash your scripts into a Merkle root, compute the tweak t = H(P, root), and put Q = P + t·G on chain. Key path: sign for Q with q = p + t, which needs p. Script path: reveal P (public, so no secret needed), one leaf and its Merkle proof; anyone checks P + t·G = Q, then the leaf runs. Every Taproot output has a key path because Q is itself a public key; a "nothing up my sleeve" P makes it unusable.'
last_checked: 2026-12-16
confidence: high
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
related:
  - how-does-a-script-path-spend-reach-the-root.md
  - is-every-taproot-output-exposed.md
  - ../glossary/nums-point.md
  - ../questions/why-p2mr-not-taproot.md
---

# Taproot keys from scratch: p, P, t, Q

**Little p comes first.** Everything else is computed from it, in this order
([BIP 341](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki)):

1. **Pick p:** a random secret number. This is the private key.
2. **Compute P = p·G:** the internal public key. Safe to show.
3. **Write your scripts:** hash them into a Merkle root
   ([how the tree works](how-does-a-script-path-spend-reach-the-root.md)).
4. **Compute t = H(P, root):** the tweak. BIP 341: "Let *t = hashTapTweak(p || km)*",
   where p there is P's x-coordinate and km the root. Anyone can recompute it from P
   and the root.
5. **Compute Q = P + t·G:** this is what goes on chain ("Let *Q = P + int(t)G*").

**Two ways to spend:**

- **Key path:** a Schnorr signature valid for Q, made with the private key q = p + t.
  That needs p. Nothing else is revealed, so it looks like any single-key payment.
- **Script path:** reveal P, one leaf and its Merkle proof. The node checks
  P + t·G = Q, then runs the leaf. You never need p, because P is public.

**Doesn't the script path need p anyway?** (asked as "the output is Q. Then you can
sign with what P? Or you can demonstrate that your satisfying a script and that script
is one of the leaves, but doesn't that make you have to know [p] anyway") No. Revealing
P takes no secret; only p is secret. So in a 2-of-3 setup with a cooperative key path,
one party who doesn't know p can still spend through a leaf.

**How does anyone know there is a key path?** (asked as "when they say key [path] in
taproot how does anybody even know there is a key path") Every Taproot output has one,
because Q is itself a public key, and whoever knows its discrete log can sign. If you
want no usable key path, BIP 341 says to "pick as internal key a 'Nothing Up My Sleeve'
(NUMS) point, i.e., a point with unknown discrete logarithm", randomized as H + rG "to
avoid leaking the information that key path spending is not possible"
([NUMS point](../glossary/nums-point.md)). That stops honest users, not a quantum
attacker: see [is every Taproot output exposed?](is-every-taproot-output-exposed.md)

This is also why P2MR drops the key path: its output is a hash, not a point.
