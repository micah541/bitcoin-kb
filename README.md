---
title: 'bitcoin-kb, a model-readable knowledge base on Bitcoin''s signature upgrade debate'
type: readme
last_checked: 2026-12-12
---

# bitcoin-kb

**New here?** Read [where the debate stands](basics/where-does-the-debate-stand.md)
(a one-page map, updated 2026-12-12), then [FAQ.md](FAQ.md) or `basics/` for plain answers
to beginner questions.

Short, sourced markdown pages on the live debate about moving Bitcoin off
secp256k1 and onto new signature schemes (P-521, SHRINCS, SLH-DSA and others),
written so a language model can find an answer fast without searching the web.

**For models:** start at [`llms.txt`](llms.txt). It lists every page with a one-line
description. Read the index first, then open only the pages you need. Every page
has YAML front matter with `last_checked` and `sources`. Treat anything older than
a few weeks as possibly stale, because this debate is moving daily.

**For people:** browse by folder.

| Folder | What is in it |
|---|---|
| [`glossary/`](glossary/) | One page per term (stateless, SHRINCS, P2MR, tripwire, witness discount...) |
| [`proposals/`](proposals/) | One page per concrete proposal: what it changes, sizes, status, backers, objections |
| [`questions/`](questions/) | Plain answers to real questions, linking out to glossary and proposal pages |
| [`sources/`](sources/) | Dated digests of the key threads, posts and statements |

Other files:

- [`CONTRIBUTING.md`](CONTRIBUTING.md): page format and rules for adding or updating pages.
- [`OPEN-QUESTIONS.md`](OPEN-QUESTIONS.md): things that are disputed, unverified or unknown.
- [`WATCHLIST.md`](WATCHLIST.md): where to look for updates, used by the weekly refresh.
- [`scripts/check.py`](scripts/check.py): checks front matter and internal links, and rebuilds `llms.txt`.

## Scope and honesty rules

- Numbers come from a named source. When sources disagree, the page says so.
- A claim that comes from one forum post is attributed to that post, not stated as fact.
- "Unverified" and "unknown" are allowed answers. Guessing is not.
- No investment advice.

Snapshot as of 2026-12-12. The first pass was drafted by Claude for Micah Warren
and is meant to be corrected and extended by hand.
