# Task A04 — Split `extract/runner.py`

## Problem

403 lines doing three separable jobs, and `extract_bundle` is 100 lines of them:

1. evaluate the bundle's data functions and write one JSON per section
2. read the OpenFL asset manifest, hash each asset against `default.pak`
3. decode Stencyl's `resources.mbs` out of `default.pak`

Jobs 2 and 3 arrived later and were bolted on as `_extract_assets` and
`_extract_resources`, which is why `_extract_assets` returns a *list* of
`SectionResult` — it also returns the resources result. That signature is the
smell.

## Design, as built

```
extract/
  runner.py        orchestration only: run the passes, assemble the report
  sections.py      Extractor + the section pass          (from runner.py)
  report.py        SectionResult, ExtractionReport       (from runner.py)
  assets_pass.py   the asset manifest pass + hashing
  resource_pass.py the resources.mbs pass
  scene_pass.py    the scenes.mbs pass -- not in the original brief; Task A10
                    landed a fourth pass mid-task, see below
```

Each pass is a function with the same shape, so `runner.py` reads as a list of
what happens:

```python
def extract_bundle(...) -> ExtractionReport:
    results = section_pass(extractor, destination, indent)
    results += asset_pass(bundle.data, destination, indent, pak)
    results += resource_pass(bundle.data, destination, indent, pak)
    results += scene_pass(bundle.data, destination, indent, pak)
    return _report(bundle, extractor, results)
```

`resource_pass` and `scene_pass` each re-read the manifest from `bundle.data`
themselves, rather than being handed the asset pass's already-parsed list. See
`decisions_log.md`, "Task A04 -- runner split, worker's findings", for why: the
pre-split code's coupling silently dropped the resources entry from
`_manifest.json` when the manifest could not be parsed, rather than recording
it failed, and that is exactly the pillar this project states twice.

## Constraints, as verified

- `store/capture.py` imports `ASSETS_SECTION`, `RESOURCES_SECTION` and
  `DIGEST_LENGTH` from `extract.runner`; `cli.py`, `store/update.py` and the
  tests import `extract_bundle`, `ExtractionReport` and `load_section` from
  there. All re-exported via `__all__` in `runner.py`.

  The brief's original wording said these constants were "referenced from
  `repos/misc/asset_repo.py`" and that `load_section`/`_safe_filename` were
  "used by `repos/version.py`" -- both checked by grep and found false.
  `asset_repo.py` defines its own copies of `RESOURCES_SECTION` and
  `SCENES_SECTION` as bare string literals rather than importing them, and
  `version.py` reads section JSON directly rather than calling `load_section`.
  Kept the re-exports anyway, because `store/capture.py`'s import is real.
- The pak-mismatch guard survives: a blob that does not match the manifest is
  set aside rather than used, because it would hash the wrong bytes for every
  asset and the hashes would look perfectly plausible. Now duplicated three
  ways (asset/resource/scene passes each check `pak.matches(assets)`
  independently) rather than computed once and threaded through, which is the
  cost of decoupling the passes.
- `_safe_filename` was renamed `safe_filename` (in `extract/sections.py`, no
  leading underscore) since it is now called across a module boundary by
  `runner.py`'s `load_section`.

## Deferred -- was "also in scope"

`logic/rewrite.py:_collect_inlinable` was originally part of this task. **It is
deferred as of 2026-08-25 so that Task A04 can run in parallel with Task A06.**

Task A06 is rewriting that area of `logic/rewrite.py` right now, and
`_collect_inlinable`'s "assigned exactly once in the whole rule" condition is the
specific root cause it exists to fix. Extracting a helper out of it concurrently
would conflict on the same function, and the helper would then be extracted from
code that is about to be replaced.

**Do not touch `logic/` in this task.** Whoever finishes Task A06 should decide
whether the named helper still makes sense afterwards; if it does and they have not
done it, it belongs to Task A08.

## Original wording, for the record

## Also in scope

`logic/rewrite.py:_collect_inlinable` — 44 lines, 17 branch nodes, the densest
function outside `tools/`. It decides which minifier temporaries can be substituted
away. Worth extracting the "is this written more than once?" question into a named
helper, because that is the rule an existing test pins (`i++` counts as a write).

## Explicitly out of scope

`extract/evaluate.py` (512 lines) and the bulk of `logic/rewrite.py` (480). Both
are one method per syntax node — long because the grammar is, cohesive, and easy
to follow top to bottom. Splitting them would spread one subject across files for
no gain. **Do not touch them.**

## Acceptance

- `tests/test_runner.py` and `tests/test_evaluate.py` pass untouched.
- A full `extract` produces byte-identical output to before the split.
- No module in `extract/` exceeds 300 lines except `evaluate.py`.

## Done, 2026-08-25

All three verified: `tests/test_runner.py` and `tests/test_evaluate.py` pass
unmodified (418 tests total, whole suite); a real `extract --version 1.19`
against the installed Steam build was diffed `-rq` against both the checked-in
`sections/1.19` and a second extraction run from the pre-split code in a
scratch git worktree, both zero differences across all 309 files, including
`_manifest.json` and `_scenes.json`; `wc -l extract/*.py` -- largest new module
is `runner.py` at 115 lines, `evaluate.py` untouched at 512. `ruff check .` and
`mypy` both clean. `export --version 1.19` still reports 61 repositories, 253
files, 12 problems, matching the documented baseline.
