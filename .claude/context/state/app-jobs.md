# The app's jobs, pages and commit view: measurements

Measured 2026-10-14 on the task branch, the worktree's code served over main's
archive and `generated/` (read-only) and over a scratch archive.

## Jobs, run from their buttons

| Job | Result | Took | Shown |
| --- | --- | --- | --- |
| `update` into a scratch archive (installed 1.22) | `failed`, exit 1, in the export stage | 605 s | stages 1-3 of 10, export counted 457 repositories; a reload reattached at stage 2 with the log from line one |
| `extract --facts-only --version 1.22` into scratch sections | `done`, 232 records | 400 s | stage 2 of 2 |
| `facts-history --only tiny_cog_roll --workers 2` | `cancelled` at 13 of 53 builds | 42 s | the count over builds; 6 python processes before Cancel, 0 after |

The `update` failure is `JusticeRule.picks` (`list[dict[str, Any]]`), which the
TypeScript export refuses; it fails the same way on main. Residue brief:
`tasks/justice-rule-picks-has-no-typescript-type.md`.

## Page times

The crawler test (`tests/test_app_crawl.py`) passes on a one-build and an
empty fixture: no 404, no 5xx, nothing over 2 s.

Over main's archive, after start-up (repositories, facts, catalogue and
commands imported in the background, about 3 s of imports for
`all_repositories()` alone):

| Route | First ask | Again |
| --- | --- | --- |
| `/capture?version=1.22&rule=Tower2Stats.BaseTowerCost` | 11.7 s before; 0.013 s now (*Preparing*) | 0.006 s |
| `/label?version=1.22&section=BugNestInfo` | 3.5 s before; 2.1 s now alone, 4.5 s while a bundle parse runs | 0.02 s |
| `/api/rules/1.22` | 2.3 s on every ask before; 202 in 1.4 s now | 0.01 s |
| `/api/commit` (56 changed files) | 6.6 s before; 0.6 s now | 0.6 s |
| `/catalogue` | 2.1 s before; 0.18 s now | 0.005 s |
| `/catalogue/AccountWideQuestRepo` | 5.4 s before; 0.93 s now | 0.16 s |

A bundle's parse runs in C and holds the interpreter for about 5 s; any
request arriving then waits for it. A bounded crawl of 400 pages of the real
archive found no 404 and no 5xx.

## Sizes

`export --version 1.22` builds 457 repositories. The job runner keeps the
newest 100 logs; `jobs.py` is 397 lines, `server.py` 849 (858 before).

## Export shape

`export --version 1.22 --no-typescript` from the same sections, with main
(`e2fad1e7`) and with this branch merged with it: 912 files each, 912
byte-identical. `format: false`.
