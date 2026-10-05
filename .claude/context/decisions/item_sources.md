# Item sources: routes from the game, and removals by editors

Read for task W35. Numbers are global across this directory; W35 takes 740
onward, clear of the 700s the open branches use. Measured on build 1.22
(`N.js` sha `49a106e5ea60`) and the live wiki, 2026-10-05. Answered by the
maintainer 2026-10-05.

**Acceptance (the maintainer, 2026-10-05): the number of source rows written
on item pages is minimised.** Every rule below is weighed by how many written
rows it retires.

## Survey

`WrittenSourceData` holds 1,473 rows on 809 pages; 978 carry no `Category`,
1 a `Chance`, 1 a `Quantity`. `Module:ItemSource/data.json` is on 1.22 with
6,367 sources, EventBox (377), LimitedSpecial (85), EventMinigame (29),
ItemUse (25) and RandomEvent (7) among them. 271 written rows are the bot's
own `overrides/tables/custom_sources.toml` (42 entries), copied onto item
pages when the item pages were migrated.

| Group | Rows |
| --- | ---: |
| Read now: the row duplicates a live source | 469 |
| An event row naming a box or edition a read row may not cover; checked per item | 83 |
| Read once a route is added | 663 |
| No game source located yet | 258 |

Routes, the rows each covers, and where the game holds them:

| Route | Rows | Game source |
| --- | ---: | --- |
| Card packs | 215 | `CardPackRepo`; Smolderin and Spirit in `EventBoxRepo` |
| Liquid Shop | 87 | `AlchemyShopRewardRepo` |
| Obol combining | 72 | `ObolRuleRepo` |
| Gem Shop obol stacks | 60 | inventory handler, `GemP9`/`GemP10`/`GemP19`/`GemP25`/`GemP35` branch; no extract yet |
| Level Up Gift bubble | 50 | `AlchemyLevelUpGiftRepo` |
| Skilling nodes | 43 | `SkillingNodeRepo` |
| Arcade | 33 | `ArcadeGrantRepo` |
| Random events | 28 | `DNSM.RandomEventqDL` pushes, 15 sites; no extract yet |
| Trapping, normal and shiny | 22 | `TrappingCritterRepo` |
| Flurbo Shop keychains | 22 | `DungeonKeychainBonusRepo` tiers, `DungeonFlurboShopRepo` |
| Forge bars | 14 | the forge's ores, bar = ore id + `Bar` |
| Idle Skilling Crossover | 9 | `CrossoverRewardRepo` |
| Giant Monsters | 8 | read already: drop table `GiantMobzz69`, published unnamed |

Not yet located: dungeon rewards (45) and Loot Dice (19), Gem Shop retired
and seasonal items (70), talent drops (16), Island Expeditions (10), Worship
souls (8), and about 90 single rows.

---

**740. A Gem Shop or Limited Special source is named "Gem Shop", linked, with
the offer's title after it only where the title differs from the item's
name.** The title is title-cased: the game writes every offer in capitals.
The Limited Specials link `Gem Shop/Limited Specials`, the shop `Gem Shop`.

| Item | Before | After |
| --- | --- | --- |
| Blubbery Icecream | BLUBBERY ICECREAM (2025-11-23; no longer available) | Gem Shop (2025-11-23; no longer available) |
| Angel Wings | RANDOM CAPE (2022-07-12, …) | Gem Shop – Random Cape (2022-07-12, …) |
| 1 HR Time Candy | JUST ONE, PLEASE | Gem Shop – Just One, Please |

- **Rejected:** "Gem Shop" alone, which loses that a cape was a random roll;
  the title alone re-cased, which repeats the item's name on 29 of 85 rows.

**741. `Remove=yes` drops a read source silently, and the article joins a
hidden tracking category.** The row leaves the table, the infobox's Source
line and every list (`p.render`, `p.summary`, `p.bulk`); an item whose last
source is removed counts as not obtainable. The category lists every page
that removes a game source, so each removal can be audited and taken out
once the bot is fixed. Matching is `same_source()`, as an overwrite's is.
- **Rejected:** a line under the table, and a struck-through row: both put
  an editor's note back on the page.

**742. The bot's own hand-written sources move off the item pages.** Routes
from the game replace every `custom_sources.toml` entry they cover. What
remains is published in `Module:ItemSource/data.json` as kind `Custom`, its
`origin` naming the file and its Type taken from the entry, and the copied
`{{ItemWrittenSourceStore}}` calls are removed from the item pages. An item
page then holds only what editors wrote.
- **Rejected:** keeping the copies as written rows: they are the bot's data,
  not the wiki's.

**743. Every route has its own Type, linked to the wiki page about it.** The
Type cell reads `[[<page>|<label>]]`: a card pack `Card Pack`, the Arcade
`Minigame Reward`, a skilling node its skill, and so on, each page checked to
exist on the live wiki.
- **Rejected:** a few broad groups (Shop, Drop, Event), which send the reader
  to the Source cell to learn where to go.

**744. A bubble source links its own cauldron page at its own heading.** The
cauldron comes from `AlchemyBubbleRepo` (LEVEL UP GIFT is in the Kazam
Cauldron), and the anchor is checked against the live page's headings for
every bubble: `[[Alchemy/Kazam Cauldron#Level_Up_Gift|Level Up Gift]]`.
Anchors are case-sensitive; the written rows' `Alchemy#Level Up Gift Rewards`
misses the live `Level_up_Gift_Rewards`.
- **Rejected:** the reward table on the Alchemy page: it fits one bubble
  only.

**745. The routes are a package of modules; `ItemSourceRepo` stays the
aggregator.** `repos/item/item_source_repo.py` keeps the dependencies, the
order `build()` runs the routes in and the naming helpers. Each route family
is a module under `repos/item/sources/` of plain functions taking the
repositories they read and the mapping they fill: `shops`, `drops`, `opened`,
`rewards`, `crafted`, `custom`. Every route is testable with stubs, and every
file stays under the 400-line cap.
- **Rejected:** mixin classes, which keep each route's dependencies implicit;
  one file over the cap.

**746. A code grant whose handler names a place a reader can go is
published, under that place's kind.** `overrides/names/code_grants.toml`
names each handler; the gem shop's grants publish as Gem Shop, the alchemy
shop's as Liquid Shop, Trapping's as Trapping, and the dungeons' as a new
Dungeon kind linked to Dungeons. A grant named "Killing a monster", "A chat
command" or "Starting a quest", or not named, stays unpublished: it tells a
reader nothing they can act on. A written row naming one dungeon still
relabels the read "Dungeons" row, and stays until the bot tells the
dungeons apart.
- **Rejected:** keeping every code grant unpublished, which leaves 83 rows
  (45 dungeon, 38 Gem Shop) as editors' notes.

**747. The hub pages' old source layer is retired within this work.**
`{{Sources/datarow}}` sits on 69 pages (1,119 calls) and fills
`ExtraSourceData` (1,264 rows from 72 pages), which `Module:SourcesQuery`
still queries on 67 item pages. Each hub page's rows are matched against the
routes; the covered blocks are removed set by set with the maintainer's go,
`Module:SourcesQuery`'s pages move onto `Module:ItemSources` first, and the
template and the table are then proposed for retirement.
- **Rejected:** a separate task; leaving the layer, which keeps a second
  hand-kept copy of the sources the routes now read.

**748. The bot runs Recreate data for a table it owns** (the maintainer,
2026-10-05: "You can recreated data"), after the declaring template is saved,
and refills it at once.

**749. Only what the code shows is retired** (the maintainer, 2026-10-05:
"only retire things you can find in code. if you cannot find it. keep it
live."). A written row, a hub page's `Sources/datarow` call or a table is
removed only where a route reads the same source from the game. A row the
code contradicts (a card filed under a pack whose tables never give it) and
an event row whose edition is not matched stay live; the audit's groups say
which rows go.

**750. Editors' notes are never merged into a read source.** The game's
rows are drawn as the bot gives them; each note is a row of its own after
them, its Type from its Category. The live `Module:ItemSources` is swapped to
the test module (`Module:ItemSources/sandbox`) only once every note the game
reproduces is removed from the item pages, so no note shows beside the row
it repeats.
- **Rejected:** notes not drawn at all, which hides the sources the game
  cannot show; merging, where one pack's note relabelled another pack's row.

**751. A row the code proves wrong is removed too** (the maintainer,
2026-10-05: "If you can prove sources are wrong by editors, remove them
too"). Proof is a route that reads the whole source from the game and does
not give the item: a card filed under a pack whose tables never give it, an
obol under a stack whose branch never draws it. An event row whose edition
the history lacks, or a source no route reads, is not proof and stays live.
This narrows 749: kept is what the code neither shows nor contradicts.
