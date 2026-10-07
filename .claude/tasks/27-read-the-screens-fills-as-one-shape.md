# Task 27: Read the screens' `$` fills from the canonical tree, as one declared shape

**Model:** Opus · **Effort:** `high` · **Size:** M · **Touches:**
`idleonwikibot/core/extract/screen_fills.py`, `idleonwikibot/facts/shapes/`,
the twelve fill readers below, their tests

## What was measured (2026-10-07, 53 archived builds, main at `ef7ab46d`)

Twelve facts read what an upgrade screen writes into a text's `$` (or `{`, `}`):
a chain of tests on the upgrade's place, each arm a `replace(text, "$", value)`.
Six go through `core/extract/screen_fills.py` (`read_screen_fills`,
`read_indexed_fills`); six carry their own copy. All but two find the code with
regular expressions over the bundle's text.

| Fact | regex calls in its module | shared helper | first read | builds read | refused after reading | broke at |
|---|---:|---|---|---:|---:|---|
| `compass_fills` | 2 | yes | 1.00 | 53 | 0 | - |
| `fountain_fills` | 3 | yes | 1.18 | 14 | 0 | - |
| `jelly_upgrade_fills` | 0 | yes | 1.22 | 1 | 0 | - |
| `legend_talent_fills` | 2 | yes | 1.00 | 53 | 0 | - |
| `minehead_upgrade_fills` | 2 | yes | 1.05 | 35 | 0 | - |
| `sushi_upgrade_fills` | 0 | yes | 1.10 | 27 | 0 | - |
| `armory_fills` | 6 | no | 1.20 | 5 | 2 | 1.20c |
| `bubba_fills` | 2 | no | 1.20 | 5 | 2 | 1.20c |
| `coral_fills` | 0 | no | 1.00 | 53 | 0 | - |
| `orion_fills` | 1 | no | 1.02 | 9 | 35 | 1.04 |
| `alchemy_bubble_fills` | 2 | no | 1.00 | 53 | 0 | - |
| `research_grid_fills` | 6 | no | 1.20 | 5 | 2 | 1.20c |

`orion_fills` refuses every build from 1.04 (35 builds) after reading 1.02 to
1.03c; three others refuse 1.20c and 1.20d after reading 1.20 to 1.20b. These
are 41 of the 84 refusals after a first read across all 184 facts.

## Why it is not a pieces shape as it stands

The record is `{"dollar": {row: expression}}`, where `expression` is **the
bundle's own text** of the arm's value with the row's expression replaced by
the row's number. A canonical-tree reader finds the arms robustly, but the
record must stay that text byte for byte where the old readers worked: the
`Raw` hole gives the arm's text; the row substitution is the part to settle.

## To build

- A `Fills` shape in `facts/shapes/`: the screen's anchor, the subject the
  chain tests (`this._GenINFO[0]`, `Research[n][...]`), and the fill marker;
  each `index == subject && (text = replace(text, "$", value))` arm read with
  `Each`, membership tests (`contains("2 3 4".split(" "), row)`) included.
- The twelve readers declared with it; each identical to its old reader on
  every archived build where that worked (`facts-history --only ...` and the
  baseline under `.claude/context/state/fact_shapes.md`).
