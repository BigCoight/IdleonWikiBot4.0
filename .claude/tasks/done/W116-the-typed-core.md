# Task W116 — The typed core

**Model:** Opus · **Effort:** high · **Size:** L

GOAL: the core hubs every repository, model and subject inherits carry real types, so `Any` stops flowing out of them and no worker needs `getattr`, `isinstance` or a dict read to reach a field. W115 waits for this, then continues on it.

RULES: [`standards/merge_review.md`](../standards/merge_review.md) (every list per file and per kind; the hook on every commit; never `--no-verify`; "How a worker tests": never wait on tests); `.claude/rules/` for each area touched.

**Branch from `main`.** W115 (`task-W115`, paused) has unmerged pilot work; do not touch its files beyond what the hubs force, and say which at READY.

## Measured at filing (mypy with Any refused, `core/tools/checks/any_types.py`; importers counted by name)

| Hub | The `Any` | What flows from it |
| --- | --- | --- |
| `Version.section(name) -> Any` (`repos/_core/version.py`) | every raw game section | 326 calls in repositories and subjects |
| `Repository.load(...) -> Any`; `Repository[Any]` as "any repository" (`repos/_core/base.py`, `places.py`) | loading and dependencies | ~480 and ~900 importers |
| `Model.from_row(row: list[Any])`, `from_entry(dict[str, Any])`, `meta(name) -> Any` (`models/_core/base.py`) | rows in, options out | ~610 importers; `meta` is a string lookup (why `said_of` reads `getattr(model, "meta")`) |
| `Combined` (`repos/_core/combined.py`, 208 errors) | `primary`/joins `Repository[Any]`, `Read = Callable[[Any, str], Any]`, the row model built at runtime (`combined_model`, `typing.cast(Any, …)`) | joined fields invisible to the type checker: the cause of `getattr(one, "made")` and `one.model_dump().get("formula")` in W115's Shown rows |
| `Subject.read(row: Any, name) -> Any`, `rows_of -> list[Any]`, `payload -> dict[str, Any]`, `built_by` (`core/wiki/subject.py`, 85) | every table's rows and the data page | |
| the rule evaluator (`core/logic/run_rule.py`, 148) | every evaluated value | a rule's result enters a repository untyped |
| `core/extract/facts.py` (`as_record -> Any`, `Fact[Any]`, the memory keys), `core/wiki/part.py` (124), `core/diff/data.py` (142), `core/store/archived_version.py` | fact records, page parts, the changelog's data | |

`Json` already exists (`core/extract/game_values.py`, from W111): a number, text, a flag, nothing, or a list or map of them.

## The work, each piece proven and merged when green

1. **`Json` only at the edge; repositories get game models** (the maintainer, 2026-10-29). `Version.section` and `manifest` return `Json`, and only the model layer (`Model.from_row`/`from_entry`) and the extractor touch it. A repository declares the section it reads with the model its rows become (`upgrades: Section[FountainUpgrade] = Section("HoleFountUPG")`); the base class validates the rows into models before `build`, refusing a changed shape loudly, so a repository works only on typed game models. The 326 `version.section(...)` calls become declared `Section[Model]` fields. A guard: indexing or digging into a `Json` value outside `models/_core/` and the extractor is a shortcut, per file and per kind. `Repository.load` is typed; dependencies are `Repository[Model]` (a bound type variable keeps "any repository").
   - **Which declaration fits a section is documented, never guessed** (the maintainer, 2026-10-29). Each section kind (`Section`, and any others: keyed maps, lists of rows, a named list of lists, split strings, a single value) states the raw shapes it accepts, with a real example from the newest build, in its docstring and in a test. A generated page, `docs/sections.md` (written by `library`, so it cannot drift), lists every section of the newest build with its raw shape, the kind that fits it, and the repositories that already read it. `new-repo --section <Name>` reads the section, names the fitting kind, and writes the declaration and a model skeleton; a section no kind fits is refused with its shape shown.
2. **Models.** `Model.meta` becomes typed options (a declared class, not a string lookup); `from_row`/`from_entry` take `Json`; the pydantic validators in `models/_core/types.py` take `object` and return their real type.
3. **`Combined` typed.** Each Combined declares its row model as a real class in `models/<area>/<system>/` (the primary's fields inherited, the joined fields written out); `Combined[Row]` checks at class creation that every joined field exists on the row with a compatible type, refusing with the field named; `Join[S: Model]` generic over its source; the runtime model building goes. All 29 Combined repositories get their declared row models.
4. **Rules.** The evaluator's values are a `GameValue` union; a rule's result is typed (`GameRule.at` returns it).
5. **Subjects.** `Subject`, `Table`, `Keyed`, `Values` and `Shown` are generic over their row (`Shown[CosmoUpgrade]`: the row arrives typed); the data page payload is `Json`.
6. **Facts and the rest of the list above:** `as_record`, `Fact[...]`, the memory keys, `part.py`, `diff/data.py`, `archived_version.py`.

7. **Typed override loading** (the maintainer, 2026-10-30). `repos/_core/overrides/loader.load(name) -> dict[str, Any]` is read by 107 raw `load("…")` calls; only 4 use `override_rows` (itself `Any`). Each of the 76 override files declares its row model once beside the loader's registry (an `OverrideRow` subclass, one row shape per file); `override_rows(name, Model) -> tuple[Model, ...]` generic, with a keyed form; the raw `load` returns `Json` and is private to the loader; a guard counts a raw override `load(` outside the loader per file (today's listed, only falling). Call sites in the hubs are converted here; the rest as subjects are rebuilt.

## Proof

- `output-compare --facts`: every data page and export byte-identical, and facts-only identical on 1.24.
- Each hub file above holds no `Any` (it leaves `tests/any_type_cases.toml` and the banned-pattern `Any` list); report the package's total from `any_types` before and after: the importers' errors fall with the hubs.
- No list rises anywhere, per file and per kind.

READ: the hubs above; `core/extract/game_values.py`; `tests/any_type_cases.toml`; `docs/library.md`.

TOUCH: `repos/_core/`, `models/_core/`, `core/wiki/`, `core/logic/`, `core/extract/facts.py`, `core/store/`, `core/diff/data.py`, the 29 Combined repositories and their new row models, the importers a hub's new type forces to change (typing only, no behaviour), their tests, `docs/`.

NOT: rebuilding subjects (W115); new behaviour of any kind; wiki writes.

OPEN QUESTIONS: none expected; a hub whose real type is unclear is asked on its real values.

DONE WHEN: every hub above holds no `Any`; all 29 Combined repositories declare their rows; output identical; `.claude/logs/W116.md` written; the ready message sent in the form `standards/merge_review.md` gives, with the `any_types` totals before and after.
