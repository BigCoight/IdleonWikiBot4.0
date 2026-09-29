# Hand-written wiki tables drawn from data

Read for task W6, part 2. Numbers are global across this directory. Measured on
the live wiki and build 1.22, 2026-09-28, with the inventory in
`context/state/wiki-tables.md` rerun that day.

---

## Scope, as measured

**290. The 45 part-2 repositories cover 1,018 hand-typed kind-1 rows.**
- Part 1's inventory predates the repositories (merged at `258791b`) and lists
  their tables under "needs a repository". Re-mapped by the table's need:
  40 repositories cover 36 table groups. The largest: skill mastery 171 rows on
  21 articles (`SkillMasteryRepo`, `ConstructMasteryRepo`,
  `SneakMasteryRepo`), summoning battles 107, justice cases 89, boss dialogue 88
  (`DialogueLineRepo`), card packs 52, anvil points 52.
- Kind-1 rows outside W3: 4,397 with a repository held before part 2, 1,018
  with a part-2 repository, 322 derived from a game formula, 1,693 with no
  repository.
- No table was found for `ItemUseRepo`, `PenPalsBonusRepo` or
  `WorshipWaveRepo`. `BogLogGuessRepo` and `GamingMutationRepo` are resolved in
  the World 5 batch.
- Of the four Caverns tables the brief calls the wiki's own: the justice cases
  (89 rows) are `JusticeCaseRepo`'s, with an editors' Notes column (21 notes on
  85 rows); the Justice Monument's two endings are a string literal in the
  game's code (`_GenINFO[75]`) that no repository holds; the Gambit challenges
  (6 rows) carry an editors' "Challenge" column; the "Thanks" table is kind 4.

## The maintainer's answers

**291. One data page per wiki subject, not per repository.**
- A subject is what one article or article family draws: `Module:Clamworks`
  holds `ClamworksUpgradeRepo`'s and `ClamworksPromotionRepo`'s rows under two
  keys, drawn by `{{#invoke:Clamworks|upgrades}}` and `|promotions}}`.
  `Module:Caverns` (14 repositories, one page) is the precedent.
- A repository drawn on several articles is its own subject:
  `Module:SkillMastery` serves 21 skill pages through
  `{{#invoke:SkillMastery|table|skill=Sailing}}`.
- One Python module under `core/wiki/subjects/` builds each page, as before.

**292. The order of the batches.**
1. Skill Mastery across the skill pages: 171 rows, 24 tables, 21 articles. One
   module and one table shape, three part-2 repositories; it sets the pattern
   for the new-repository data layer on the smallest tables.
2. Sailing's 9 typed tables and The Caverns' 5, on `Module:SailingShips` and
   `Module:Caverns`.
3. Tasks and merit shops, 775 rows, all held.
4. World 7 systems (838 rows, 130 of them part 2's), World 6 skills (510),
   Account upgrades and minigame shops (474), World 4 skills (439), Classes
   (314), Dungeons (278), Alchemy (246), World 3 skills (220), Boss and NPC
   dialogue (197), Gem Shop (196), Star signs (161), then the rest.
5. The formula-derived tables last (297).
- Rows convertible (held plus part 2) order the work. Readers and page size
  were measured and set aside: readers rank World 1–2 first on 113 rows, and
  page size is W2's measure.

**293. Editor-kept data lives on a `Data:X Notes` page of `{{XNote}}` calls,
read by the module without Cargo.**
- The page's wikitext is the storage. The module reads it with
  `mw.title.new('Data:X Notes'):getContent()`, a shared helper parses the
  `{{XNote|key|...}}` calls into arguments by key, and the module joins them to
  the game's rows and renders them with `frame:preprocess`.
- `getContent()` records the notes page as a transclusion of every article that
  reads it, so saving the notes page refreshes them as a template edit does. No
  Cargo table, no refill, no purge, no Recreate data.
- The helper keeps `[[...]]` and `{{...}}` inside an argument whole. A malformed
  call loses that one note and marks its row; a key matching no game row is
  listed under the table.
- **One notes page per data page**, not per drawn table. `Data:Skill Mastery
  Notes` serves all 24 tables `Module:SkillMastery/data.json` draws; a note's
  first argument names its list (`Mining`, `Sneak`, `Construct`), and a note
  on a line shows wherever that line is drawn.
- **Every article whose tables read a notes page carries `{{TableNotes|...}}` at
  the top of its wikitext**, visible to readers and editors: a `{{MessageBox}}`
  saying the tables are drawn from game data and linking each notes page the
  article's tables read, one name per page, as many as there are
  (`{{TableNotes|Skill Mastery|Sailing}}`; `Module:TableNotes` joins them).
  *(Revised: first a hidden comment; replaced on the 24 articles of batches 1
  and 2.)* A link to a general "how to add notes" page is added once that page
  exists; the page itself is not part of W6.
- **Every notes page carries a "How to add a note" section**: the steps, the
  template's parameters, and an example taken from the page.
- The key is chosen per subject and stated on the notes page's header: the case
  number for justice cases, the task name and tier for Tasks.
- Cargo is added only where another page queries the notes, and its reader is
  named in the batch's report.
- Chosen over invoke arguments, which suit a handful of notes but not the 599
  `Tasks/row` notes across 7 pages; over the Cargo notes pattern (Gem Shop,
  Spelunking), which needs a table per subject and leaves an article stale
  until purged; and over hand-edited JSON, which one stray quote breaks.
- A whole kind-2 table (no game rows) is drawn the same way, from its
  `Data:X Notes` page.

**294. A run of kind-1 row-template calls becomes one `#invoke` over data.**
- `Tasks/row`, `Compass/row` and `FarmingCrops/row` are called only by the
  articles holding their rows; nothing else depends on them.
- An editor's argument that the game does not hold (`Tasks/row`'s fifth,
  `Kill 2,000 Monsters`) moves word for word to the subject's notes page (293).
- A row template that stores a Cargo row (`Sources/datarow`, `DropTable`)
  stays until its readers move.
- Feeding the calls from data was declined: the bot would rewrite articles on
  every run, and each call stays one expansion against the include limit.

**295. Game text in capitals is drawn in sentence case.**
- The game writes `+25% SAILING EXP GAIN`; the table draws `+25% Sailing EXP
  gain`, as the live wiki does: the first letter capital, the rest lower, and a
  list of terms kept in capitals (EXP, DMG, LV, AFK, …) held in the subject
  module as a rule.
- The data page keeps the game's text; the case is presentation.

**296. The game's fill-in markers are drawn as `{N per level}` or `X`.**
- Where the repository holds the value per level: `+{% Build Rate` with 10 per
  level draws `+{10 per level}% Build Rate`, the live Bubba upgrades table's
  convention.
- Where the game fills the value from a save and no repository holds it:
  `}x Class EXP multi` draws `Xx Class EXP multi`.

**297. Formula-derived tables are W6's last batches; tables needing a
repository go to the Architect.**
- 322 rows in 21 tables on 15 articles are computed by the game (Arcade bonus
  costs, meal levelling costs, Liquid Shop costs, …). Each formula is ported
  with tests, as `core/wiki/subjects/sailing.py` does.
- 1,693 rows need a repository nobody has built (area features 481, crops 330,
  colosseum waves 141, Post Office orders 118, …). They are listed for the
  Architect; W6 does not build repositories.

**298. A column a repository lacks goes to the Architect; only its table
waits.**
- `ClamworksUpgradeRepo` holds the upgrades' descriptions but not the names the
  wiki shows (Pearl Value, Clam Comrades); the bundle holds them
  (`"PEARL_VALUE CLAM_COMRADES LUCKY_DAY MULTI-SCALPING …"`).
- The rest of the family's batch proceeds.

**299. Part-2 repositories with no table stay unpublished.** `ItemUseRepo`,
`PenPalsBonusRepo` and `WorshipWaveRepo` get a data page when a page wants one.

## Skill Mastery (batch 1)

**300. Research's Skill Mastery is blank until the developer answers.**
*(Revised: first drawn from the notes page under an editor-kept label.)*
- No build can select Research on the Rift's mastery screen: the selected
  skill is clamped with `Math.min(18, ...)` in all 53 archived bundles, and
  entries 19 to 23 of the skill words are `FILLER`. Asked of the developer
  (`overrides/tables/written_questions.toml`).
- `Data:Skill Mastery Notes` carries the Research page's seven lines, which
  equal the game's general lines with Research's name (line 200: +10%
  efficiency). The Rift grid's +30% is not carried.
- The seven lines sit inside a comment on `Data:Skill Mastery Notes`, with the
  reason, so the module reads none of them and an editor can restore them.
  A skill with no lines draws *The game's Rift screen lists no Skill Mastery
  for Research (build 1.22).*; The Rift's grid has no Research cell.

**301. The game's `#` in Sneak Mastery rank IV (`1.10# DMG MULTI`) is drawn
as `x`**, as the live table had it, pending the developer's answer.

## Sailing and The Caverns (batch 2)

**302. The Maw is named by the island names override.**
*(Revised: first held back until the repository named it.)*
- `IslandInfo`'s seventeenth island is named `Island 16`, a placeholder. It is
  The Maw: the Research grid upgrade `The_Maw` reads "Unlocks a new island in
  Sailing, THE MAW!", the artifact Enigma Fragment reads "The Maw has its
  secrets to keep...", and the island panel draws THE MAW as a picture, with
  200,000Mm travel distance and 4 artifacts, as the repository holds.
- `overrides/tables/sailing_islands.toml` names the seventeenth row The Maw, on
  the maintainer's instruction; the island and its four artifacts (Fang of the
  Gods, Nomenclature, Me First Dollar, Enigma Fragment) are drawn.

**303. Batch 2 converts five tables.** Sailing's Artifacts, islands and
captains; The Caverns' Bell actions and Justice cases. Sailing's chest odds and
ship tiers, and the Justice Monument's two endings, are code literals no
repository holds: asked of the Architect. Sailing's slot unlock costs are a
formula table (297). The Gambit challenges are drawn from a notes page (293).

**304. Artifacts belong to islands by the game's running count.** Every Sailing
screen finds island *i*'s artifacts at the sum of `IslandInfobox[0..i-1][2]`.
The Jade Emporium's bonus 34 (Brighter Lighthouse Bulb) sets
`IslandInfobox[14][2]` to 4, so The Edge holds four; with it the counts total
41, `ArtifactRepo`'s count. The tables show every island's artifacts with that
upgrade owned.

**305. An island's treasures are `2i+1` (normal) and `2i+2` (rare).** The chest
draws `SailT(1+2*island)`, and `TreasureGoldBarConvert` pairs treasure *t* with
island `floor(t/2)`.

**306. A captain's bonus range per tier is the game's roll.**
`CaptainPedastalBonusQTYGen`: tiers 0-5 roll
`floor(0.15 * randInt(min, trunc((0.5+0.8*tier) * max)))`; tier 6 rolls from
`trunc(5.3 * max * 0.65)` up. The table draws the minimum and each tier's maximum.

**307. A table's shape is proved on a live render, not a draft.** A draft
decodes the data into a plain Lua table, where `#` counts; on the live page
`mw.loadJsonData`'s proxy gives `#` as 0. `Module:SailingShips` drew the
captains table with `colspan=0` and no tier headings until the tiers were
counted with `ipairs`; the sandbox showed it. A module this task writes counts
proxy data with `ipairs` or `pairs` only.

## Tasks and merit shops (batch 3)

**308. Every Tasks note is carried word for word.** 92 of the 599
`Tasks/row` calls have a Notes cell (first counted as 145, by a split that took
the `|` inside a link for a new argument). Some restate the tier's figure
("Kill 2,000 Monsters"), others add to it. All 92 go on `Data:Tasks Notes`: 91
as notes, and the one on a daily task the game no longer lists ("I'll Get to
Fighting Later") inside a comment, word for word.

**309. The task and merit shop fields are named from the game's use of them,
on the maintainer's instruction.**
- `TaskShopEntry`: the task shop allows a purchase while the world's merits
  (`Tasks[4][w+1]`) reach column 6 (`cost`), the purchases so far are under
  column 5 (`max_purchases`), and column 2 (`requires_task`) is 0 or the task at
  column 3 (`required_task`) has reached column 4 (`required_tier`) plus the
  purchases so far; it draws "Complete <task> <tier>" from columns 3 and 4.
  Column 11 (`bonus_per_purchase`) times the purchases is the bonus
  (`TaskShopDesc[0][1][11] * Tasks[2][0][1]` in the respawn sum). Column 9
  stays `x6`: nothing explains it.
- `TaskDescription`: column 2 (`tier_words`) is split on `|` and indexed by tier
  (`TaskDescriptions[0][3][2].split("|")[tier]`); column 3
  (`first_tier_points`) is what claiming tier *k* adds to the unlock points,
  `floor(first_tier_points + (w+1)*k)`.
- The export's keys for `TaskShopDescRepo` and `TaskDescriptionRepo` change.

**310. The task rules the tables draw.** Merits for tier *k*:
`MeritsGiven = 1 + floor(k/5)`. The ninth task slot of a world is its daily
task, a row from position 8 on, one tier, no merits. A tier's threshold is
column `5+k`.

**311. Both of Tasks/Unlocks' typed tables are drawn, on the maintainer's
instruction.** The trophies each unlock needs are `UnlockPtsFORMULA`:
`9t + 2*max(0,t-5) + 7*max(0,t-12) + 11*max(0,t-20) + 1` (it gives 21 -> 296
and 22 -> 325, the rows the live table has); the unlocks each tab needs are the
task board's own list (`_GenINFO[20]` of `ActorEvents_312`). Both are ported
into the subject module with a test against the game's code, as Sailing's
formulas are.

## The order from batch 3 on

**312. Every remaining batch is built to its sandbox before any is sent.** On
the maintainer's instruction, 2026-09-28. Each batch is built locally (data
page, module, notes page, drafts, migration dry run) and committed, with
nothing written to the wiki. Then one plan covers every batch's new pages and
sandboxes, for a single go; the maintainer reviews every sandbox; then the
article swaps go batch by batch, each with its own go. Batch 3 (Tasks) waits
with the rest.

## World 7 systems (batch 4)

**313. New subjects draw through one shared library and one note template.**
`Module:GameTable` fills the game's marks, writes amounts as `{{Numdisplay}}`
does, draws a table from rows and joins notes; `Template:TableNote`
(`{{TableNote|<table>|<row>|<column>=...}}`) is the note template for every
subject built on it. Each subject keeps its own data page, module and notes
page (291, 293). The subjects of batches 1 to 3 keep their own templates.

**314. A live cell is carried word for word, or the game's text drawn, by
rule** (`.claude/scratch/table_swap.py`):
- carried: a column no game data fills (the editors' column: a place, an
  unlock level, a cost the repository does not hold); a cell holding wiki
  markup the game's text lacks (a link, a template, a list, a footnote mark
  such as †); a cell where the game's text has a value only a save fills, drawn
  as X, and the wiki has a figure; a picture that differs by file name;
- replaced: any other difference, reported per table and reviewed before the
  batch is final.
Rows pair by the game's name, by position where the table has no naming column,
or by a figure each row has uniquely where the wiki lists rows in another order
(the reef's fish). A live row that pairs with no game row is refused if it
carries editor text other than a picture.

**315. Tables left typed in batch 4, with why.** The Button (no repository
holds its bonus per five presses); Bubba's Megaflesh, Poppy's Megafish,
Orion's Megafeathers (no repository); Poppy's and Orion's bonuses (their
repositories hold no amount per level); the Clamworks' upgrades (names, 298);
the Coral Reef's coral upgrades (calculators in the cells); Minehead's
opponents (HP and charges from a formula with a server value, 297); Research's
grid (placeholder rows) and lenses (no repository); The Gallery (no
repository); the kind-2 tables (Clamworks' play effects, the reef's bonuses).

**316. The Emperor article is left out of every batch.** Its embargo entry
asks for no non-minor edits until the developer says otherwise. The Poppy
(July 2024) and Wind Walker (April 2025) entries have expired; Wind Walker's
"W3-W6 abominations pictures" line concerns uploads, which W6 makes none of.

**317. A cell where the game's text has an X is carried only when the wiki's
cell holds a figure or a word the game's text lacks** (revises 314). A wiki
cell that only drops the mark ("+%" for "+X%", "??x" for "Xx") or cuts a line
the game fills from a save ("Price resets in X") is replaced by the game's
text and reported. Words compare in lower case; a lone x is a mark, not a
word. Rerun on batch 4, this drops 13 cells of that kind across Bubba, Poppy,
Minehead and Coral Kid, and keeps every cell with added words
(Happi Boi's "every hour", More Sides' "higher", Numbahs' range).

**318. Farming's land rank bonuses draw the game's mark as X.** The upgrade's
value is not a step per level (Evolution Boost holds 250), so `{N per level}`
(296) would misstate it; the Value column shows the number. How the game scales
the value goes to the Architect with the other formula tables (297). Seed
evolution chances draw through {{Chancedisplay}}; the Medal Seed's crop count
is the game's (100 crop items, FarmCrop230 to FarmCrop329; the wiki had 50).

**319. The worker builds the repositories and code facts a table needs**
(the maintainer, 2026-09-28; narrows 297 and 298). A gap is filled in the
branch and listed in the change note, not queued for the Architect. First:
`JadeEmporiumOrderRepo` (`NinjaInfo[24]`, the Emporium's display order; the
three `UNDER_CONSTRUCTION` rows kept unnamed).

**320. Sneaking's items are grouped as the game groups them.** `hand_kind` 1
is the nunchaku (5), 2 the kunai (4), 0 the gloves (3); the wiki's group
titles stand. Ninja Knowledge upgrades are drawn in the game's declared order
(no display list exists); the wiki's own order is not kept.

**321. The carry check compares what a module draws, as drawn** (revises
314). A chance compares as one figure whether written `{{Chancedisplay}}` or
as its expansion; a decimal's trailing zeros are dropped (1.80 = 1.8);
`{{Numdisplay}}` and `{{Chancedisplay}}` are not the editors' markup; a
picture in any column (`[[File:]]` or `{{Icons}}`, extension aside) that
differs is carried; a cell the game leaves empty keeps the editors' text.
`Module:GameTable` writes each cell as `| text`: a cell opening with `+` or
`-` on its own line read as a caption or a row break, which dropped cells from
batch 4's drafts. Batch 4's notes pages are rebuilt on these rules; they gain
the Legend Talents' † marks, Posty Note 14's level, two Research shape
figures and Dancing Coral's coral pictures.

**322. Sneak Mastery is read from the game's code** (319). Two facts in
`_customBlock_changemonsterDEF`:
- `sneaking_mastery_loot`: each item a rank splices into a floor's loot list
  (`NinjaInfo[12 + floor]`), with its chance, and the class a character on the
  account must have where the game tests one. Emerald and Firefrost need a
  Wind Walker (`hasClassTypeN` 29, any character of that class); the wiki
  listed them under Rank I with no condition.
- `sneaking_mastery_scaling`: each per-floor list's factor and base floor, and
  the first-floor literals. A rank rescales in place, so floor 12's door is
  raised to floor 11's rescaled door (7.2e30 at rank I, where the wiki had
  1.8e22), and floor 1's EXP scales (the game resets only its door and
  detection).
Repositories: `SneakingMasteryLootRepo`, `SneakingMasteryScalingRepo`. The
floors table shows ranks I to VIII, the wiki's span; the game sets no highest
rank. Gemstone bonus words are in no data and no code string, so the gems'
Description stays the editors' column. Pristine charms are filled as their
collection screen fills them: `}` as 1 + value / 100, `{` as the value, `#`
dropped. Build 1.22's `_customblocks` in main needs
`extract --facts-only --version 1.22` after the merge; the worktree holds its
own copy of the sections.

**323. The Jade Emporium's prices are the game's formula for each place.** The
`EmporiumCost` branch of `_customBlock_Ninja`, run by the evaluator for places
0 to the `AvailableEmporiumPurchases` count (47), is the `jade_emporium_prices`
fact; `JadeEmporiumOrderRepo` prices each place with it (reading the fact
without declaring `_customblocks`, so a build without facts keeps its order).
The price belongs to the place, not the upgrade. It matches the wiki's Price
column at 44 places; Quick Ref Access costs 300 (the wiki had 1080, a figure
the Emporium screen uses for an animation) and Science Chalk 5.15e43 (the
wiki had 5.15e42). The Price column is now the game's.

**324. Summoning's upgrades are drawn from `SummonUpgradeRepo`, one table per
essence colour.** Colours 0 to 7 are White, Green, Yellow, Blue, Purple, Red,
Cyan, Teal; each colour's table is its own notes table (two colours each have
an upgrade named Another Slot, so the subject reads the ordered view). A
highest level of 9999 is the game's "none" and is drawn as a dash; a one-level
upgrade's increment is left out. Lines reporting the player's running total
("Total bonus: +}%", "Cost resets in") are left out of the text. The wiki's
Timely Essence, Health and Damage are the game's Infinite Essence, Health and
Damage.

**325. Summoning's stone battles are drawn from data as
{{SummoningBattle/Row}} calls.** The `summoning_stones` fact reads the
summoning screen's choice of opponent: stone 0 (White) starts at `Pet1` and
walks on through the ids of that stem; stone k fields `DeathNoteMobs[k - 1]`
in order; the boss mode's opponents start at `babaMummy`, one per stone.
`SummoningStoneRepo` holds each stone's opponents (positions `SummonEnemies`
names `_` hold none) and its boss, with `SummonEnemies[13]` and `[14]` as the
boss's base damage and HP (the game's 0.8 and 2 times them, by 4000 to the
round). The rows keep calling the template, so the opponent's attack, HP and
speed stay the editors' formulas; Name, BonusID, BonusQty, Essence and
Difficulty are the game's, and Enemy (the monster's picture name on the wiki,
Piggo for Mr Pig) is the editors' column. Every stone's count matches the
wiki's tables (Teal 18: six of World 7's Deathnote monsters field no
opponent). Left typed: the boss stones (the bosses of stones 7 and 8 carry the
game's placeholder names "W7 boss" and "W8 boss") and the familiars (no
repository holds the units' names).

**326. A Sneaking symbol's column 3 is its chance multiplier.** Using a symbol
succeeds when a random draw is below the slot's base chance
(`SneakSymbolChanceBase`) times `NjEQ[symbol][3]`; `NinjaSymbol.x2` is renamed
`chance_multiplier` (an export key change; `format: true`). Columns 1 and 5 keep
their neutral names. The generated reports `named-columns.md` and
`questions-internal.md` still name `x2` and are regenerated by their tools,
which also drops the developer question on that column. The Symbols table is
drawn from data and matches the wiki.

**327. Batch 5's tables left typed, with why.** Farming: the crops (the names
are the editors'; the game shows only pictures, and Module:CropCalcs already
computes the figures), the Day and Night Markets (four upgrades packed to a
row, with a "next crop every N levels" figure no rule gives), the Exotic
Market (in-cell calculators). Summoning: the boss stones (the bosses of stones
7 and 8 carry the game's placeholder names) and the familiars (no repository
names the units).

**328. Batch 6 (World 4 skills) starts with Cooking's meals**, drawn from
`MealRepo`. The wiki lists them in the game's order under some older names
(Head Chef Bread for Chef Geustloaf, Burned Marshmallow for Burned Mello), so
the rows pair by position and the wiki's names and pictures are carried.

**329. A row spanning a table is the editors' and is carried whole.** A live
row of one cell in a table of several (a heading inside the table, such as the
Laboratory's "The following are added by Jade Emporium purchases") becomes
`{{TableNote|<table>|before <row>|raw=<its wikitext, bars as {{!}}>}}`, and
`Module:GameTable` draws it as its own row before that row.
`Module:GameTable` also gains `withoutTotals`, which leaves out the game's
lines reporting the player's running total; Summoning uses it. The
Laboratory's nodes are drawn from `LabBonusRepo`, with their anchors. Left
typed: the jewels and nanochips (their rows are {{LabTableRow}} calls that
store Used-in rows other pages query) and The Rift's challenges (the HP is a
formula in `_customBlock_RiftStuff`, and how many levels to show is not
settled: the monster ladder holds 70 rungs, the wiki shows 66).

**330. Breeding's genetics, territory fights, territories' foraging and Arena
rewards are drawn from data.** `PetGene.x2` is the ability's `cooldown` (a pet
battle fires the ability when its timer reaches it and restarts the timer at
0.3 of it; an export key change). Gene types are drawn Red as Fighter, Green
as Forager, Special as Special, and the fourth (Shiny's) as a dash. The
territories' names and spice pictures are the editors' columns; the foraging
table pairs by forage amount, which is each territory's own. The game's
Special gene is now Shiny, with new text. The Nebulon Mantle's fight group is
named BRuh in the game; the wiki's fights table has no row for it, and the
foraging table none for The Koi Gee Biv Crew. The Arena's rewards are drawn in
title case; the rounds are the editors' column. Left typed: the unlockable
mobs (four tables, one per world), the egg rarities, breedability, shiny
levels, the pet arena waves and the Upgrade Tab (its costs are totals of a
formula).

**331. A cell's links and templates are carried even where its words match
the game's** (the rule 314 states, which the check applied only to cells whose
words differed). Rerun, this carries 21 more cells: the Legend Talents', Jade
Emporium's and Zenith Market's descriptions with links.

**332. Batch 7 (account upgrades and minigame shops) starts with the Bonus
Ballot and Multi Meritocracy.** Both are drawn from their `NinjaInfo`
repositories with the fill the game's screens use at base: `{` the value, `}`
1 + value / 100 (`Module:GameTable`'s `base`; the ballot screen multiplies
both by the player's voting multiplier, which is 1 at base). The ballot's
entry 0 repeats entry 1 and is never offered (the server names the
categories, defaulting to 1 to 4); Meritocracy's entry 0 is its placeholder.
The ballot's Type column is the editors'.

**333. The Equinox's dream upgrades, dreams and nightmares are drawn from
data.** `DreamUpgrade.x1` is `base_max_level` (the screen's `UpgMaxLV` starts
from it) and `x2` is `bonus_per_level` (the text's `}` is the level times it);
export key changes. The Equinox font draws `{` as a plus sign, so the module
does too; the running-total lines are left out. The game keeps dreams and
nightmares in one list and draws those from position 36 (0-based) in its
nightmare font; the module splits there. The upgrades' Unlocks column is the
editors'. The wiki's 14th upgrade was a placeholder ("Hmm..."); the game names
it Nonstop Studies. `Module:GameTable` gains a `style` field.

**334. Weekly Battles' tasks and actions are drawn from data.** The actions
are drawn per type (ATTACK, BUFF, MISC) in the game's order; a task's
requirement keeps the game's `{` as X, so the wiki's figures are carried (what
`WeeklyTask.req_for50` is, and whether the screen fills the requirement with
it, is not settled). Left typed: the weekly bosses and the shop rewards.

**335. The guild bonuses are drawn from `GuildBonusRepo` as {{guildbonus}}
boxes.** The page holds the boxes in a run, not a table; `table_swap` replaces
such a run whole (`region`). The box's `form` names a calculator in
MediaWiki:Common.js and is the editors' column: Bonus GP for small guilds keeps
the wiki's `special1` (the game computes it another way than its listed
`decay`). The box fills `{` with its value, so the game's `}` is passed as `{`.
The game names Bestone as Skilley Skillet's prerequisite and Anotha One as Wait
A Minute's; the wiki had them the other way round. Left typed: the guild task
tables (their rows open through {{Guildtasks/head}}, and the wiki's task
names carry links) and the giftboxes.

**336. The Upgrade Vault is drawn from `UpgradeVaultRepo`.** The cost cells
are the editors' (their totals follow no rule the game gives) and so are the
Notes; each row's highlight (which Vault Mastery boosts it) is carried as the
note's `row=`, which `Module:GameTable` writes on the row's |- line. The
game's unlock requirements differ from the wiki's on most rows (Wicked Smart
42, where the wiki had 36) and are drawn. `table_swap` now reads a table line
by line with its depth: a table nested in a cell (the vault's Increasing Bonus
table) stays in that cell, and a line opening with || starts a cell.

**337. Batch 7's tables left typed, with why.** Killroy's Skull Shop (a grid
of five offers to a row, with the editors' links and additions per offer) and
Room Upgrades; Glimbo's Swap Meet (materials no repository pairs with the
vault upgrades); the Arcade's bucket rewards and rare odds; the guild task
tables and giftboxes; The Tome's bonuses (the page lists 23 rows against
`TomeBonusRepo`'s 6); Island Expeditions (no repository).

**338. Batch 8 (class systems): the Death Bringer's Grimoire and the Arcane
Cultist's Tesseract are drawn from their upgrade repositories.** 999999 is the
game's "no highest level", drawn empty; the bone and tachyon each upgrade
costs are the editors' columns (no data names them); the game's `(#)` in a
Grimoire name marks a count its screen shows and is left out. New in the game:
Ripped Page (Grimoire), Universe Talent and Boundless Energy (Tesseract).

**339. Batch 8's tables left typed, with why.** Wind Walker's Compass (171
{{Compass/row}} calls in six path tables): the wiki's base cost is the game's
times 3.1 (2 to 6.20, 30 to 93.00), a multiplier to be read from the code
before it is drawn; the total cost is the editors' sum; which path table an
upgrade sits in is not yet read from `CompassUpgrade.group`. The Abominations
(the HP the wiki shows is `Titan.total_hp` scaled by a rule not yet read; the
area and weakness need a map and attack-type naming). The Arcane Crystal's
bonus by kills (a formula table).

**340. Batch 9 (dungeons): the five RNG Items pages are drawn from
`DungeonItemRepo` as {{RNGItem}} boxes**, one rarity a page (Common to
Legendary; the counts match the wiki's 20, 12, 8, 5, 3). An item's `{` is its
level-1 value, and its next-level text's `{` what a level adds. The achievement
and world that unlock an item are the editors'. The five pages share one notes
table, keyed per page by the call (`table_swap` looks keys up by the draft call
first). The boxes are a portable infobox, which the draft console returns as
strip markers; their render is checked on the sandbox. Left typed: the
Dungeons page's traits, passive stats and equipment enhancers (rowspan layouts,
and the traits' wording and order differ from the game's), the Keychains page
(bonuses by tier; the repository is per keychain), the Flurbo shop, and the
dungeon room and enemy tables.

**341. Batch 10: the star signs are drawn from `StarSignRepo`, one chart a
tab.** The charts are the game's positions 0 to 33 (Chronus), 34 to 63
(Hydron) and 64 to 93 (Seraph); the game's Fillerz placeholders are left out,
and the wiki's 13 "Unknown" rows standing for them are dropped (a table may
name such placeholder rows, `drops`, and each drop is reported). The rows are
{{Starsigns/row}} calls with positional arguments, which `table_swap` now
reads; a sign's # on its chart and the notes are the editors'. A store call in
a carried cell (Chronus 9a's {{Sources/datarow}} for the Sanic Ring) stays on
the article, after the module call; `table_swap` refuses a table whose store
calls are not all in carried cells. Left typed: the constellations
(`ConstellationRepo` holds 64 against the wiki's 49, their areas are map
names, and the requirements carry progress readouts).

**342. Batch 11 (World 3 skills): Worship's prayers are drawn from
`PrayerRepo`.** A prayer's value at level L is its level-1 value times
max(1, 1 + (L - 1) / 10) (read in the code for the curse); the ranges run from
level 1 to the prayer's highest level, and a bonus or curse with no value has
none. The soul is named through `ItemRepo`. Ruck Sack and Fibers of Absence now
reach level 50 (30 - 177; the wiki had 117, level 30's), and Antifun Spirit's
level 10 gives 700 - 1330 (the wiki had 1130). Left typed in World 3: the
totems and towers (rows of {{Shrine/row}} and {{Tower/row}} with their own
calculators), worship enemies, Construction's cogs, flags and refinery, and
Trapping's tables.

**343. Alchemy's bubbles are left typed.** The cauldron pages' {{Bubble}}
cards are calculators; their `baseCost` differs from `BubbleRepo`'s
requirement quantities (Roid Ragin's copper 5 on the wiki, 1 in the data), and
a wrong figure would break the card's own calculation. The rule between the
two is to be read before the cards are drawn from data.

**344. Stage 1 for batches 3 to 11 is live (the maintainer's go, 2026-09-29).**
111 pages created (revisions up to 98346): Module:GameTable, Template:TableNote,
the task board's five pages, and each of 26 subjects' data page, module, notes
page and sandbox (User:BigCoight/sandbox/W6 <Subject>). Each read back as sent,
except one figure in Module:Sneaking/data.json, which the wiki's JSON writer
saved as the integer 52591824768894380 (sent 5.259182476889438e+16; 4 apart,
below a double's precision, drawn the same). Every sandbox renders with no
error, <BAD NUMBER> or 1 in INF; the largest include size is the task board's,
823,941 of 2,097,152. The template-drawn tables render as boxes (96 RNG item
infoboxes, 36 guild bonus boxes). No article was edited.

**345. User:BigCoight/sandbox is an index (the maintainer's instruction,
2026-09-29).** Revision 98347 replaces the page's text (the item infobox notes
of revision 94775, still in its history) with the W6 sandboxes by batch and a
{{Special:PrefixIndex}} of every sandbox subpage (259 at the time).

**346. A table must hold every game fact with its notes page emptied (the
maintainer, 2026-09-29).** Notes carry only what the game does not know: the
editors' commentary, the pictures and names the wiki gives things the game only
draws, footnotes and calculators. A value the game computes in code is read by
a code fact, never left to a note. The audit (`.claude/scratch/notes_audit.py`)
drafts each subject with an empty notes page and classifies every note; its
first run is `.claude/context/state/W6-notes-audit.md`. Replaces 343: Alchemy's
bubbles are drawn from data, the wiki's baseCost being stale.

**347. The swap carries a game cell only for what it adds (2026-09-29).** A
live cell in a game column stands as a note when it holds a footnote or
calculator, or words or figures the game's text lacks. A cell that only adds
links is the game's: links come from Data:Autolink
(`.claude/context/state/W6-autolink-proposal.md`). A drawn row highlight equal
to the live one is not carried.

**348. Code facts added for the tables (2026-09-29).** mega_rewards,
orion_poppy_bonuses, orion_fills, upgrade_vault_rules, tesseract_rules,
coral_rules, posty_notes, sneaking_charm_rule, farming_rules, minehead_rules,
bubba_fills, summoning_discounts. Each reads one rule anchored on its name and
refuses any other shape; each has a one-row repository or fills its rows'
repository. GrimoireUpg column 3 is named cost_type (the code spends the bone
it names).

**349. Stage 1 updated with the notes-free drawing (the maintainer's go,
2026-09-29).** 49 pages edited (Module:GameTable and the data pages, modules
and notes pages of the subjects rebuilt under 346-348); every page read back as
sent and every sandbox renders with no error, <BAD NUMBER> or 1 in INF. No
article edited; Alchemy is not yet sent.

**350. The Worlds page and the Area templates and modules belong to W11 (the
wiki agent, 2026-09-29).** Worlds, {{AreaSection}}, the AreaData table,
Template:Area, Template:Areas, Module:Area, Module:AreaMapDisplay and
Module:Areas leave W6; the inventory family "Maps and mechanics" goes with them.
W6 had touched none of them. Portal Requirements stays in W6 only if it does
not read AreaData.

**351. Stage 2 written for every subject with a sandbox (the maintainer's go,
2026-09-29).** 46 articles now call their modules: the 27 subjects of
stage1_all.py and the Tasks pages. Each was built on its live text under a
revision guard, and each renders with no error, <BAD NUMBER> or 1 in INF. A
note an editor reworded on the notes page counts as carried (their wording
stands); a note an editor removed after the bot saved it is not carried.

**352. Wind Walker (the maintainer, 2026-09-29).** The Compass upgrades get a
sixth tab, Abomination, as the game groups them (compass_abomination_upgrades).
The eleven commented-out "Titan doesnt exist" Abomination Slayer rows are left
out: the game has no titan for them. Wind Walker/Enemies Drops is converted in
the same pass as the Wind Walker page.

**353. Wind Walker stage 2 written (the maintainer's go, 2026-09-29).** Wind
Walker and Wind Walker/Enemies Drops call Module:WindWalker and render with no
error, <BAD NUMBER> or 1 in INF. The drops page keeps the bosses each box
showed (also=, the editors' world for monsters the game places on no map); The
Rift's own monster is drawn as the game lists it, with no picture on the wiki;
World 7 has no box, as before.

**354. World 7 is not released for the Wind Walker (the maintainer,
2026-09-29).** Wind Walker/Enemies Drops shows no Shimmerfin Deep box, although
the game data lists World 7 monsters with Tempest drops. The Rift's own monster
is left out of Hyperion Nebula on the sandbox (except=The Rift), not yet on the
article.
