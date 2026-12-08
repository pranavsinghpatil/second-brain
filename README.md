# Second brain

A working second brain: **folders and markdown files**, nothing else. No database,
no runtime, no lock-in. Any agent harness — Claude Code, Codex, whatever comes next —
can open this folder and immediately know who I am, what I'm working on, what I've
already decided, and where every claim came from.

Built following Nate Herk's method. Deliberately at **Level 2** of his five levels:
a routing file, topic wikis with an index, and an auto-updating memory file. Not
Level 5, because Level 2 is the lowest level that solves my actual problem.

## Start here

| File | What it is |
|---|---|
| **[CLAUDE.md](CLAUDE.md)** | The router. Loads automatically. Holds *where* knowledge lives, not the knowledge. |
| [wiki/index.md](wiki/index.md) | Every knowledge page, reachable in one hop |
| [wiki/sources/sources.md](wiki/sources/sources.md) | The citation ledger. Every claim traces here or it doesn't ship. |
| [projects/wylth-reel/](projects/wylth-reel/) | The project this brain was first used for |

## Layout

```
CLAUDE.md          router + house rules
AGENTS.md          same instructions for non-Claude harnesses
memory.md          auto-memory: durable observations across sessions
context/           evergreen — about me, priorities, voice, decision log
projects/          live work — brief, status, output per project
wiki/              topic pages: concepts, companies, audiences, platforms, sources
.claude/skills/    capabilities: hook-forge, reel-writer, ingest, grill-me,
                   audit, level-up, brain-map
tools/             build_graph.py — renders the vault as a graph
```

## The Four C's, mapped

| C | Here |
|---|---|
| **Context** | `context/`, `wiki/`, `memory.md` — evergreen, still true in a year |
| **Connections** | the routing table in `CLAUDE.md` — *pointers* to fast-moving data, never copies of it |
| **Capabilities** | `.claude/skills/` — seven skills |
| **Cadence** | weekly review, index update after every ingest, monthly `audit` → `level-up` |

## The one rule that matters

> Every factual claim that leaves this brain traces to a line in
> `wiki/sources/sources.md`. If it can't be sourced, it gets deleted — not softened.

That rule is why the Wylth reel contains no invented statistics, and why the one
rhetorical figure in it is labelled illustrative inside the script itself.

## Seeing its shape

```bash
python3 tools/build_graph.py
```

Emits `tools/graph.json` — a node per file, an edge per link, including the pointers
the router uses. Current state: **30 files, 87 links, 0 orphans**, biggest hub
`CLAUDE.md`. The `brain-map` skill explains what to read from it: orphans to fix,
hubs that reveal the real subjects, thin clusters that were collected rather than
understood, and bridges whose failure would poison two areas at once.

## Honest self-audit

Run the `audit` skill. Current score **14/20** — Context 4, Connections 3,
Capabilities 5, Cadence 2. Connections is the weakest because no live source is wired
in yet, and Cadence is earned over weeks rather than claimed on day one. The rule the
skill enforces: score what is there, not what is intended.

## What it produced

**[`assets/wylth-reel-40s.mp4`](assets/wylth-reel-40s.mp4)** — a 40.5 second reel on
how Wylth changes a mutual fund distributor's day, opened with Kallaway's three
aligned hooks. 1080×1920, motion graphics, voiceover recorded live rather than
synthesised.

The shot-by-shot script, the claim ledger and the prompt log are in
[`projects/wylth-reel/`](projects/wylth-reel/). Every claim in the reel traces to a
line in [`wiki/sources/sources.md`](wiki/sources/sources.md); the one rhetorical
figure is labelled illustrative inside the script.

---

Pranav Singh Patil · [pranavsingh.vercel.app](https://pranavsingh.vercel.app) ·
[github.com/pranavsinghpatil](https://github.com/pranavsinghpatil)
