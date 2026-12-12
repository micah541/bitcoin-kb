---
title: 'Related work - other Bitcoin knowledge bases for models'
type: meta
summary: 'Existing efforts to make Bitcoin development knowledge usable by language models, and how this repo differs.'
last_checked: 2026-12-12
sources:
  - https://mirror.b10c.me/delvingbitcoin-org/2026-06-02-a-bitcoin-native-llm-dataset-architecture-and-open-questions-id2550.html
---

# Related work

- **"A Bitcoin-native LLM: dataset, architecture and open questions"** (Thomas Suau,
  Delving, Jun-Jul 2026). Started as a fine-tuning plan; the thread converged on
  tool-using frontier models plus retrieval. David Gumberg suggested exposing a search
  index through an MCP tool. Produced a benchmark repo,
  github.com/tsua0002/bitcoin-wizard-bench. l0rinc stressed keeping attribution of
  arguments, which this repo follows.
- **bitcoinsearch** (github.com/bitcoinsearch/bitcoinsearch-app): full-text index of
  mailing list, Delving and more. Raw retrieval, no curated answers.
- **Freedom Skills** (github.com/brenorb/freedom-skills): skills-based tooling.
- **Bitcoin MCP servers:** several exist on MCP directories but the ones found serve
  blockchain data (RPC, mempool), not discussion archives.

**How bitcoin-kb differs:** curated, short, dated pages that answer questions and
attribute positions, so a model can answer without reading 200-post threads. Raw
archive search (bitcoinsearch, an MCP) complements it: use the archive to find new
material, then distill it here.
