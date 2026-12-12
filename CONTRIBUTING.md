---
title: 'How to add or update a page'
type: meta
last_checked: 2026-12-12
---

# Page format

Every page is one idea, short (aim for under 400 words), and starts with front matter:

```yaml
---
title: Plain title
type: glossary | proposal | question | source
summary: One sentence. This line is copied into llms.txt.
last_checked: YYYY-MM-DD      # date someone last verified the page against its sources
status: draft | proposed | ... # proposals only
confidence: high | medium | low  # how settled the content is
sources:
  - https://...
related:
  - ../glossary/shrincs.md
---
```

Body conventions:

1. First paragraph answers the question or defines the term in plain words.
2. Every claim, number and "who proposes this" carries an inline link to its source,
   for example "5,777 bytes ([SHRINCS draft, Aug 2026](https://groups.google.com/g/bitcoindev/c/HbVboXIFiG8))".
   A reader asking "how do we know?" should be one click from the answer.
   Name people as they appear in the source (forum handle or real name).
3. Disagreements get a "Disputed" or "Uncertain" line, never a silent pick.
4. Link to other pages with relative links. Link outward only to primary sources
   (BIPs, mailing list, Delving Bitcoin, papers, official statements) where possible.
5. Mark your own arithmetic as "(our arithmetic)".

# Adding things

Questions are added as they come up: research, write a `questions/` page that answers
in the first paragraph, link every claim, and add or update glossary and proposal pages
it touches. If the question rests on a mistaken premise, say so plainly at the top.


- New term: add `glossary/<term>.md`.
- New proposal: add `proposals/<name>.md` with sections What it changes, Sizes,
  Status, Who backs it, Objections, Links.
- New question: add `questions/<question-slug>.md`. Start with a one-paragraph answer.
- New important thread: add `sources/YYYY-MM-DD-<slug>.md` with a dated digest.

Then run:

```sh
python3 scripts/check.py          # validate front matter and links
python3 scripts/check.py --write  # also regenerate llms.txt
```

## Beginner questions

Every beginner question gets its own page in `basics/` (type `basic`), with an `asked_as`
field holding the original wording, a one-sentence answer first, plain language, inline
source links, and a "Want more?" list pointing to the detailed pages. Add a row to
`FAQ.md` in the asker's words.
