---
task: 29
bump: minor
format: false
renderer: false
---
- `/capture`: a `Function.Function` rule opens as the function's body (100 of
  100 such rules on 1.22; all 100 answered "no branch" before). A fact captured
  from a rule is declared on the rule, `at=Branch(F, K)` or `at=Block(F)`, with
  no anchor: `tower_base_costs`-style pieces read 1.22 in 3.5 s, anchored across
  the bundle 67.4 s.
- `/capture?find=` names each function (handler name, `_customBlock_`/event
  name, or the variable holding it) and lists 200, saying how many there are
  (319 for `_NumberOfEnemiesTEMP`, 731 for `CurrentMap`; 40 listed before).
- New offers: **equality chain, read by key** (`facts/shapes/keyed.py`; records
  `{reads, keys, otherwise}`, two-term keys `"0:8"`), and **screen fills**
  (`Fills`, the start taken from the statement that draws the text). On 1.22
  the Sushi Station click offers the declared `sushi_upgrade_fills` record
  (22 keys, equal) and the saved test holds every arm.
- `update-report --version V` writes `update_report.json` for a captured build
  (1.22: 24 repositories with new problems, 1.21 holds no `problems.json`, and
  `/report` says so).
- `overrides/names/not_data.toml` sets aside sections and code entries that
  are not data; the lists leave them out and count them (1.22: 19 of 114
  sections, 6 of 179 code entries).
- `export --latest` mirrors the build onto `exported/latest/`.
- `/label` reads the repository list again after a save.
- `weekly_shop_picks` reads `picks` in code order: `FoodG, EquipmentStatues`
  under four hash seeds (set order gave both orders before). The next
  `latest/` refresh reorders `WeeklyShopPickFacts` rows' picks once.

`format` measured on the exported repositories: `weekly_shop_picks` keeps the
same keys and values, ordered; no repository file gains or loses a key. The two
build-side files gain one key each (`not_yet_read.json` `not_data`,
`update_report.json` `failed_unknown`), read with a default by older files.
`renderer`: `canonical_render` writes a hole for a whole term only when a hole
is given for its span, which no rule rendering does.

Verified in a worktree against the main checkout's archive (a pytest plugin
pointing `Archive()` at it): see the report.
