#!/usr/bin/env python3
"""Validate bitcoin-kb pages and (with --write) regenerate llms.txt.

Checks: front matter present; required fields per type; last_checked is a date;
relative links (in body and `related`) point to existing files.
No third-party dependencies.
"""
import os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDERS = ["basics", "glossary", "people", "proposals", "questions", "sources"]
REQUIRED = {"title", "type", "summary", "last_checked", "sources"}
SITE = "https://micah541.github.io/bitcoin-kb"  # placeholder until the repo exists

def parse(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fm, body, meta, key = text[4:end], text[end + 5:], {}, None
    for line in fm.splitlines():
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val.startswith("'") and val.endswith("'") and len(val) >= 2:
                val = val[1:-1].replace("''", "'")
            meta[key] = [] if val == "" else val
        elif line.strip().startswith("- ") and key:
            if not isinstance(meta.get(key), list):
                meta[key] = []
            meta[key].append(line.strip()[2:].strip())
    return meta, body

def main():
    errors, pages = [], {f: [] for f in FOLDERS}
    for folder in FOLDERS:
        d = os.path.join(ROOT, folder)
        for name in sorted(os.listdir(d)):
            if not name.endswith(".md"):
                continue
            path = os.path.join(d, name)
            rel = f"{folder}/{name}"
            meta, body = parse(path)
            if meta is None:
                errors.append(f"{rel}: missing front matter"); continue
            try:
                import yaml  # optional: stricter check when PyYAML is installed
                fm_text = open(path, encoding="utf-8").read().split("\n---\n", 1)[0][4:]
                yaml.safe_load(fm_text)
            except ImportError:
                pass
            except Exception as ex:
                errors.append(f"{rel}: invalid YAML front matter ({ex.__class__.__name__})")
            missing = REQUIRED - meta.keys()
            if missing:
                errors.append(f"{rel}: missing {sorted(missing)}")
            try:
                datetime.date.fromisoformat(str(meta.get("last_checked", "")))
            except ValueError:
                errors.append(f"{rel}: bad last_checked")
            links = re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", body) + list(meta.get("related") or [])
            for link in links:
                if re.match(r"^[a-z]+://", link) or link.startswith("mailto:"):
                    continue
                target = os.path.normpath(os.path.join(d, link))
                if not os.path.exists(target):
                    errors.append(f"{rel}: broken link {link}")
            pages[folder].append((rel, meta.get("title", name), meta.get("summary", ""), meta.get("last_checked", "")))
    for e in errors:
        print("ERROR", e)
    total = sum(len(v) for v in pages.values())
    print(f"{total} pages checked, {len(errors)} errors")
    if "--write" in sys.argv:
        write_llms(pages)
    return 1 if errors else 0

def write_llms(pages):
    heads = {
        "basics": "Basics (plain-language answers to beginner questions; start here if new)",
        "questions": "Questions (direct answers with more detail)",
        "glossary": "Glossary (one term per page)",
        "proposals": "Proposals (what each changes, sizes, status, objections)",
        "people": "People (who argues what, with links to their own writing)",
        "sources": "Source digests (dated summaries of key threads)",
    }
    newest = max(p[3] for v in pages.values() for p in v)
    out = [
        "# bitcoin-kb",
        "",
        "> Short, dated, sourced markdown pages on Bitcoin's 2026 debate about moving off "
        "secp256k1: P-521, SHRINCS, SLH-DSA/SPHINCS+, P2MR (BIP 360), tripwires, witness "
        "space. Read this index, then open only the pages you need. Every page has "
        "`last_checked` and `sources` in its front matter; treat claims older than a few "
        "weeks as possibly stale and prefer the linked primary sources.",
        "",
        f"Last updated: {newest}. Unresolved items: OPEN-QUESTIONS.md. Update sources: WATCHLIST.md.",
        "",
    ]
    for folder in ["basics", "questions", "glossary", "proposals", "people", "sources"]:
        out.append(f"## {heads[folder]}")
        out.append("")
        for rel, title, summary, _ in pages[folder]:
            out.append(f"- [{title}]({rel}): {summary}")
        out.append("")
    out += ["## Meta", "",
            "- [FAQ](FAQ.md): every beginner question in one list, in the asker's words",
            "- [README](README.md): what this repo is and how it is organized",
            "- [Open questions](OPEN-QUESTIONS.md): disputed or unverified items",
            "- [Watchlist](WATCHLIST.md): where updates come from",
            "- [Related work](RELATED-WORK.md): other Bitcoin knowledge bases for models",
            "- [Contributing](CONTRIBUTING.md): page format", ""]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(out))
    print("wrote llms.txt")

if __name__ == "__main__":
    sys.exit(main())
