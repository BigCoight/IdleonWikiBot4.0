# Jelly Operator

Read for task W14: the Jelly Operator minigame on the wiki, drawn from game data.
Numbers are global across this directory. Measured on build 1.22 (bundle
`49a106e5ea60`, build id 25394689).

---

**427. The system is called Jelly Operator; it lives on the Jelly NPC's page.**
- Every text a player sees says *Jelly Operator*: the changelog ("New research
  game - Jelly Operator!"), both `INSTA OPERATION` gem-shop rows, the grid
  square `Jelly_Operator_Linguistics`, the palette bonus. `JellyOperation` is
  the name of the code block only. The Tome metric "Successful Jelly
  Operations" counts operations, not the system.
- The maintainer's choice: the tables go on the article `Jelly`, the NPC the
  player talks to in Jellofish Fields (`uAquaB5`) to play. `Jelly Operator` and
  `Jelly Operation` are redirects to `Jelly#Jelly Operator`.
- Presentation pages carry the system's name: `Module:JellyOperator`,
  `Module:JellyOperator/data.json`, `Data:Jelly Operator Notes`.
- `Jelly` was a three-template NPC page with no bot marker; the sections are a
  one-off article edit and the page stays the editors'.

**428. The opponents are obstructions: 72 rows, all published.**
- `Research[45]` names, `[46]` bonus text, `[47]` bonus value, one per
  obstruction, fought in list order (`Research[7][9]` is the count beaten).
- HP is `BossHP`: a 12-value list, then `100000 × 1.65^(t−11) × (1 + 0.9 ×
  floor((t−11)/12))`. The time limit is `BossTime`, `30 + 5 × floor(t/12)`
  seconds (the timer falls by 1/60 a frame). In Critical Condition the
  obstruction kills a cell every `BossAtkCD` frames, `max(10, 120 − 20 ×
  floor(t/6))`.
- The bonus text is filled as the screen fills it: `{` is the rounded value,
  `}` is `1 + value/100` as a multiplier.
- Obstructions 65–72 carry the bonus text `Nothing_yet...`. They are fought and
  the Tome counts to 72, so the rows stay; the text is a sentinel and the bonus
  cell shows a dash.

**429. Upgrades: the buying order, per-level value, Research level and cost.**
- Rows in `Research[44]` order; each needs the previous one bought.
- Per level is column 3 (`UpgradeQTY = JellyUPG[t][3] × level`). In the text,
  `{` is that total and `}` is `1 + total/100`.
- Research level: `UpgLvREQ(t) = 15 + 2t + floor(t/15) − floor(t/11)`, drawn by
  the screen as `RESEARCH_LV_n`.
- Cost of level *L* of the upgrade at position *t*: `max(0.1, base or 1) ×
  (1 + t/7) × (6 + 5t + t²) × (1.4 + max(0,t−3)/30)^max(0,t−4) ×
  1.3^max(0,t−20) × growth^L`; position 0 is free. Shown before the Lower
  Cholesterol discount, through `{{Numdisplay}}`: the values are fractional and
  reach 5.5e20, and the game itself shows them in its notation.
- Columns: max level, per level, Research level, first cost, cost multiplier
  per level, cost to max (capped upgrades only).
- Rift Guy's Upgrade has a cap of 0; `CanWeBuyUpg` never allows it. Published
  as the game has it, with "cannot be bought" in the cost column.

**430. Tier sub-tables: every upgrade capped at 25 levels or fewer; the
Feverizer's names its fevers.**
- The maintainer's choice is the wider set, with the narrower one (Feverizer
  only) kept available: the module draws the sub-tables from a parameter, so
  one argument switches back.
- The Feverizer's level *L* lets the player pick the first *L* fevers (COLD,
  RASH, SEPSIS, NAUSEA, RABIES, PLAGUE), each with the screen's effect text.
- The eight Cultivation upgrades unlock one cell each and point at the cells
  table instead of carrying a sub-table.

**431. Cells: eight, with base stats and the level scaling.**
- Names, base damage (`5 × list`), base attack interval (`1.5 × list` frames),
  passive and special texts are lists in the screen code and
  `_customBlock_JellyOperation`. Base DPS is the screen's own `DMG × 60 / CD`.
- The ninth name, *Bruhollio*, has no Cultivation upgrade and `UnitsOwned` is
  capped at 8; it is not published.
- Size is the count of slot offsets in `Research[49]`.
- The Virus's special is published as the game writes it, picture glyph and
  all: "Each 狙 multiplies all DMG by +0.1x". No note replaces it for now.
- Levels: `CellExpREQ = 20 × 1.3^LV` to reach the next level; each level adds
  1% of the cell's damage, times `1 + Cell Mutilation level`. Drawn as the
  formula plus a table at LV 0–10, then every 5 to 50, with EXP to next level
  and cumulative EXP.

**432. Links: Shimmerfin Deep; the Main Page is left alone.**
- Shimmerfin Deep gets `=== Jelly Operator ===` with `{{MainArticle|...}}` after
  Sushi Station, as its other Research systems have.
- The Main Page is not edited, and no `Mainpage Jelly Operator.png` tile is
  made or uploaded. Its w7 feature box needs a 436x336 tile, which editors
  make by hand; the maintainer declined a tile composed from game sprites.
- The Research article's hand-made grid (H3 shown as "Filler") is the editors'
  and is not touched.

**433. Data: code facts and repositories, built by this task.**
- The maintainer's allowance: any data the page needs may be extracted, and it
  goes into a repository or a code fact, never read raw by the wiki code.
- The screen reads `Research[45]`, `[46]`, `[48]` (cell glyphs), `[49]` (cell
  shapes) and `[51]` (bullet spawn offsets); these indices are named.

**434. Pictures are uploaded, in this task.** The obstruction, cell and
upgrade pictures were not on the wiki under any name (checked by SHA-1). The
maintainer confirmed the uploads belong to this task. They go up as the raw
assets under the game's asset names, the wiki's convention for research
minigame pictures (`SushiUpg41.png`): `JellyUpg<row>.png` for the 40 upgrades,
`JellyUnit<cell>.png` for the 8 cells, `JellyOp<n>.png` for the 72
obstructions -- the names the screen itself draws them by.

---

**807. Slot purchases: one table of what lets the player buy a plot.** (Measured on build 1.26.)
- `SlotPurchasesLeft` adds six terms: Slot Unlocking and Another Unlock (Jelly
  upgrades, their level times their bonus), Loveloon (obstruction 45, its bonus
  once removed), the gem-shop bundle `ban_j` (1 once owned), Two Time Jelly
  Operation (legend talent, its level over 2 rounded up, at most 3) and Ivory
  Locket (Event Shop, 3).
- The names are joined in a View (`JellySlotSourceView`) over the upgrade,
  obstruction, legend talent and Event Shop repositories; the subject declares
  data-only tables and `Module:JellySlots` words each row from its `how`.
- The bundle has no name in the game: it is drawn as "Gem Shop bundle" with its
  banner (`File:Ban j.png`, the asset `ban_j`), never with a typed name.
- Free slots: "At the start", then "Obstruction N removed". The 40 plots stay in
  the data, off the page. The table sits in a `=== Slots ===` section after
  Cell Levels, with one sentence of the article's own.

**808. The upgrade chart replaces the per-upgrade tier tables.**
- The nine Upgrade Tiers tables repeated the chart's level box and are gone with
  the `tiers` data table (430's sub-tables are withdrawn). Their readers were the
  Jelly article, `Module:JellyOperator`, its doc and the notes page's column list;
  `Module:GameTable/titles.json` keeps a stale title, harmless and left alone.
- The Feverizer's row carries `fevers`, and `Module:JellyOperator` folds a LV /
  Fever Unlocked table under its effect, drawn by a cell `draw` through `T.draw`;
  GameTable is unchanged.
