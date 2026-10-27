# Manageable code: the cleanup pass and the merge gate

The maintainer, 2026-10-26: "The job isn't to get the work done, it's to get the work done and have it manageable." No feature task starts until the cleanup pass has run. No milestones in this project.

## Answers

| Question | Answer | Reason |
| --- | --- | --- |
| How the pass starts | **Review first, then fix.** One review-only task writes a findings register; the maintainer rules on each finding; behaviour-preserving fix tasks follow, each proven by identical output. | One list to rule on before anything moves. |
| How models, repos and subjects are organised | **By place, all three layers**: `area/system/` from `overrides/layout/places.toml`. | One rule for where anything goes, matching the wiki's grouping. |
| The file size limit | **400 lines** per Python file, enforced at merge review and by a test, with named exceptions in one list. | Forces the 63 files over 500 lines to split; most files are under it already. |
| `wiki/`, `item-pages/`, `reports/`, `.claude/scratch/` | **Decided in the review**: it lists who reads each folder, then the maintainer decides. | |

## Measured on 2026-10-26

- 37 files define their own `said()` (`raw.replace("_", " ")`) beside `GameText`; 155 underscore-to-space replacements in 125 files.
- 63 Python files over 500 lines; the largest `core/extract/scene_code.py` 1,829, `core/diff/changelog.py` 1,554, `repos/overrides.py` 1,548, `core/app/views.py` 1,453.
- The bonus system: `subjects/bonuses.py` 737 lines, `core/bonuses/` 2,697.
- 143 override TOML files in six folders, one README for all of them.
- `subjects/` 109 files in one folder; `models/` and `repos/` by world.

## Standing rules from here

- Every merge passes [`standards/merge_review.md`](../../standards/merge_review.md).
- Every worker writes the two logs (hardcoded; likely needed elsewhere) named there.
- From the master-architect playbook: the brief template (GOAL, READ, TOUCH, NOT, OPEN QUESTIONS, DONE WHEN), the ready message with duplication lines, restructures alone and proven by identical output, review-only tasks ranking findings by payoff. Not taken: milestones.

## Rulings on the register (2026-10-26)

[`context/review/register.md`](../review/register.md) holds the findings; these settle its **Decide** points.

| Finding | Ruling |
| --- | --- |
| R1 game text | One shared `spaced(text)` beside `GameText` with `said()`'s exact form (underscores only, pipes and edges kept). No page changes. |
| R4 numbers | One writer, **positional** (`core/wiki/numbers.py`): no value reaches a page as an exponent. Values written as exponents today change; the dry run lists them before any send. |
| R6 Lua helpers | Folded **now, as one batch**: `T.text`, `T.given`, `T.blank` in `Module:GameTable`, every copy dropped, sandboxed, `Module:GameTable` saved first and once, each module once, with a go. |
| H3 World 2 | **Yum-Yum Desert** everywhere, read from `places.toml`. |
| E1 repositories declared in `facts/` | **Move to their places** with every other repository. |
| E2 subjects' place | **A subject declares its place**, as a repository does, checked against what it reads; the folder follows the declaration. |
| F1, G3 `item-pages/`, `.claude/scratch/`, the finished `drafts-<task>` folders | **Dropped**; git history keeps them. |
| F2, F3 `reports/`, `outside_data/` | **Both folded**: the question list into `idleonwikibot/reports/`; `outside_data/` under `tests/fixtures/`, the commands that read it given the new path. |
| F4 `wiki/` | Kept as a mirror of only the pages the bot owns or edits, organised by place (`wiki/<area>/<system>/`), refreshed by `wiki-pull` with a drift check (2026-10-27, superseding "kept as is"). |
| G1, G2 docs | The register's shape: `CLAUDE.md` at most 80 lines with the seams, area rules naming theirs; the maintainer reviews it at merge. |
| O3 game-held overrides | A row equal to the game's text is dropped; the rest stay with evidence and a per-build check; each file's outcome listed at merge. |
