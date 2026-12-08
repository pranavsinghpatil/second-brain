#!/usr/bin/env python3
"""Walk the vault and emit tools/graph.json: a node per markdown file, an edge per link.

Edges come from three places, because a brain links to itself in three ways:
  1. markdown links            [text](../wiki/x.md)
  2. wiki links                [[x]]
  3. bare path mentions        `wiki/companies/wylth.md` in prose or a routing table

(3) matters most here: the router points at files by path, and those pointers are
real edges even though they are not clickable.
"""
import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {'.git', 'node_modules', 'assets', 'tools'}
GROUPS = {'context': 'Context', 'projects': 'Projects', 'wiki': 'Wiki',
          '.claude': 'Capabilities'}

def group_of(rel: Path) -> str:
    top = rel.parts[0]
    if top in GROUPS:
        return GROUPS[top]
    return 'Root'

files = []
for p in sorted(ROOT.rglob('*.md')):
    rel = p.relative_to(ROOT)
    if any(part in SKIP for part in rel.parts):
        continue
    files.append(rel)

by_path = {str(r).replace(os.sep, '/'): i for i, r in enumerate(files)}
by_stem = {}
for i, r in enumerate(files):
    stem = r.stem if r.stem != 'SKILL' else r.parent.name
    by_stem.setdefault(stem.lower(), i)

MD   = re.compile(r'\[[^\]]*\]\(([^)]+?\.md)\)')
WIKI = re.compile(r'\[\[([^\]|]+)')

nodes, edges, seen = [], [], set()
for i, rel in enumerate(files):
    text = (ROOT / rel).read_text(encoding='utf-8')
    stem = rel.stem if rel.stem != 'SKILL' else rel.parent.name
    nodes.append({
        'id': str(rel).replace(os.sep, '/'),
        'name': stem,
        'group': group_of(rel),
        'words': len(text.split()),
    })
    targets = set()
    for m in MD.findall(text):
        t = os.path.normpath(os.path.join(str(rel.parent), m)).replace(os.sep, '/')
        if t in by_path:
            targets.add(by_path[t])
    for m in WIKI.findall(text):
        j = by_stem.get(m.strip().lower())
        if j is not None:
            targets.add(j)
    for path, j in by_path.items():            # bare path mentions
        if j != i and path in text:
            targets.add(j)
    for j in targets:
        if j == i:
            continue
        key = (min(i, j), max(i, j))
        if key in seen:
            continue
        seen.add(key)
        edges.append({'source': nodes[i]['id'], 'target': str(files[j]).replace(os.sep, '/')})

deg = {n['id']: 0 for n in nodes}
for e in edges:
    deg[e['source']] += 1
    deg[e['target']] += 1
for n in nodes:
    n['deg'] = deg[n['id']]

out = {'nodes': nodes, 'links': edges}
(Path(__file__).parent / 'graph.json').write_text(json.dumps(out, indent=1))

orphans = [n['name'] for n in nodes if n['deg'] == 0]
hubs = sorted(nodes, key=lambda n: -n['deg'])[:5]
print(f'{len(nodes)} nodes, {len(edges)} edges')
print('hubs:   ' + ', '.join(f"{h['name']}({h['deg']})" for h in hubs))
print('orphans: ' + (', '.join(orphans) if orphans else 'none'))
