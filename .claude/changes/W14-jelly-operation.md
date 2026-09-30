---
task: W14
bump: minor
format: true
renderer: false
---
- **Code facts `jelly_rules` and `jelly_screen`.** `jelly_rules`, from
  `_customBlock_JellyOperation`: the upgrade price (`UpgCost`) and Research
  level (`UpgLvREQ`) by place in the buying order; the obstruction's HP
  (`BossHP`), time limit (`BossTime`, seconds) and Critical Condition kill
  interval (`BossAtkCD`, frames); each cell's base damage and attack interval
  (`MainAtkDMG`, `MainAtkCD`, frames); cell EXP (`CellExpREQ`) and the Cell
  Mutilation level term; the cell cap and the Cultivation rows (`UnitsOwned`),
  the Feverizer's row (`FEVERunlocked`), Viral Injection (`VirusesAllowed`),
  Stronkroid (`RoidMulti`) and the Organelle's neighbour speed
  (`OrganelleSPD`). `jelly_screen`, from the minigame screen: the 9 cell
  names, 8 passives and 9 specials, the 6 fever names and their effect lines.
  Both refuse a rule of another shape and lists out of step.
- **Repositories** (`Worlds/7`): `JellyRulesRepo` (one row, `jelly`),
  `JellyCellRepo` (9 cells; `obtainable` false past the cap of 8, so
  Bruhollio), `JellyFeverRepo` (6), `JellyObstructionRepo` (72, from
  `Research[45..47]`). Each model's docstring says what its values are and
  what the game does with them.
- **`Module:JellyOperator/data.json`** (`core/wiki/subjects/jelly_operator.py`):
  40 upgrades in the buying order with Research level, per-level bonus, first
  cost, growth and cost to max, exact through `Fraction`; a table of each level
  for the 9 upgrades with 2 to 25 levels, the Feverizer's naming its fevers;
  72 obstructions with HP, time limit, kill interval and bonus text filled as
  the bonus page fills it; 8 cells with base stats; cell levels 0-10 and every
  5 to 50. 50,701 bytes on 1.22.
- `shared.multiplier`: the game's `NotateNumber(..., "MultiplierInfo")`, rounding
  half up as `Math.round` does.
- `Research[45]` `JellyObstructionNames`, `[46]` `JellyObstructionBonuses`,
  `[48]` `JellyCellGlyphs`, `[49]` `JellyCellShapes`, `[51]`
  `JellyCellBulletOffsets`, evidence `content`, each with the screen code that
  reads it. The written question about them is withdrawn; one is added, on
  Cell Metabolism's text (every 10 Cell LVs) against `CellDMG` (every 100).
- `bonus_fields.toml` classifies `JellyCellRepo.special`,
  `JellyFeverRepo.effect[]` and `JellyObstructionRepo.bonus` as `Effect`; the
  stat bonus index gains the obstructions' bonuses (Gold Bangle, drop rate;
  Surrage and Tribunal Helmet, class EXP).
- **On the wiki**, each with the maintainer's go: 120 pictures (`JellyUpg0-39`,
  `JellyUnit0-7`, `JellyOp0-71`, SHA-1 checked after upload),
  `Module:JellyOperator/data.json`, `Module:JellyOperator`,
  `Data:Jelly Operator Notes`, the sandbox page, the Jelly Operator section on
  `Jelly` (revid 98775), redirects `Jelly Operator` and `Jelly Operation` to
  `Jelly#Jelly Operator`, and a section on `Shimmerfin Deep` (98778). `Jelly`
  renders 14 tables and 273 rows: 0 errors, 0 BAD NUMBER, 0 `1 in INF`, 0
  leaked template markup, 120 pictures resolved.

**After merging, re-read 1.22's code facts on `main` before any `wiki-data`
run**: `python -m idleonwikibot extract --version 1.22 --facts-only` (about
three minutes). Until then `main`'s `_customblocks` lacks both facts, and the
Jelly data page builds with nothing but its header.

`format` measured by exporting 1.22 with `main`'s code and this branch's, into
the scratchpad: 8 files new (`list/` and `repo/` for the four repositories),
none gone; `StatBonusRepo` changes in 5 entries (`artifact-chance`,
`class-exp`, `drop-rate`, `talent-points`, `total-damage`), keys unchanged;
57 problems both ways; 21 unclassified text fields both ways. `renderer`: no
rendered rule reads Research 45, 46, 48, 49 or 51, and no rule text moved.

Suite, in the worktree with 1.22's sections copied from `main` and its facts
re-read: `4189 passed, 121 skipped, 2 failed`. Skipped: 1.04c, 1.20a, 1.20d
(101, THE REAL CORPUS WAS NOT CHECKED) and 1.21 are not in the worktree. Both
failures fail on `main` too: `test_docs` (`docs/commands.md` carries
`wt-08`'s path) and `test_wiki_titles` (`Template:CompanionTable/price` in
`wiki/_pages.json`). `ruff` clean. `mypy`: 80 errors in 7 files, none in a
file this branch touches.
