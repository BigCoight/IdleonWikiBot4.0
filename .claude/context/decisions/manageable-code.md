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
