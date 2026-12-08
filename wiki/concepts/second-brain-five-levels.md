# Second brain: the five levels

**Source:** Nate Herk, *Every Level of a Claude Second Brain Explained*.
See `wiki/sources/sources.md` → S3, S4.

A second brain is **folders and markdown files** — notes, transcripts, threads —
organised so an agent can find them again. Because it's only files, any harness can
read it; it isn't tied to one tool.

Its job: ingest things and **route them to the right place**. The test is whether
the agent can find it again, and whether you could. The design rule that follows:
**work backward from how you'll ask for the data**, because retrieval determines
storage.

## The levels

| Level | Question it answers | Mechanism |
|---|---|---|
| **1. Search & routing** | Can I find a file or fact by exact name? | A routing file (`CLAUDE.md`) that says where things live |
| **2. Topic wikis & memory** | Can I pull everything on a topic together? | Wikis with an index and links; an auto-updating memory file |
| **3. Semantic search** | Can I find things by meaning, not wording? | Chunk → embed → vector store |
| **4. Knowledge graphs** | Can I trace relationship chains? | Entities and edges |
| **5. Autonomous** | Does it refresh itself? | Scheduled sync, always-on agent |

## The important part

**Don't climb.** Find the lowest level that actually solves your pain, so you stop
re-explaining things and the agent always knows where to look. Level 5 is not the
goal; Herk says he runs most of his own project at Level 2.

Level 3 carries a real cost worth naming: chunking can destroy whole-document
context — ask "which week had the highest sales" of an embedded table and the chunk
that comes back can't answer it. Some data should stay as plain markdown.

## This brain

Level 2, deliberately. See `context/decisions.md` → 2026-12-08.

## Related

[four-cs](four-cs.md) · [decisions](../../context/decisions.md) · [CLAUDE](../../CLAUDE.md)
