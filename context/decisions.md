# Decision log

Append-only. Each entry: date, decision, why, what it rules out.

## 2026-12-08 — Second brain built at Level 2, not Level 5

**Decision:** Routing file + topic wikis + auto-memory. No vector database, no
knowledge graph, no always-on sync.

**Why:** The pain this brain has to solve is *re-explaining context* and *losing
where a claim came from*. Level 2 solves both. Semantic search would add
infrastructure and a new failure mode (chunking loses whole-document context) for a
problem I don't have at this corpus size.

**Rules out:** Pinecone/Supabase embedding pipeline, LightRAG, cron-driven refresh —
until the corpus is big enough that exact search and an index actually fail me.

## 2026-12-08 — Reel delivered as rendered visuals + a dub script, not an AI voiceover

**Decision:** Render the motion graphics and on-screen text; record the voiceover in
my own voice.

**Why:** The submission is for an AI *implementation* role. Showing judgement about
where a human belongs in the loop is part of the answer. A synthetic voice on a
40-second pitch also reads as low-effort to a human reviewer.

**Rules out:** Fully automated end-to-end render with TTS narration.

## 2026-12-08 — No invented statistics in the Wylth reel

**Decision:** Every product claim traces to Wylth's own public material; the one
rhetorical figure ("eleven tabs") is labelled illustrative in the script.

**Why:** A fabricated stat in a hiring submission is disqualifying, and it would be
caught by anyone who works at the company.

**Rules out:** "Saves X hours a week", "Y% more AUM" — unless Wylth publishes it.

## Related

[second-brain-five-levels](../wiki/concepts/second-brain-five-levels.md) · [script](../projects/wylth-reel/script.md)
