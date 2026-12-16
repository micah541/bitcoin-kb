---
title: 'How does spending one leaf prove it belongs to the Merkle root?'
type: basic
asked_as: 'I need to be educated on the mechanics of actually satisfying of a tap route or a Merkel route script ... you have four leaves two branches and then a root you only need to satisfy one of the leaves ... How does that get up to the route?'
summary: 'You don''t satisfy the hashes. You reveal the one leaf script in full plus the sibling hashes on its path (the Merkle proof); the node hashes its way up and checks the result against the root in the output. That proves the script was committed to. The node then runs the script, and satisfying it (usually with a signature) is the actual ownership check.'
last_checked: 2026-12-16
confidence: high
sources:
  - https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
  - https://bips.dev/360/
related:
  - is-p2mr-a-new-output-type.md
  - taproot-keys-p-P-t-Q.md
  - ../glossary/p2mr.md
---

# How does spending one leaf prove it belongs to the root?

**The setup:** the leaves are scripts, and the hashes are only there to commit to
them. Take four leaves A, B, C, D:

- branch AB = H(H(A), H(B)), branch CD = H(H(C), H(D)),
- the output stores root = H(AB, CD).

**To spend through C, the witness carries three things:**

1. **What C asks for**, such as a signature.
2. **The script C itself**, in full.
3. **The Merkle proof:** just H(D) and AB.

The node hashes C, combines it with H(D) to get CD, combines that with AB to get the
root, and compares with the output. A match proves C was in the tree. A and B stay
hidden, and D appears only as a hash. Taproot sorts each pair before hashing, so the
proof needn't say left or right: BIP 341 orders the children "lexicographically", so
"it is not necessary to reveal the left/right directions"
([BIP 341](https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki)). The
proof sits in a control block of 33 + 32m bytes for depth m (BIP 341); P2MR uses
1 + 32m because it has no internal key to carry ([BIP 360](https://bips.dev/360/)).

**The last step:** matching the root only shows C was committed to. The node then runs
C, so you must also provide whatever C demands. That is where ownership is checked.

**His explain-back** (asked as "If you want to spend via C. You first need to prove
that C is there. To do this you present c. Then hash d and hash (an) so you don't have
to reveal D but you have to know hast d ... gives you what is unchained as this
route"): yes, that's it. Show C in full, give H(D) and H(AB) without revealing D, A or
B, and the node hashes up to the root on chain.

In Taproot there is one more step: the node checks that the internal key P tweaked by
that root gives the output key Q ([see p, P, t, Q](taproot-keys-p-P-t-Q.md)). P2MR
skips it, because its output *is* the root.
