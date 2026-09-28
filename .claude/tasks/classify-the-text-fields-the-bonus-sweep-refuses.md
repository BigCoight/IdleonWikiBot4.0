# Classify the text fields the bonus sweep refuses

**Nineteen text fields have no entry in `overrides/names/bonus_fields.toml`**, so
the bonus sweep (`core/bonuses/statements.py`, `gather`) reports them
unclassified and reads none of them; the bonus report exits non-zero on a
non-empty list. Measured 2026-09-28 on 1.22, the same nineteen on `main` and on
`task-06-code-literals`:

| Repository | Field |
| --- | --- |
| `ElixirRepo` | `description` |
| `FeatherRepo` | `featherRequirement` |
| `ItemRepo` | `itemSet.effect`, `sources[].page`, `specific.bonus`, `specific.cardData.effect`, `specific.description`, `specific.goldenFoodData.effect`, `specific.misc1`, `specific.misc2`, `specific.stampData.effect`, `specific.stampData.upgradeText`, `specific.statueData.effect` |
| `ItemSetRepo` | `effect` |
| `PetGeneRepo` | `lowerLetter` |
| `ReadoutRepo` | `at`, `readings[].value` |
| `SourceRepo` | `item`, `sources[].page` |

## What each needs

An entry per field, as the file's header specifies: `verdict`, `shape`, `rows`
and `marked` measured on the build, and a `reason` about the field. Several are
not bonus text at all and are only caught because their name contains an
effect word or a value carries a marker: `sources[].page` is a wiki page title,
`ReadoutRepo.at` a save address, `PetGeneRepo.lowerLetter` a letter. Some of
`ItemRepo`'s may be the same text already classified on the repository that
owns it (`ItemSetRepo.effect` and `ItemRepo.itemSet.effect`), which the reason
should say.

## Acceptance

- `gather(Version("1.22")).unclassified` is empty.
- `tests/test_bonus_fields.py` passes.
