---
task: 44
bump: patch
format: false
---
- The whole suite now runs across every core, and it is the default: **2,182 tests in ~41 seconds** where it was 180. Nothing is sampled and no test asserts less than it did.
- Two markers name occasions rather than costs. `slow` needs the installed game's bundle; `archive` runs over every capture the archive holds, so its cost grows with the archive rather than with the code. `pytest -m "not archive and not slow"` is **2,108 tests in 15 seconds** for the development loop, and is opt-in -- the command you forget to type is still the one that checks everything.
- `test_monster_sheets` fell from **62.5s to 14.5s** with all 9,976 of its sheet checks intact, by deleting three duplicate reads: every capture's `data.json` read once per test, a second full re-read inside one test's own loop, and 9,976 picture reads of 226 distinct pictures.
- `pytest-xdist` added, at `--dist load`, measured against `loadfile` and `loadscope` over three passes each.
- **The narrative is out of the package.** 411 marker occurrences across 159 files, and 221 references to the 3.0 fork across 138 more, are down to four -- all of them data rather than history. Every rule, trap and measurement they carried is kept, restated in present tense. The export is byte-identical across all 305 files touched.
- `tests/test_logic.py::TestSaveIndexAnnotation::test_it_runs_as_part_of_annotate` passed only in company: its fake overrides directory was missing a file `annotate()` reads. Fixed; the class now passes alone.
- `standards/coding_style.md` and `MASTER_STATE.md`'s dispatch template both changed, since they are what produced the weight in the first place.

`format: false` is measured, not judged. 1.20c was exported to a scratch directory before the first edit and again after the last -- 652 export files and 60 logic pages, `diff -r` empty both times. That is also the check that says Part One touched no behaviour.

The brief's two headline premises did not survive re-derivation and its conclusion did anyway. `slow` covered **20** tests, not three, and `-m "not slow"` still took 134s because the three most expensive did not carry it. `ImageCache()` was named as the cost of `test_monster_sheets`; constructing one measures **0.00s** -- the cost was reading fifty captures three times over. The brief's marker grep also missed the single largest source of narrative, the 3.0 references, which is why sweeping those was put to the maintainer as a decision rather than assumed.
