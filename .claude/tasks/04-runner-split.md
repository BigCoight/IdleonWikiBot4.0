# Task 04 — Split `extract/runner.py`

## Problem

403 lines doing three separable jobs, and `extract_bundle` is 100 lines of them:

1. evaluate the bundle's data functions and write one JSON per section
2. read the OpenFL asset manifest, hash each asset against `default.pak`
3. decode Stencyl's `resources.mbs` out of `default.pak`

Jobs 2 and 3 arrived later and were bolted on as `_extract_assets` and
`_extract_resources`, which is why `_extract_assets` returns a *list* of
`SectionResult` — it also returns the resources result. That signature is the
smell.

## Design

```
extract/
  runner.py       orchestration only: run the passes, assemble the report
  sections.py     Extractor + the section pass          (from runner.py)
  report.py       SectionResult, ExtractionReport       (from runner.py)
  assets_pass.py  the asset manifest pass + hashing
  resource_pass.py the resources.mbs pass
```

Each pass is a function with the same shape, so `runner.py` reads as a list of
what happens:

```python
def extract_bundle(...) -> ExtractionReport:
    results = section_pass(extractor, destination, indent)
    results += asset_pass(bundle.data, destination, indent, pak)
    results += resource_pass(bundle.data, destination, indent, pak)
    return _report(bundle, extractor, results)
```

## Constraints

- `ASSETS_SECTION` / `RESOURCES_SECTION` constants are referenced from
  `repos/misc/asset_repo.py`. Keep them importable from a stable place.
- The pak-mismatch guard must survive: a blob that does not match the manifest is
  set aside rather than used, because it would hash the wrong bytes for every asset
  and the hashes would look perfectly plausible.
- `load_section` and `_safe_filename` are used by `repos/version.py`.

## Deferred -- was "also in scope"

`logic/rewrite.py:_collect_inlinable` was originally part of this task. **It is
deferred as of 2026-08-25 so that Task 04 can run in parallel with Task 06.**

Task 06 is rewriting that area of `logic/rewrite.py` right now, and
`_collect_inlinable`'s "assigned exactly once in the whole rule" condition is the
specific root cause it exists to fix. Extracting a helper out of it concurrently
would conflict on the same function, and the helper would then be extracted from
code that is about to be replaced.

**Do not touch `logic/` in this task.** Whoever finishes Task 06 should decide
whether the named helper still makes sense afterwards; if it does and they have not
done it, it belongs to Task 08.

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
