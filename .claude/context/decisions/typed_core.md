# The typed core

Rulings for typing the hubs every repository, model and subject inherits (the maintainer, 2026-10-29).

## A repository of any model

`Repository[T]` is invariant in `T`: it takes rows in (`add`, `append`) as well as giving them out, so
`Repository[Sub]` is not a `Repository[Model]` and cannot stand for "any repository". The non-generic
base `AnyRepository` holds everything that does not depend on the row type and reads rows back as
`Model` (`ReadRows`: `Sequence`/`Mapping`, which are covariant). A mixed collection (dependencies, the
loader, the export) holds `AnyRepository`; a function over one repository takes
`[M: Model] type[Repository[M]]`. `Repository.load` returns `Self`; `Loader.get` returns the class it is
given.

## Json only at the edge

`Version.section` and `manifest` return `Json`; only the model layer and the extractor read it.
A repository declares each section it reads with the model its rows become
(`upgrades: Section[FountainUpgrade] = Section("HoleFountUPG")`); the base validates the rows before
`build` and a repository works only on typed models. Indexing into a `Json` value elsewhere is a
shortcut, held per file and per kind.

- **Plain-value entries** (`ClassNames`, a list of names; `HolesInfo[BUILDING_ORDER]`, a list of
  numbers) are read into two value models in `models/_core/`, `Texts` and `Numbers`, so every `Section`
  holds a model and the guard has no exception.
- **Sections a rule reads as `CustomLists.h`** are read through the rule environment's `Build.section`
  (`Version.section_read_by_rules`, the same object typed as a `GameValue`), not declared on the
  repository; the rule layer is exempt from the guard, as the extractor is.
- **A row that does not fit** is reported in one wording, `<Section> row <i>: <error>`, and skipped;
  data pages and exports are unchanged, only the wording of problem reports.
- **Order:** the `Section` base and the guard first, with today's cases listed; then one commit per
  world folder, the guard's count falling at each.

## Combined rows: hide and show

Each Combined repository's row is a declared model whose `Meta.hide`/`show` lists its joined fields as
any model does (`LaboratoryRulesRow.Meta.hide` names `slot_seeds` and `slot_step` with the primary's).
`Combined[Row]` refuses, at class creation, a row whose `hide`/`show` for a joined field differs from its
source's. Nothing is put together at runtime; the check catches drift. Six Combined repositories have
joined fields a source hides: LaboratoryRules, GamingPalette, GamingSuperbit, OrbletMarketUpgrade,
RoyalArmoryRules, JadeEmporiumUpgrade.

## Combined rows: declared beside the repository, built by pydantic

A model built at runtime (`create_model`) is invisible to the type checker, so each Combined
declares its row beside it: `class GuildBonusRow(GuildBonusModel)` with the joined fields written out,
`class GuildBonus(Combined[GuildBonusRow])`, the row named once, under the class name the export
already used. `Combined.row()` reads it from the base, checked when the class is made, through one
listed `cast`: the type checker cannot follow a class read from a base. Rejected: a second
`row = GuildBonusRow` (the name written twice) and a row nested in its Combined (named in quotes in
the base list). The row is built by
`row.model_validate(JoinedParts(...), from_attributes=True)`: pydantic reads the primary and joined
rows through the view and checks each value against the row's declared type. The one read of a field
by a name held in data, of a field's declared type and of a class's attributes (a model's `Meta`) is `models/_core/field_reads.py`, listed;
`combined.py` holds no `Any`. Rejected: a typed copy written per row (29 hand constructors, each field
written twice) and joins held whole (exported rows nest; output changes). `Join` stays non-generic:
`Repository` is invariant, so `Join[S]` could not be collected into one `joins` tuple. A mixed
collection of combined repositories holds `AnyCombined`.

The pydantic mypy plugin is on: a model class holds no `Any` and is built with its fields' types.

## Values, groups, helpers and columns (the maintainer, 2026-10-29)

- **Values not in the row** come in through the declaration: `Section(Model, "X", position="index")`
  (`start=1` for a count from 1) puts the row's position (its key, in a `KeyedSection`) into that field.
- **Grouped sections** are one type: `GroupedSection(Model, "X", group="tier", position=...)` reads row by
  row and gives `list[Group[Model]]` (`models/_core/group.py`: `position`, `rows`); a bad row is
  `<Section>[<g>] row <i>: <error>` and its group stays.
- **Repeated comprehensions are library helpers**: `values_of(rows)`, `values_by_position(rows)`.
- **Column mappings done properly**: a game row reaches its model through `from_row`/`from_entry` or a
  declared section, its positions declared on the model (`column`, `held`); a value for a typed field from a
  parallel list is converted by the model's own types (`number_of`, `whole_of`, `flag_of`, `numbers_of`,
  `wholes_of`). `model_validate` outside `models/`, `repos/_core/combined.py`,
  `repos/_core/repository_facts.py` and `core/extract/` is a banned pattern ("model built from a dict";
  today's 47 cases in 43 files listed in `tests/banned_pattern_cases.toml`, only falling).
- **Game text is spaced by the library**: a name read from a section is spaced by `despace` (the rule
  `GameText` applies) or read from the model's `DisplayText` field, never by a hand
  `.replace("_", " ").strip()`; text assembled in a repository whose pipes must stay uses `spaced`
  (the existing `"spaced"` banned pattern; its listed cases only fall).
- **The `model_validate` cases are this task's to clear** (the maintainer, 2026-10-29): every listed
  "model built from a dict" case goes before READY, not only the ones a piece touches.

## The homes of a model built by name (the maintainer, 2026-10-29)

- `core/wiki/curves.py`: `PerLevel.from_entry`, a published curve read back from a data page or an export,
  validates there; it is a wiki-side model, not a game model in `models/`.
- `core/wiki/row.py`: `Row.of` builds a published row from its source row's fields of the same names as
  `combined.py` builds a joined row: `model_validate(RowParts(...), from_attributes=True)`, `RowParts` in
  `models/_core/field_reads.py` beside `JoinedParts`, a nested row made by its own `of`.
- Both are allowed homes of the "model built from a dict" pattern; no other file is.

## Tables over a subject method's rows (the maintainer, 2026-10-29)

`Table[R]` infers `R` from the repository its rows come from (`rows: type[RowSource[R]]`, a covariant
protocol over `items()`), so a lambda over a repository's rows reads that model's fields. A table whose
rows a subject method makes (`rows="method"`; 316 tables in 144 subject files) holds `PageRow`
(`Model | Mapping[str, Json]`) for now; typing those methods' rows is filed as a task of its own.

## Archived artefacts (the maintainer, 2026-10-30)

`ArchivedVersion` reads each artefact as a typed model, not `Json` narrowed by its callers: the manifest's
sections as `ManifestSections` (a field optional where an old capture lacks it), the rules as rule
records, the assets manifest as asset records, the data export by repository name. `core/store/` is not a
home of raw JSON reads.

## Rows from game data and joined values (the maintainer, 2026-10-30)

- **`from_entry` takes game data in its JSON form only** (`entry: Mapping[str, JsonLike]`, no keyword
  extras). A model made from typed values is built by its constructor; a mismatch is converted by the
  field's type (`number_of`, `whole_of`, `flag_of`, `whole_or_none`, `server_value`) or typed at the fact
  record. `test_from_entry_is_given_game_data` holds it.
- **A value joined onto a row is a declared section's `joined=`**: `KeyedSection(Model, "X",
  joined={field: reader})`, the reader worked out once per read and answering per row key. A list's keys
  are a `Membership` (`repos/_core/membership.py`): yes, no, or unknown where the build lacks the list.
  "Membership by hand" and "model copied with an update" (`model_copy(update=)`) are banned patterns; their
  listed cases only fall.
- **A game model accepts the game's spellings** through `AliasChoices(game, camel, field)` (`Monster`).
- **The default build**: a repository that declares one row section and works nothing out writes no
  `build`; the base adds that section's rows, keyed by `row_key` (a field) or their position
  (`repos/_core/declared_rows.py`). The registry holds a repository that builds rows: its own build, or
  one declared row section.
- **A helper's name says where it reads**: `rando_list_names`, `rando_list_numbers`.

