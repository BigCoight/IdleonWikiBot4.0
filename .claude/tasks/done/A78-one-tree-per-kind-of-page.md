# Task A78 — One tree per kind of page

The wikitext export puts entity pages and changelog pages in the same directory
and tells them apart by a leading underscore. The maintainer, 2026-09-03:

> *"Wikitext should be `wikitext/repo`, `wikitext/changes`, `wikitext/logic`
> (when we get to that eventually)."*

**Everything below was measured on the 1.20d export, 2026-09-03. Re-take it.**

## What it looks like now

```
generated/exported/<v>/wikitext/
    DropTableRepo/  EnemyRepo/  GemShopRepo/  ItemRepo/  NpcRepo/
    RecipeRepo/     SlabItemSortRepo/  TrapBoxRepo/  WeeklyBossRepo/
    _changes/
```

Ten directories of entity pages beside one of changelog pages, and the uploader
separates them by name (`core/cli/wiki.py:322`):

```python
# A leading underscore marks a directory that is not pages -- the
# changelog's own tree lives under `_changes/`, and uploading those
# under their slugs would create pages nobody asked for.
if folder.name.startswith("_"):
    continue
```

**That rule is load-bearing and it is a naming convention.** A repository whose
name began with an underscore would silently stop publishing, and the uploader
cannot say what a directory *is* — only what it is not.

## What to build

```
generated/exported/<v>/wikitext/
    repo/       one directory per repository, as now
    changes/    what `_changes/` holds
    logic/      reserved; nothing writes it yet
```

- **The uploader is told which tree it walks**, rather than inferring it from a
  name. `repo/` and `changes/` both publish, to different page-name schemes —
  `<Name>` and `Changelog/<version>/<Name>` — so the tree it is reading is
  exactly the thing it needs to know.
- **Delete the underscore rule.** It exists only to make the current layout work
  and outlives its reason.
- **`logic/` is created and left empty, or not created at all** — say which and
  why. A directory that exists and is always empty is a claim that something
  writes it.
- **13 modules name `wikitext`** and `core/cli/wiki.py` names it ten times. The
  path is worth being one constant rather than thirteen literals, if it is not
  already.

## Already decided

Task A76 settled what a page is called and which repositories publish
(`overrides/layout/changelog_pages.toml`). **This moves where files sit and
changes neither.** A page's published title must be byte-identical before and
after.

`_changes/<Category>/<Repo>.txt` came from 3.0 and the category folder stays —
it is how a reader finds a file, and 76's comparison against 3.0's 72 reference
files depends on the shape below `changes/` matching.

## Acceptance

- **Every page's content and published title is unchanged.** The export before
  and after differs in paths only — prove it by comparing the two trees' files
  by title and content, not by counting them.
- **The uploader knows which tree it is reading**, and the underscore rule is
  gone. A directory named `_anything` under `repo/` would now publish, which is
  correct.
- **76's comparison against 3.0's 72 files still runs** and reports the same
  numbers.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/wiki/export.py:111` writes the entity tree, `core/cli/wiki.py:212` the
changelog tree and `:318-330` the uploader's walk; `core/wiki/changes.py:70`
documents the filing convention; `overrides/layout/changelog_pages.toml` is 76's
list of which repositories publish.
