# Subjects: the rules as they stand

The maintainer's rulings, current only. How they were reached: [subject-pipeline-history.md](subject-pipeline-history.md). This page is the target for every subject; it does not change while W113 runs. A new question goes on W113's list and waits for the pilots' sign-off.

## The two layers

| Layer | Holds | Exported |
| --- | --- | --- |
| **Repositories** (`repos/<area>/<system>/`, rows in `models/<area>/<system>/`, a Combined's row beside it as `<Combined>Row`) | Game data: what the build holds, and game data joined with its own rules or parameters (a Combined repository named for the thing: a measurement with its cost, a jar with its price, a foe with the name its rule gives it). A rule's step bindings (`Stepped`) and its calculator formula are declared here. | Yes |
| **Subjects** (`subjects/<area>/<system>/<subject>.py`) | One page: declarations over repositories, and nothing else. | No |

**No folder for one module** (the maintainer, 2026-10-31): a place's folder holding a single module (beside `__init__.py`, with no sub-folders) is folded into its parent, in every layer (`models/`, `repos/`, `subjects/`, `facts/`). `move-places` and the module-at-its-place check apply the rule, so a place's folder exists only when it holds two modules or more.

**No wiki below subjects** (the maintainer, 2026-10-31): models, repositories and facts hold the game only. A wiki name, picture number, template, page or the wiki's reading of a value belongs to the subject (or a wiki override a subject reads), never to a model, repository or fact, in code or in docstrings. The banned pattern "wiki below subjects" holds today's cases per file, only falling.

## The wiki-side layer

`views/` (the maintainer, 2026-10-31) holds the wiki-side data several pages or the machinery use: joins of repositories with wiki overrides for wiki names, item titles, pictures and display text (`item_titles`, `bonus_names`, `bonus_display`). Layers: models, repos, **views**, core/wiki, subjects. `core/wiki` may read a view; a view never imports `core/wiki` or `subjects`, and models, repositories and facts never import a view.

- **Never** game data or a game join (a repository's: `Combined`, sections, rules), page rows, or one page's assembly (its subject's: the Bonuses page's `BonusRows`/`BonusVials` stay with it unless a second page reads them).
- **Several readers**: a view read by one page only moves into that subject; one reader is enough where it is the machinery under `core/` (`tests/test_views.py`).
- Wiki words are allowed in `views/` and `subjects/` only; the shortcut scan holds views to a repository's rules, per file and per kind; the layer order is `test_package_habits`'.

**core/wiki reads and writes the wiki; subjects/_core builds pages** (the maintainer, 2026-10-31):

- `core/wiki` is the bot's traffic with the wiki only: the client, sandbox writes, handover, files and uploads, purges and wiki checks.
- `subjects/_core` is the page machinery: `Subject`, `Table` and the declarations, `Shown` rows, the data-page writer, the number writer and the per-level notation. The changelog builds wiki pages and sits on the subjects side too.
- **A view holds data; a subject writes.** A view gives typed rows and never formats a number; a page's words with numbers in them (a worn item's amounts, a group's label) are display columns on the subject's `Shown` rows, through the number writer. A piece several pages write the same way is one shared `Shown` row, not a module of helpers.
- Game-value tidying is not writing: `whole_or_float` (an int where the value is whole) belongs to the model layer, and repositories and stores read it there.
- The move of the page machinery out of `core/wiki` is W106's; until it lands, new code follows the rule against today's paths.

## A subject

A subject file holds only:

- its `place`;
- `Table`, `Keyed` and `Values` declarations, each over a repository or a `Sampled` source, with `key=`, `group=`, `under=`, `where=`, `order="<field>"`, `names={...}` and `Join(..., on=)`;
- `Sampled(...)` sources at module level: the bot's range over a rule, with the screen's rounding as `shown=`;
- the rows a page lists, only where the game has no end, as a page option with its own reason (`rows=Rows(1, 18, why="Module:Caverns lists the first 18 opals")`). A count the game holds is read (a repository's length); a cap it sets is a fact (`pending` until read). No two typed values share a reason (`tests/test_reasons_are_specific.py`);
- its imports: its places' indexes (`repos/<area>/<system>/index.py`, every repository at that place) and the declarations (`from idleonwikibot.core.wiki import declare as d`), a handful of lines;
- a `Shown` row only for a column that is purely display, built from the repository row's typed fields.

A subject never holds, and the shape check fails on:

| Pattern | Where it belongs |
| --- | --- |
| `source.repo(`, `.get(`, a lookup by index | a declared `Join`, or the repository |
| a method other than a `Shown` column, any `assemble`/`build` | a declaration; a missing piece goes into the library once, with a test |
| `getattr(`, `hasattr(`, a cast | the typed field on the repository's model |
| a string holding game code (`Name[12]`, `Holes("…")`, `CustomLists`, `DNSM`) | the repository that runs the rule (`pending(..., why="fact: …")` until read) |
| a formula built by f-string, `+` or `format` | the rule, read from the game and written by the formula writer, as a repository column |
| `round(`, `floor(`, `or ""`, `or 0`, `None if … else` | the writer (numbers), `shown=` (the screen's rounding), or a declared requirement (a value that must exist) |
| `lambda` in a declaration | `order="<field>"`, `where="<field>"`, or a named library option |
| a model repeating another model's fields | the repository's row, published as it is |
| a typed game value (`pending`) | the repository that runs the rule |

## Rows and pages

- **One model per table.** A table publishes its repository's row and that row's own keys; a value the module can derive from the row is derived by the module. Display types (`SpacedText`, `ItemId`, a typed curve) are written by the writer. A `Shown` row adds only display columns.
- **Keys.** The pilots (Arcade, Bonuses, the Caverns) publish their repositories' keys; each module follows in one sandboxed edit with a go, module before data. Every other subject keeps its data page byte-identical through `names={...}` on its `Table`; its module moves to the repository's keys later.
- **Optional means the game has no value.** A value the page needs is a declared requirement (`page`, `row`, `warn`), never a `None` or `""` carried to the page. A failed requirement does what it declares, listed at the top of a dry run and of `update`'s summary.
- **Typed.** No `Any` in a row; a curve is a typed curve model, never `dict[str, Any]`.
- **Units are explicit.** A value's unit is its type (a percent, a fraction, seconds, a multiplier); a conversion happens only through a named, documented conversion on the unit type (`Chance.from_percent`), never a raw `/ 100`, `* 100`, `/ 60` in a repository, model or subject (the maintainer, 2026-10-31).
- **Numbers.** The writer normalises (whole or float, never an exponent); the module chooses `{{Numdisplay}}` and the rest. The screen's own rounding is `shown=` on the rule.
- **No wiki words below subjects.** A repository yields `ItemId`; the subject's writer turns it into a page and name.

## Repositories

- **Game values a rule needs are read from the game.** Until a facts task reads one, it is `pending(..., why="fact: <what, where in the code>")` in the repository that runs the rule, listed in the task's Hardcoded log. The lasting form is the rule fact declaring its inputs, mapped to save names in `names/save_indexes/`.
- **A value the build holds is read, never typed** (the rupies: read from `JarRupieTypeGiven` by a declared shape).
- **Repeated rule plumbing is one library piece**: block answers (`answered`), per-level probes (`per_level`), a rule's scratch map (the runner gives each run its own).
- A fact record a Combined row carries lives in `models/`. Which Combined tables are uploaded to the changelog and History pages is the maintainer's choice when that work resumes.

## Proof

- Per subject: `output-compare --facts` on the newest build; identical data pages, or every change listed (the pilots' key changes, each module edit they need).
- The shape check passes with no exception list for the subject; its count of departures across `subjects/` only goes down.
- Size: subject + its repositories + models, against the same measure before.
