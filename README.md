# Second brain

I was asked to build a second brain and use it to make a reel.

This is the brain. The reel is in [`assets/`](assets/). Everything in between — the
research, the decisions, the prompts, the sources — is in here too, because an output
is only as trustworthy as the thing that produced it.

---

## Watch this first

**[`assets/wylth-reel-40s.mp4`](assets/wylth-reel-40s.mp4)** — 40.5 seconds on what
Wylth does to a mutual fund distributor's day.

It opens with Kallaway's three hooks, aligned on one subject:

| | |
|---|---|
| **Text** | `MUTUAL FUND DISTRIBUTORS` / `11 TABS BEFORE 11 AM` |
| **Spoken** | "Eleven tabs. Not even eleven a.m." |
| **Visual** | A pile of browser tabs that won't stop growing |

Cover any two of those. The third still tells you what the video is about — that's the
alignment test, and the hook didn't ship until it passed.

The picture turns from red to indigo at 4.4 seconds, on the line *"the fix isn't
another tool, it's ten fewer."* You feel the fix a beat before you understand it.

Voice is mine. The role is AI implementation, and knowing where a human belongs in
the loop is part of the answer.

---

## What this actually is

Folders and markdown. No database, no runtime, nothing to install.

A router at the top says where everything lives. Topic wikis sit underneath it. A
source ledger sits under those, and every factual claim has to trace back to a line in
it. That's the whole architecture.

It's plain files on purpose. Claude Code opens it today; Codex or whatever comes next
can read the same folder tomorrow. A brain locked to one tool isn't a brain, it's a
subscription.

```
CLAUDE.md          the router — where things live, not what they are
AGENTS.md          the same instructions for non-Claude harnesses
memory.md          durable observations across sessions
context/           about me · priorities · voice · decision log
projects/          brief · status · script · prompt log
wiki/              concepts · companies · audiences · platforms · sources
.claude/skills/    seven skills that encode method
tools/             build_graph.py — renders the vault as a graph
```

**Start here:** [`CLAUDE.md`](CLAUDE.md) to see how it routes ·
[`wiki/sources/sources.md`](wiki/sources/sources.md) to see how claims are kept honest ·
[`projects/wylth-reel/script.md`](projects/wylth-reel/script.md) for the shot-by-shot script.

---

## The one rule

> Every factual claim that leaves this brain traces to a line in
> `wiki/sources/sources.md`. If it can't be sourced, it gets deleted — not softened.

That rule did real work. The reel contains **no invented statistics**. The one
rhetorical figure in it, "eleven tabs," is labelled illustrative inside the script so
nobody downstream mistakes it for research.

It also cost me a number I wanted. Wylth's own site shows ₹312.83 Cr on a dashboard
screenshot. It's a mockup, not a company metric — so it stayed out, even though it
would have looked good on screen. Quoting a company's placeholder back at them as a
real figure is the kind of mistake you only get to make once.

---

## Built at Level 2, deliberately

Nate Herk describes five levels, from exact search up to an autonomous always-on
brain. The point isn't to climb. It's to find the lowest level that solves the pain
you actually have.

Level 3 would add an embedding pipeline and a new failure mode — chunking destroys
whole-document context, so an embedded table can't tell you which week had the highest
sales. For one project and a handful of concepts, that's infrastructure bought with a
problem I don't have.

The reasoning and what it rules out are in
[`context/decisions.md`](context/decisions.md), so the next session doesn't
relitigate it.

---

## Self-audit: 14 out of 20

The [`audit`](.claude/skills/audit/SKILL.md) skill scores the brain against the Four
C's and returns one fix, not twenty.

| | Score | Why |
|---|---|---|
| **Context** | 4/5 | Router, priorities, a decision log with reasoning |
| **Connections** | 3/5 | Pointers are right, but no live source is wired in yet |
| **Capabilities** | 5/5 | Seven skills, each a method a stranger could follow |
| **Cadence** | 2/5 | The rhythm is defined but one day old |

I'd rather show you the two weak numbers than a score I rounded up. Cadence is earned
over weeks; claiming it on day one would be a lie the file itself could disprove.

**The one fix:** wire a single real connection before adding anything else.
Connections is the lowest score and the one that compounds.

---

## Seeing its shape

```bash
python3 tools/build_graph.py
```

Every file becomes a node, every link an edge — including the pointers the router
uses, which are real connections even though they aren't clickable. Right now:
**30 files, 89 links, 0 orphans**, with `CLAUDE.md` as the biggest hub.

The first time I ran it, two skills came back orphaned. That's exactly what it's for —
an unreachable page may as well not exist. Fixed by making the router point at exact
paths.

---

## Decisions I'd defend

1. **Level 2, not Level 5** — and I can tell you what Level 3 would have cost.
2. **A source ledger before a single line of script**, so no claim could drift in.
3. **Dropping Wylth's own published figure**, because it's a mockup, not a metric.
4. **Writing the audit and brain-map skills from the Four C's framework** rather than
   importing someone else's pack, so they're mine to defend.
5. **Keeping a human on the voiceover**, then rescuing a bad export in software
   instead of re-recording it.

The full prompt log is in
[`projects/wylth-reel/prompts-log.md`](projects/wylth-reel/prompts-log.md). It's
written out as working instructions rather than a chat transcript, and it says so.

---

Pranav Singh Patil · [pranavsingh.vercel.app](https://pranavsingh.vercel.app) ·
[github.com/pranavsinghpatil](https://github.com/pranavsinghpatil) ·
[linkedin.com/in/pranavsinghpatil](https://www.linkedin.com/in/pranavsinghpatil)
