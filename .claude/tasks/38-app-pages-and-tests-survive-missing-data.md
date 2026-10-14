# Task 38: App pages and tests survive missing data

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`core/app/server.py`, the review view, `tests/test_app_crawl.py`


## The crawler test reads the real fact histories

`tests/test_app_crawl.py` starts the app on a fixture archive, but `/facts`
reads `HISTORY_ROOT` -- the checkout's own `generated/facts/` -- not the
fixture. With the 112 MB of histories `facts-history` writes there, the crawl
of the "one build" case stalls in `fact_history.load` (thread dump,
2026-10-14) and ran for over ten minutes without finishing, on `main` as on a
task branch. With the folder moved aside the same three app test files pass
in 68 s (102 tests).

### What to build

- The server takes the fact-history root as it takes `exported_root` and
  `sections_root`, and the crawler fixture points it at an empty directory.
- The crawl then measures the pages it is meant to, under its 2 s limit.

### Acceptance

- `pytest -m "not slow" tests/test_app_crawl.py` finishes in the main checkout,
  with `generated/facts/` present, in about the time it takes without it.

## `/review` fails where a build lacks the leaderboard section

On 1.22's sections as the main checkout held them on 2026-10-14, `/review`
answers "The page failed": `SectionNotFound: Section
'_server_leaderboard_history' was not found in version 1.22`. The review page
loads every repository, and the leaderboard history repository reads a server
section a build extracted before it existed does not have.

### What to build

- A repository whose section a build lacks is reported on the review page as
  not built for that build, as the report page reports a repository that
  failed, and the rest of the page draws.

### Acceptance

- `/review?version=1.22` draws on sections without
  `_server_leaderboard_history`, and names the repository it could not build.
