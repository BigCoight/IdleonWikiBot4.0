# Repositories for the wiki -- decisions awaiting numbers

Settled by the maintainer on 2026-09-28, in Task 6's question round. Another
worker was live, so these carry no numbers; the architect assigns them at the
merge.

## Code literals are facts in `_customblocks`

**A value the game writes only as a literal in its code is read by a `Fact` of
the existing facts pass and lands in the `_customblocks` section.** The
repository that holds it reads `_customblocks` like any other section.

- **Why:** the facts pass already reports a fact that cannot be read by name,
  and a section is what the patch report compares. The logic corpus's rendered
  rules (`rules.json`) are text this project writes; a repository parsing them
  would depend on the logic stage and read by regex. A second section
  (`_codeliterals`) would duplicate the reporting path for no gain.
- **How:** the branch is located on the syntax tree, never by text. Shapes that
  repeat get one shared reader each -- a threshold chain
  (`5>P?"Grasslands1":15>P?"Grasslands2":…`) and an actor's
  `this._GenINFO[n].push(literal)` list -- and a family is a `Fact` that names
  where its literals are and calls the reader.
- **Shown on:** anvil points, `if("Costs2TypeAnvilPA"==e)return 5>P?"Grasslands1":
  15>P?"Grasslands2":…:600>P?"GalaxyC1":"GalaxyC4"` in
  `_customBlock_RunCodeOfType`.

## The Caverns repositories use `DisplayText`; the wiki reads `.raw`

**Text fields of the Caverns repositories are `DisplayText`**, as everywhere
else, and the wiki's pages read the field's `.raw` through their own `said()`.

- **Why:** the export carries both forms; `.raw` is the game's own bytes, so the
  page's output does not change. `HolesInfo[32][0]` is `+{%|Mining|Efficiency`;
  the readable form is `+{% Mining Efficiency`, and the page keeps the `|` that
  `Module:Caverns` draws as a line break.
- **Numbers** are `Numeric` or `Count`, and read through the page's own
  `number()`, which writes a whole number without a decimal point.

## `HoleBuildingRepo` carries `position`, not `display_order`

**`HolesInfo[40][t]` is the building shown at position `t`** -- `BuildCost(t)`
reads `HolesBuildings[HolesInfo[40][t]]` -- so a building's place is the `t` at
which its row appears. The old field paired row `i` with `HolesInfo[40][i]`,
which is another building's row: 99 of 107 rows were wrong on 1.22
(`Cavern_'Porting`, row 2, held 58 and is shown at position 4).

- **Renamed as well as fixed**, so the change is visible in the export's shape
  rather than a value changing meaning under an old name. A row in no position
  (row 106 on 1.22) has `None`.

## Rows read out of a shared list are repositories of their own

**A table the wiki reads is a repository, never a method on another
repository.** Rows read out of `RANDOlist`, `RandoListo2` or a shared section
(`forge_upgrades()`, `pen_pals_bonuses()`, `sneak_masteries()`,
`troll_lines()`, `bog_log_guesses()`, `VialRepo.levels`, and the Cove upgrades
of `RandoListo2[11..14]`) each become a repository that reads its entries by the
name in `overrides/tables/randolist.toml` or `randolisto2.toml`.

- **Why:** a method's rows never reach the export or its checks -- the gap the
  *Repositories first* decision closes.

## Defaults stated in the question round, not overruled

- **Skill mastery lines are resolved by running the Rift's own draw
  expression** for each skill and line, not by a port of it. Where the
  evaluator cannot run it, the four lists are published as the game holds them
  and the rule is named.
- **Boss dialogue is grouped by the event the call sits in**
  (`SceneEvents_136._customEvent_AttackBoss`); the wiki's captions ("Attacks")
  stay the wiki's.
- **Events hold what 1.22 holds**: the current box editions, the minigame tiers
  without chances (the chances are not in the game's data), and the live shop
  lineup. Earlier editions stay the wiki's own.
