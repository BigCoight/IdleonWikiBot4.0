# Sixty-one files are over the four-hundred-line cap

Measured over `idleonwikibot/` after Task A116, which was asked to report these
rather than fix them.

`.claude/standards/coding_style.md`, under *Length and depth*:

> **Files: 400 lines.** Where a file is over it and its functions are not, the
> file is what wants splitting and the split follows what the file already
> groups.

**61 of 713 files are over it.** Six are past 1,300 and account for 9,099 lines
between them:

| lines | file |
| ---: | --- |
| 1,817 | `core/extract/scene_code.py` |
| 1,551 | `repos/overrides.py` |
| 1,550 | `core/diff/changelog.py` |
| 1,421 | `core/tools/scenes/map_picture.py` |
| 1,398 | `core/app/views.py` |
| 1,362 | `core/wiki/data_pages.py` |

The other 55 run from 866 (`core/tools/reports/repo_overlap.py`) down to 403
(`core/diff/canonical.py`).

## What this is not

**It is not a request to split all 61.** Task A114 split
`core/tools/reports/questions.py` from 1,643 lines to three modules of 786, 584
and 381, and recorded that two of the three stop over the cap on purpose --
`context/decisions/foundations.md`, *"The question list is three modules and one
of them is the document"*. The same question has to be asked of each of these,
and for several of them the answer will be the same: the file is one document
and the split would be arbitrary.

**Prose is not the reason any of them is long.** Task A116 measured it: the six
worst carry 3,370 lines of docstring and comment between 9,099 lines of file,
and the prose is specification rather than narrative after that task. Splitting
on the docstrings would move the prose and leave the code where it is.

## What would settle it

For each of the six: does the file already group its contents into parts that
have names? `scene_code.py` reads a scene's animations, its terrain, its
arrangement, its creations and its event -- five sweeps against one bundle, in
the shape `questions.py` split along. `data_pages.py` is one function per page
and could be one module per subject. `overrides.py` is one reader per override
file and the folder taxonomy is already the grouping. `views.py` is one context
builder per page of the app.

The check that makes any of them safe is the one Task A114 used: **the generated
artefact is byte-identical either way**, and for `views.py` and `changelog.py`
that is a rendered page rather than a file, so the check is the test suite.
