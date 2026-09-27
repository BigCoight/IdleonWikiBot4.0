# Task A95 — A half-extracted build reads as present

**Found 2026-09-06**, while verifying task A91, and not caused by it.

Task A77's rule is that a test names its build and **skips** where that build is
not on disk, so that a checkout missing a capture stops checking rather than
turns red. The check for "on disk" is a directory test:

```python
# tests/conftest.py
def look_up(label: str, strict: bool = False) -> Version:
    if not (SECTIONS_ROOT / label).is_dir():
        pytest.skip(NOT_EXTRACTED.format(label=label))
```

and `tests/test_export.py::_archived_labels` decides the same way, per capture,
for the registry check it parametrises.

**A directory that exists and is incomplete satisfies both.** Copying two
section files of 1.21 into an otherwise empty worktree was enough to make
`_archived_labels` offer `1.21`, and the case then failed:

```
SectionNotFound: Section 'scripts.MonsterDefinitions' was not found in
version 1.21. It may have been renamed or removed in this patch.
```

which reads as the game having dropped a section. Nothing had; the directory
held 2 of 320 files.

## Why it matters

`extract` writes 320 files one at a time, and a run interrupted part way leaves
exactly this shape. So does a partial copy, and so does a `sections/` tree that
somebody cleaned up by hand. In each case the suite goes red with a message
about the game's sections rather than skipping with a message about the
checkout -- which is the failure mode 77 existed to remove, reached by a
different route.

The count is right there to check against: `_manifest.json` in each extracted
directory records what the run wrote.

## The shape of a fix

Decide "extracted" on the manifest rather than on the directory: a build is
present when `sections/<label>/_manifest.json` is readable and the files it
names are there, and a directory that is neither empty nor whole is its own
answer -- *partially extracted*, which is worth saying out loud rather than
treating as either of the other two. `tests/conftest.py`'s `extracted` and
`tests/test_export.py`'s `_archived_labels` are the two places that decide it.

Not done in task A91: it changes what "on disk" means for every test that names
a build, which is 35 of them, and that is a decision of its own.
