# Prompt log

Kept as the assignment asked.

**What this file is, precisely:** the working prompts that drove the build, written
out in full and in order. It is **not** a verbatim chat transcript. The real session
was conversational — short instructions, corrections, a few dead ends — and a
screenshot dump of that would be longer and less useful than this. What's below is
the same work, stated as the instructions a person would need to reproduce it.

If you want the one-line version: **research everything before building anything, and
refuse to let an unsourced number into the output.** Those two rules produced most of
the difference.

---

## 0 — Framing

> [The assignment email, pasted verbatim.]

The first useful move was *not* writing. It was naming what was unknown: what Wylth
actually sells, how Nate Herk structures a brain, and what Kallaway's three hooks
specifically are. Nothing was drafted until all three were researched and cited.

## 1 — Research, before any building

> Research three things and keep them separate: (1) what Wylth is — their own
> positioning, modules, rails, published proof points, and anything they explicitly
> do NOT claim; (2) how Nate Herk structures a second brain — the levels, the folder
> layout, the Four C's, and what he says the job of a brain is; (3) Kallaway's three
> hooks — what the visual, spoken and text hook each do, the rules for each, and what
> makes them fail. Cite everything. Do not summarise from a snippet — read the source.

## 2 — Deciding the level

> Given the corpus is one project and a handful of concepts, which of Nate Herk's
> five levels is the right one to build at? Argue for the lowest level that solves
> the actual pain, not the most impressive. Write the decision and what it rules out
> into `context/decisions.md`.

→ Level 2. Reasoning in `context/decisions.md`.

## 3 — Building the brain

> Build the vault: `CLAUDE.md` as a router holding where things live and the house
> rules — not the knowledge itself. `context/` for evergreen facts. `wiki/` with an
> index, one page per subject, every page citing an S-number.
> `wiki/sources/sources.md` as the ledger. `memory.md` for durable observations.
> Then skills in `.claude/skills/`: each encodes a method as a checklist so output
> quality doesn't depend on my mood that day.

## 4 — The hook (ran `.claude/skills/hook-forge`)

> Use hook-forge. Subject: what a mutual fund distributor's workday looks like and
> what Wylth does to it. Produce text, spoken and visual hooks and run the alignment
> gate on them — cover two, check the third implies them. If it fails, rewrite rather
> than ship and hope. Then write the lock-in beat and name which lever it pulls.

→ `MUTUAL FUND DISTRIBUTORS / 11 TABS BEFORE 11 AM`, "Eleven tabs. Not even eleven
a.m.", a growing tab pile. Gate passed. Lock-in lever: proof.

## 5 — The script (ran `.claude/skills/reel-writer`)

> Use reel-writer with the hook from step 4. 40 seconds. Read
> `wiki/audiences/mutual-fund-distributor-india.md` first — write at *them*, in their
> language. Every product claim comes from `wiki/companies/wylth.md` and carries an
> S-number. Order the payoff beats so the least expected one lands last. Build a claim
> ledger. Check the spoken word count per scene against the pace budget.

## 6 — The constraint that shaped everything

> No invented statistics. If Wylth doesn't publish a number, the reel doesn't claim
> one. The "eleven tabs" figure is rhetorical — label it illustrative in the script
> itself, not just in your head, so nobody downstream mistakes it for research.

This is also why the reel does **not** reuse the ₹312.83 Cr figure visible on Wylth's
own dashboard screenshot: that's an illustrative mockup, not a company metric, and
quoting it back as one would have been exactly the error being guarded against.

## 7 — Render

> Render the visuals: 1080×1920, 30fps, one encoded file per scene, concatenated.
> Draw the busiest frame of each scene at full size and look at them before committing
> to a full render.

That check caught five defects — a tab counter that never reached 11, a hook breaking
to three lines, product chips covering the phone header, a card that read as an empty
box, and the AUM figure above.

## 8 — Matching the AIOS structure properly

> The reference video sets up more than we built: a priorities file separate from
> about-me, an `/audit` command that scores against the Four C's, a "level up" skill,
> and a 3D visualisation of the knowledge graph. Add equivalents. Write them from the
> Four C's framework directly — do not copy anyone's resource pack.

→ `context/priorities.md`, plus the `audit`, `level-up` and `brain-map` skills and
`tools/build_graph.py`. The map immediately found two orphaned skills, which is what
it is for. Fixed by making the router point at exact skill paths.

## 9 — Harness

> Should this live only as a Claude Code folder, or also as a claude.ai Project?

→ Claude Code folder is the base, because two copies drift and drift is the failure a
second brain exists to prevent. If a Project is wanted, point it at the GitHub repo
with the GitHub integration and sync, rather than uploading copies.

## 10 — The audit, published as-is

> Run the audit. Score honestly and do not round up.

→ **14/20.** Context 4, Connections 3, Capabilities 5, Cadence 2. Connections is low
because no live source is wired in yet; Cadence is low because a rhythm one day old
has not been exercised. Both left visible on purpose. A dashboard that only shows
green is a brochure.

## 11 — Voiceover: deliberately not automated

> Should the voiceover be mine or AI-generated?

→ Mine. The role is AI *implementation*; showing judgement about where a human belongs
in the loop is part of the answer, and a synthetic voice on a 40-second pitch reads as
low-effort to a human reviewer. Recorded scene by scene against the timings in
`script.md`.

## 12 — Catching the export

The first dubbed export came back at 478×850 and −25.3 LUFS — CapCut had downscaled it
and the voice was about 11 dB quieter than Instagram expects.

> Check whether the visuals were edited or just re-encoded. If they match the original
> render, take the audio track alone and mux it onto the full-resolution master, then
> normalise to −14 LUFS.

Frame comparison at four timestamps confirmed the visuals were unchanged, so the audio
moved onto the 1080×1920 master. No re-export needed.

---

## What I actually decided

The prompts above are instructions. These were the judgement calls, and they are the
part worth asking me about:

1. **Level 2, not Level 5** — and being able to say what Level 3 would have cost.
2. **A source ledger before a single line of script** — so no claim could drift in.
3. **Dropping Wylth's own published AUM figure**, because it is a mockup, not a metric.
4. **Writing the audit/level-up/brain-map skills from the framework** rather than
   importing someone else's pack, so they are mine to defend.
5. **Keeping a human in the loop for the voice**, then rescuing the resolution in
   software rather than re-recording.

## Related

[script](script.md) · [decisions](../../context/decisions.md) · [sources](../../wiki/sources/sources.md)
