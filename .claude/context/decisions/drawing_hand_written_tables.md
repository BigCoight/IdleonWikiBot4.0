# Drawing the hand-written tables (W16) -- decisions awaiting numbers

Settled by the maintainer on 2026-09-30, in W16's question round, on the
design in [`state/hand-written-tables-part1.md`](../state/hand-written-tables-part1.md).
Other workers were live, so these carry no numbers; the architect assigns them
at the merge.

## Families are drawn by rows

**The Button first, then Post Office, Colosseum, the dialogue on free pages,
the dungeon subpages, the card packs, Events/Shop, then the rest by rows.**
W13's and W18's pages wait until each merges.

- **Why:** the largest pages first, and the first four were paired before the
  question round (The Button 490 of 500, Post Office orders 118 of 118 and
  rewards 88 of 88, Colosseum waves on all six pages).
- **Rejected:** by readers; by the maintainer's own use.

## The event tables are this task's

**The 48 event tables (547 held rows on the `Events/*` pages) are drawn by
W16, as its last family of Part 2, extending W3's events subject.**

- **Why:** the maintainer's choice; the brief left it open between W16 and
  W3's follow-up.

## A row template's reader is repointed, in this task

**Where a drawn table stops calling a row template that fills a Cargo store,
the store's readers are pointed at the bot's data instead, in this task.**
`Orders/rowR` fills `PORewards`; `Module:SourcesQuery` reads it for the item
infoboxes (`InfoItem`, `InfoCard`, `ItemInfoboxLayout`, `EnemyDropTable`).
`Module:SourcesQuery` is repointed at `Module:ItemSource/data.json`'s
`PostOffice` sources, then `PORewards` is left to empty. Each edit is shown
for the maintainer's go.

- **Why:** the maintainer widened the brief to include it rather than file a
  separate task. The architect records the widening in W16's brief.
- **Rejected:** keeping the store filled from the module; leaving the
  templates and listing them only.
- **Consequence:** Post Office is published after, or with, the repoint.
  Templates left with no caller are not deleted by the bot (it deletes only
  its own sandbox); they are listed in the report.

## This task builds the repositories its tables need

**A gap one table needs is built here, from the game's own code or list, with
a test against the wiki row**, as W6, W13 and W15 may. A value written in the
game's code is captured as a `_customblocks` fact first, as Task 10 does.

- **Found so far:** The Button's bonus per press (`Button_BonusPerTime`, the
  nine on-screen labels), the Colosseum chest thresholds (bronze
  `c6 * s^5`, silver `c7 * (s+1)^4`, gold `c8 * (s+1)^2`), Keychains (no
  repository; the inventory's `KeychainBonusRepo` does not exist).
- **Rejected:** sending every gap to the Master Architect.

## The game's value is published where it contradicts the wiki

**Where the game and a hand-written value disagree, the game's value is
published, and the report lists every changed cell, the wiki's value against
the game's.** Divinity's sacrifice cost row 0: wiki 50 and 100, game 49 and 97.

- **Rejected:** a note on each changed row; a stop per table.

## Events/Shop's Source column is the wiki's, carried as notes

**Name, price and description come from `EventShopHistoryRepo`; the Source
cell is the wiki's text, carried word for word as a `{{TableNote}}` per
upgrade.** The repository's upgrades the page lacks are added with an empty
Source.

- **Why:** the repository holds only the editions archived builds captured.
  Golden Tome: the wiki lists Summer Break (2024), Anniversary (2025) and
  Valenslimes Day (2026); the repository holds `1.06 LovelyDovey` and
  `1.19 SummerFunner`.
- **Rejected:** the repository's editions alone; both, with the wiki's
  remainder as a note.

## The wiki's correction of a game typo is carried as a note

**The game's text is published and the wiki's correction overrides the cell
as a `{{TableNote}}`.** The Button, 10 rows: the game writes "the 4rd type of
Arcane Cultist Tachyon", the wiki "4th".

- **Rejected:** publishing the typo with no note.

## A card pack's Gem Shop description carries a summary from its code

**Each pack's Gem Shop description is followed by a one-line summary computed
from the pack's code, labelled "From the pack's code"; where the game's text
is `Blah` (Eternal, Galaxy, Smolderin, Spirit) the summary stands alone.**
The summary gives the cards per pack, the sets by share, the guaranteed boss
pass or the chance of at least one boss card, and each border's share with
the level it reaches.

- **Why:** `Blah` is a sentinel, in `MTXinfo` and in every language of
  `gemshopDescLANG`; the shop's panel for a pack is a picture, so its text is
  not in the code. The picture rounds Spirit's borders to 30% / 35% / 35%; the
  code (`randomInt(1,100)` against 30 and 65) gives 29% / 35% / 36%. Newbie's
  and Ancient's own text is stale: "Contains 3 cards from ." leaves out the
  set, and Ancient says World 3 is not out yet.
- **Rejected:** an empty cell linking the pack's page; keeping `Blah`; the
  summary alone for every pack; the game's text alone for Newbie and Ancient.

## Events/Shop: this build's price, the earlier ones on hover

**The Price cell is this build's price; each earlier build that sold the
upgrade at another price or under another name is listed in a tooltip**, from
`EventShopHistoryRepo`'s editions. It replaces the wiki's hand-written
"15 (20)*" tooltips.

- **Rejected:** this build's price alone.

## Events/Shop: a wiki row no build sells is a note

**More Storage (10 points, Valenslimes Day 2025), in no archived build's shop,
is carried word for word on Storage Chest's Source note**, the upgrade with
the same effect. The build that sold it is likely one the archive lacks.

- **Rejected:** dropping it, listed in the report.

## Events/Shop: the wiki's additions to a description are a line under it

**The game's description is published; a line the wiki adds ("Works like
Sacred Methods Pack from Gem Shop") is a `{{TableNote}}` drawn small and
italic under it.** The wiki's links inside the game's sentence are dropped.

- **Rejected:** dropping the additions.

## World 7: a `$` the game fills from the save is drawn as X

**Every `$` in a World 7 text (Minehead's opponents, Bubba's Megaflesh) is
drawn as X, `Module:GameTable`'s default, and no sentence or `@`-line is
dropped.** "Current Research AFK rate: X%." stays on Gemhead's row.

- **Rejected:** dropping a sentence or line that only reports the player's
  figure.

## Minehead: a new account's depth charges, and what lowers them

**The Depth Charges column is `Minehead("Mines_Opp")` with Super Bit 66,
Cloud Bonus 41 and Emporium 45 at 0, and a line under the table names the
three.** HP is `Minehead("MaxHP_Opp")` with the server's `A_MineHP`.

- **Rejected:** a second column with all three bonuses.

## Clamworks: the upgrade names are a code fact

**The names the Clamworks screen draws (`PEARL_VALUE ... ANTI_INFLATION`) are
read by a code fact into `ClamworksUpgradeRepo`, and drawn in Title Case.**

- **Rejected:** the wiki's names as notes.

## Coral Reef: the Corals table keeps its design

**`Module:CoralReef` draws the Corals table as the live page has it**: the
nested collapsed level lists (Pillar's Sneaking unlocks, Anemone's Tome
Epilogue bonuses) and the `{{calculator}}` cost cell, built from the game's
base cost and growth. The coral names stay the wiki's, as notes (W6).

- **Rejected:** one flat table with the level lists below it.

## Arcade: each reward is what the game's grant code hands out

**A bucket reward's name and picture come from the code that grants it**,
read as a code fact: an item reward is drawn with `{{ItemDisplay}}` from its
item id; balls, portals and money by what the code adds. The panel itself
shows only a picture, an amount and a chance.

- **Rejected:** the wiki's names as notes.

## Guild tasks: the game's guild points are a column

**The guild task tables gain a GP column from `GuildTaskRepo`**: Task,
Objective, GP, Notes, Rotates. Notes and Rotates are the wiki's, word for word,
as `{{TableNote}}`s.

- **Rejected:** the live four columns only.

## The Tome: one table over three game lists

**The Tome's bonus table stays one table in the live order**: the Tome pages
(`TomeBonusRepo`), the Tome bubbles (Alchemy) and the Epilogue bonuses
(`TomeEpilogueBonusRepo`), each row's effect from its own list; the Source
cell is a note.

- **Rejected:** three tables, one per list.

## Arcade: the rare reward odds are computed from the ball's motion

**Each reward's chance is its expected count per ball launched, counting the
balls its portals and the jackpot drop after it**, computed from the game's
own ball rules: the launch kick, the ten peg rows (one way at .525, the left
wall forcing it), the bucket edges, the portal gates and the jackpot's drops,
times each bucket's chances. The table lists every reward but the portals.

- **Why:** the code moves the ball itself; only the per-row draw and the kick
  are random, so the odds are exact. They reproduce the wiki's measured
  figures (Gold Food Coupon 1/58 against 1/54; Red Dice 1/106 against 1/116).
- **Rejected:** per ball that lands; the wiki's selection of rewards; each
  one-of item on its own row; leaving the wiki's measured table.

## The Tome: each bonus as its formula in Tome points

**A Tome bonus's effect is its rule written out, as the per-level notation
is**: "+{10 × ⌊points ÷ 100⌋^0.7}% DMG", from `Summoning("TomeBonus")`'s own
numbers, with what it needs (Blue or Red pages, the Golden or Singed Tome).
The live groups stay: the pages, the six Tome bubbles (the Tome's own STR,
AGI and WIS and the three Chapter bubbles, which grow with Tome points too),
and the Epilogue.

- **Rejected:** values at set point totals; both; only the Tome's own three
  bubbles.

## Weekly Battles: the Trophies per difficulty are the game's rule

**The Trophies row is the kill handler's
`floor(6 + (difficulty + 1) / 3 + CloudBonus(1) + CloudBonus(11))` at each of
the five difficulties, the clouds at 0, with a line naming the two clouds.**

## Traps: each trap page shows every box type it can choose

**A trap item lets the player choose box types 1 to its ID; its page draws all
of them, the newest it adds marked.** Cardboard to Royal add one each (IDs 1
to 7); Egalitarian, Forbidden, Containment of the Zrgyios and Prehistoric are
ID 7 and choose the same seven as Royal. The Trapping page draws all seven.

- **Rejected:** only the box a trap first unlocks; the newest box only.

## Salt Lick: each upgrade's material is the section's own

**The material is `SaltLicks[i][0]`, which the Salt Lick screen draws**: two
upgrades per refinery salt. The wiki's Froge, Dune Soul, Mousey and the other
odd rows' materials are listed in the report.

## The Lore Journal's curves and levels per read

**A chapter bonus's curve is written in the per-level notation**, as Alchemy's
vials and the Tome's bubbles write theirs: `decay` is `{x1 × level ÷ (x2 +
level)}`, `decayMulti` is `{1 + x1 × level ÷ (x2 + level)}`. **A "Levels per
Read" table sits under the Lore Journal**: per count of levels, the fewest pages
that can give it and the fewest that always give it, with no chapter bonus, to
the game's stack cap (`MaxCapacity("HardCappy")`).

## The Laboratory's Mainframe board

**Drawn as the star charts are (decision 423 of the area maps): the game's
background with `Module:Laboratory` placing each node and jewel from data**,
replacing the static `Laboratory Mainframe Full Board.png`. The maintainer's
answers:

- **Circles as the game draws them**, traced from the screen's code.
- **Each icon has its name on hover and links to its row** in the tables below.
- **The pictures are the game's own set, uploaded fresh** (the background, every
  `LabBonus` and `ConsoleJwl` picture), not the wiki's existing files.
- **Rings: the fixed connection ranges and Sapphire Rhombol's line-width ring**
  (the maintainer's answer, after the trace showed the game draws only the
  latter, on hover): dashed rings at the fixed ranges `Labb("Dist")` gives, and
  the 150 px ring, each from the game's numbers.
- **The background repeats the game's two parallax layers** (`LabBGa0`, then
  `LabBGa1` over it) across the board's width, one picture.

## Portal Requirements

`MapExitRepo` (code fact `scene_portals`) gives every exit's destination and
its portal's kills. The maintainer's answers:

- **The way back is dropped**: an exit to a map whose own portal into this one
  is gated is the way the player came, and is left out; open side exits stay,
  shown as 0.
- **Every target an area holds is listed**, read from the game rather than one
  AFK target per map.

## Item pages with hand-typed drop rows

The 13 item pages whose drop rows W16 replaces also carry a hand-written
infobox (`{{Fishingaccessory}}`, `{{InfoItem}}`). The maintainer's answer: they
move to the generated item blocks within W16.

- **Each page becomes what `wiki-item-migrate` builds**: `{{ItemInfobox}}`,
  the hub pages' written sources as `{{ItemWrittenSourceStore}}`, then
  `{{ItemSources}}`, `{{ItemRecipe}}`, `{{ItemSections}}` and `{{ItemUsedIn}}`.
  The generated infobox gives the fishing stats the old box typed.
- **Gem Envelope is built by hand**, because the command refuses it: its gem
  table is read as the infobox's notes and again as residue, so a second build
  differs. The page keeps its line "can drop:" over
  `{{#invoke:Events|uses|edition=iOS Release 2022|item=Gem Envelope}}` in place
  of the typed table.

## Seashell ranks

The Gaming screen shows the stored rank plus one (`"Rank_" + (rank + 1)`), so
the table labels each row by that number. The picture is chosen on the stored
rank, and the last picture covers Ranks 40 and up. The table runs to Rank 45.

## The anvil tabs

The seven `Smithing/Anvil Tab N` pages were hand-typed `{{ForgeSlot}}` calls,
each storing a row of the `AnvilCraft` table. The maintainer's answers:

- **`AnvilCraft` is retired.** `Module:Anvil` draws the tabs from
  `Module:Anvil/data.json`, and every reader moves onto it first:
  `Module:SourcesQuery`, `Module:Usedin`, `Module:RecipeDetails/data`,
  `Template:InfoItem`, `Data:RecipeDetails`, and the Smithing, Dilapidated Slush
  and Quest Items pages. The tab pages stop storing once they are published.
- **Recipe From is the game's.** It covers monster drops, shared drop tables,
  world task unlocks, Merit Shop purchases, quest rewards and quest drops, an
  item used, and an Equinox dream. A shared table is named once, linked, with
  its monsters on hover.
- **A recipe unlocked at the start says nothing** until the game's rule is
  traced. The start set is the new-account setup plus about ten save migrations
  and some events, not one list. Two tab 7 recipes (Demented Emperor Opal and
  Bramble of the Emperor) have no source anywhere in the game's files, and also
  say nothing.
- **`{{ForgeSlot/row}}` writes "Unobtainable" for an empty source.** A recipe
  whose source is not known passes a blank cell instead.

## Templates inside a note

Inside a `{{TableNote}}`, write a template's pipes as `|`, never `{{!}}`.
MediaWiki matches braces before `{{!}}` becomes a pipe, so `{{Tooltip{{!}}...}}`
stays text; `Module:Notes` keeps a nested `{{...}}` whole, so `{{Tooltip|text|*}}`
renders.
