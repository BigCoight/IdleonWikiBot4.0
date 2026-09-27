# Task 3 — Fix the checks the item-templates branch shipped red

`item-templates-of-our-own` merged with `pytest` green — **3,547 passed** — and
`ruff` and `mypy` both failing. Step 6 asks for all three.

**Measured 2026-09-12 on `main` after the merge. Re-take it.**

## What fails, and where

| | errors | where |
| --- | ---: | --- |
| `ruff` | **76** | `scratch/` (155 committed files) |
| `ruff` | 1 | outside `scratch/` |
| `mypy` | **45** | `tests/test_wiki_item_page.py` — missing `-> None`, and `str \| None` used unchecked |
| `mypy` | **28** | `tests/test_wiki_written_source.py` — the same shape |
| `mypy` | 3 | `core/wiki/item_page.py:139`, `:142`, `:172` |
| `mypy` | 2 | `tests/test_wiki_npc.py:87` (a `SimpleNamespace` passed as `Npc`), `tests/test_wiki_npc_store.py:39` |
| `mypy` | 1 | `repos/item/source_repo.py:116` — returns `Any` where `float` is declared |
| `mypy` | 1 | `core/cli/wiki_item_migrate.py:202` — a parameter unannotated |

Re-measured 2026-09-27 on `main` after the third wiki merge, at `5926c3a`: `ruff`
77, `mypy` 80 in 7 files. `mypy`'s configuration already leaves `scratch/` out.

## One of them is a real defect, not style

`core/wiki/item_page.py:139` assigns the result of `REGENERATED.search(rest)` --
a `Match[str] | None` -- to `found`, which line 130 has already bound to a
`tuple[str, str, int, int] | None` from `first_call`. Line 137 then calls
`found.start()`, which a tuple has not got.

**It works at runtime** because the two branches never overlap: the tuple is
unpacked immediately and the name reused. It is one variable doing two jobs, and
`mypy --strict` is right to refuse it. **Give the second one its own name**
rather than widening the annotation.

## The question that is not mine to answer

**76 of the 77 `ruff` errors are in `scratch/`**, which the branch commits: 155
files of audit scripts and reports, with its own `.gitignore` excluding
`*.json`, `*.wiki` and `*.tsv` so only the code and the notes are kept.

Three answers and the maintainer picks:

- **Keep and lint it** -- fix the 76, and scratch code is held to the standard.
- **Keep and exclude it** -- add `scratch/` to `ruff` and `mypy` config, on the
  ground that working material is not shipped code.
- **Do not commit it** -- `.gitignore` the directory; the audits are
  reproducible from the commands that wrote them.

**Do not choose this alone.** Ask, with the count either way.

## A second collapsed distinction, in the same shape

`wiki_item_migrate.py` now reads in batches of `client.BATCH`. `read_many`
documents that a title the wiki refuses as malformed is **absent** from its
result, where a page that does not exist is **None** -- the two are different
answers, and its docstring says so. The caller does `got.get(title)`, which
makes both None, so a malformed title is reported as `not on the wiki -- this
command creates nothing`.

Nothing is created either way, so no page is harmed; the report names the wrong
reason. Default runs take their titles from the wiki's own `embeddedin`
listing and cannot carry a malformed one -- a `--pages` file can. Separate the
two, and say `refused as a page name` for the absent case.

## Acceptance

- **`ruff` and `mypy` clean**, by whichever route the maintainer picks for
  `scratch/`.
- **`item_page.py`'s two names separated**, and a test that exercises both
  branches -- the bug is invisible at runtime today and would stay invisible.
- **The wiki tests typed.** `test_wiki_item_page.py`, `test_wiki_written_source.py`,
  `test_wiki_npc.py` and `test_wiki_npc_store.py`, 75 errors between them.
- **The batch reader's two absences separated**, with a test for a title
  the wiki refuses.
- **`pytest` still 3,569 or more**, and no test weakened to pass.

## If you need more

The branch's own report is in `.claude/changes/`; `core/wiki/item_page.py` is
the infobox rewrite's parser, and `core/cli/wiki_item_migrate.py` the bulk
command that writes articles.
