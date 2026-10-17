# Build 1.23 on the wiki: what is done and what is open

Written when the work stopped for lack of usage (2026-10-17). Branch `task-W64-build-1-23`, committed, not pushed, not merged. Causes of the fact breaks: `fact-breaks-build-1-23.md`.

## Done and live

- Every data page on 1.23 except `Module:Menagerie/data.json` (the Menagerie session's page; a dry run from this branch shows it differs from the live page, so it was not sent). A final dry run: 100 pages built, the rest match the wiki.
- Item, ItemSource, ItemUses, ItemExtras, Enemy; 41 subject pages; then Cooking, LegendTalents, SailingShips, Talent, TalentBookLibrary, Bonuses, FriendBonuses.
- Item pages moved: Commemorative Coin to Medallion, Chapter Seven 'FILLER' to Chapter Seven 'Burning Crusade' (redirects left).
- Item stubs created: Celebration Gown, Tome Immortal Nametag, Burned Tunnel Card.
- `Module:LegendTalents` gained one line (the unlock under a talent that a Menagerie unlock adds).
- Code: six code facts read the 1.23 code; three silent readers (statue flairs, meal level costs, ship frames); artifact tier 7; Legend Talents (the two White talents, the +3 Max LV rule); friend bonuses from every server reading; Captain EXP stat; the pre-send check made faster and limited to the readers a change reaches.

## Open (not started unless stated)

1. **Issue #6**
   - Arcade values by rotation: `Module:Arcade/data.json` keeps each upgrade's older values with the rotations that held them; `{{ArcadeShop|ids=#|rotation=73}}` draws them. Not started.
   - `Luminous Menagerie` unlocks, "The Mobs Drop Omega Arcade Balls": a calculator from the balls found to the chance (the unlock repository already computes the chance at none owned: `OMEGA_COUNT = OptionsListAccount[626]`). Not started.
   - `Breeding#Arena_Bonuses`: the Crucible bonuses as a table of their own. The arena data (`BreedingArenaBonusRepo`, 32 rows) and the Crucible health rule (`hp_hard_by_cycle`) are in the data; no table is drawn. Not started.
   - `Coral Reef`: the Molten Edge fish's animated sprite (needs the game's frames as a GIF, an upload with the maintainer's go) and the table sorted by POW Required. Not started.
2. **Item 3 code lookups.** Royal Armory cost types (Wool Ball id not checked); the captains' LOOT bonus as its own multiplier (1.23 has `Sailing("LootMulti")` and `CaptainEXPmulti`, so the split is in the code: the stat now follows `CaptainEXPmulti`; `LootMulti` has no stat name); No Meal Left Behind's Lv.150 cap and the free What's Under The Log 75% cap were not found in the changed logic and not looked for in the bundle.
3. **Brief extras not done:** a Talent Max Level notes page of its own (the `feeds` lines of the talents now carry the stat); the stacking chips for Broken Time (Anvil Production Speed, Bubble Cauldron Speed) and the other `bonuses=` names without a chip; issue #5 item 7 (Gaming's Mutation card chip) and the `Notes` capitalisation sweep (item 6).
4. **Held:** "(White 1)" and "(White 2)" on the two new Legend Talents: not in the game's data or the code strings searched; belongs on the developer question list or the notes page. Pictures: `File:Legend Talent 41.png`, `42.png` and the new items' pictures are not uploaded (no go given).
5. **Item pages for Singularity Spiral and Omega Arcade Ball** were skipped on purpose: items of their kinds have no pages.
6. **The Menagerie data page** (`Module:Menagerie/data.json`): compare the build from `main` with the live page before any send.
7. **Not mine, failing the same on `main`:** `test_every_registered_repository_builds` on 1.22 (`MenagerieMissionRepo` builds empty with no problem recorded) and on 1.20b (`CardPackCardRepo`).
8. **Local state:** `generated/sections` in `wt-W64` holds copies of 1.22 and 1.23 (gitignored). The shared `generated/sections/1.23` in the main checkout was overwritten once by another worker's facts run: extract into a worktree's own sections root.

## Rules learned

- A fact whose code changes should also keep its record loadable for the older build: new fields are optional.
- The send check covers the readers a changed row reaches; `--scan-all` is the exception.
- Data pages built in a worktree need the facts extracted there (`extract --facts-only`) after every merge that adds a fact, or the build fails on a missing rule.
