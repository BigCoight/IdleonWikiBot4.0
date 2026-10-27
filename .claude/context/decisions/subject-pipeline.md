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

- **Views are their own layer, `views/<area>/<system>/`** (the maintainer, 2026-10-28), between repositories and subjects: models → repos (exported) → views (page joins, never exported) → subjects. **One View and its row model per file, in the same file**, named for what it holds (`views/world_5/the_caverns/cavern_layers.py`: `CavernLayers` and `CavernLayersView`); a nested part of that row (a layer of a cavern) sits with it. A view may import models, repositories, facts and overrides, never `core.wiki` or subjects. The layer has its own rules file (`.claude/rules/views.md`) and checks: layer order, package habits, its shape (requirements declared, no wiki words, no export), and its `pending`/`bot_parameter` counted in the ratchets. Nothing under `views/` or `subjects/` is unchecked.
- **A join that uses only the build, and whose change a changelog reader would call a game change, is a Combined repository** (exported, with History): a record joined with its own rule or parameters (a bonus with its rule, a measurement with its cost and multiplier, a monument's rewards, a schematic, a cove upgrade). **A View** is everything else: a rule sampled over a range the bot chose (layers to `MOST_LAYER`, levels to `MOST_LEVEL`, prices by count), a join with an override, a page's own assembly, order or filter. A Combined repository is named and placed as every Combined is (`repos/<area>/<system>/<thing>.py`, the class named for the thing, e.g. `GuildBonus`; its row model in `models/<area>/<system>/`), never a `View`: only page joins carry the View name. A View that turns out to be game data moves from `views/` to `repos/` and is renamed when it becomes Combined: the join to `repos/<area>/<system>/<thing>.py` on the Combined base, its row model to `models/<area>/<system>/`. A model may not import `facts/`, so a field typed with a fact's record or a `GameRule` needs that record in `models/` first (the fact's `gives=` model, moved there when it is declared in the fact's file). Its export, changelog and History upload follow the Combined rules; the upload is the maintainer's choice. Which Combined tables are uploaded to the changelog and History pages is decided with the maintainer when that work resumes.
- **A row is built from its repository or View row by field name.** A field taken from elsewhere declares its path (`From("monument.index")`); an `of()` stays only for a column derived for display.
- **One model per table where the page shows nothing differently**: the `Table` publishes the repository's or View's own row. A page row model exists only where the page differs (an item as its page and name, a display-only column).
- **No copied game models.** A row field may hold a game model or record; it is published whole. A page model repeating a record's fields (`HarpRulesRow` for `HarpRulesRecord`) is a copy.
- **Optional means the game has no value.** A rule or fact the page needs is a declared requirement on the View (`page`, `row`, `warn`), never a `None` carried to the page. No `None if x is None else X(...)` in a subject.
- **One `Values` per block a module reads**, each over its own View; `Values` takes the key it publishes under, so a data page stays byte-identical. No single row of unrelated values.
- **Joins, filters, invented rows and fallback values belong to the View; numbers to the writer.** No `round()`, `or ""`, prepended placeholder rows or lookups by index in a row model.
- **A curve is typed**: one published curve model (by kind) that `curve()` and `fitted_curve` return and row fields carry; `LevelCurve.of` typed on its input. No curve as `dict[str, Any]`.
- **Files:** one file per subject with its rows at the top; its Views one per file in `views/`. `<what>_rows.py` only past 400 lines. The game is explained once, on the repository or View; a row class whose fields name themselves takes one line.
