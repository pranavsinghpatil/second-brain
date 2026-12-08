# Prompt log

Kept as the assignment asked. These are the prompts that actually drove the work, in
order, lightly trimmed. The point of logging them is reproducibility: run these
against this repo and you should land somewhere very close to the same output.

---

## 0 — Framing

> [The assignment email, pasted verbatim.]

The first useful move was *not* writing anything. It was deciding what was unknown:
what Wylth actually sells, how Nate Herk structures a brain, and what Kallaway's
three hooks specifically are. All three got researched before a word was drafted.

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
> index, one page per subject, every page citing an S-number. `wiki/sources/sources.md`
> as the ledger. `memory.md` for durable observations. Then four skills in
> `.claude/skills/`: hook-forge, reel-writer, ingest, grill-me. Each skill encodes a
> method as a checklist so output quality doesn't depend on my mood that day.

## 4 — The hook (ran `.claude/skills/hook-forge`)

> Use hook-forge. Subject: what a mutual fund distributor's workday looks like and
> what Wylth does to it. Produce text, spoken and visual hooks and run the alignment
> gate on them — cover two, check the third implies them. If it fails, rewrite rather
> than ship and hope. Then write the lock-in beat and name which lever it pulls.

→ `MUTUAL FUND DISTRIBUTORS / 11 TABS BEFORE 11 AM`, "Eleven tabs. Not even eleven
a.m.", tab pile. Gate passed. Lock-in lever: proof.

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

That check caught five problems — a counter that never reached 11, a hook breaking to
three lines, chips landing on top of the phone header, and the AUM figure above.

## 8 — What was deliberately left to a human

The voiceover. See `context/decisions.md`.

## Related

[script](script.md) · [decisions](../../context/decisions.md) · [sources](../../wiki/sources/sources.md)
