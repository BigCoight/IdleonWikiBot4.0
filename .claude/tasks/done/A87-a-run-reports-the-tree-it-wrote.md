# Task A87 — A run reports the tree it wrote

Capturing 1.21 crashed. **After writing everything**, while listing what it had
written:

```
ValueError: '.../1.21/wikitext/changes/Cards/CardRepo.txt' is not in the
subpath of '.../1.21/wikitext/changes/Arcade'
```

`core/cli/update.py:137`:

```python
where = result.wiki_pages[0].parent
print(f"{len(result.wiki_pages)} wiki changelog page(s) -> {where}")
for path in result.wiki_pages:
    print(f"  {path.relative_to(where).as_posix()}")
```

**The first page's parent is taken for the tree's root.** A changelog page is
filed `<Category>/<Repo>.txt`, so the first page's parent is a *category* —
`Arcade` — and every page in any other category raises.

**Everything below was measured 2026-09-06. Re-take it.**

## Why it had never fired

It needs a patch that touches more than one category. 1.21 touched **eight**:

```
Arcade  Cards  Dungeon  Item  Misc  Npc  Talents  Worlds
```

24 pages. Page one is `Arcade/ArcadeBonusRepo.txt`, page two is
`Cards/CardRepo.txt`, and there it stops.

It arrived in `73c03cc`, one of Task A79's commits — *"The run that captures a
build writes its wiki pages"*. Every patch it was exercised on until now
happened to be narrower.

## The root is already computed and thrown away

`core/store/update.py:248` builds it from Task A78's own machinery:

```python
root = folder_of(exported_root / label, Tree.CHANGES)
```

The writer knows the tree. `UpdateResult` carries the pages and not the root, so
the reporter guesses it back from a path — and guesses wrong. **Carry it**
rather than re-deriving it in the CLI, so the two cannot disagree.

## The part that is not the crash

The run **exited 0.** A traceback reached the terminal, the summary was never
printed, and the exit code says the run succeeded. Task A82 has just made the
same argument about `release`: a command that fails partway should not leave a
caller believing it finished. Here everything on disk *is* correct — the capture,
the export and all 24 pages — so the fix is that the exit code and the report
agree with that, not that the work is redone.

Whether a reporting failure after a good capture should be non-zero is the one
judgement here. Say which, and why.

## Acceptance

- **A patch spanning several categories reports its pages**, exercised on 1.21's
  own 24 across 8 — the case that broke.
- **The root comes from the writer**, not from a page's parent. `folder_of(...,
  Tree.CHANGES)` is called once.
- **A reporting failure does not exit 0 silently**, or does, deliberately and
  with the reason recorded.
- **A test with pages in more than one category.** The bug survived because
  every test had one.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/store/update.py:231` is `_wiki_pages` and `:56` is `UpdateResult`;
`core/wiki/trees.py` holds `folder_of` and `Tree` from task A78;
`core/cli/update.py:134-141` is the reporter. 1.21's tree at
`generated/exported/1.21/wikitext/changes/` is the fixture the bug needs.
