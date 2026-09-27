# Task A33 — The changelog and the rule pages read

**Raised from a question, not dispatched as a task.** The maintainer, shown
Task A26's changelog, asked *"there has to be a way to further fix the other
parts of the changelogs that don't read well. what are some ideas?"* — and, on
being shown twenty-one closing brackets stacked on one line, *"Goal number 1
with logic is to make it readable."* Written up afterwards so the change has a
record; the reasoning is in `.claude/context/decisions/logic.md` and
`.claude/context/decisions/app.md`.

## What was wrong, measured

Five things, ranked by how much page they took up.

| | |
| --- | ---: |
| changed rows on a data page that are one field moved by a constant | **1,511 of 3,282** |
| `AssetRepo` rows that are a picture's byte length, which the assets comparison already reports | 157 of 171 |
| longest line on a rule page, worst rule | **3,552 characters** |
| lines where a bracket opens and closes somewhere invisible | 55 |
| small text blemishes -- `PIT O ' PAGES`, `getbonus2(1, 238, - 1)`, `**Removed** \`round\`` | 9 |

And three renderers of one thing: `logic/markdown._fold` broke where the width
ran out, `diff/wrapping.wrap` where a line held two reads, and the app's rule
browser printed the formula raw.

## What was decided

* **One layout, in `logic/layout.py`.** The stage that produces a rule owns how
  it is laid out, and `diff/` reads it — the shape `logic/rules.py` already has
  with `_rules.json`. `diff/tokens.py` moved to `logic/tokens.py` for the same
  reason. The read pass runs first and the width is the backstop behind it.
* **The compiler's associativity brackets go**, and the sum's own bracket stays,
  because `1 + (A + B)/100` is not `1 + A + B/100`.
* **A repeated finding is said once and counted.** Ten rows before a shift
  collapses; one line per constant, because five constants is five places rows
  were inserted at.
* **A field another comparison answers better is declared** on the model
  (`Meta.reported_by`), counted, and pointed at — never hidden (decision 147).

## What it was verified against

Two things, because the maintainer asked for both: *"read it critically and see
if it matches completely, if it does, read it again and see if it matches the
in-game code."*

* **The expression.** Of 1.20b's 1,070 rules, 653 are a single expression and
  **all 653 parse to the same expression after layout** — compared as values,
  with sums flattened carrying the signs their addends actually have, so a
  bracket that mattered would show. Asserted as a test over the corpus.
* **The bundle.** `ResearchStuff.ResearchEXPmulti` and `Minehead.CurrencyGain`
  were read against the game's own code token by token: every addend in the
  game's order, `/100` closing the sum rather than its last term, and the
  multipliers in sequence. The only differences are this project's own — the
  `save.`/`cache.` prefixes, `.15` read as `0.15`, `Math.max` as `max`, and the
  annotator's `ArcadeBonus(63 = +{% Research XP)`.

## Where it landed

| | before | after |
| --- | ---: | ---: |
| change lines carrying more than one term, 1.19 -> 1.20 | 6 of 129 | **4 of 144** |
| rule pages over 120 characters on a line | 329 | **155** |
| longest line on a rule page | 3,552 | 1,040 |
| `ItemRepo` page | 820 lines | **127** |
| `SlabItemSortRepo` page | 818 | **82** |

The four change lines that still carry more than one term are named in
`.claude/context/state/logic.md`; each is a shape where two reads genuinely
belong together.
