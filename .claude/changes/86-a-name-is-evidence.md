---
task: 86
bump: minor
format: true
renderer: true
---
- **618 names confirmed against 196, and the queue's first 3 rejections.** 383
  save slots where the game reads the container and a shipped table at one index
  and a real save is *exactly* as long as that table, and 39 more where the
  game's own name for the function or rule a slot lives in shares a word with a
  name transcribed from a cloud save.
- **The 0.9 band no longer claims two names agreed.** It is documented as "two
  independent routes agree" and 762 of its 763 rows had exactly one route that
  produced a name; the corroborating route reached the row and said nothing. The
  band now says what happened, and a save's length says "exactly as long as the
  table" or "long enough, with 66 spare, and worth nothing beyond that".
- **Three names at 0.9 were wrong, and a reader could not have told.**
  `save.StampLevelMAX[0]` was proposed as "+{ Base Damage" -- a real string from
  the right table at the right index, on a slot holding a whole stamp book. A
  table whose rows differ in width is a table of groups and has no name column,
  and is refused as a source of names.
- **`Meta.leaf` removed** -- the key, `Model.is_leaf()`, and all 27 declarations
  across 26 models. 15 of the 27 have a `render()` that drops at least one field,
  so it could never have been wired up as declared, and `SAID` already does the
  half that works. Declaring it now raises.
- **Every one of a stamp's thirteen values is named from the game's own cost
  function.** `material_cost_exponent` and `coin_cost_exponent` were the *base*
  of a power rather than its exponent; `start_value` is the material cost's
  multiplicand; `i10` indexes `save.Lv0` and governs over-levelling; `i12` is a
  pixel offset on one drawn line.
- **New report `named-columns.md`**: 458 names this project gave to positions in
  the game's data, and how many say what they rest on. 64 today.
- **Question 3 re-measured at 175 columns across 47 tables**, and 33 of them hold
  the same value in every row -- said beside the position, because "reserved" or
  "left over" is a one-word answer and "what does it hold" is not.

`format` measured on the exported keys: `StampData` writes `materialCostBase`,
`materialCostGrowth`, `coinCostBase`, `coinCostGrowth`, `overlevelSkill` and
`materialTextOffset` where it wrote `startValue`, `materialCostExponent`,
`startingCost`, `coinCostExponent`, `i10` and `i12`. Six keys change; five are
unchanged; none is added or removed.

`renderer` measured by re-rendering 1.20d and diffing `_rules.json` as text
against the copy built before the branch: **37 of 1,497 rules differ**, all of
them a confirmed name arriving -- `save.AchieveReg[34]` becomes
`save.AchieveReg[34 = Platinum 200G]`.

What was deliberately not confirmed. The other 244 rows at 0.9 rest on a save
merely long enough for the table, and 94 transcriptions have nothing beside them
but the transcription; both stay `proposed` with their evidence. The 1,888 rows
at 0.2 carry no name at all -- the route names the system and not the thing --
and nothing there was touched.

`reports/README.md` lists `named-columns.md` and still does not list `naming.md`,
which was already absent before this branch and is written by
`idleonwikibot naming --report`.
