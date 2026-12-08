---
name: level-up
description: Recommend the next concrete upgrade to this second brain — a connection, a skill, or a cadence — based on what it is actually being used for. Use after an audit, or when deciding whether to move up a level.
---

# level-up

Turns an audit score into **one next move**. Run `.claude/skills/audit` first; without
a score this recommends in the dark.

## The rule that governs everything here

> Find the lowest level that solves the pain. The highest level is not the goal.

Most "upgrades" are new infrastructure bought with a problem you don't have. Before
recommending anything, name the pain it removes. **If you can't name the pain, don't
recommend it** — say the brain is at the right level and stop. That is a valid and
common answer.

## Procedure

1. **Read the last 3–5 sessions' worth of evidence** — `memory.md`, project status
   files, recent decisions. What did I actually ask of this brain?
2. **Find the friction.** One of:
   - I re-explained something already written down → *routing* problem, not a level problem
   - I couldn't find a thing I knew was there → exact search failing → consider Level 3
   - I needed to trace how two things connect → consider Level 4
   - I did the same multi-step task three times → that's a **skill**, write it
   - Something needed doing on a schedule and didn't happen → that's **cadence**
3. **Name the cheapest fix for that friction.** Order of preference, cheapest first:
   fix the router → write a skill → add a pointer → add a cadence → change level.
4. **Say what it costs.** Every upgrade adds a failure mode. Name it. Semantic search
   loses whole-document context; automation fails silently; more skills mean more to
   maintain.

## Output

```
FRICTION OBSERVED:   <with evidence — quote the file or session>
CHEAPEST FIX:        <what to do>
COST OF THAT FIX:    <the new failure mode it introduces>
NOT RECOMMENDED YET: <the fancier thing, and the pain it would need before it's worth it>
```
