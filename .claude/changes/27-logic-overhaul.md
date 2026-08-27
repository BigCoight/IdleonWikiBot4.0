---
task: 27
bump: minor
format: false
---
- `logic --with-proposals` now reaches input names as well as save slots.
  `overrides/logic_inputs.toml` gained a verdict and the twenty proposals
  `docs/logic-inputs.md` had been holding on its own; only a confirmed name
  prints by default, and a proposal is marked `?ninja`. A rule that assigns to
  its own input's letter is refused and said out loud, because there one name
  would stand for two values.
- A save slot is a **path** of any depth. `overrides/save_indexes.toml` takes
  `path = [11, 37]`, `index = N` still means `path = [N]`, and the annotator
  names every bracket independently, so `save.Holes[1 ?Villager levels][3]` is
  writable and a row name can no longer be printed over the slot inside it.
  The write and read finders walk the chain: **1,420 written slots, from 949**,
  471 of the new ones two or more deep. `docs/save-slots.md` is regenerated at
  813 proposals from 595 and says what moved.
- **`Holes[11]` is removed from the atlas.** It is read as owned jars, gloomie
  kills, golem kills, a dawg-den best score, three monument rounds, a challenge
  time and a cavren's layer, so no name belongs on the row; its nine slots are
  recorded at their own depth instead. `Holes[9]` is narrowed to the ten slots
  its name is true of.
- The engine's minified classes are printed as what the bundle calls them.
  Haxe writes `c.__name__ = "com.stencyl.behavior.Script"` for every class it
  emits -- **1,075 of them, and no letter bound to two** -- so `c.randomInt(1, 6)`
  is `randomInt(1, 6)`, `new l()` is `new StringMap()`, and `Utils`,
  `StringTools`, `FirebaseStorage`, `Engine`, `GameModel`, `ShapeReader`,
  `HxOverrides` and `ItemDefinitions4/5/6` keep a name. A receiver is resolved
  per site against the scope chain, so the eleven `u`s and five `t`s that are
  ordinary values are left alone. `n.__cast` is untouched.
- `Utils.contains(x, y)` reads `y in x` and `Utils.mapCount(x)` reads `len(x)`,
  both proved by reading those functions in the bundle. 94 rules stop listing
  engine machinery -- `randomFloat` in 20, `contains` in 15 -- in their Uses
  line as though it were a piece of Idleon.
- Two residue categories added **before** the fix, so both sides are measured:
  `engine-namespace` 95 rules -> 4, `engine-constructor` 14 -> 0. The five old
  categories had been reporting a corpus cleaner than it was by 49 rules.
- A C-style `for`'s initialisers are lifted above the loop, where they belong:
  the initialiser runs once, before the first test. `for (` headers that do not
  close on their own line: **183 -> 11**, and the eleven left are an assignment
  welded into the *condition*, which runs every pass and must not move.
  `uncounted-loop` 137 -> 77 rules, `post-increment` 127 -> 66, rules carrying
  any residue 257 -> 215.
- That fixed two renderings that were **saying something false**. A three-line
  header hid the counter's own initialiser, and the peephole folded it into the
  header: `ShinyBonusS` printed `0 < t`, a loop condition that never changes.
  And the adjacent collapse checked only the next statement for a use, so in
  71 rules it dropped the line that set a name while something later still read
  it. Both fixed at the source.
- An indexed save read now says which slots it walks:
  `save.TowerInfo[9 + s]` under `for s in range(9)` is `save.TowerInfo[9..17]`.
  25 spans across 10 rules, every one checked against the bundle by hand, and
  `logic --markdown` prints the four ways a read is left as it was.
- **The brief's premise for that last one was wrong, and the measurement is
  the result.** Of the 698 save subscripts whose index looks like a loop
  variable, **504 are the rule's own input** -- `t` 447, `i` 51, `s` 6 -- and
  only 62 are a loop variable with a derivable bound. `save.Ninja[floor(t)]` is
  one slot the caller chose. Naming the input is what makes those readable.

`format: false`, measured rather than judged: `export --version 1.20a` was run
with the new code into a separate root and its `repo/` and `ts/` trees are
byte-identical to the ones the pre-task code wrote -- 150 repositories, 42,071
rows, 41,260 keyed, 32 problems, 652 files. Nothing under `models/`, `repos/` or
`export/` was touched; `repos/overrides.py` was, but `save_indexes()` has two
callers and neither is a repository, and `extract/writes.py` has one caller,
`tools/save_slots.py`, which is not on the extract-to-export path.

`_rules.json`'s *content* moves, as a capability landing must: 215 of 1,070
rules across the whole task. `logic-diff` over the same bundle deciphered with
the old code and the new reports 0 added, 0 removed, 0 functions moved, and of
889 term edits the only two with a number on either side are `0 -> r` and
`0 -> e`, which are the false loop conditions above being repaired.
