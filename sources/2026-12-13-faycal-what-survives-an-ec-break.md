---
title: 'Faycal, "What survives an elliptic curve break: ownership, recovery and migration of existing coins" (Delving 3637, Dec 13, 2026)'
type: source
summary: 'A three-part Delving post. Part 1 sorts holders by what private evidence would survive if anyone could compute a private key from a public key, and proposes proofs of knowledge for those with surviving secrets plus a per-coin rate limit for coins with no evidence, under one rule: time alone must never transfer ownership. Part 2 surveys about 72 forum topics, compares mechanisms by holder group, and tests an offline "signed pairs" method. Part 3 is a chain census at block 978,959: 35.7% of unspent value (7,189,753 BTC) has its key or script public, and 86.9% of reuse-exposed value arrived after the key or script was already public. Group D (exposed key, nothing else) stays open. Replies from jonathanbulkeley, shridlock and JamesT (QSAVE).'
last_checked: 2026-12-18
status: 'active thread; read through post 28, plus posts 31 and 33 (jonathanbulkeley, Dec 17); last checked 2026-12-18'
confidence: medium
sources:
  - https://delvingbitcoin.org/t/what-survives-an-elliptic-curve-break-ownership-recovery-and-migration-of-existing-coins/3637
related:
  - ../basics/could-satoshis-coins-be-drained.md
  - ../proposals/bip-361-legacy-sunset.md
  - ../questions/do-hashed-addresses-protect-coins.md
  - ../basics/where-does-the-debate-stand.md
  - 2026-12-09-faycal-smaller-stateless-shrincs.md
---

# What survives an elliptic-curve break (Faycal, Delving 3637)

Posted Dec 13, 2026 in three parts
([thread](https://delvingbitcoin.org/t/what-survives-an-elliptic-curve-break-ownership-recovery-and-migration-of-existing-coins/3637)).
The only assumption is that someone can compute a private key from a public key, so it
covers a classical curve break and a quantum one alike. All numbers below are from the
posts; we have not rerun the census.

## Part 1: who can still prove ownership

- **The one rule:** "the passage of time must never, by itself, transfer ownership."
  So a coin nobody touches should not drift to whoever claims it later.
- **Proof of knowledge (§1.2):** a holder whose address hides the public key (for
  P2WPKH the chain shows only a hash of it) can prove they know the original key or the
  seed behind it, without revealing the key, and bind that proof to a post-quantum
  destination. The proof must rest on maths that doesn't depend on elliptic curves. The
  catch, in the post's words: "a proof of knowledge needs something to be known that the
  chain does not already show."
- **Historical evidence (§1.5):** for the rest, look for evidence created when the coin
  was made. The post's best candidate is an independently timestamped backup made
  before the break.
- **Bounded loss (§1.4):** for coins with no such evidence, limit how much can leave per
  period and leave the rest under its original key. The worked example: periods of
  8,064 blocks (about eight weeks) and 32 periods, so a 50 BTC output releases 1.5625 BTC
  a period. Across all measured P2PK that is about 53,215 BTC per period. The post
  calls these "illustrative parameters, not recommended consensus settings."
- **Compared with:** Hourglass V2 (one P2PK spend per block, at most 1 BTC), MartinS84's
  Transition Budget, shridlock's queue (6.5 BTC per block shared cap), Bram Cohen's
  rate-limited vault covenant, Jonathan Bulkeley's evidence-graded settlement, James
  Tagg's QSAVE, Tadge Dryja's recovery framework and BIP 361
  ([our page](../proposals/bip-361-legacy-sunset.md)).

## Part 2: holder groups and a survey of proposals

Faycal read the 48 topics under Delving's post-quantum tag as of Dec 12 plus 24 related
ones, about 816 posts, and stresses the counts are "not a poll."

| Group | What they still have | Route | Status (per the post) |
|---|---|---|---|
| A1 prepared, online | keys and time | migrate directly | solved |
| A2 prepared, then offline | a signed authorization | signed pairs or presigned spend | solved in simulation |
| A3 prepared by commitment | an off-chain opening | commit then reveal | partly solved |
| B never prepared, kept backup | seed and path, minikey, passphrase | prove the last derivation step | partly solved |
| C never prepared, accidental secret | hidden key, script, Taproot internal key, unpublished xpub | prove knowledge or commit first | partly solved |
| D never prepared, exposed key only | "The same key an attacker can derive" | freeze or rate-limited queue | **open** |
| E custodians, threshold wallets | a signing process | migrate while the quorum can sign | partly solved |
| F spending after the tripwire | a SHRINCS key | per-input signature, shared certificate, or sweep | solved for cost |

**Signed pairs** (for owners who can sign ahead but may be offline later): each owner
signs one input paired with one output paying the full amount to a post-quantum address,
using SIGHASH_SINGLE|ANYONECANPAY. A helper can bundle pairs, drop spent ones and add a
fee input, but cannot redirect or shrink a payment. Each authorization is enrolled on
chain; after a cutoff, every P2WPKH spend needs a matching enrollment, and helpers
deliver the payments. In a 1,000-owner simulation all 989 enrolled coins were eventually
moved without their owners; with only one archive and that archive lost, 886 stay
protected and none are delivered. Faycal says real failure rates are unknown.

## Part 3: census at block 978,959

Faycal's own node, snapshot Dec 6, 2026; totals match public tables to the satoshi.

| Category | BTC | Share of unspent value |
|---|---|---|
| Key visible in the output (P2PK, P2TR, bare multisig) | 1,904,364 | 9.5% |
| Hashed, key or script already published | 5,285,389 | 26.3% |
| Hashed, no publication found | 12,929,139 | 64.3% |
| **Exposed total** | **7,189,753** | **35.7%** |

- **Reuse:** of exposed hashed value, 86.9% "was received after its key or script was
  already public" (8.5% before, 4.6% in the same block). So most exposure comes from
  sending to an address that had already revealed its key.
- **Concentration:** half of exposed hashed value sits on 125 scripts; 62 scripts hold at
  least 10,000 BTC each (2,247,281 BTC in total). The largest exposed address
  (248,598 BTC) was emptied just after the snapshot, per shridlock.
- **P2PK:** 1,702,868.79 BTC unspent; 1,690,600.40 BTC (99.28%) created 2009 to 2011;
  99.31% came from block rewards; 33,398 keys hold exactly 50 BTC each.
- **Older than BIP 32:** 1,806,048 BTC of exposed value is on coins from 2009 to 2011,
  94% of it P2PK.
- **Cross-checks:** within 0.1 percentage point of duncan0k's total (35.6%) and within
  1.5% of shridlock's spent-from count; some per-class gaps are unreconciled.
- **Limits:** the scan doesn't expand compressed keys or follow Taproot internal keys,
  and misses keys disclosed off chain or on other chains.

## Replies (through post 9, Dec 14)

- **jonathanbulkeley:** maps his evidence-graded settlement onto the groups: it covers
  A1, A2, A3, C, D and E, with D handled by an escrow that "settles after a challenge
  window." "There is no class yet for B." He also suggests putting all evidence in a
  separate post-quantum "carrier" input so legacy inputs stay unchanged, binding a
  batched rescue commitment per input-output pair so one owner's early spend doesn't
  void the whole batch, and offers to try the remainder rule "in the prototype."
- **shridlock:** the three censuses agree within 1.5%; the 53,215 BTC per period is
  about 6.6 BTC per block against shridlock's 6.5. Because the limit is per coin, someone
  who can sign for every key could take the whole 53,215 BTC early in each period. Asks
  how a rule could tell that a commitment was made before the break.
- **JamesT (QSAVE):** after activation every spend needs a second proof: an SLH-DSA
  signature for owners who registered, or a zero-knowledge proof of the wallet seed for
  those who didn't. A computed key can only move a coin into a recovery output the owner
  can reclaim, with no deadline. The seed proof covers 64-byte BIP 39 seeds on standard
  paths, not Bitcoin Core's 32-byte seeds or minikeys.
- **Faycal (two replies, Dec 14):** nothing on the chain can date when someone became
  able to forge, so a rule can only fix a cutoff height. Early coins (1,806,048 BTC
  pre-BIP 32) were made without a second secret, so little evidence beyond the key
  itself is likely to survive; that is why the post looks for a rule that needs no
  evidence. On QSAVE, Faycal calls the exposed-key case "a freeze with a human exit":
  it keeps the coin from a thief but rests on an evidence standard few early coins
  would meet.
- **Faycal, post 9 (Dec 14, to jonathanbulkeley):** agrees the commitment should be per
  pair. Reports a candidate remainder rule that survived two small exhaustive models
  (with fees, splits, a sponsor input and reorgs): the coin keeps its original cap
  ceil(V/N); each protected input has at most one successor at the same position and
  script; whatever it doesn't return, fee included, is charged against the cap. Variants
  that failed include recomputing the cap from the remainder or a per-script cap.
  Accepts the prototype offer as "the independent implementation the rule still lacks."
  Open: an aggregate cap across coins has not been modelled.

## Replies, posts 10 to 16 (Dec 15)

- **jonathanbulkeley, post 10:** reports "results rather than plans": a draft per-pair
  extension to section 19 of his spec, where "Each owner signs
  SIGHASH_SINGLE|ANYONECANPAY", run as 18 transactions that unmodified Bitcoin Core
  accepted and mined on regtest. He also implemented the remainder rule, found it
  conflicts with his settlement rule, and asks which of two fixes people prefer.
- **bruce-104, posts 11, 13, 15** (works on post-quantum wallet recovery): asks
  whether the owner's original approval can still cover what is left after a partial
  release, since "having to sign again would defeat the point of approving recovery in
  advance." Favours the challengeable escrow, then posts a worked example (100 units,
  two escrows and a successor, with and without a reorg) concluding that "a rebuilt
  challenge could use the same owner authorisation" if validators can check the new
  inputs are live and not double-counted.
- **jonathanbulkeley, posts 12, 14:** the pair challenge reuses the owner's pre-signed
  signature, so the owner "does not sign again"; following a coin after a release is
  open: "Preventing a second claim is the part neither has worked out yet." Least sure
  about the reorg case.
- **Faycal, post 16:** calls the prototype the independent implementation the rule
  lacked, but notes the six clauses in the repository "model amounts only" and so
  establish no recovery path; the post asks that the rule keep "any independently
  established recovery authority available for the remainder." Then turns to the
  conflict with the settlement rule (not yet read in full here).

## Replies, posts 17 to 28 (Dec 15 to 16)

- **Partial approvals (17 to 20):** jonathanbulkeley notes that if the owner signed for
  less than the whole coin, per-piece rules would pay the destination more than signed,
  and proposes capping at the signed amount with the rest as fee. bruce-104 agrees
  ("at most 75 in total, not 75 per piece") and simulates 10 + 80 pieces against a 75
  signature: "the recovery destination received 75 in either order", reorg included.
  jonathanbulkeley argues the leftover piece should be claimed, since an unclaimed
  escrow tends to go to whoever started the release, often the thief, and "The owner
  has already authorised the fee."
- **Fee rule and reorg tests (21 to 23):** bruce-104 models the fee rule (anything
  above the signed amount goes to fees) and a reorg that rolls back a claim; both
  orders still pay 75 and a duplicate claim is rejected. jonathanbulkeley proposes
  reorgs that move the trigger or swap a challenge and a settlement.
- **Fixed slices (24 to 26):** Faycal argues a cap based on what earlier claims left
  makes claims depend on each other, and prefers each escrow fixing its own slice at
  creation. bruce-104's table shows fixed slices didn't change what the destination got;
  jonathanbulkeley adopts them, adds a check that slices share an origin and don't
  overlap, and says wallets should wait until the trigger is buried before a bundled
  spend.
- **Flaw in §19 of v2.4 (27, 28):** reviewing the text without running it, Faycal found
  that a SIGHASH_SINGLE|ANYONECANPAY (0x83) signature used as whole-transaction evidence
  fixes only one output, and carrier inputs are checked for form but not signature, so
  someone holding the owner's signed pair before the trigger could add a second output
  paying themselves. Smaller points: nLockTime and sequence aren't evaluated in
  challenges, the fallback verifier rejects high-S signatures that consensus accepts,
  and tests are needed for shared outputs and the per-block limit. Proposed fix:
  SIGHASH_ALL for two evidence kinds, keeping 0x83 for the other two. jonathanbulkeley
  reproduced it ("a committed transaction's carriers are declared but never
  verified") and plans to verify each carrier's signature and require SIGHASH_ALL,
  noting relabelling the destination as change still works with SIGHASH_ALL, so the fix
  is planned, not confirmed.

## Replies, posts 31 and 33 (Dec 17)

Posts 29, 30 and 32 are not yet read.

- **Post 31 (jonathanbulkeley):** answers noego's ideas for P2PK keys after an EC break.
  A thief and the owner hold the same key, so "a rule has to tell them apart or slow
  them both down." A tranche vault is close to Faycal's and bruce-104's rate-limited
  release work, and it helps only if owners get a window to reclaim each tranche before
  it unlocks. A Patoshi-style signature rate limit doesn't separate thief from owner and
  would put an off-chain guess into consensus. A storage fee charges every P2PK holder
  from day one. Coins that never migrate are called the next "elephant in the room."
- **Post 33 (jonathanbulkeley):** agrees the aim is to deter for-profit attackers, but
  an owner waking up only helps "if it happens before the break." Asks noego what
  happens if the break comes during the window, and to untouched coins when it closes.

## Related thread: "Unmigrated coins: getting the data on the table" (Dec 19)

jonathanbulkeley opened [Delving 3834](https://delvingbitcoin.org/t/unmigrated-coins-getting-the-data-on-the-table/3834)
to collect data on coins that never migrate. By the post's figures, exposed supply was
7.24M BTC on Nov 30 and about 6.35M by Dec 13, after exchanges moved coins to fresh
addresses; about 2.28M BTC in exposed holdings of at least 1 BTC looks dormant, roughly
1.1M of it attributed to Satoshi. The poster's view: "a freeze isn't an option for
Bitcoin." Danblitz (post 2) predicts a hard fork that miners and ETFs would follow.
Figures are the poster's own, unchecked.

## Why it matters for the debate

This is the most detailed public map so far of the "old coins" problem: who can be
saved by proofs, who can only be protected by delay, and how much value sits in each
bucket. It frames group D, mostly early P2PK coins, as the part nobody has solved
([our page](../basics/could-satoshis-coins-be-drained.md)).
