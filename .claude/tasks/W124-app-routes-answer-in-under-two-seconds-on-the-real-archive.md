# Task W124 — The app: fast screens and links that open

**Model:** Opus · **Effort:** `medium` · **Size:** L
(the slow views), `core/export/find_index.py`

## What and why

The maintainer: the app never stalls. `tests/test_app_crawl_archive.py`
(marked `slow`) passed at Task 32's merge. On main at `809c2988` (after Tasks 37
and 38), `test_every_route_answers_in_under_two_seconds_once_warm` fails. Times
once warm, against a 2 s limit:

| Route | Seconds |
|---|---:|
| `/find?q=AchievementRepo` | 32.2 |
| `/facts/code?fact=breeding_rules` | 24.8 |
| `/label?version=1.22` | 12.5 |
| `/find?q=AchievementTaskFacts` | 9.2 |
| `/find?q=AccountWideQuestRepo` | 8.4 |
| `/changelog`, `/changelog?old=1.21&new=1.22` | 2.4–2.5 |
| `/changelog/data/…`, `/changelog/logic/…` (4 pages) | 2.3–2.6 |
| `/facts?fact=atom_rules` | 2.2 |

The run shared the machine with another worker's jobs (6 Python processes), so
the pages near 2 s may be contention. `/find` reads a 180 MB `find.sqlite`; Task
37 added the searched-string highlight there and on `/facts/code`, and changed
`/label`.

## What to build

1. **Measure each route alone**, with nothing else running, warm, three times.
   Profile those still over 2 s (`cProfile` on the handler) and name the cost.
2. **Fix each one.** Work done per request that does not depend on the request
   is done once and kept, as the changelog's page cache does; a long query
   gets an index; work that cannot be fast becomes a job with a progress bar
   (Task 31's runner), never an inline wait.

## Acceptance

- `pytest -n0 tests/test_app_crawl_archive.py` passes in the main checkout,
  run alone.
- Each route in the table measured before and after, in the report.
- The touched tests (`-m "not slow"`), `ruff`, and `mypy --strict` on what you
  touch.

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W130**, [The bundle parse blocks other requests while it runs](parts/W130-bundle-parse-blocks-requests.md): its brief is part of this task, acceptance included.
- **W131**, [The Label list links repositories its screen refuses](parts/W131-label-list-links-repositories-the-screen-refuses.md): its brief is part of this task, acceptance included.
