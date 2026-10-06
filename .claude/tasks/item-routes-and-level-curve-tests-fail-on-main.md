# Two tests and four type errors fail on main

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S · **Touches:**
`idleonwikibot/overrides/names/item_routes.toml`, the model holding `LevelCurve`,
`idleonwikibot/core/wiki/item_page.py`, `idleonwikibot/core/cli/wiki_item_migrate.py`

## What was measured (2026-10-06, main at `3686b1de`)

Run in `main`'s own checkout:

| Check | Result |
|---|---|
| `tests/test_item_routes.py::test_no_source_is_mined_from_a_repository_that_only_mentions_an_item` | fails: `AlchemyLevelUpGiftFacts is a source route with no verdict` |
| `tests/test_ts_export.py::test_no_column_reaches_the_typescript_as_a_position` | fails: `placeholder fields in the TypeScript: ['LevelCurve.x1', 'LevelCurve.x2']` |
| `mypy idleonwikibot/core/wiki/item_page.py idleonwikibot/core/cli/wiki_item_migrate.py` | 4 errors: `item_page.py:139` (a `Match` assigned to a tuple), `:142`, `:172` (`out` unannotated); `wiki_item_migrate.py:202` (an untyped parameter) |

`AlchemyLevelUpGiftRepo` became `AlchemyLevelUpGiftFacts` in the typed-facts
rename; `item_routes.toml` still holds the old name or no entry. Any `mypy` run
that imports the wiki package (the labelling screen's check does) reports the
four errors.

## To do

Give `AlchemyLevelUpGiftFacts` its route verdict, name `LevelCurve`'s two
positional fields from what the game does with them (or mark them `asked`), and
type the four lines. Each is a deliberate change to the test's subject, not to
the test.
