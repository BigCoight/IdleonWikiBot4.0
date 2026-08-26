# Structural debt, and what the workers found

Measured, not estimated. Re-measure before trusting it.

## The layout, since decision 102

**All the code is under `idleonwikibot/`.** Everything in this file names
packages without that prefix -- `extract/`, `repos/`, `store/` -- because the
stage is what matters and the prefix is on all of them equally. The paths written
in full are `generated/` and `archive/`, which are siblings of the code.

```
idleonwikibot/  app cli diff export extract logic models repos store tools
                paths.py templates/ __main__.py
generated/      sections/ exported/ cache/   -- deletable, two commands rebuild it
archive/        NOT regenerable, the only copy there will ever be
tests/ docs/ overrides/ changes/
README.md RELEASES.md pyproject.toml pytest.ini requirements*.txt
```

The root holds **13** entries, from 26. Decision 102 predicted 12; it counted
`requirements.txt` and `requirements-dev.txt` as one line of a table.

The command is `python -m idleonwikibot`, with no install step: `-m` puts the
working directory on `sys.path` by itself.

## Structural debt, re-measured 2026-08-26 (after Task 08)

The pre-Task-01 table that used to sit here has been deleted rather than
annotated: three of its seven rows named modules that no longer exist, and a
table of solved problems reads as a list of open ones.

| | 2026-08-23 | 2026-08-25 | 2026-08-26 (Task 08) | 2026-08-26 (Task 09) |
| --- | ---: | ---: | ---: | ---: |
| Python files | 225 | 251 | 336 | **359** |
| Lines | 14,801 | 19,686 | 29,370 | **31,074** |
| Functions over 40 lines | 20 of 530 | 36 of 1,117 (3.2%) | 43 of 1,583 (2.7%) | **43 of 1,661** (2.6%) |
| Root directory entries | -- | 26 | 13 | 13 |
| Tests | -- | 553 | 872 | **928** |

The share over 40 lines has gone 3.8% -> 2.8% -> 3.2% -> 2.7% -> **2.6%**, the
lowest it has been, while the codebase grew by half again. Nothing here needs
tearing up. Task 09's enemy group added 23 files and not one function over 40
lines.

The file and line counts jump partly because they now include `cli/` as twelve
modules rather than one, and partly because Task 08 added prose: the sweep put
docstrings on the six top-level packages, `Raises:` sections on seven public
functions and `#:` docs on eight dataclasses.

**872 tests, from 553.** 298 of the new ones are one parametrised case per module
in `tests/test_imports.py`, which exists because `mypy --strict` does not execute
anything and therefore cannot see a circular import -- Task 08 wrote one and only
found it by running the tool.

Longest functions now:

```
 69    2 br  store/update.py:61            run_update       -> decision 106, deliberate
 59    9 br  store/release.py:260          release
 57    9 br  export/ts_export.py:239       data_source
 56   15 br  diff/assets.py:195            diff_assets
 56   13 br  tools/port_coverage.py:163    verify
 56    5 br  extract/sections.py:113       section_pass
 55   16 br  extract/manifest.py:236       read_manifest
 55    1 br  store/capture.py:154          capture
 54   15 br  export/validate.py:74         compare_repo
 54    9 br  extract/scenes.py:92          read_scenes
```

Everything over 60 lines is gone except `run_update`, and decision 106 is the
written reason it stays: thirty of its sixty-nine lines are eleven parameters and
a documented `Args`/`Raises` block, and the body is six named pipeline stages in
order.

Largest modules: `logic/rewrite.py` 729, `tools/port.py` 615,
`extract/evaluate.py` 518, `tools/port_coverage.py` 516, `store/archive.py` 491.
The first and third are the standing exclusions -- one method per syntax node,
long because the grammar is.

Resolved by Task 08, 2026-08-26:

- **`cli.py`, 995 lines** -- `build_parser` 241 and `_add_archive_commands` 180 --
  is gone. Twelve modules under `cli/`, the largest 191.
- **`tools/port.py:emit`, 81 lines and 19 branches**, the worst function in the
  tree, is four functions. It was also emitting `from models.base import Model`,
  which has not been importable since the collapse; a test now imports every
  module the generator names.
- **`tools/port_coverage.py:render` 76/15 and `classify` 60/17**, both split.
- **`tools/questions.py:render_public`, 73/11**, split into a preamble and one
  function per question.
- **`store/capture.py:capture` 67 and `tools/asset_families.py:write_report` 66**,
  both split; the report half of `asset_families` is now its own module.
- **`diff/assets.py:diff_assets` 64/20** -- the bucketing rules are their own
  function, with the reason for their order written down.
- **`repos/misc/asset_repo.py:build` 63/9** -- the four naming routes are a
  `_Naming` class whose docstring says why they are tried in that order.
- **`logic/rewrite.py:_collect_inlinable`, 45 lines and 17 branches** -- Task 04's
  deferred rider, unowned since 2026-08-25. The "is this written more than once?"
  walk is now `_uses`, and the three thresholds are named constants.

Resolved earlier:

- **`tools/port.py:survey`, 104 lines and 37 branches** -- the worst function in
  the tree at every measurement before Task 09 -- restructured to 52 and 7.
- **`extract/runner.py:extract_bundle`, 101 lines** -- Task 04 split the module
  403 -> 115 lines across five passes.
- **`logic/diff.py`, 374 lines doing three jobs** -- Task 03 moved it to
  `diff/logic.py` (242) with the tokeniser in `diff/tokens.py` (79) and the
  canonicaliser in `diff/canonical.py` (249).

## One model per file, one repository per file

Restored 2026-08-26. Five files held two things each:

| Was | Now |
| --- | --- |
| `models/world4/territory_fight.py` | `+ infinite_territory.py` |
| `models/dungeons/keychain_bonus.py` | `+ keychain_bonuses.py` |
| `models/world2/post_office_upgrade.py` | `+ post_office_box.py` |
| `repos/world4/territory_fight_repo.py` | `+ infinite_territory_repo.py` |
| `repos/world7/orion_upgrade_repo.py` | `+ poppy_upgrade_repo.py` |

`models/world7/orion_upgrade.py` was renamed `owl_upgrade.py` to match the
`OwlUpgrade` it holds. Both shared row readers moved to the model whose row they
read -- `enemies_from_row` and `upgrade_from_row` -- rather than into a third
module, and `POPPY_STARTS_AT` is stated once so the two repositories cannot
disagree about where the boundary is.

**The coverage number did not move**, and was not expected to: Task 09 had
already changed `tools/port.py:ported()` to match on class names rather than
model module stems, which is what the doubled-up files were breaking. Verified by
regenerating `docs/still-to-port.md` byte-identical either side of the split.
Coverage stands at 65 of 160, 41%.

## Dead code removed, 2026-08-26

Eight module-level names that nothing referenced anywhere in the package, the
tests or the docs:

| Removed | Because |
| --- | --- |
| `extract/evaluate.py:evaluate_all` | a convenience helper with no caller |
| `extract/resources.py:names_by_asset` | superseded by `AssetRepo._resource_names`, which reads the same table and additionally explains the actor/sprite distinction |
| `logic/markdown.py:_link_calls` | superseded by `_cross_links`, which lists reached rules as a "See also" rather than rewriting the formula |
| `store/rederive.py:can_rederive` | `why_not` answers this for a pair, the only form any caller wants |
| `store/rederive.py:missing_inputs` | its docstring said "for `archive list`", which reads the entry directly |
| `store/images.py:seed_cache` | no caller since Task 16 landed |
| `store/capture.py:UNCAPTURED` | a constant nothing read; the fact it carried is now a comment on `SOURCES` |
| `models/item/item_detail.py:CRAFT_CATEGORIES` | a frozenset nothing validated against, which read as though the parser did; the ten labels are now in the field's own `#:` doc, with a note that they are deliberately not a whitelist |

## Two bugs the sweep found

**The asset-family report was not reproducible.** `_tables_near` returned a
`set[str]` which fed a `Counter`, and `most_common` breaks ties on insertion
order -- so string hash randomisation reordered the Reads column between runs of
identical code over the same bundle. Two runs produced different documents, which
is indistinguishable from the game having changed. Now sorted; verified stable
across three runs. Six rows of `docs/asset-families.md` changed once, all
tie-order only, no count or proposal affected.

**`Annotate._section` caught `Exception`.** An annotation resolver naming a
section this build does not ship is not fatal and should be swallowed; a section
that exists and will not parse is a different thing and was being swallowed too.
Narrowed to `SectionNotFound`. `_steam_roots` was narrowed the same way, to
`(ImportError, OSError)`.
