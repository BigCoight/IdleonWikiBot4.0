# Task 46 — Sixty tests are the whole suite

**Status: ready.** Independent of 44 and 45; touches `tests/`, `pytest.ini` and
the dispatch template, and none of them.

The maintainer, 2026-08-30: *"we spend the majority of development running tests
and things are taking forever. we need to a shorten the tests, or b only run
specific tests when that's what's been updated. no point running the full suite
10s of times."*

**Both, and the first is easier than it looks.**

---

## Measured, 2026-08-30 at 4.44.1

```
2,173 tests                                            213s
the same suite with seven files deselected             34s
                                                       ---
242 tests                                              ~180s
```

**1,931 tests run in 34 seconds. The other 242 take three minutes.**

| Test | Seconds |
| --- | ---: |
| `test_monster_sheets::test_every_named_sheet_can_hold_the_frames_it_claims` | **36.2** |
| `test_monster_sheets::test_every_pairing_comes_back` | **26.5** |
| `test_harness::test_the_installed_game_runs_outside_the_game` | 22.5 |
| `test_logic::TestAgainstTheRealBundle` (setup) | 14.2 |
| `test_monster_sheets::test_the_fixture_still_reaches_the_route` | 13.4 |
| `test_values::test_no_rule_computes_something_different` | 10.1 |
| `test_save_state::test_the_installed_build_states_which_versions_it_will_run_against` | 9.5 |
| `test_export::test_every_registered_repository_builds` × **50 captures** | **~57** |
| `test_logic_markdown::test_writing_every_page` | 4.4 |

**The `slow` marker exists and covers three tests.** `-m "not slow"` is not the
escape hatch it was built to be.

## Three different causes, and only one of them is "this work is expensive"

### 1. A test that grows by 1.1 seconds every patch, forever

`test_export.py::_archived_labels` parametrises over **every capture the archive
holds**. Its own docstring:

> *"Asking the archive means the case list follows what actually exists — **one
> entry today**, and it grows by itself the day a second capture lands."*

It was written when the archive held **one** capture. Task 32 then recovered 49
builds and Task 43 added a 50th. **The growth it describes as a feature is now
57 seconds, and it gets worse every patch day.**

The intent was right — decision 168 wrote it because the test had been pinned to
a hard-coded pair that died with 1.19. **Asking the archive is correct; running
every answer is what does not scale.**

### 2. A cache built fresh three times

`test_monster_sheets` constructs `ImageCache()` per test and decompresses the
sheets again each time — **76 seconds across three tests**.

Decision 140 recorded this check as *"Arithmetic only, 219 sheets in half a
second"*. **It is not arithmetic any more**; it opens the pictures. Establish
what changed before assuming the decision was wrong when written.

### 3. Work that is genuinely expensive

Node evaluating a 25 MB bundle (22s), tree-sitter parsing it (14s). **These are
the real cost of testing against the real thing, and they are worth paying —
just not on every run.**

---

## The constraint that governs everything here

**No test may be deleted, weakened, or made to assert less in order to be
faster.**

This suite's slowest members are the checks that have actually caught things.
`test_monster_sheets`'s frame-count check is the one decision 140 credits with
finding **58 sheets named after the wrong monster** — *"Arithmetic only… 21
failures the day the names were wrong."* The `test_values` corpus check is what
holds 973 of 1,070 rules to agreeing.

**Speed comes from how often a check runs and how much data it runs over, never
from what it asserts.** A sampled run that still fails when the thing is broken
is fine; a check that stops testing the thing is not.

**Where a full sweep is reduced to a sample, the full sweep must still be
runnable by one documented command**, and the report must say which command that
is.


---

## Settled with the maintainer, 2026-08-30

**`pytest-xdist` is approved.** This machine has **24 cores**.

**`test_monster_sheets` and the all-captures `test_export` do not need to run
often.** *"I doubt we'll ever need to run the monster sheets and text export very
often. the others are more understandable."*

### That changes the order of the work, and the order matters

**Parallelism is lossless. Sampling is lossy. So parallelise first, re-measure,
and only sample what is still slow.**

At 24 cores the 50-capture export is ~57 seconds of work that spreads across
workers almost perfectly — **it may cost about three seconds and need no sampling
at all**, which is strictly better than any sampling rule, because nothing stops
being checked. **Do not write a sampling rule before measuring what is left after
xdist.** If sampling turns out to be unnecessary, that is the result.

### The distribution mode is the whole question, and the two goals conflict

`--dist loadfile` keeps a file's tests on one worker, which is what protects the
expensive session fixtures — `real_decipherer` costs 14 seconds and must not be
paid 24 times.

**But `loadfile` also pins all 50 export cases to a single worker**, so that file
becomes the critical path and the 57 seconds do not move.

The two wants collide on exactly this file. Note that **the export cases do not
need the decipherer** — they build repositories from extracted sections — so they
are cheap to spread, while `test_logic`'s and `test_values`' cases are not.
**Measure the modes rather than reasoning about them**: `load`, `loadfile`,
`loadscope`, and whether marking the two heavy files for a different mode is
worth its complexity.

### "Not often" is a schedule, not a deletion

Neither check may simply stop running. **A check that runs on no occasion is a
deleted check with extra steps**, and `test_monster_sheets` is the one decision
140 credits with catching 58 sheets named after the wrong monster — **on a patch
day, which is exactly when sheets change.**

So they run **when the thing they guard moves**:

| Check | Runs when |
| --- | --- |
| `test_monster_sheets` | a capture is taken, or `sprites/`, `AssetRepo` or the resource parse changes |
| all-captures `test_export` | a capture is taken, or a model or repository changes |

**Patch day is the occasion for both**, and Task 43's shape already runs the
suite green-before and green-after. Propose how that is expressed — a marker the
patch-day step selects, a separate command the template names, or both — and say
what a person has to remember. **A rule nobody has to remember beats one they
do.**

---

## Part A — the four expensive shapes

**Fix the shape, not the assertion.**

- **The 50-capture parametrisation.** **Measure it under xdist before proposing
  a sample.** If parallelism is enough, nothing is sampled and nothing stops
  being checked. If it is not, a sample that always includes the newest and the
  oldest catches a repository that stops building; the other 48 catch a
  capture-specific quirk, which is rarer. Say what any sample stops catching, and
  keep the full sweep one command away.
- **The image cache.** A session fixture rather than three constructions is the
  obvious move and it changes no assertion. Measure it before and after.
- **The real-bundle and Node work.** These belong behind a marker that actually
  covers them, not behind one that covers three tests.
- **Anything else in the 242.** Re-measure; the table above is one run and two
  suites overlapped on the machine while it was taken, so treat the absolute
  numbers as a hypothesis and the ordering as the finding.

## Part B — the development loop, which is the maintainer's actual complaint

**The dispatch template tells every worker to run the full suite at least
twice** — once before it starts and once at step 7 — and workers run it many
more times while iterating. **That is the "10s of times".**

What is wanted:

- **A fast default for the loop.** The 34-second run already exists; it needs a
  name, a documented command, and a marker vocabulary that actually selects it.
- **Area-scoped runs.** `tests/` is 79 files named after what they cover —
  `test_layout.py`, `test_archive.py`, `test_app_*.py` — so *"run the tests for
  what you touched"* is already expressible. Say how, in the template.
- **The full suite once, before the merge.** That is where it belongs: `main`
  must stay releasable, and step 7 is the gate.

**Change the dispatch template in `MASTER_STATE.md` in the same task**, or every
future worker keeps running the full suite ten times. The template is the cause.

## Part C — parallelism, now approved

`pytest-xdist` was measured and rejected once, on the grounds that *"a worker
process re-parsing the bundle once each would still cost more than the one parse
the session fixture now pays"*. **That reasoning was about one 14-second parse**,
and the cost is now spread across pictures, Node and 50 captures.

**The maintainer has approved the dependency.** What is left is the distribution
mode, above, and a measured wall time against the current 213s on 24 cores.

**It is the fifth dependency and the second taken by decision rather than
necessity** (Pillow was the first, decision 134). Record it as such.

---

## Do not

- **Do not delete or weaken a test to make it fast.** If a check has to go, that
  is a finding to report, not a change to make.
- Do not remove the full sweep. Reduce what runs by default; keep the full run a
  documented command.
- Do not add any dependency beyond `pytest-xdist`, which is approved.
- Do not mark a test `slow` because it is inconvenient. The marker means *needs
  real game data or a real archive*, and a marker that means "I did not want to
  wait" is worthless within a month.
- Do not change what any test asserts while moving it behind a fixture.

## Verification

- **The full suite still passes, and still contains every test it does now.**
  Paste the count before and after; it must not fall.
- The fast loop command is named, documented in the template, and timed.
- Wall time with xdist, and the distribution mode chosen, with the numbers that
  chose it.
- **`test_monster_sheets` and the all-captures export still run on a stated
  occasion**, and you say which command runs them and when.
- The full sweep over every capture is one command and you paste it running.
- `test_monster_sheets` timed before and after the session fixture.
- The `slow` marker covers the expensive set; say how many tests carry it now
  against the three it covers today.
- **A deliberately broken repository still fails the sampled export run.** Break
  one, show it fails, put it back. A sample that cannot fail is not a test.
- The dispatch template in `MASTER_STATE.md` says what to run when.
- `ruff` and `mypy --strict` clean.

## If you need more

`context/decisions/archive.md` decision 168 for why the export test asks the
archive, and what it cost when it was pinned instead;
`context/decisions/identification.md` decision 140 for what
`test_monster_sheets` is for and the 58 wrong names it caught;
`context/decisions/foundations.md`'s test-suite section for the session fixture
and why `pytest-xdist` was refused;
`MASTER_STATE.md`'s prompt template for the steps that run the suite.
