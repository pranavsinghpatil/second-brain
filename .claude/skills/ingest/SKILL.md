---
name: ingest
description: Route a transcript, article, note or meeting recording into the right wiki page and log its source. Use whenever new raw material arrives that should become part of the brain.
---

# ingest

Raw material does not get stored where it landed. It gets **routed**.

## Procedure

1. **Read it.** All of it. Summarising from a snippet is how wrong facts enter.
2. **Classify.** Which single page does this belong to?
   - a framework or technique → `wiki/concepts/<slug>.md`
   - a company or product → `wiki/companies/<slug>.md`
   - an audience and their pains → `wiki/audiences/<slug>.md`
   - a platform's constraints → `wiki/platforms/<slug>.md`
   - a fact about me → `context/about-me.md`
   - a choice I made → `context/decisions.md`
   - live, fast-moving data → **do not ingest.** Add a pointer to the routing
     table in `CLAUDE.md` instead. Ingesting it turns the brain into noise.
3. **Write in my own words.** Paraphrase. No long verbatim passages — this brain is
   a set of notes, not a mirror of someone else's work. Short quotes only where the
   exact wording carries the meaning.
4. **Assign an S-number** in `wiki/sources/sources.md` with the retrieval date and
   what the source is used for.
5. **Cite inside the page** so a future reader can trace any line back.
6. **Separate fact from inference.** If you concluded it rather than read it, mark it.
7. **Update `wiki/index.md`** in the same turn. An unreachable page doesn't exist.

## The retrieval test

Before finishing, ask the question you'd actually ask in three months, out loud. Can
the router get you to this page from `CLAUDE.md` in one hop? If not, fix the routing
table, not the page.
