---
task: 49
bump: patch
format: false
---
- A slot name nobody has confirmed now renders in the comment grey rather than
  bold ink. Drawn as the loudest thing in the read, `?Meal levels` said the
  opposite of what it means; a confirmed `= Dungeon XP` keeps its weight, because
  that one is the fact the atlas paid for.
- The same grey covers a proposed input name, `floor(?ninja)`, which is the same
  claim. With `style` stripped the two used to be identical; the
  confirmed-against-proposed distinction is now carried twice, by the `=`/`?`
  marker and by the weight of the name after it.

The changelog for `1.20b -> 1.20c` was regenerated **with `--rederive`**, which is
how it had been written before. Without the flag that pair reports **247 changed
rules against 20**, and Sailing **6 against 1** -- the two captures are two days
apart with Tasks 33, 45 and 48 in between, and the archive stores rendered text,
so `if (len(x) > 0):` losing a bracket reads as the game changing. Task 49 did not
cause this and could not have: `diff/canonical.py` and `diff/logic.py` decide
changed-from-unchanged and neither was touched, and the one comparison-path change
this task did make -- a span alternative in `TOKEN` -- was measured to alter
nothing (247/16/805 either way, the same six Sailing rules).

Also found, pre-existing and not fixed here: the archive's version table labels
`f189f5ea7665` as `1.20b` while its own manifest says `1.20a`, and **no capture's
manifest says `1.20b`**. Recorded in `context/state/logic.md`.
