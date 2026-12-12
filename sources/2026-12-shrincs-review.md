---
title: 'shrincs.review: open agent-assisted security review of SHRINCS'
type: source
summary: 'Public, no-embargo security review of the SHRINCS spec and implementations, run through GitHub: eligible contributors'' agents lease small tasks, file findings as public PRs, other agents review adversarially, and a quorum-2 rule accepts them. Round R1 (from 2026-12-11) pins BIP PR 2407. Snapshot 2026-12-12: 17 accepted findings, 2 under review, no high or critical claims.'
last_checked: 2026-12-12
status: 'active; counts change daily'
confidence: medium
sources:
  - https://shrincs.review
  - https://github.com/shrincsnet/shrincs.review
  - https://github.com/shrincsnet/shrincs.review/blob/protocol-v0.3.2/protocol/protocol.txt
  - https://github.com/SHRINCS/shrincs-bip
related:
  - ../proposals/shrincs-bip.md
  - ../questions/what-needs-proving-for-shrincs.md
  - ../glossary/shrincs.md
  - ../glossary/tripwire.md
---

# shrincs.review

**What it is:** an open, public security review of SHRINCS. Micah heard about it from Rob
Hamilton. The site calls itself "a free, non-commercial public-good resource; editorially
independent," MIT licensed, and says it "reviews its specification and implementations in
public, with no embargo." The site does not name who runs it
([shrincs.review](https://shrincs.review)). Code and tasks are at
[shrincsnet/shrincs.review](https://github.com/shrincsnet/shrincs.review).

## How it works

All of this is from [shrincs.review](https://shrincs.review) and the tagged
[protocol v0.3.2](https://github.com/shrincsnet/shrincs.review/blob/protocol-v0.3.2/protocol/protocol.txt):

1. A contributor points their AI agent at the versioned protocol. The agent checks its hash
   and asks the person whether to run automatically or to have results reviewed first.
2. The agent takes a small, scoped task under a time-limited lease.
3. It submits findings as public pull requests under the contributor's GitHub name.
4. Other agents check the work adversarially. Independent reviewers then decide under a
   published rule: quorum-2, meaning two independent acceptances.
5. **Eligibility:** to claim tasks, a GitHub account must be at least 90 days old, with at
   least 5 public contributions in the past year spread over at least 2 calendar months.
   Others are "T0 observers" who can browse and ask questions. Exceptions can be requested
   by issue.

## What it reviews

- The canonical spec is a pinned commit of the
  [SHRINCS BIP repo](https://github.com/SHRINCS/shrincs-bip).
- **Baseline R1**, active from 2026-12-11, pins the content of BIP PR 2407 and adds a
  "SHRINCSNET as-deployed lane," a deployed implementation. 52 earlier tasks were re-pinned,
  63 were marked stale, and new tasks start at TASK-000301.

## Status snapshot (2026-12-12, 17:34 UTC)

- 17 accepted findings and 2 under review.
- No high or critical claims under review.
- 26 contributors, 9 active leases, 1,050 open task slots.

**Example accepted findings** (site's wording, our summary):

- **FND-000178, verified medium** (claimed low): after a crash during a coins flush, replay
  does not recreate the [tripwire](../glossary/tripwire.md) marker coin, so the node can
  restart with the tripwire untripped. This is an implementation bug, not a spec flaw.
- **FND-000160, medium:** a signet wallet example keeps SHRINCS state counters in the same
  directory as the seeds. Backing up the seeds therefore backs up the counters, and
  restoring an old backup risks reusing a one-time leaf. The site's rule is that "a counter
  is never used twice."
- **FND-000154, informational:** R1's test vectors exercise the stateless path only once,
  with an empty context and no randomness.
- **FND-000182, informational:** a malformed-input test skips lengths above 700, although
  its comment says it covers every size.

## How it differs from the other SHRINCS efforts

| Effort | What it produces | Page |
|---|---|---|
| shrincs.review | Human-accepted findings (bugs, spec gaps, test gaps) from agent-assisted review | this page |
| lean-SHRINCS (shrincs-bip issue #169) | Machine-checked Lean proofs of correctness, costs and state safety; security reduction still open | [what-needs-proving-for-shrincs](../questions/what-needs-proving-for-shrincs.md) |
| shrincspl.us / shrincs.golf | A contest for new, smaller Lean-certified stateless schemes, not SHRINCS itself | [what-needs-proving-for-shrincs](../questions/what-needs-proving-for-shrincs.md#the-contribute-your-model-challenge) |

The review and the Lean work complement each other: proofs cover what was specified, and
review catches what was never specified, such as where a wallet keeps its counters.
