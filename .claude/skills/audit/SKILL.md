---
name: audit
description: Score this second brain against the Four C's and report what is actually missing. Use periodically, or when the brain starts feeling stale, vague, or like it is being re-explained to.
---

# audit

Scores the brain on Context, Connections, Capabilities, Cadence. The output is a
**scorecard plus the single highest-leverage fix** — not a list of everything
imaginable. A list of twenty suggestions gets ignored; one gets done.

## Procedure

Walk the repo. For each C, score 0–5 against these tests.

### Context — /5
- [ ] `context/about-me.md` exists and would still be true in a year
- [ ] `context/priorities.md` reflects *this* quarter, not last
- [ ] `context/decisions.md` has decisions with reasoning and what they rule out
- [ ] Every wiki page cites sources
- [ ] No page contradicts another

### Connections — /5
- [ ] The router names where fast-moving data lives
- [ ] Fast-moving data is **pointed at, not ingested** (ingesting it is a failure, not a win)
- [ ] The lookup order is explicit: which source to check first, second, third
- [ ] Dead pointers removed

### Capabilities — /5
- [ ] Skills exist for the tasks actually done repeatedly
- [ ] Each has frontmatter with a description that says *when* to use it
- [ ] Each encodes a method, not a vibe — a reader could follow it without me
- [ ] No skill duplicates another

### Cadence — /5
- [ ] A review rhythm is defined and named in `CLAUDE.md`
- [ ] The post-ingest index update is actually happening
- [ ] `memory.md` has entries from more than one session
- [ ] Finished projects have been closed out, not left "in progress" forever

## Output

```
CONTEXT      ?/5   one line on what's weakest
CONNECTIONS  ?/5
CAPABILITIES ?/5
CADENCE      ?/5
-------------------
THE ONE FIX: <the single change with the most leverage, and why it beats the others>
```

Then ask whether to make that fix now. Do not make it unasked — an audit that
rewrites things is no longer an audit.

## Honesty rule

Score what is there, not what is intended. A brain that scores 11/20 honestly is more
useful than one that scores 18/20 by being generous with itself.
