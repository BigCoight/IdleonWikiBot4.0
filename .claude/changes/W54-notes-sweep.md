---
task: W54
bump: minor
format: true
renderer: false
---
- **Talents carry what the game's code does with their bonuses.** New code facts: `talent_bonus_rules`
  (every `Math.min`/`Math.max` a bonus is read inside, kept where every read carries it; every
  `AddBuffType` time; the attacks a cast picks and their chances), `talent_total_bonus` (how the talent
  screen totals bonus 1: log10, steps of N, linear per N, power; 54 talents), `talent_picks` (the skills
  Crystal Countdown picks from, the modulo Polytheism's god is picked by) and `talent_cap_bubble`
  (Toilet Paper Postage's highest level: the Stamp Tramp bubble's level plus the Buncha Banana meal,
  at least 1). Talent rows publish `bounds`, `buff`, `casts`, `screenTotal`, `skills`,
  `godByLevelModulo`, `capFrom` and `capBase` (the level boosters raise a cap from). Chaotic Force
  casts Mini Fireball 45%, Floor Is Lava 33% and Tornado 22%.
- **The Liquid Shop's talent book draws 4 to 104**, and from Dream Cloud #9 climbs to 101-150 (18.75% a
  purchase) or 151-204 (6.25%): `liquid_shop_book_levels`. Its book was 4-204 unconditionally. A book
  publishes `dream`, the cloud it needs.
- **Names from the game where a table's list had none**: Worship totems 1-5 from `RANDOlist` td_areas and
  6-7 from the achievement naming each (`overrides/names/worship_totem_names.toml`), each catching node's
  nest (`BugNest<n>`, checked against `BugNestCurrentMap`), the Dungeon enhancer tiers by their items.
  A skilling node's maps include those whose own code places it (Equinox Valley's dream nodes).
- **When an NPC is shown**: `npc_appearance` reads the checks a town runs as its actors load (Woodsman
  from the first character's class level 11, Nebulyte to Maestro, Voidwalker and Infinilyte and talking
  from class level 150, Obol Altar and Postboy Pablob from the highest character level 30 and 50);
  NPC rows publish `appears`.
- **Other rules from the code**: Killroy's ten-ball offer sells 50 times a week (`killroy_shop_limits`,
  `weeklyLimit`); No Bubble Left Behind levels 3 to 10 bubbles a day from level 2, below 10,000,
  among the first 15 of each cauldron (`lab_bubble_levels`); the Bell's clean odds
  (`bell_method_odds`) and ring bonuses (`bellBonuses`); the Harp's note shares and opal odds
  (`harp_rules`). Account slot 71 is confirmed as Dungeon XP.
- **A row's wiki picture comes from the bot's wiki layer, not a notes page**:
  `overrides/wiki/table_pictures.toml`, applied by `Subject.declare` to any data table (Post Office's
  shipments, Worship totems, single rows), and `overrides/wiki/world_feature_pictures.toml` for the
  Worlds features (file, link, or none yet).
- **The notes check reads Cargo note templates** (`notes_cargo.py`): TalentNote against the talent data,
  TomeNote against the Tome lines; `--data` checks a branch's data before it publishes.
- Suite: the 62 test files the change touches or that import a changed module, in a worktree on 1.22: 1,231 passed,
  69 skipped, 1 failed (`test_cli.py::test_the_stated_commands_are_all_of_them`, failing on `main` as well). The
  whole suite was not run.
