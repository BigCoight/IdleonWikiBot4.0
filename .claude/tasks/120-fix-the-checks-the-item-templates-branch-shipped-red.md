# Task 120 — Fix the checks the item-templates branch shipped red

`item-templates-of-our-own` merged with `pytest` green — **3,547 passed** — and
`ruff` and `mypy` both failing. Step 6 asks for all three.

**Measured 2026-09-12 on `main` after the merge. Re-take it.**

## What fails, and where

| | errors | where |
| --- | ---: | --- |
| `ruff` | **58** | `scratch/` |
| `ruff` | 2 | `core/wiki/data_pages.py` (import order), `repos/item/uses_repo.py` (Yoda condition) |
| `mypy` | **47** | `tests/test_wiki_item_page.py` — every test missing `-> None` |
| `mypy` | 2 | `core/wiki/item_page.py` |
| `mypy` | 1 | `core/cli/wiki_item_migrate.py:156` — a parameter unannotated |

## One of them is a real defect, not style

`core/wiki/item_page.py:134` assigns the result of `REGENERATED.search(rest)` --
a `Match[str] | None` -- to `found`, which line 130 has already bound to a
`tuple[str, str, int, int] | None` from `first_call`. Line 137 then calls
`found.start()`, which a tuple has not got.

**It works at runtime** because the two branches never overlap: the tuple is
unpacked immediately and the name reused. It is one variable doing two jobs, and
`mypy --strict` is right to refuse it. **Give the second one its own name**
rather than widening the annotation.

## The question that is not mine to answer

**58 of the 60 `ruff` errors are in `scratch/`**, which the branch commits: 121
files, 0.4 MB of audit scripts and reports, with its own `.gitignore` excluding
`*.json`, `*.wiki` and `*.tsv` so only the code and the notes are kept.

Three answers and the maintainer picks:

- **Keep and lint it** -- fix the 58, and scratch code is held to the standard.
- **Keep and exclude it** -- add `scratch/` to `ruff` and `mypy` config, on the
  ground that working material is not shipped code.
- **Do not commit it** -- `.gitignore` the directory; the audits are
  reproducible from the commands that wrote them.

**Do not choose this alone.** Ask, with the count either way.

## Acceptance

- **`ruff` and `mypy` clean**, by whichever route the maintainer picks for
  `scratch/`.
- **`item_page.py`'s two names separated**, and a test that exercises both
  branches -- the bug is invisible at runtime today and would stay invisible.
- **`test_wiki_item_page.py` annotated.** 47 functions, mechanical.
- **`pytest` still 3,547 or more**, and no test weakened to pass.

## If you need more

The branch's own report is in `.claude/changes/`; `core/wiki/item_page.py` is
the infobox rewrite's parser, and `core/cli/wiki_item_migrate.py` the bulk
command that writes articles.
