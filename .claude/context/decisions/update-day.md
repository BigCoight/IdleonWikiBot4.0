# Update day made quick: decisions

Question round, 2026-10-19.

| # | Question | Decision | Reason |
|---|---|---|---|
| 1 | The scratch-tool commands already exist on a separate branch | That branch is merged into this one; the commands are not rebuilt | The commit already carries the commands and their tests |
| 2 | What decides which pages are checked and sent | The built subject's tables, rows and keys are diffed against the live page (the previous bot compared repositories key by key and never sampled); only pages showing a changed row key are checked, with no sample of untouched pages | 379 of 471 repositories moved on 1.23, so "a repository changed" would rebuild nearly everything on a large build |
| 3 | How a subject's reads are recorded | Traced while the subject builds (repository, section, fact), saved with the build; a test fails when the saved map is stale | Nothing to declare, so a new read cannot be skipped; no subject file is edited while other work edits them |
| 4 | Where the checklist output goes | Terminal, a markdown file under `.claude/context/updates/`, and an app route | The maintainer's choice |

Measured before the round: 1.23's update report lists 379 changed repositories, 31 changed facts, 6 refused facts, 72 new code entries and **0 new columns**, although the artifact table grew from 15 to 17 columns: the new-columns list does not see every added column.
