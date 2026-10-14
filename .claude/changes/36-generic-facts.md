---
task: 36
bump: minor
format: false
renderer: false
---
- Every fact on `/facts/code` now shows how it is captured. A rule fact outlines each branch it keeps as a formula run as code; a hand-written reader marks each value where a shared helper read it, with a picker for readers whose values lie in several functions. Of 232 facts on 1.22, none shows "no span is marked" (before: 171 showed no marks).
- New fact shapes: `Collect` (a pattern matched many times, grouped), `PerBranch` (one shape per branch of a chain or dispatch), `Join` (several readers under their names) and `Run` (a formula run at chosen inputs). 29 hand readers moved onto shapes: 90 shapes, 49 rules and 93 hand readers, each remaining hand reader listed with why no shape fits.
- No fact reads the game's code with a regex any more, nor with a tree-sitter `#match?` predicate (before: 77 facts used regex, 35 of them only regex; 40 predicates). A test fails on either, with an allow-list naming the four uses on values the tree already isolated.
- Readers that broke on older builds now read them: 12 facts gained builds (`class_drops` 46, `tempest_drops` 51, `coral_kid_swaps` and `summoning_discounts` 48, `boss_rules` 16 among them), every gained value the later builds' or that build's own. `arcade_grants` on 1.00 to 1.04c now reads three rewards' draw thresholds, and `npc_appearance` on 12 early builds the Woodsman's first level, which every later build has.
- Finding a block's function takes about 10 ms instead of 2.5 s a call, and the rewritten readers no longer canonicalise the code around every occurrence of a common name.

`format` and `renderer` were measured: the facts section (`_customblocks.json`)
written by the old and new readers from the same 1.22 bundle is byte-identical,
and no repository, model or logic module changed. On 1.00 it differs only by the
gained facts and the two differences above. All 232 facts were read on all 53
archived builds with both: 218 identical, 12 gaining builds, 2 differing as
above, none lost. Tests ran in the worktree, which has no `generated/`: tests
that read 1.22 sections skipped there, and the readers were checked on the
archived bundles directly.
