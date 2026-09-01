---
task: 62
bump: minor
format: true
renderer: false
---
- Every NPC now derives where it stands. `Npc.derivedMaps` lists each map the
  game's own data places it in, with the map's internal name, its display name
  and which source vouches for the placement. **112 of 121 NPCs placed, 9 in
  more than one map, 9 placed nowhere.**
- Two sources are joined and neither is blended into the other: an NPC actor
  standing on a map, named by the map's own compiled behaviour, and the shipped
  `MapMainNPC` table. Every placement records which -- **64 both, 40 an actor
  only, 19 the table only** -- because a table naming a map's headline NPC is a
  weaker claim than a figure standing on it, and a fifth of that table's values
  are monster ids.
- **The wiki's declared location is left exactly as it was**, byte-identical for
  all 121 rows. Where it disagrees with the map the NPC stands in, the
  disagreement is recorded and never resolved: `Trappers Folly` against
  `Trappers Folley` is the developer's own, and nothing says which was meant.
- `reports/npc-placement.md` is new: every NPC, both answers side by side, the
  **5 disagreements** with both spellings printed, and the 9 nowhere with what is
  known about each instead of a guess.

`format` was measured, not judged: the same capture exported with the old code
and the new differs in **6 files of the whole export** -- `NpcRepo` in both JSON
views and in TypeScript, the NPC model, and two new TypeScript files. Every one
of the 121 rows gains `derivedMaps` and **no other field on any row moved**.

`renderer` was measured the same way: `logic --all --markdown` on 1.20d from both
trees, **60 files byte-identical**.
