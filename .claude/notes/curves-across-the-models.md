# Note — a curve and its arguments are one thing, everywhere

**This is a note, not a task.** It has no number and asks for none. The
maintainer, 2026-09-05: *"Write a note for the architect to take a look through
ALL models to see if we can make them scalings. Its not your task but the
Architect should write it as one."* It carries the measurements so whoever
writes the task does not have to take them again.

Everything below was measured on 2026-09-05 against
`generated/exported/latest/repo`, 165 repositories, on the branch for task A79.

## What task A79 did, and why

`Bubble` held three columns — `x1`, `x2` and a `scaling` naming the game's own
function. They are one fact. Task A79 replaced them with a single
`scaling: Scaling | None`, `Scaling` moving out of `talent_detail.py` into
`models/common/scaling.py` where anything can hold it.

The reason is not tidiness. **The coefficients cannot be named apart from the
function beside them.** `x1=2, x2=50, decayMulti` is *a multiplier approaching
3x, half of it at level 50*; `x1=23.5, x2=1.5, bigBase` is *23.5 base, plus 1.5
per level*. `x2` is a rate under `add` and an interval under `intervalAdd`.
Splitting them into columns invites exactly the invented label this project
refuses to write.

Two independent confirmations:

- **The wiki keeps them together and unnamed too.** `Alchemy/Power_Cauldron`
  calls `{{Bubble}}` with `|x1=1 |x2=0 |func=addDECAY` for *Roid Ragin* —
  matching our row exactly.
- **`models/formula.py` already reads them.** `describe` puts 208 of the 232
  bubble curves into English, and `evaluate` runs all of them.

The contrast is the card, settled in the same task: `x1` and `x2` there *were*
nameable — `{{InfoCard}}` publishes them as `bonus=` and `reqtier=` — so they
became `bonus` and `tier_requirement`. **The test is whether the game or the
wiki names them, not whether a name can be thought of.**

## Group A — a curve the module already reads, beside its two arguments

These are the same shape as the bubble was. **326 rows across six
repositories**, every curve one `formula.is_known` reads:

| repository | field holding the curve | rows | read by `formula` |
| --- | --- | ---: | ---: |
| `SpecificItemRepo` (`StampData`) | `function` | 128 | 128 |
| `ArcadeBonusRepo` | `func` | 72 | 72 |
| `PostOfficeUpgradesRepo` | `func` | 72 | 72 |
| `ChapterRepo` (`ChapterBonus`) | `scaling` | 20 | 20 |
| `GuildBonusRepo` | `func` | 18 | 18 |
| `DungeonPassiveRepo` | `scaling` | 16 | 16 |

`BubbleRepo`'s 232 rows (208 read) are the seventh and are already done.

Two of these need a decision rather than a substitution:

- **`StampData` is `Scaling` with an effect and nine more values.** It already
  names its curve `function`, already holds `x1` and `x2` beside it, and its
  docstring already gives this note's argument in its own words: the unnamed
  values *"keep their positions rather than being given invented meanings"*. Its
  other nine fields are a second, separate curve — the *cost* curve
  (`material_cost_exponent`, `coin_cost_exponent`, `starting_cost`) — and may be
  a second `Scaling`-shaped thing with a vocabulary of its own.
- **`ChapterBonus` carries `x3`–`x6` as well.** A sample row is
  `x1=5, x2=0, scaling=add, x3=1, x4=100, x5=320, x6=0`. Only `x1`, `x2` and
  `scaling` are the curve; the other four are something else and stay where they
  are until something says what they are.

## Group B — a curve field the module does not read

Not candidates yet. Each is a question before it is a change.

- **`GameClassRepo.familyScaling`, 29 rows: 21 read, 8 say `txt`.** `txt` is not
  a curve — it is how the game marks a bonus that is a sentence rather than a
  number. A `Scaling` here would hold a function that is not one, on eight rows.
- **`ButtonTaskRepo.scaling`, 57 rows, 0 read.** It speaks a different
  vocabulary — `exponent` ×34, `linear` ×17, `step` ×6 — with its own
  `scalingRate` beside it and a single `x1`. Either `formula` gains a second
  family of curves, or this is not the same thing wearing the same word.

## Group C — arguments with no curve written beside them

**3,196 rows across 52 repositories** carry `x1`, `x2` and upward with nothing
naming a function. The largest are `CardRepo` (273 — now `bonus` and
`tier_requirement`, so already answered), `ResearchGridBonusRepo` (240),
`CompanionRepo` (174), `CompassUpgradeRepo` (173), `DiscoveryRepo` (115),
`TaskDescriptionRepo` (113); the tail runs down to `GamingUpgradeRepo` at 3.
Widths run to twelve — `Colosseum` and `Titan` hold `x1`…`x12`.

**These are not `Scaling` candidates on this evidence.** Nothing in the row says
which curve the numbers are arguments to, and calling them one would be the
invented meaning this note exists to avoid. They are candidates for the
*identification* work instead: find the function in the bundle that consumes the
table, and the answer either produces a curve name or produces real field names,
as `{{InfoCard}}` did for the card.

## The abstraction that already exists and is used by nothing

`models/formula.py` holds `Bonus`, a frozen dataclass whose docstring says it
*"Attaches to any model carrying `func`/`x1`/`x2`: arcade bonuses, bubbles,
talents, and the upgrade trees."* **Nothing imports it but its own tests.** It
asserts precisely the generality this note is arguing for, and no model holds
it; `Scaling` is the `Model` form of the same thing, and only a `Model` can be a
field, be diffed, be presented and be exported. The task should decide whether
`Scaling` takes `Bonus`'s `at`, `description`, `render` and `sample` and `Bonus`
goes, or whether `Scaling` grows a `bonus` property returning one.

## What the change costs, from having made it once

- **A nested model is not a column.** `column(n)` reads a position out of a row;
  `Scaling` is three of them. The repository assembles it —
  `Scaling(func=str(row[SCALING]), x1=row[X1], x2=row[X2])` — and the model
  field takes a default instead of a position. Every repository in Group A needs
  the same edit.
- **The export shape changes**, so `format` bumps and every archived
  re-derivation is stale against it. Run `wiki-changes --rebuild` when checking
  the effect on a branch: the cache is keyed on the format and renderer
  versions, both assigned at merge, so a branch that changed a model is
  otherwise served pages built before the change, silently.
- **`Scaling` declares no `Meta.leaf`.** `is_leaf` is false, so a changed curve
  decomposes into up to three changelog lines rather than collapsing to one
  sentence. It has a `render` — `func(x1, x2)` — and `formula.describe` can do
  better than that. Whether a curve should print as one line, and in whose
  words, is worth settling in the same task rather than seven times.

## Suggested shape for the task

1. Group A's six repositories, one at a time, each with the row count above as
   the check that nothing was lost.
2. `StampData`'s second, cost-shaped curve — name it or leave it, with the
   reason recorded either way.
3. `Scaling` and `formula.Bonus`: one of them, and `Meta.leaf` decided.
4. Group B's two, as questions for the developer list rather than edits.
5. Group C untouched, and referred to identification with the counts above.
