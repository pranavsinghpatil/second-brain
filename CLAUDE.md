# CLAUDE.md — the router

You are my second brain. This file loads automatically when an agent opens this
folder. It does not hold knowledge. It holds **where knowledge lives** and **how to
behave**. Read it, then go to the file that answers the question.

## Who I am

Pranav Singh Patil — B.E. Computer Engineering (JSPM's Imperial College of
Engineering & Research, Pune, 2021–2025). I build AI/ML systems and I am applying
for AI implementation roles. Full detail: `context/about-me.md`.

## The job of this brain

Ingest notes, transcripts and research → route them to the right file → make them
findable later. The test is simple: **can the agent find it again, and could I?**
Store things the way I will later ask for them.

## Routing table

| If the question is about… | Go to |
|---|---|
| Who I am, how I write, what I'm optimising for | `context/about-me.md`, `context/voice-and-style.md` |
| What I'm pushing on this quarter | `context/priorities.md` |
| A choice already made and why | `context/decisions.md` |
| What I'm working on right now | `projects/<project>/status.md` |
| A concept, framework or technique | `wiki/concepts/<slug>.md` — start at `wiki/index.md` |
| A company or product | `wiki/companies/<slug>.md` |
| An audience and their pain | `wiki/audiences/<slug>.md` |
| Where a claim came from | `wiki/sources/sources.md` |
| What I learned about myself in past sessions | `memory.md` |

If the answer is not in a file, say so and ask whether to ingest it. **Never invent a
fact and never invent a number.** Every factual claim that leaves this brain must
trace to a line in `wiki/sources/sources.md`.

## Rules of the house

1. **Context before output.** Read the relevant wiki page before writing anything
   that will be seen by someone else.
2. **One file per subject.** A fact about Wylth goes in `wiki/companies/wylth.md`,
   not in whichever file you happen to have open.
3. **Claims are cited or cut.** If a statistic has no source line, delete it rather
   than soften it. An illustrative figure must be labelled illustrative.
4. **Append, don't overwrite.** Keep superseded decisions with a date; history is
   useful.
5. **Skills over improvisation.** If `.claude/skills/` has a skill for the task, use
   it. They encode method so output quality doesn't depend on my mood.

## Capabilities

See `.claude/skills/`:

- [`hook-forge`](.claude/skills/hook-forge/SKILL.md) — write three aligned hooks (visual, spoken, text) to Kallaway's method
- [`reel-writer`](.claude/skills/reel-writer/SKILL.md) — turn a brief into a timed, shot-by-shot short-form script
- [`ingest`](.claude/skills/ingest/SKILL.md) — route a transcript, article or note into the wiki and log its source
- [`grill-me`](.claude/skills/grill-me/SKILL.md) — interview me on a topic until the brain actually understands it
- [`audit`](.claude/skills/audit/SKILL.md) — score this brain against the Four C's and name the one fix worth making
- [`level-up`](.claude/skills/level-up/SKILL.md) — turn that score into the next concrete upgrade, cheapest first
- [`brain-map`](.claude/skills/brain-map/SKILL.md) — render the vault as a graph so orphans and thin clusters are visible

## Cadence

Weekly: re-read `projects/*/status.md`, close what's done, update `memory.md`.
After every ingest: update `wiki/index.md` so the new page is reachable.
Monthly, or when the brain feels stale: run `audit`, then `level-up`. Do the one fix,
not all of them.

## Also readable by other agents

`AGENTS.md` is a pointer to this file so Codex and other harnesses load the same
instructions. The brain is only folders and markdown — it is not tied to one tool.
