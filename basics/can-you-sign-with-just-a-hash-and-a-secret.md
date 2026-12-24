---
title: 'Could you "sign" with just a hash of the transaction and a one-time secret?'
type: basic
asked_as: 'is there a way in scripting or you could basically sign with just a hash which combines a transaction and a hash of just some secret key like the only assumption is secret key some sort of one time secret key for transaction'
summary: 'Not directly: checking H(tx || secret) means revealing the secret, and once it is in the mempool anyone can use it to hash a different transaction paying themselves. Two known fixes: reveal only part of the secret, chosen by the transaction''s bits (Lamport and Winternitz one-time signatures, the basis of SHRINCS and SPHINCS+, hence kilobyte signatures), or commit to H(tx || secret) in an earlier block and reveal later (the Guy Fawkes protocol), which Tadge Dryja proposed for Bitcoin as a quantum fallback at the cost of two transactions and a wait.'
last_checked: 2026-12-24
confidence: medium
sources:
  - https://www.cl.cam.ac.uk/~rja14/Papers/fawkes.pdf
  - https://groups.google.com/g/bitcoindev/c/LpWOcXMcvk8
related:
  - ../glossary/shrincs.md
  - ../glossary/sphincs-plus-slh-dsa.md
  - ../glossary/stateful-vs-stateless.md
---

# Could you "sign" with just a hash of the transaction and a one-time secret?

Not as stated, but two well-known designs make the idea work.

## The problem

To check H(tx ‖ secret) on-chain, the spender must reveal the secret. Once that spend is in
the mempool, anyone can copy the secret, compute a valid hash for a different transaction
that pays themselves, and try to get theirs mined first. The hash doesn't bind the secret
to your transaction. A plain hashlock in today's script has the same weakness (our
reading).

## Fix 1: reveal only part of the secret

Lamport and Winternitz one-time signatures publish only the pieces of the secret that
match the bits of the transaction's hash, so the revealed pieces can't sign a different
message. SHRINCS and SPHINCS+ are built from such one-time keys, which is why their
signatures run to kilobytes ([SHRINCS](../glossary/shrincs.md)).

## Fix 2: commit first, reveal later

Publish a hash committing to the transaction and the secret in an earlier block, then
reveal once that commitment is buried. A thief who sees the secret would need an older
commitment they don't have. This is the "Guy Fawkes" protocol: "commit to a string
consisting of (codeword, message, [hash of next codeword]) by publishing a hash of it,"
then reveal it ([Anderson et al.](https://www.cl.cam.ac.uk/~rja14/Papers/fawkes.pdf)).
Tadge Dryja proposed a Bitcoin version as a soft fork for after a quantum break: put a
transaction's txid "into an OP_RETURN output," wait ("a minimum delay can be enforced by
consensus"), then reveal the transaction
([bitcoin-dev, May 28, 2025](https://groups.google.com/g/bitcoindev/c/LpWOcXMcvk8)). The
cost is two transactions and a wait.
