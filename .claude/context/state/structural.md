# Structural debt

**Measured, not estimated. Re-measure before trusting it.**

## The layout, since decisions 102 and 169

All the code is under `idleonwikibot/`; **the machinery is one level further
down, in `core/`** (decision 169). This file names packages without either
prefix, because the stage is what matters and the prefix is on all of them
equally -- `extract/` means `idleonwikibot/core/extract/`.

```
idleonwikibot/  models/ repos/ overrides/   <- the three a person adds to
                reports/                    <- what the tools write, for reading
                core/                       <- the machinery
                paths.py __init__.py __main__.py
   core/        app cli diff export extract harness logic save sprites
                store tools
generated/      sections/ exported/ cache/   -- deletable, two commands rebuild it
archive/        NOT regenerable, the only copy there will ever be
outside_data/   saves and recorded answers -- evidence we cannot produce again
tests/ docs/
```

**Measured 2026-08-29, after Task 40:**

| | Files | Lines | |
| --- | ---: | ---: | --- |
| `models/` | 206 | 7,818 | ← a person adds here |
| `repos/` | 179 | 9,205 | ← a person adds here |
| `overrides/` | — | TOML | ← a person adds here |
| `reports/` | — | markdown | generated, never hand-edited |
| **`core/`** | **157** | **38,066** | the machinery, in eleven packages |

Inside `core/`: `tools` 35/9,768, `logic` 21/6,011, `store` 19/5,440, `diff`
11/4,033, `extract` 21/3,732, `cli` 21/3,552, `app` 7/1,743, `export` 7/1,486,
`sprites` 6/853, `save` 4/836, `harness` 4/590.

**`tools/` is five subpackages** (decision 170), grouped by what each module
imports rather than by filename: `checks/` (15 modules -- the four
`against_bare*`, the `value_*` and `statement*` families, `oracle`,
`harness_oracle`, `absurdity`, `rules_against_the_game`), `assets/` (4),
`saves/` (2), `port/` (3), `reports/` (6).

**The four `against_bare*` modules are four different checks, not four
generations of one tool**, and must not be consolidated: names, then constants,
then operators, then evaluated values, each docstring naming what the one before
it cannot see.

The root holds **12** entries. The command is `python -m idleonwikibot`, with
**no install step**: `-m` puts the working directory on `sys.path` by itself.

**The move cost 627 import references and nothing else.** A missed one is an
`ImportError`, caught by mypy and 2,148 tests. **The risk was the documents** --
57 lines across 11 live files, plus six generated reports that were regenerated
rather than hand-edited. The pattern, for the next mover:

```bash
grep -rn "idleonwikibot[./](app|cli|diff|export|extract|harness|logic|save|sprites|store|tools|templates)" docs/ .claude/context/ .claude/standards/ .claude/MASTER_STATE.md README.md idleonwikibot/reports/ | grep -v "idleonwikibot[./]core[./]"
```

**`.claude/tasks/done/` and `.claude/prompts/done/` are deliberately not
rewritten.** A finished task says what a worker was told at the time; editing it
to name paths that did not exist then makes the record lie about its own date.
So that grep needs its scope, and the scope is the argument.

**Two things nothing type-checks caught the move out**, and both are worth
remembering because neither would have failed a test:

- `harness/runner.js`, reached through `PACKAGE_ROOT / "harness"`. The old
  spelling still *resolved* -- to a path that no longer existed. Now anchored on
  `__file__`, so the file travels with the module that runs it.
- `docs/adding-a-data-type.md`'s import examples had said
  `from models.base import Model` since decision 102 invalidated it. **Nothing
  runs a document.**

## The trend, not the series

| | 2026-08-23 | 2026-08-26 | 2026-08-29 (Task 40) |
| --- | ---: | ---: | ---: |
| Python files | 225 | 359 | **623 checked** |
| Functions over 40 lines | 20 of 530 (3.8%) | 43 of 1,661 (2.6%) | re-measure |
| Root entries | — | 13 | **12** |
| Tests | — | 928 | **2,148** |

**The share of long functions went 3.8% → 2.6% while the codebase grew by half
again.** Nothing here needs tearing up. The pre-Task-01 debt table was deleted
rather than annotated: three of its seven rows named modules that no longer
exist, and **a table of solved problems reads as a list of open ones.**

**Standing exclusions**, both long because the grammar is: `logic/rewrite.py` and
`extract/evaluate.py` — one method per syntax node.

**`run_update` stays at 69 lines** (decision 106) and is the only survivor over
60. Thirty of those lines are eleven parameters and a documented `Args`/`Raises`
block.

**`tests/test_imports.py` is one parametrised case per module**, and exists
because **`mypy --strict` does not execute anything and therefore cannot see a
circular import** — Task 08 wrote one and only found it by running the tool.

## Conventions that are enforced, not just stated

**One model per file, one repository per file.** Restored 2026-08-26; five files
held two things each. A shared row reader moves to the model whose row it reads,
never into a third module, and a shared boundary constant is stated once so two
repositories cannot disagree about it.

**A module named `base.py` is skipped by the registry**, which is how an abstract
repository stays out of discovery.

## Two bugs worth not repeating

**The asset-family report was not reproducible.** `_tables_near` returned a `set`
feeding a `Counter`, and `most_common` breaks ties on insertion order — so
**string hash randomisation reordered the report between runs of identical code
over the same bundle.** Two runs produced different documents, which is
indistinguishable from the game having changed. Now sorted and verified stable.

**A narrowed `except` is the point of an `except`.** `Annotate._section` caught
`Exception`: a resolver naming a section this build does not ship is not fatal
and should be swallowed, but **a section that exists and will not parse is a
different thing and was being swallowed too.** Narrowed to `SectionNotFound`;
`_steam_roots` narrowed to `(ImportError, OSError)`.

## Dead code, and why each went

Eight module-level names nothing referenced anywhere. Two are worth keeping the
reason for:

- **`models/item/item_detail.py:CRAFT_CATEGORIES`** — a frozenset nothing
  validated against, **which read as though the parser did.** The ten labels are
  now in the field's own `#:` doc, with a note that they are deliberately not a
  whitelist.
- **`extract/resources.py:names_by_asset`** — superseded by
  `AssetRepo._resource_names`, which reads the same table **and additionally
  explains the actor/sprite distinction.**
