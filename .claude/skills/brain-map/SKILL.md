---
name: brain-map
description: Build an interactive 3D map of this brain — every file as a node, every link as an edge — to see what is connected, what is orphaned, and where knowledge is thin. Use when the brain has grown enough that its shape is no longer obvious.
---

# brain-map

A knowledge base you can't see the shape of is a knowledge base you'll let rot. This
renders the vault as a force-directed graph so the gaps are visible instead of
theoretical.

## Procedure

1. Run `tools/build_graph.py`. It walks the repo, treats every `.md` file as a node
   grouped by top-level folder, and reads edges from both markdown links and
   `[[wiki-links]]`.
2. It writes `tools/graph.json`.
3. Render it, or publish it into the overview page.

## What to actually look for

The picture is not the point. These four readings are:

- **Orphans** — nodes with no edges. Either link them or delete them. An unreachable
  page doesn't exist.
- **Hubs** — the most-linked nodes. These are the brain's real subjects. If a hub
  surprises you, your mental model of your own work is out of date.
- **Thin clusters** — a folder with few internal links is a topic you've collected
  rather than understood. Candidate for `grill-me`.
- **Bridges** — single edges joining two clusters. These are fragile. If that one
  page is wrong, two whole areas inherit the error.

Fix orphans before admiring the picture.
