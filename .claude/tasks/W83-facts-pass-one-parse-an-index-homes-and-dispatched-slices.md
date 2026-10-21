# Task W83 — The facts pass: one parse, an index, homes, and slices dispatched to workers

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. **Starts after W72 merges** (it reshapes how facts match) and after W82 (its profile and caching). This task may change `core/extract`, `facts/` and the shapes.

## Source

The maintainer, 2026-10-21: one smart coordinator parses the bundle once and distributes sections of it to workers, instead of every worker holding the whole tree. Today the facts pass parses once with tree-sitter and runs about 207 facts one after another (`read_facts`, 260–300 s on 1.23; slowest scene_monsters 29 s, random_event_loot 15 s, dialogue 13 s, frog_cauldron 10 s); 188 facts are `at=WHOLE_FILE` and walk the whole tree. A tree-sitter tree cannot be sent to another process; text can.

## The work

1. **An index, built once from the one parse**: string literal → nodes, function and branch name → node; facts find their candidates through it instead of walking the tree.
2. **Homes**: a fact that matches records the named code it matched in (`_customBlock_X`, a `"Name"==e` branch), by name, not offset; kept per build.
3. **Reuse**: a fact whose home's text equals the last build's reuses its record; a hotfix runs in seconds.
4. **Dispatch**: the coordinator holds the only full tree, cuts each changed fact's home as text and sends it to a worker that parses and matches just that slice; memory stays near one tree. A fact whose home moved or vanished runs on the full tree in the coordinator and records its new home; every such fact is listed on `update-checklist`, never skipped silently.
5. Output byte-identical to a serial full run on every archived build (a test), and the run reports per-fact time, reuse and fallbacks.

## Acceptance

`extract --facts-only` on 1.23 from scratch and on a build with one changed block, timed against today's 260–300 s, with peak memory; identical records; tests check invariants. **CHECK, DON'T RECALL.**
