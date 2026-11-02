# Task W126 — Task 3 — Fix the checks the item-templates branch shipped red

`item-templates-of-our-own` merged with `pytest` green — **3,547 passed** — and
`ruff` and `mypy` both failing. Step 6 asks for all three.

**Measured 2026-09-12 on `main` after the merge. Re-take it.**

## What fails, and where

| | errors | where |
| --- | ---: | --- |
| `ruff` | 1 | `core/wiki/data_pages.py` or `repos/item/uses_repo.py` — re-take it |
| `mypy` | **45** | `tests/test_wiki_item_page.py` — missing `-> None`, and `str \| None` used unchecked |
| `mypy` | **28** | `tests/test_wiki_written_source.py` — the same shape |
| `mypy` | 3 | `core/wiki/item_page.py:139`, `:142`, `:172` |
| `mypy` | 2 | `tests/test_wiki_npc.py:87` (a `SimpleNamespace` passed as `Npc`), `tests/test_wiki_npc_store.py:39` |
| `mypy` | 1 | `repos/item/source_repo.py:116` — returns `Any` where `float` is declared |
| `mypy` | 1 | `core/cli/wiki_item_migrate.py:202` — a parameter unannotated |

Re-measured 2026-09-27 on `main` after the third wiki merge, at `5926c3a`: `ruff`
77, `mypy` 80 in 7 files. **Re-measured the same day after `scratch/` moved to
`.claude/scratch/` and out of `ruff`: `ruff` 1.**

## One of them is a real defect, not style

`core/wiki/item_page.py:139` assigns the result of `REGENERATED.search(rest)` --
a `Match[str] | None` -- to `found`, which line 130 has already bound to a
`tuple[str, str, int, int] | None` from `first_call`. Line 137 then calls
`found.start()`, which a tuple has not got.

**It works at runtime** because the two branches never overlap: the tuple is
unpacked immediately and the name reused. It is one variable doing two jobs, and
`mypy --strict` is right to refuse it. **Give the second one its own name**
rather than widening the annotation.

## `scratch/` is settled

The maintainer, 2026-09-27: move it under `.claude/`. It is `.claude/scratch/`,
155 files, and `pyproject.toml` excludes `.claude` from `ruff`; `mypy` never
read it. The scripts' working-directory paths were rewritten to match. **Nothing
in it is this task's.**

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

## Two `pytest` failures the NPC merge shipped

`5926c3a` rewrote `repos/npc/npc_head_repo.py`, and `tests/test_npc_placement.py`
fails twice on `main`; it passes at `5926c3a^1`. Found 2026-09-27 at Task 1's
merge.

- `test_the_placement_never_writes_the_declared_location`: on 1.20d, NPCs placed
  on a map with no declared location go **26 -> 6**.
- `test_the_five_disagreements_are_on_the_page`: the 1.20d NPC placement report
  no longer carries `## The 5 disagreements`.

**Say which it is before changing either test.** Twenty more declared locations
is a correct outcome if `NpcHeadRepo`'s new rows (99 -> 116) declare them from the
game's own data. It is a regression if a derived placement now fills the declared
field, which is the property the first test is named for.

## Acceptance

- **`ruff` and `mypy` clean.**
- **`item_page.py`'s two names separated**, and a test that exercises both
  branches -- the bug is invisible at runtime today and would stay invisible.
- **The wiki tests typed.** `test_wiki_item_page.py`, `test_wiki_written_source.py`,
  `test_wiki_npc.py` and `test_wiki_npc_store.py`, 75 errors between them.
- **The batch reader's two absences separated**, with a test for a title
  the wiki refuses.
- **`test_npc_placement.py` green**, with the answer to the question above.
- **`pytest` still 3,590 or more**, and no test weakened to pass.

## If you need more

The branch's own report is in `.claude/changes/`; `core/wiki/item_page.py` is
the infobox rewrite's parser, and `core/cli/wiki_item_migrate.py` the bulk
command that writes articles.
