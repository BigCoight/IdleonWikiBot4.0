# Subjects declare; loading, checking, joining and writing each have one home

The maintainer, 2026-10-27, on `arcade_beyond`: a subject's validation and building are to be abstracted, not brute-forced. The design below was reviewed for its flaws before it was adopted; the rulings are the maintainer's.

## The four stages

| Stage | Home | Rule |
| --- | --- | --- |
| Load | repositories, facts, typed override loaders | An override file loads into a typed model (`OverrideRow`), keyed, one row shape per file (two shapes are two variants). Loading checks the shape only; it needs no build. |
| Check | declared requirements on repositories, Views and overrides; override claims | Run once per build by the base class, never in a subject. A check that needs a build (an `ItemId` exists, evidence holds) is an override claim, per build, and applies only to the builds it names. A subject never raises `FactMissing`. |
| Join | **Combined** (W87) for game data that belongs together, seen by the changelog and History; **View** for a join a page needs, built only for the build being sent, never stored or diffed | A page's override and presentation joins are Views. |
| Shape | the subject: a `Table` over a repository or View, and a row model | No loops, lookups, casts or formatting in a subject. A subject method only derives a display-only column from a typed row. |

## Rulings

- **Page joins are Views, not combined repositories** (maintainer). An override edit never shows in the changelog as a game change, and old builds are never re-read through today's overrides.
- **A failed requirement does what it declares** (maintainer): `page` holds the page, `row` drops the row and reports it, `warn` publishes and flags it. Every outcome is listed at the top of a dry run and of `update`'s summary.
- **The row model is the one source** (maintainer): its fields carry their column options (header, size, sort, notes, filters) and `Table` reads them. The Lua field test reads the same model.

## Rules that follow from the review

- **Data pages stay data.** A row field's type says what a value is (`Amount`, `Chance`, `Multiplier`, `ItemId`, `Curve`); the Python writer only normalises it (whole or float, never an exponent). The module keeps choosing `{{Numdisplay}}` and the rest; every data page stays byte-identical.
- **No wiki words below subjects.** A repository or View yields `ItemId`; the subject's row model turns it into the item's page and name through the item data (its `name`, `page`, `picture`).
- **Not every page is a table.** Declared page kinds (Table, Board, Calculator, a page of other subjects); any page still built by a function is named in one exception list with why.
- **Joins rename clashing fields** (`Join(..., rename=…)`).
- **Proven per subject** with `output-compare`; tests follow `standards/merge_review.md` ("How a worker tests").

- **Row models sit at the top of their subject's file** (maintainer, 2026-10-27): no `rows.py` in every folder. A subject file past 400 lines splits into modules named for what they hold (`arcade_bonus_rows.py`), never `rows.py`.
- **No `Any` in a row model** (maintainer): every field a real type; a curve is a `LevelCurve` or its typed published shape.

- **A View's row model sits in the View's module**, not in `models/` (a model may not import `facts/`, and a View's row can carry a game rule). A subject's Views share one module, `<subject>_page_views.py`, in its repository place.
- **Shared pieces from the Arcade pilot**: `repos/_core/view.py` (View), `repos/_core/earlier_values.py` (a field's earlier values from the stored changes, through each rotation; a missing stored change is a problem on the version), `models/_core/override_row.py` (OverrideRow, Evidence), `models/_core/text_marks.py` (the game's text marks, a typed Unit), `core/wiki/row.py` (`Row[S]`, generic over the model it is built from), the `ItemId`, `Chance` and `Amount` types, `core/diff/stored_change.py` (reading the stored changes).

## Order

Built first on three subjects (Arcade, a table-heavy one, a bonus list) and shown to the maintainer for sign-off; then one subject per commit.

## `new-subject` writes the shape (the maintainer, 2026-10-27)

- **A row option for column tables keeps the repository's own field names.** A drafted table's columns read the model's fields and record paths as they stand (`stats.attack`); its row model keeps those names instead of publishing camelCase keys.
- `new-subject` writes a typed row with them, at the top of the subject, and a View module (`repos/<place>/<subject>_page_views.py`); drafted columns stay as they are.

## The pilot review (the maintainer, 2026-10-28)

These supersede the lines above where they differ.

- **Two layers, not three** (the maintainer, 2026-10-28, superseding the `views/` layer of the same day). A View and its subject held the same model twice (`Collectible` and `CollectibleRow`), and `views/` took the subjects' hand work instead of removing it. **Repositories** hold game data, exported; **subjects** hold the page. `views/` is dissolved:
  - **Game data joined with its own rules or parameters** (a bonus with its rule, a measurement with its cost and multiplier, a monument's rewards, a schematic, a cove upgrade, a jar with its price, a foe with the name its rule gives it) is a **Combined repository**, `repos/<area>/<system>/<thing>.py`, the class named for the thing (as `GuildBonus`), its row model in `models/<area>/<system>/`. A model may not import `facts/`, so a fact record a Combined row carries moves to `models/` first. Export follows the Combined rules; which Combined tables are uploaded to the changelog and History pages is the maintainer's choice when that work resumes.
  - **A rule run over a range the bot chose** (layers to `MOST_LAYER`, levels to `MOST_LEVEL`, prices by count) is a library declaration on the subject's table (a `Sampled(rule, steps=...)` source), not a class per table.
  - **A page's own assembly** (an override join, an order, a grouping, keys for a module) is declared on the subject's `Table`, `Keyed` or `Values` (`key=`, `group=`, `under=`, `Join(..., on=)`), not written as a method.
- **Game-held values a rule needs are facts, kept `pending` in the repository until then** (the maintainer, 2026-10-28). A screen factor, a value the game's code writes, a code path a rule reads, which blocks a rule answers: each sits as `pending(..., why="fact: ...")` in the repository that runs the rule, never in a subject, and is listed in the task's Hardcoded log; a later facts task reads them. The lasting form is the rule fact declaring its inputs, mapped to save names in `names/save_indexes/`, so a `Sampled` source binds names, not code. The bot's own bounds (rows a page lists) stay `bot_parameter`.
- **No `assemble`/`build` method that hand-builds a row.** A subject is declarations; where one cannot be declared, the missing piece is added to the library once, with a test.
- **A row is built from its repository row by field name.** A field taken from elsewhere declares its path (`From("monument.index")`); an `of()` stays only for a column derived for display.
- **One model per table**: the `Table` publishes the repository's own row; a display type on a field (`SpacedText`, `ItemId`) is the writer's, not a second model's. A page row model exists only to add a column derived for display, and then holds only that column over the repository's row.
- **No copied game models.** A row field may hold a game model or record; it is published whole. A page model repeating a record's fields (`HarpRulesRow` for `HarpRulesRecord`) is a copy.
- **Optional means the game has no value.** A rule or fact the page needs is a declared requirement on the repository or the subject's source (`page`, `row`, `warn`), never a `None` carried to the page. No `None if x is None else X(...)` in a subject.
- **One `Values` per block a module reads**, each over its own repository; `Values` takes the key it publishes under, so a data page stays byte-identical. No single row of unrelated values.
- **Joins and filters are declared; invented rows belong to the module; numbers to the writer.** No `round()`, `or ""`, prepended placeholder rows or lookups by index in a row model.
- **A curve is typed**: one published curve model (by kind) that `curve()` and `fitted_curve` return and row fields carry; `LevelCurve.of` typed on its input. No curve as `dict[str, Any]`.
- **Files:** one file per subject, declarations only. The game is explained once, on the repository; a row class whose fields name themselves takes one line.
