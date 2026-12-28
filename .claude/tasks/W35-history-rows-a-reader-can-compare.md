# Task W35: History rows a reader can compare, on every page

**Model:** Opus · **Effort:** `high` · **Size:** L. About 40 systems store a cost in pieces, and each page's rows have to be judged, not only drawn.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-12-28, on Construction's History (Salt Lick, 1.17): "These costs should be with the CraftReq or ItemDisplay form and the cost in the per level form so they can be properly compared. There's not nearly enough nesting or compacting to understand what this actually means." The layout below was shown and agreed ("Yes this looks right"), with a sweep of **every** History page asked for.

## The agreed layout

One row per thing changed, named for what it is, its cost whole on each side:

| Upgrade | Before | After |
|---|---|---|
| **+4 Obol storage slots** / Cost per level | (picture) Froge × `100 × 1.92^Level` / Total to max: 19,960 | (picture) Redox Salts × `10 × 2.3^Level` / Total to max: 6,012 |
| **+% Movement Speed** / Cost per level | (picture) Frigid Soul × `100 × 1.15^Level` / Total to max: 21,270 | (picture) Dioxide Synthesis × `10 × 1.4^Level` / Total to max: 112,500 |

1. **Costs.** Material, base and growth are one cost, drawn with its picture as the wiki's own tables draw it. A change to any part shows the whole cost before and after.
2. **Names.** A row is named for the upgrade, never for what it costs. A "Display name" row that repeats the item is not drawn.
3. **Nesting.** A thing with several changes has its name once, its lines beneath it.
4. **Raw columns** ("Cost inc", "Base cost") are never published. A check fails where a model has cost columns and does not say how they form a cost.

## What is known

- The stored pair `generated/history/changes/1.16__1.17.json` holds `SaltLickRepo`: six changed rows and one new, each with whole new row and changed fields, so the old row can be rebuilt (`_old_row`, `core/wiki/changelog_page/rows.py`). No pair should need comparing again.
- Two Salt Lick rows are both named Dioxide Synthesis: they are two upgrades that cost it. The name comes from `display_name`, the material's.
- The rows are made in `core/wiki/changelog_page/` (`rows.py`, `cells.py`, `fills.py`, `curve_levels.py`), and History (`core/wiki/history/`) regroups them; so the changelog pages get the same rows. `wiki/Module_History.lua` and `wiki/Module_Changelog.lua` draw them.
- `core/wiki/cost_formula.py` has `notation`, `total`, `check`: use them. Salt Lick's formula is `cost_formula` in its subject.
- A cost's rule is declared once and shared by the page's own table, the changelog and History. Subjects are above the changelog in the layers, so where the declaration lives is the first design point: propose it to the master before building.
- An old build's cost must use that build's rule. Where the rule has not been checked on the old build, find out; do not print a total from today's rule as if it were the old one.
- `History` design: `.claude/context/decisions/history-design.md`. Update it to the layout above.

## The work

1. **Survey.** Over all 227 stored pairs, list every repository and field History draws, with counts and an example. Mark: a cost in pieces, a row named for the wrong thing, several rows for one change, a raw column or label, a value a reader cannot compare. The list goes in the handoff.
2. **Three first:** Salt Lick, Stamps and Sneaking, drawn in the sandbox. Stop and show the maintainer.
3. **The rest,** after their yes: every system in the survey, and the entity pages (items, enemies, NPCs, classes).
4. **The checks:** cost columns with no declared cost, and a raw column label, each fail a test.

## Rules

- The clean-up (C4) is halted. Its branch `claude/c4-example-178b0e` changes shared files (`core/wiki/subject.py`, `blocks.py`, `max_levels.py`, `rule_pricing.py`, `repos/_core/rule_declaration.py`): do not merge it, and keep changes to those files small.
- New facts and repositories are not cleared for this task: ask the master first.
- Main's `generated/` is read by other sessions: no extract on main, no re-comparison without asking.
- Nothing is written to the wiki, the sandbox included, without a go, asked in your own session. Check a sandbox page's last revision before saving over it. Tables start expanded; check at 375 px and desktop.
- Check the include size of the largest pages (Smithing/Anvil Tab 2 is at about 2.04M of 2.10M).

## Done when

- Every row in the survey is redrawn or has a reason it stands, the checks and touched tests, `ruff` and `mypy` pass, and the work is on its own branch, READY for the master. The send is a dry run first and waits for its own go.
