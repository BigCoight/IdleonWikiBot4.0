# Names and documentation -- measurements

Task 8. Build 1.22 (bundle `49a106e5ea60`), `main` at `0f01fb2` and, after the
merge, `6866a48`. 2026-09-29.

## Repositories and models

| | Count |
| --- | ---: |
| Repository classes | 253 concrete: 250 registered and exported, 3 abstract bases (`NamedListRepo`, `TieredUpgradeRepo`, `BonusMapRepo`) |
| After Task 7's merge | 253 registered (`ServerVarRepo`, `TournamentLevelUpRepo`, `TournamentShopItemRepo` added; not on the approved list, not renamed) |
| Repositories renamed | 94 |
| Model classes reachable from a repository | 320 |
| Models renamed | 90 |
| Module files moved with their class | 161 (tests included) |
| Files naming a repository before the rename | 374 package `.py`, 165 test files, 24 overrides, 64 `core/wiki/`, 3 docs |
| Changelog page titles on the wiki that follow the new names | 87 |

A model shared by more than one system keeps its name (`Scaling`, `Component`,
`BaseItem`, `Recipe`, `SushiStationUpgrade`, `OwlUpgrade`, and others).

## The export, old code against new (1.22)

- 1,088 files either side. With names mapped: 1,045 identical, 41 differing only
  in order that follows the names, 2 differing only in a union type's name.
- Through `renamed.toml`: the JSON differs only in `GameClassRepo` (curve
  restructure, 28 rows) and `StatBonusRepo` (30 rows; grants are ordered by
  repository name).
- Repository names as values: 6,097, all exact, all in `origin` or
  `repository` fields of `ItemRepo`, `ItemSourceRepo`, `ItemUsageRepo`,
  `StatBonusRepo`. The record maps them.
- Rendered logic: byte-identical, `_rules.json` included.

## Changelog continuity

Archived 1.21 (old names) against the new-code 1.22 export: 0 only in 1.21, 73
only in 1.22, 134 touched. The old code against the old export: the same three
numbers.

## Placeholder fields

| | Fields |
| --- | ---: |
| In the TypeScript before, `x<n>` | 123 in 45 models |
| Named from the game's code | 89 |
| of which proven only by code outside the logic export | at least 56 |
| Proposed names, `asked=True` | 28 |
| Curve arguments kept as `x1`/`x2` in `Scaling` | 6 (4 became two `Scaling` fields on `GameClass`) |
| In the TypeScript after, `x<n>` outside `Scaling` | 0 |
| Developer list, unnamed columns | 109 in 36 sections -> 27 in 16 |

## The logic export against the bundle

Every `CustomLists.<section>[row][<literal column>]` read in the 1.22 bundle:

| | Bundle | Logic export |
| --- | ---: | ---: |
| Distinct (section, column) pairs | 650 | 219 |
| Read sites | 2,138 | 406 |

| Enclosing function | Read sites | Of them, reading a pair the export lacks |
| --- | ---: | ---: |
| `_customBlock_*` (rule functions) | 553 | 31 |
| `_event_*` | 1,069 | 882 |
| `_customEvent_*` | 260 | 217 |
| `init` / `update` / `draw` | 256 | 232 |

## Our TypeScript against the 3.0 fork's

`test_our_export_differs_from_the_fork_only_where_it_is_declared` passes on
`main` only against the recorded 1.20d export on disk. A fresh 1.20d export from
`main`'s own code raises 31 complaints; from this branch's code, the same 31
once names are mapped. None is caused by the rename.

## Reports

Regenerated from this branch's code against `main`'s sections and archive:
`questions-for-the-developer.md`, `questions-internal.md`, `named-columns.md`,
`bonuses.md`, `repo-overlap.md`, `shipped-names.md`, `still-to-port.md`,
`typescript-against-3.0.md`, `item-routes.md`. Several were stale on `main`
beyond the names (`repo-overlap.md` compared 170 repositories, not 250).
`asset-families.md` is not regenerated: its tool needs 1.19's `_resources`
section re-extracted.
