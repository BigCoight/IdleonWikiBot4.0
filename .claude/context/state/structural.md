# Structural debt

**Measured, not estimated. Re-measure before trusting it.**

## The layout, since decision 102

All the code is under `idleonwikibot/`; this file names packages without the
prefix, because the stage is what matters and the prefix is on all of them
equally.

```
idleonwikibot/  app cli diff export extract harness logic models repos save
                store tools  paths.py templates/ __main__.py
generated/      sections/ exported/ cache/   -- deletable, two commands rebuild it
archive/        NOT regenerable, the only copy there will ever be
outside_data/   saves and recorded answers -- evidence we cannot produce again
tests/ docs/
```

The root holds **13** entries, from 26. Decision 102 predicted 12; it counted
`requirements.txt` and `requirements-dev.txt` as one line of a table.

The command is `python -m idleonwikibot`, with **no install step**: `-m` puts the
working directory on `sys.path` by itself.

## The trend, not the series

| | 2026-08-23 | 2026-08-26 | 2026-08-29 |
| --- | ---: | ---: | ---: |
| Python files | 225 | 359 | **611 tracked** |
| Functions over 40 lines | 20 of 530 (3.8%) | 43 of 1,661 (2.6%) | re-measure |
| Root entries | — | 13 | 13 |
| Tests | — | 928 | **2,092** |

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
