---
task: 21
bump: minor
format: true
renderer: false
---
- A fact the game keeps in its code is one declaration in `facts/<system>/`: where
  it is read (`at=`), its reader, and the model its record validates against
  (`gives=`). Nothing lists it; the extract stage finds every declaration and
  refuses, by name, a record that does not fit its model.
- `extract --facts-only --only <fact>` rereads one fact and merges it into the
  build's `_customblocks.json`, in seconds; the file is written sorted by fact
  name.
- Repositories read facts typed, with `self.fact(DECLARATION)` and
  `self.rule(DECLARATION, key)`; mypy checks the fields read.
- A fact declared with `publish=OneRow(key, category=…)` is a repository of one
  row with no class written; 20 are.
- A repository whose rows come from code facts and rules only is named `…Facts`:
  89 repositories are renamed, each recorded in `overrides/names/renamed.toml`.
  The `origin` and `repository` values naming one follow it.
- The export writes `sources.json`: each repository's source (`table`, `code`,
  `server`, `derived`, `hand`) and category.
- `tiny_cog_roll` is recorded flat, as its row: `gridBonus` and `jellyBonus`
  rather than `startBonuses.grid` and `.jelly`.
- The facts pass on 1.22 takes 262 s, from 527 s (1.00: 209 s, from 444 s): a
  query over the same node with the same pattern, and the scenes' behaviour
  bodies, are worked out once per pass.

`format: true`, measured: 1.22, 1.00 and 1.00a exported with main's code and
this branch's, from the same sections. Every row's keys and values are
identical; 89 repository files carry their new names, `sources.json` is new,
and `ItemUsageRepo` wraps three rows whose longer repository name passes the
inline width (equal as parsed). `renderer: false`: no logic rendering code
changed.
