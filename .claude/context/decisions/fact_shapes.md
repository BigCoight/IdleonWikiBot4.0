# Fact shapes and capturing a fact by clicking

The maintainer's answers of 2026-10-06, taken in the question round of the fact
shapes and the capture view. Unnumbered: other workers are live.

## How a shape's pattern is written

- **JavaScript text in the rule runner's names, with `$name` holes and `$_` for
  anything.** The pattern is parsed by tree-sitter and canonicalised exactly as
  the code is, so the two meet in one tree. Hole types and ranges are declared
  beside the pattern (`holes={"startCap": Int(1, 9), "climbChance": Chance()}`).
  **Why:** it reads like the rendered logic, and the capture view writes it
  directly. Python builder calls are three times longer and generate code
  nobody reads; an S-expression is a third notation beside the bundle and the
  page.

## Where a click lands

- **The capture view draws the body itself, from the canonical tree, in source
  order; every token carries its node.** `/rules` and `/handlers` link each
  body to it. The body is re-parsed from the newest archived bundle (8.4 s on
  1.22) and cached for the app's life. The rule pages' text is not touched.
  **Why:** `simplify`, `annotate` and `layout` rewrite the rendered *text*, so
  a code position does not survive them: the Tiny Cog loop
  `9>d&&(_=d++,.5>c.randomFloat())` reaches the page as
  `for index5 in range(9): if randomFloat() >= 0.5: break`. Threading markers
  through those passes risks moving 1,722 rules' text; aligning a selection on
  the page by its literals is ambiguous where a literal repeats or is absent.

## The threshold-chain acceptance

- **Met on `RunCodeOfType.Costs2TypeAnvilPA`**, the threshold chain on `/rules`
  that `anvil_point_costs` already reads; its record on 1.22 is the reference.
- **A `/code` entry opens any body by a string literal it holds**, so code in
  neither `/rules` nor `/handlers` can be captured (the Birthday gift chain,
  `"Gift"==this._Ani`, is in neither, and in no fact).
- **No Birthday gift fact is saved by this work.** W41 owns it.

## Sorting the operands of `+`

- **`*` is always flattened and sorted. `+` is flattened and sorted only when
  no operand is a string literal, a string conversion (`str()`, `h.string()`),
  or a concatenation already known to be a string**; otherwise it keeps its
  order. **Why:** `+` is also string concatenation here, where order is the
  meaning: `"CogSm" + Number2Letter[..] + max(..)` must not match its
  reordering.

## Taken as proposed, not overruled

- **Value history** is a generated file, `generated/facts/history.json`, rebuilt
  incrementally and keyed by declaration hash and bundle hash. A changed value
  shows in the app's history view and in the update report. No accept state is
  stored.
- **A migrated fact that reads where the old reader refused is kept and
  listed.** Byte-identical output is required where the old reader worked.
- **Screen fills (`$`-replace) and rolls (`core.extract.rolls`) count as
  shapes**: their readers already share one helper and take only data.
- **A declaration may map its holes to its record** with a small function
  (`tiny_cog_roll` exports `kinds = lastKind + 1`), since byte-identical output
  rules out renaming the exported field.
- **The canonical tree is built only around an anchor**, found by one
  tree-sitter query; never by a Python walk of the whole bundle (10.7 M nodes).

## Screen fills as one shape

The maintainer's answers of 2026-10-07, taken in the question round of the
screen-fills shape. Unnumbered: other workers are live.

- **`Fills` declares the eight facts that map a place to a mark's expression**
  (`compass_fills`, `fountain_fills`, `jelly_upgrade_fills`,
  `legend_talent_fills`, `minehead_upgrade_fills`, `sushi_upgrade_fills`,
  `coral_fills`, `alchemy_bubble_fills`); **`Pieces` declares the four that read
  constants out of formulas** (`orion_fills`, `bubba_fills`, `armory_fills`,
  `research_grid_fills`). No regular expression is left in the twelve.
  **Why:** the four have no row-to-mark map, so a fills shape does not fit
  them; and every one of their 41 refusals after a first read is a minifier
  rename the canonical tree already takes out (`[i]` to `[s]` in Orion's
  `}` fill from 1.04; `y.replace` to `z.replace` in 1.20c and 1.20d). A regex
  with wildcards fixes those renames and no other kind.
- **Every `Fills` fact writes the row's own number where an arm's value holds
  the subject**, as `sushi_upgrade_fills` and `jelly_upgrade_fills` did. **Why:**
  one rule, and the expression becomes one a repository can run. Measured cost:
  one value, `minehead_upgrade_fills` row 28, on its 35 reading builds; the
  repository's row 28 is unchanged.
- **The guide's `/capture` example is a Pieces capture**; a screen's `$` chain is
  declared by hand with `Fills`. Adding `Fills` to `/capture` is a residue
  brief, not this task.
- **Following `/label` and `/capture` to their saves for the guide writes
  files that are then removed by name**, never committed: a docs task brings no
  new repository or fact into `main`.

## Collect, PerBranch, Join and Run

Decided with the maintainer, 2026-10-14, each on a real fact on 1.22.

- **Collect** is a shape of its own: one pattern matched any number of times
  in the anchor's scopes, the matches grouped by `by=`, either a hole's name or
  the place a match sits in (the behaviour class, or the function). The groups
  are the record's keys. (`scene_spawns`: grouped by the `SceneEvents_<n>`
  class each `dummyMonsterTYPE = $monster` sits in.) **Why:** Pieces' rule that
  a piece matches once stays whole; a collection's normal count is any.
- **PerBranch** reads a sub-shape in each branch of a dispatch, keyed by the
  branch: `if ("Key" == e)` branches and `N == t ? ... :` chains alike, `arm=`
  any hole type or sub-shape. **Keyed becomes `PerBranch(arm=Literal())`.** A
  new hole type, `Formula`, writes an arm as plain arithmetic, with names
  substituted for the code a record names (`amp_debuffs`: `L` for
  `Holes[12][t]`).
- **Join** composes named parts, each part's record under its name; `record=`
  reshapes where an existing record is laid out otherwise (`tiny_cog_bonus`:
  the rule's `block` and `rules` at the top, `labels` beside them). **Why:**
  flat merging hides a key two parts share, and cannot hold a part that is not
  a mapping.
- **Run** declares code to run, the inputs it is run with, and the calls it
  may make. **`random=Rolls()` hands a run to the existing roll engine,
  unchanged**; other runs use the evaluator. **Why:** the roll facts keep
  reading the values they read, with no rewrite of the engine to prove.
