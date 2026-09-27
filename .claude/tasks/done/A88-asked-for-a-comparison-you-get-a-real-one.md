# Task A88 — Asked for a comparison, you get a real one

The maintainer, 2026-09-06:

> *"I don't want it to warn, it should say that, then rederive the old version.
> one key thing I need you to understand is there's NO point saving old format
> versions. they should be updated as needed."*
> *"I only want it to update if I call on it through the app or the cli."*

**A command that needs a re-derived capture does the re-derivation, says so, and
carries on.** Nothing re-derives on its own; nothing warns and stops.

**Everything below was measured 2026-09-06 on `main`, format 15. Re-take it.**

## What happens today

Capturing 1.21 wrote a changelog whose own header says:

> *These two captures were written by different shapes of exported data --
> format version 12 against 15. Fields our own models gained or lost between
> them will be reported below as though the game changed them. Re-derive both
> sides to compare the game alone:*
> ```
> python -m idleonwikibot changelog 1.20d 1.21 --rederive
> ```

**The document knows exactly what is wrong with it, knows the remedy, and prints
the remedy instead of applying it.** That is the whole of this task.

Three surfaces, three behaviours:

| surface | today |
| --- | --- |
| `wiki-changes` | **re-derives every run and says so every run** |
| `changelog` | `--rederive`, opt-in, documented *"Never automatic"* |
| `update` | warns in the document it just wrote |
| the app | `views.py:603` calls `build_changelog` with **no re-derivation at all** |

The app is the worst of them: it silently shows at-the-time artefacts, so our own
model changes read as the game's, with nothing on the page saying so.

## The decision this supersedes

**Decision 96** says a comparison across differing versions *"**says so** and
points at re-derivation."* The pointing is what goes; the saying stays.

Its caution was earned — a report that silently changed meaning is how a patch
came to look like it changed 272 cards — but **Task A79 already found which half
was right**, in `rederive.py`'s own words: *"The half of that which was right is
the `quietly`: `wiki-changes` now re-derives every run, and says so, every run."*

`wiki-changes` is the shape. The others copy it.

## The cache is 768 MB of what can never be served

An entry is served only while the format and renderer versions beside it match
what this code writes. Today, format 15 renderer 3:

| entry | format | renderer | size | |
| --- | ---: | ---: | ---: | --- |
| `1251d9b28be3` | 13 | 3 | 116.8 MB | stale |
| `25daf0ee63c5` | 13 | 3 | 118.7 MB | stale |
| `399de2ced67d` | 13 | 3 | 118.7 MB | stale |
| `59ac69500c88` | 13 | 3 | 116.8 MB | stale |
| `9772dd7f002f` | 6 | 2 | 84.3 MB | stale |
| `d136596ab49a` | 12 | 3 | 115.6 MB | stale |
| `f189f5ea7665` | 6 | 2 | 84.2 MB | stale |
| `84cff975ded2` | **15** | **3** | 126.7 MB | **usable** |

**767.9 MB across 8 entries that no run can ever serve**, and one usable only
because a re-derivation was running while this was measured. A superseded entry
is not history — it is a rebuild nobody will ask for. **Replace it rather than
keep it.**

## What to build

- **A pair that needs re-deriving is re-derived, by the command that was asked
  for it.** `changelog`, `update` and the app. `wiki-changes` already does.
- **It says so, every run.** Not once, not only on the boundary run. That is the
  half of decision 96 that was right and it is not up for removal.
- **The flag inverts.** `--rederive` becomes the default; whatever replaces it
  exists to *prevent* re-derivation, for someone who deliberately wants
  at-the-time artefacts. Both modes are already named in `store/report.py` and
  both still appear in the document.
- **Nothing re-derives unasked.** No sweep, no eager rebuild of the archive, no
  background job. The trigger is a command the maintainer ran.
- **A superseded cache entry is replaced, not accumulated.**

## The one that needs a real answer

**Re-deriving is the whole pipeline over 23.5 MB of JavaScript, and the app
serves web requests.** A page that silently blocks for minutes is not an
improvement on a page that silently lies. Say what the app does — refuse with the
reason, offer it, do it and stream progress — and why. This is the judgement in
the task; the CLI half is mechanical.

## Acceptance

- **`changelog 1.20d 1.21` with no flags produces a re-derived report**, and
  says so in the document.
- **`update` on a build whose predecessor is at an older format re-derives it**
  rather than writing a warning. 1.21 against 1.20d is the case; it happened
  today.
- **The app never shows an at-the-time comparison without saying so on the
  page**, and does whatever you settled above.
- **A run that re-derives says so every time**, shown on a second consecutive
  run of the same pair.
- **Superseded entries do not accumulate.** State the cache size before and
  after.
- **Nothing re-derives without a command asking**, proven by a test.
- Decision 96 amended in `.claude/context/decisions/` — the pointing goes, the
  saying stays. Do not delete it; record what changed and why.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/store/rederive.py`'s docstring is the argument this task rests on,
including which half of the old caution was right; `_stale` at `:182` is the
rule for what can be served. `core/cli/wiki.py:290` is the shape to copy.
`core/cli/changelog.py:90` is the flag that inverts. `core/app/views.py:603` and
`:657` are the app's two comparison calls. `core/store/report.py:43` names the
two modes.
