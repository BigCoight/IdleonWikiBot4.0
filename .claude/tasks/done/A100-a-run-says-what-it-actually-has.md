# Task A100 — A run says what it actually has

**Absorbs Task A87 and Task A95** (decision 94). Both briefs stay at
`.claude/tasks/done/`; **read them both.** They are two small faults with one
shape: **a run reports a state it is not in**, and the report is believed.

**Everything below was measured 2026-09-06. Re-take it.**

## Fault one — a run that crashed said it succeeded

Capturing 1.21 crashed **after writing everything**, while listing what it had
written:

```
ValueError: '.../1.21/wikitext/changes/Cards/CardRepo.txt' is not in the
subpath of '.../1.21/wikitext/changes/Arcade'
```

`core/cli/update.py:137` takes **the first page's parent for the tree's root**.
A changelog page is filed `<Category>/<Repo>.txt`, so page one gives `Arcade`
and page two raises. It needs a patch spanning two categories; **1.21 spanned
eight** and wrote 24 pages.

The root is not missing — `core/store/update.py:248` builds it with Task A78's
own `folder_of(..., Tree.CHANGES)` and `UpdateResult` does not carry it, so the
reporter guesses it back from a path.

**Nothing on disk was wrong**, and **the run exited 0** with a traceback on the
screen.

## Fault two — a half-extracted build reads as present

Task A77's rule is that a test names its build and **skips** where that build is
not on disk, so a checkout missing a capture stops checking rather than turning
red. The check is a directory test:

```python
if not (SECTIONS_ROOT / label).is_dir():
```

**A directory that exists and is half-extracted passes it.** The test then runs
against missing data and fails as though the data were wrong — which is the
opposite of what the skip is for.

## Why they are one task

Both are a run or a test **claiming a state it is not in**, and being taken at
its word: one exits 0 having failed, one says "present" of a build that is half
there. Both are small, both are `tests/` and `cli/` rather than anything a model
touches, and neither shares a file with the other — so one worker does both
without either fix waiting on the other.

The judgement they share is also one judgement: **what should a run say when it
is partly done?** 87 asks it of a command that wrote everything and failed to
report; 95 asks it of a build that is partly extracted. Answer it once.

## Acceptance

- **A patch spanning several categories reports its pages** — exercised on
  1.21's own 24 across 8, the case that broke.
- **The root comes from the writer**, not from a page's parent.
  `folder_of(..., Tree.CHANGES)` is called once.
- **A reporting failure does not exit 0 silently**, or does, deliberately, with
  the reason recorded.
- **A half-extracted build skips rather than fails**, and says which build and
  what was missing.
- **Tests with pages in more than one category**, and a fixture for a
  half-extracted build. Both bugs survived because no test had either shape.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## What must not happen

- **Do not re-run the capture or touch the writer.** 1.21's capture, export and
  all 24 pages are correct; fault one is the report.
- **Do not fix fault two by removing the skip.** A checkout without a capture
  must still stop checking rather than turn red — that is Task A77's rule and it
  is right.

## If you need more

`.claude/tasks/done/A87-a-run-reports-the-tree-it-wrote.md` and
`.claude/tasks/done/A95-a-half-extracted-build-reads-as-present.md`.
`core/cli/update.py:134-141` is the reporter, `core/store/update.py:231` is
`_wiki_pages`, `core/wiki/trees.py` holds `folder_of` and `Tree`, and
`tests/conftest.py` holds `look_up`.
