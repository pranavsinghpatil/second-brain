# The Four C's

**Source:** Nate Herk's AI-operating-system framework.
See `wiki/sources/sources.md` → S3, S4.

Four layers for an AI operating system. For a second brain specifically, the first
two carry most of the weight.

## Context — evergreen

Holistic information about you and the business that is **still true in a year**:
decisions, priorities, project status, who you are. This is what stops you
re-explaining yourself every session. Lives in `context/` and `wiki/`.

## Connections — fast-moving

Data that changes constantly: email, chat threads, CRM records, customer data.

The counter-intuitive rule: **don't ingest it.** Pull it in and it becomes noise
that drowns the evergreen layer. Instead the agent should know *where to look*, in
order — check the priorities file, then the wikis and transcripts, then the live
system.

## Capabilities — what it can do

Skills and subagents that turn a knowledge store into something that acts. In this
brain: `.claude/skills/`.

## Cadence — when it acts

Scheduled and triggered work; the difference between a reference library and a
system. In this brain, a weekly review loop defined in `CLAUDE.md`.

## Mapped onto this repository

| C | Where it lives here |
|---|---|
| Context | `context/`, `wiki/`, `memory.md` |
| Connections | the routing table in `CLAUDE.md` — pointers, not copies |
| Capabilities | `.claude/skills/` — hook-forge, reel-writer, ingest, grill-me |
| Cadence | weekly review + post-ingest index update, defined in `CLAUDE.md` |

## Related

[second-brain-five-levels](second-brain-five-levels.md) · [CLAUDE](../../CLAUDE.md) · [priorities](../../context/priorities.md)
