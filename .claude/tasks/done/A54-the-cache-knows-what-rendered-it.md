# Task A54 — The cache knows what rendered it

Task A52 built `renderer_version` and made a changelog re-derive both sides across
a renderer change rather than report our rewriting as the game's. **The
re-derivation cache defeats it.** `generated/cache/rederived/<hash>/` is keyed on
the bundle hash alone, and the cache-hit test is only *"do the four artefact
files exist"* — no version is compared. So after a renderer change the cache
serves output from the **old** renderer, and the comparison it feeds is exactly
the distortion the feature exists to remove.

Measured 2026-08-31, immediately after 4.50.0 released `renderer_version 1 -> 2`:

| `changelog 1.20c 1.20d` | repositories changed | changed rules |
| --- | ---: | ---: |
| with 1.20c's day-old cache entry | **16 of 165** | **91** |
| after deleting that one entry | **1 of 165** | **0** |

One row of one repository is what the game changed. **The cache turned it into
91 changed rules, inside the code path built to prevent precisely that**, and
said `1.20c: already re-derived, reading the cache` while doing it.

`rederive.py:155` already warns that *"a cache keyed on something changeable goes
stale in a way nobody notices."* It guards the label axis and not this one.

## What to build

- **A cache entry records what built it and is not reused when that has moved.**
  `rederive.py:128-129` already stamps `format_version` and `renderer_version`
  onto the rebuilt entry; nothing reads them back. Compare before the hit at
  `:141`, and re-run the pipeline when either differs.
- **Say which happened.** A reused entry and a rebuilt one already print
  differently; a *rejected* entry should say it was rejected and why, because
  silence here is what made this expensive to find.
- **Decide what to do with entries already on disk** that predate the stamp.
  Treating unstamped as stale is the safe reading; treating it as current
  reproduces this bug once more. Ask.

## Already decided

Decisions 22 and 96 stand. `renderer_version` and the automatic re-derivation are
Task A52's and are correct — **this is the cache defeating them, not a design to
revisit.** Do not make re-derivation fire on its own in more cases; the rule that
it is asked for stays.

## Acceptance

- **`changelog 1.20c 1.20d` reports 1 changed repository and 0 changed rules on a
  cold cache and on a warm one.** Paste both.
- A cache entry built before a renderer bump is not silently reused. Show the run
  that rejects one, with what it printed.
- **No cache entry is deleted that a run of today's code would rebuild
  identically** — re-deriving is the whole pipeline over 23.5 MB and the cache is
  what makes a second comparison cheap.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.
- A test that would have caught this: a cached entry stamped with an older
  renderer is not served.

## If you need more

`core/store/rederive.py` — the cache, the hit test at `:141`, and the docstring
at `:155` that names this failure on a different axis. `core/store/release.py`
for the two counters. `context/decisions/archive.md` for Task A52's decisions.
