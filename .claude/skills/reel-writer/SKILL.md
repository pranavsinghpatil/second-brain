---
name: reel-writer
description: Turn a brief into a timed, shot-by-shot script for a 30-60 second vertical video, with on-screen text, voiceover lines and per-scene durations. Use for Instagram Reels, Shorts or TikTok scripts, or to re-time an existing script.
---

# reel-writer

## Preconditions

1. Read `wiki/platforms/instagram-reels.md` for format constraints.
2. Read the audience page in `wiki/audiences/` — the script is written at *them*.
3. Read the product or company page in `wiki/companies/` — claims come from there.
4. Run `.claude/skills/hook-forge` first. The hook is not a scene you write later.

## Hard rules

- **Word budget:** spoken delivery lands at ~2.9 words/second for this format.
  A 40-second reel is **≈115 words of voiceover**. Count them. Over budget means
  the voiceover gets rushed and the reel reads cheap.
- **Visual change every 2–4 seconds.** Nothing static past 5 seconds.
- **On-screen text is a headline, never a transcript** of the voiceover.
- Two lines of text on screen maximum.
- Every claim traces to an S-number in `wiki/sources/sources.md`. An illustrative
  figure is labelled illustrative in the script itself, not just in your head.
- Last 2–4 seconds are the CTA and the brand. Don't let it eat the payoff.

## Shape

| Beat | Time | Job |
|---|---|---|
| Hook | 0–3s | Stop the scroll. All three hooks aligned. |
| Snapback | 3–5s | Overturn the expectation. |
| Lock-in | 5–11s | Confirm the claim with proof. |
| Payoff beats | 11–33s | 3–4 concrete capabilities, one per scene, most → least obvious |
| Kicker | 33–37s | The emotional point. The thing a competitor can't say. |
| CTA | 37–40s | One action. Brand lockup. |

Order the payoff beats so the *least expected* one lands last — that's the beat
people quote back.

## Output format

A table, one row per scene: `#  |  in–out  |  on-screen text  |  voiceover  |  visual direction`.
Then a word count, a total duration, and a note on what to film or render.

## Self-check before returning

- [ ] Total duration inside the brief's window
- [ ] Voiceover word count inside budget
- [ ] Hook passes the alignment gate
- [ ] No scene longer than 5s
- [ ] Every number sourced or labelled illustrative
- [ ] Read the whole voiceover aloud on a timer — it fits
