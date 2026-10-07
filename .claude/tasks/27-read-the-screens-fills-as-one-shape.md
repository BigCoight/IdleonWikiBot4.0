# Task 27: Read the screens' `$` fills from the canonical tree as one shape, and write the maintainer's guide

**Model:** Opus · **Effort:** `high` · **Size:** L · **Touches:**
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

## Part 2: the maintainer's guide

The maintainer asked for this on 2026-10-07: a user guide to the new screens,
for whoever maintains the bot next. The tools are built (the typed builder,
"Not yet read", the update report, `/label`, `/find`, `/catalogue`, `/capture`,
`/facts`), but nothing walks a person through using them together. `docs/app.md`
lists each page; `docs/workflow.md` covers capturing a build;
`docs/adding-a-data-type.md` covers the code. None answers "the game updated,
now what?" from start to finish in the app.

Write **`docs/maintaining.md`**, a task-ordered guide:

1. **Update day.**
   - Run `update`, then open `/report`.
   - Read "what broke": facts that refused, with the nearest-match diff; new
     repository problems. Explain how to decide whether a break is a game change
     or a reader to fix.
   - Read "what's new" and "what changed".
2. **Working the "Not yet read" lists.**
   - `/not-yet-read/tables` and `/not-yet-read/code`, with `?new=1`.
   - How to tell data from presentation: about a quarter of the code list's top
     entries are not data. What to dismiss, and how.
3. **A game table into a repository: `/label`.**
   - Naming and typing columns from the evidence and the "who reads this column"
     links.
   - Links, the key, never-shown rows, preview and save.
   - Reopening an existing repository.
   - What the save writes, and what still needs a hand edit.
4. **A fact from the code: `/capture`.**
   - Finding the code with `?find=` or from `/rules` and `/handlers`.
   - Clicking, choosing a shape, naming holes, preview and save.
   - When a shape doesn't fit and a hand reader is right (78 of 184 facts), and
     where that reader goes.
5. **Finding things.** `/find` for a value seen in the game, including its
   display forms; `/catalogue` for "where does X live?".
6. **Keeping facts healthy.** `facts-history` and `/facts`: reading a refusal,
   a changed value, and re-capturing.
7. **Releasing the change.**
   - Change notes: what to write, and `format:` when the export's shape moved.
   - Refreshing `latest/`.
   - Handing a new repository to the wiki side.

**How it is written:**
- **Worked examples on real 1.22 data**, each followed in the app as written.
  Use one table from "Not yet read: tables", one entry from "Not yet read: code"
  captured with `/capture` (one of this task's new `Fills` facts is a good
  case), and one value found with `/find`.
- **Screenshots** where a screen is easier shown than described, saved under
  `docs/images/`, small, and taken from the local app.
- **Plain language** for a maintainer who knows the game but not this codebase:
  rules, not narrative, and no task or decision numbers (the maintainer's rule).
- **Linked from the README and from `docs/app.md`.** Each page in `docs/app.md`
  links to its section of the guide.

**Acceptance for part 2:**
- Every step in the guide was followed in the app on 1.22, and the report says
  where the app made a step harder than the guide can explain. That list is
  residue: a brief per problem.
- The README's docs list and `docs/app.md` link to the guide.
- `tests/test_app_docs.py` and any docs test still pass.
