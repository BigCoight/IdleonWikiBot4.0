# Limited Specials and the event history across every capture

Read for task W20. Numbers are global across this directory; this file starts at
530 to stay clear of the numbers open on other branches (502 the highest on
2026-10-02). The inventory they rest on is `context/state/w20-inventory.md`:
220 captures, 44 Limited Specials lineups, 14 old-series event editions.

---

## Rulings of 2026-10-02 (the question round)

**530. A Limited Specials period is dated by its first build's Steam manifest.**
Every capture records the manifest it came from, and `docs/steam-manifests.md`
gives each manifest's publish time: 216 of 220 captures are dated, all 167 of
the old series among them. The date a build was published is the day its
lineup started; a period ends where the next one starts. Laid against the
page's 12 headings, the manifest dates give the same day for 10 of 11 that
have a manifest. Chosen over the wiki's `Changelog/<year>` version dates, whose
version numbers and the game's update titles disagree (`O2.12b` is titled
`Bonus_Voting_v2.12`; the changelog dates "Bonus Voting" as v2.13), and over
build labels only.

**531. The day is the UTC day.** 1.18 was published 2026-06-16 00:28 UTC and
its heading becomes June 16, 2026 (the wiki's June 15); the change is listed
in the report. Chosen over the US Pacific day, which reproduces every wiki
date, and over keeping the wiki's dates where it has them.

**532. The newest manifests are in `docs/steam-manifests.md`.** The maintainer
pasted the six rows from 29 August 2026 to 18 September 2026. Captures 1.20c,
1.20d, 1.21 and 1.22 record no manifest id. Steam's depot cache on this machine
holds two manifests, `4532347902643306895` (5 September 2026) and
`7258034139183582154` (18 September 2026), the builds installed when 1.21 and
1.22 were captured. **The architect records the two ids in the register**
(`overrides/archive/versions.toml`); until then 1.22's period has no manifest
date. 1.20c and 1.20d stay unlinked: three August manifests fit two captures.

**533. The page is one section per period, drawn by one `#invoke`.**
`{{#invoke:LimitedSpecials|periods}}` draws every period, newest first, each
with its heading and banner, so a new build's period appears without an
article edit. The banner picture of a period is the wiki's and is kept,
keyed by the period's first build. Chosen over the wiki's headings kept as
article text with one `#invoke` a section, which needs an article edit per
new period, and over one table with a period column, which has no place for
the banners.

**534. A new period starts when an offer leaves.** An offer removed or replaced
starts one; an offer added, renamed or re-described stays in the period, and
the table shows the period's latest build. Measured: four such changes
(`2023-02-14` VALENSLIME BOXES added, `O2.37a` EMPEROR REENTRY renamed WORLD 6
KILLS RING, `1.00a` HELPFUL POCKETWATCH added, `1.06a` a new description). The
wiki's November 6, 2025 section lists all five offers of 1.00a. Chosen over
every change being a period.

**535. W20 builds the history repositories.** A per-capture Limited Specials
record and its repository, `EventShopHistoryRepo` reading both archives, a
code fact for the wheel's odds as angle slices, and the box reader extended to
the older code shape. Chosen over the Master Architect building them.

**536. The history is kept in `generated/exported/history/`, committed.**
One file per subject (`limited_specials.json`, `event_shop.json`), one record
per capture of both archives in build order -- label, `sha256`, manifest,
publication, value -- every capture included, an empty value for one that sold
nothing. `archive history` fills what a file lacks, reading each bundle once for
every subject; `archive capture` adds the build it files. The history
repositories read these files and the build itself, never an archive.
`archive-old/` is never committed, so this folder is the only copy git holds of
what the old series sold. Chosen, after the first answer (records in each
capture's folder) was withdrawn for that reason, over the repositories'
exported rows (an `update` could not extend a period from them) and over a copy
in each capture folder as well. `event_shop.json` per capture folder, Task 10's,
is still written and no longer read.

**537. Where a capture and a page disagree, the capture's value is published**
and the change is listed in the report, as ruling 459. On `Events/Shop`, 23 of
44 Source cells gain editions the wiki omits (Supreme Wiring: the wiki has
Giftmas 2024 and Anniversary 2026; the captures add Cropfall 2025).

**538. An old edition's box is drawn only from a build the edition ran in**, as
ruling 450. The box reader reads code from `2023-02-11` on; W20 extends it to
the older shape so Giftmas 2021, Easter 2022 and iOS Release 2022 are read
from their own builds. The two first readings that look too large (`Quest40`
180 rows at `2023-02-14`, `Quest70` 231 at `2023-02-11`) are verified before
anything is drawn from them. Chosen over drawing only what today's reader
reads, and over a later build whose function is byte-identical.

**539. Old editions are named in `overrides/wiki/event_editions.toml`.** The 14
old-series editions are added: the wiki's event and year, the server key, the
build read, and the evidence. The game gives a key and an end epoch only
(`WintoOn` ends 2025-01-03 and is Giftmas 2024), so the year is the table's.
The shop history names each edition from it, as ruling 453. Chosen over
deriving names from the key and the epoch.

**540. Summer Break 2025 is read from the old series**, the builds that ran it
(ruling 450): `O2.40a`, the last of `O2.38` to `O2.41` published before its
end, by ruling 450's rule. Its shop, live minigame with odds, cooler and oyster. 1.00 held only its
Buried Treasure. Where the game holds a table the wiki's text is replaced;
where it does not, the wiki's text stays word for word.

## Written

**541. Limited Specials stage 1 is live (the maintainer's go, 2026-10-02).**
Three new pages: `Module:LimitedSpecials/data.json` (revision 99418, 129,755
bytes, 44 periods, from 1.22), `Module:LimitedSpecials` (99419) and
`User:BigCoight/sandbox/Gem Shop/Limited Specials` (99420). Each read back
equal to what was sent. The sandbox renders 44 tables and 359 rows with no
error, `<BAD NUMBER>` or `1 in INF`; include size 85,912 of 2,097,152; 12
pictures missing (old-series offers with no file on the wiki). The article
is not edited. Before it, the manifests of 1.21 (`4532347902643306895`) and
1.22 (`7258034139183582154`) were recorded in `archive/index.json` and
`overrides/archive/versions.toml` (the maintainer's answer: W20 records them),
from the two manifests Steam's depot cache holds for the depot.

**542. Limited Specials stage 2 is live (the maintainer's go, 2026-10-02).**
`Module:LimitedSpecials` 99419 -> 99428: the page's third tooltip
("Research Papers{{Tooltip|Incorrectly named|*}}", period 1.06) and three
pictures the wiki holds under other names, found by SHA-1 (Island Bottles ->
Message Bottle, Discount Balls -> Med Arcade Balls, Dungeon Dice -> Dungeon
Loot Dice). Nine pictures uploaded, each from the build that sold it, none
held by the wiki under any name: Rupie Slug (O2.34), Aethermoon (O2.35), Low
and High Tier Ribbon (O2.26), 2 Hours Of Feathers and 2 Hours Of Fish
(O2.12b), Battle Trophies (O1.90), Lifetime Tickets and Single Entry (O2.37;
the maintainer's call over `IdleOn:Embargoes/Emperor`, which gives no expiry).
`Gem Shop/Limited Specials` 97601 -> 99438 (20,340 -> 80 bytes): the body is
`{{#invoke:LimitedSpecials|periods}}`. Carried: 81 of 81 rows equal in name,
price and picture, 12 banners, 3 tooltips. Changed: 32 old-series periods
added (278 rows); 1.18 starts June 16, 2026 (ruling 531; the wiki had June
15); prices with separators; the game's `@` drawn as a line break in four
descriptions. After purging, the article and the sandbox each render 44
tables, 359 rows, no error, `<BAD NUMBER>` or `1 in INF`, include size 86,296,
129 pictures, none missing. Nothing else transcludes the module or its data.

**543. A drawn cell opens with "| " (the maintainer's go, 2026-10-02).**
`Module:LimitedSpecials` 99428 -> 99447. Three 1.06 descriptions begin
"+1 Hat Rack multi, know what I mean?"; written as `|+1 …` on a line of their
own they were read as table captions, and the February 26, 2026 table lost
its shape. With every cell opened by `| `, the article and the sandbox render
44 tables, 312 data rows, every row of 5 cells, no caption, no error. The
earlier counts (359 rows) included the broken rows: a row count is not a
check of a table's shape, so each render is now checked for captions and for
rows that are not the table's width. Rule for the guide: a module writing a
wikitable cell on its own line opens it with `| `, since game text may begin
with `+`, `-` or `!`.

**544. The old event editions are live (the maintainer's go, 2026-10-02).**
`Module:Events/data.json` 98646 -> 99476: 14 editions, 146,414 bytes; the
seven new-series editions byte-equal, Summer Break 2025 read from O2.40a
(minigame unchanged, shop and two boxes added), six old editions added. Seven
pages, each built on its live text, guarded by its revision and read back
equal: Summer Break 2023 (99477), Anniversary 2024 (99478), Summer Break 2024
(99479), Giftmas 2024 (99480), Valenslimes Day 2025 (99481), Anniversary 2025
(99482), Summer Break 2025 (99483). Kept as the wiki's: Summer Break 2023's
Beach Oyster (its code tests map and scene) and Giftmas 2024's Present (its
separate Golden Gift roll is not yet read as one). Carried word for word: the
two jackpot lines (50 and 60 wheel spins), every datarow (stored 0, 44, 0,
54, 29, 43 of 44 -- one exact duplicate -- and 0). All 14 pages reading the
data were purged and render with no error, `<BAD NUMBER>` or `1 in INF`.
Pictures missing: `EquipmentHats1116` (the game's misspelt id in the
Anniversary 2025 box), `Storage Chest`, `Funny 2hr Fishy`.

Published where the game and the page differed (ruling 537): Gem chances
0.1919 for the wiki's 0.2 (the game draws 1 to 100); Anniversary 2024's Gem
bands break at 300 and 500 (wiki: 600); Giftmas 2024's Golden Gift gives
Cosmic Time Candy where the wiki listed six rings and four nametags (the code
overrides that part of the oyster roll it shares); Summer Break 2025's Golden
Oyster pays 3, 2 or 1 Event Points (wiki: a 16-row table); Valenslimes Day
2025's Choco Box has the Giant Rose Card (wiki: Valentslime Card); Summer
Break 2024's Golden Oyster rolls the 72 HR Time Candy (wiki: 12 HR).
Falloween 2023 is not drawn: its Treat's code computes one prize.

## Ruling of 2026-10-02 (after the events write)

**545. A normalising pass lets every code fact read the pre-2023 output.** The
53 captures from `2021-04-02` to `2023-01-30` come from the game's earlier
compiler (unminified, 40 to 51 MB); from `2023-02-11` the bundle is minified
(16 MB) and every code fact is written for that. Laid side by side (the
`Xmas2021` branch in `2021-12-31` and `2023-02-11`), the two differ in five
mechanical forms and nowhere in their logic: `setReserved`/`getReserved`
around a game attribute, the cast boilerplate around a number, `if`/`else`
blocks for `?:` and `&&` chains, `var` temporaries, and an alias of `this` in
the inventory's dispatch. W20 adds one pass that rewrites those forms before
any fact reads a pre-2023 build, for every fact, not only the boxes. Chosen
over scoping it to the box fact, and over leaving the four editions (Summer
Break 2021, Giftmas 2021, Easter 2022, iOS Release 2022) as the wiki's.

**546. No internal name is shown on the wiki (the maintainer, 2026-10-03).**
Server keys (`SummerFRlessgo`), build labels and item ids are the game's
internal names. An event shop edition carries its wiki name from
`event_editions.toml` (`Summer Break 2025`), a key the table does not name
being a recorded problem; the shop's price tooltip is drawn from that name once
W16's `Events/Shop` work merges (its published `Module:EventShop/data.json`,
99342, still shows keys and build labels). A box item whose id no item carries
is never drawn: a `[[correction]]` names the item and a note, or the box is
refused. Anniversary 2025's `EquipmentHats1116` (the game's misspelling,
corrected at 1.00e) is drawn as Goldberry with the note "This edition's code
named an item that does not exist; the game corrected it to Goldberry in
version 1.00" (the maintainer's choice over dropping the row). Written:
`Module:Events` 98647 -> 99508 (a row's note as a tooltip),
`Module:Events/data.json` 99487 -> 99509; 15 pages purged, no error, the id
on none. Giftmas 2021 was written before it: data 99476 -> 99487,
`Events/Giftmas/2021` 98789 -> 99488 (17 datarows stored).

## Rulings of 2026-10-03 (the five boxes the table could not state)

Read from each box's own build (Easter 2022 `2022-04-21`, Summer Break 2021
`2021-07-18`, iOS Release 2022 `2022-09-21`, Giftmas 2024 `O2.25`, Falloween
2023 `O1.91a`, Summer Break 2023 `O1.89`), they reduce to six mechanisms: a
rare prize whose chance moves with the count opened, an independent override
roll, monster spawns, conditions on opening the item at all, a computed family
or a conditional slice, and repeat counts.

**547. A rare prize whose chance moves with the count is a line and a small
table.** The line states the rule from the code; the table gives the chance at
real counts. Bunny Ears (Easter 2022): on every 5th egg opened while fewer than
1,000, and on 1 in 3,000 others, 19 in max(500 - 3 x eggs opened, 1); certain
from the 165th; getting them adds 1,000 to eggs opened. The same shape: Summer
Shell (Summer Break 2021, 1 in max(400 - 2n, 50), 1 in 4,000 otherwise) and
Apple Launch Hat (iOS Release 2022, 9 in max(400 - 2n, 30), 1 in 1,000
otherwise). Chosen over a line only and over a row with a tooltip.

**548. An independent override roll is a line, and the table is at its true
chances.** Giftmas 2024's Present: "1 in 100 Presents become a Golden Gift
instead"; every other row is scaled to the other 99 in 100. Chosen over an
unscaled table.

**549. A spawning item shows its spawn table, the spawned monster's HP and EXP
as the code computes them from the character's level, and when it cannot be
opened.** An unlabelled condition (`NONdummies[46]` on Summer Break 2023's
oyster) is left off the page; the developer list already asks it, among
the save slots its sweep finds (`NONdummies` 46). Chosen over the
spawn table alone.

**550. Repeated gems read times x amount** ("10 x 1,000", "3 x 2-10",
"2-4 x 1"), as the game gives them. Chosen over the total.

**551. A wiki line the game's rule restates is dropped (the maintainer,
2026-10-03).** Three lines said what a drawn rule now states from the code:
Easter 2022's "Bunny Ears are calculated separately…" note, the iOS Release
"1 in 30 (3.33%) chance for Apple Launch Hat" line (the game: 2.31% on the 5th
box to 30% on the 200th, every 5th box), and its Gem Envelope footnote "These
are given a range because…", written for the old table that now reads
"10 x 1,000". Chosen over keeping them word for word. A wiki line the drawing
does not restate is carried: Giftmas 2024's note that the Nametag sets opened
Presents to 1,500 stays, word for word, under the Present.

## Written (2026-10-03)

**552. The five boxes are drawn (the maintainer's go, 2026-10-03).**
`Module:Events` 99508 -> 99517 (the lines of rulings 547 to 550, a spawn
table, a box with no ordinary row drawing none), `Module:Events/data.json`
99509 -> 99518 (19 editions: Summer Break 2021, Easter 2022, iOS Release 2022
and Falloween 2023 added; Giftmas 2024's Present and Summer Break 2023's Beach
Oyster read; four rows of chance 0 dropped from Summer Break 2023's cooler,
Summer Break 2026's cooler and Giftmas 2024's Golden Gift). Six pages, each
built on its live text, guarded by its revision and read back equal:
`Events/Summer Break/2021` 98799 -> 99519, `Events/Easter/2022` 98809 ->
99520, `Events/iOS Release` 81646 -> 99521 (its last edit, by Kiokurashi on
2025-02-12, only replaced `{{CraftReq}}` with `{{ItemDisplay}}`; 14 of 14
datarows kept), `Events/Falloween/2023` 98812 -> 99522, `Events/Giftmas/2024`
99480 -> 99523 (54 of 54 datarows kept), `Events/Summer Break/2023` 99477 ->
99524. All 19 pages reading the data were purged and render with no error,
`<BAD NUMBER>`, `1 in INF` or internal id. Kept as the wiki's: the three
Beach Oyster tables of Summer Break 2021, whose spawn count, monster and pearl
the 2021 code ties in one branch the reader does not separate. Pictures still
missing on pages this write did not change: Storage Chest, Funny 2hr Fishy,
Funny 2hr Feather, Skeleton Key and 16 others on the 2025 and 2026 editions.

**553. Fourteen event pictures uploaded (the maintainer's go, 2026-10-03).**
With `wiki-files --version 1.22`, each checked by SHA-1 against the wiki
first and named as the wiki names its items: Blonde Hairpiece, Native
Headdress, Starry Hairpins, IdleOn 5th Anniversary Card, Skeleton Key, Sun
Hat, Lovely Top Hat, Polkadot Beanie, Luckulyte Card, Potluck Card, Fudd Hat,
and three nametags whose asset was named by hand (All That Glitters
`EquipmentNametag41`, Singed `EquipmentNametag42`, Sweet Chocolate
`EquipmentNametag32`). Not uploaded, the wiki holding the same picture under
another name: Storage Chest (`More Storage.png`, pixel-equal to
`EventShopBuy10`), Another Page (`Extra Page.png`, `EventShopBuy17`), Funny
2hr Feather and Funny 2hr Fishy (`2 Hours Of Feathers.png`, `2 Hours Of
Fish.png`, the same bytes). No game asset: the three edition banners
(5th Anniversary Celebration, Valenslimes day 2026, Goldrush 2026). Summer
Break 2026 has no missing picture after the purge.

**554. A picture the wiki holds under another name is a file redirect (the
maintainer, 2026-10-03).** Four were written: `File:Storage Chest.png` ->
`More Storage.png`, `File:Another Page.png` -> `Extra Page.png` (the game
renamed those shop slots; each picture is pixel-equal to `EventShopBuy10` and
`EventShopBuy17`), `File:Funny 2hr Feather.png` -> `2 Hours Of Feathers.png`,
`File:Funny 2hr Fishy.png` -> `2 Hours Of Fish.png` (the same bytes). Chosen
over a name-to-picture table in `Module:Events`. The three edition banners
(5th Anniversary Celebration, Valenslimes day 2026, Goldrush 2026) have no
game asset and stay red (the maintainer's call).

**555. A box that spawns and gives is three tables (the maintainer's go,
2026-10-03).** The 2021 Beach Oyster rolls how many monsters spawn (1 to 3),
which, once per monster, and a pearl, independently; its leaves are every
combination. The roll reader states a spawning loop's count
(`RollOutcome.spawn_count`); where every combination's chance is the product
of its parts', the box is drawn as which monster, how many and the item, and
otherwise refused. Re-read with and without the loop rule, the 19 edition
builds differ in that box only. Written: `Module:Events` 99517 -> 99557
(`part=drops|spawns|number` draws one table; every other page renders as
before), `Module:Events/data.json` 99518 -> 99558 (Summer Break 2021 only),
`Events/Summer Break/2021` 99519 -> 99559, its three tables under their own
headings. Published where the game and the page differed (ruling 537): Mr
Blueberry 37% and Plasti Doug 63% (wiki 38/62); 1, 2 or 3 monsters at 63.6%,
26.3%, 10.1% (wiki 64/26/10); Black, Shiny, Stained, Aqua Pearl at 5.05%,
24.2%, 40.4%, 30.3% (wiki 6/24/40/30). All 19 pages purged, no error.
Before the data was rebuilt, twelve edition builds' code facts were
re-extracted (they predated the box rules); the published data was unchanged
by it.

**556. Chancedisplay stays; Funny 2hr Feather has its page (the maintainer,
2026-10-03).** `{{Chancedisplay}}` already reads `1 in` and the number as
`{{Numdisplay}}` writes it (`1 in 200 K`), the percentage on hover; kept as it
is. `Funny 2hr Feather` (`GemP37`, a usable) had its data on the wiki and no
page: created with the item skeleton `Funny 2hr Fishy` carries (ItemInfobox,
ItemSources, ItemRecipe, ItemSections, ItemUsedIn), no error. The event pages
now link no missing page; their only red links are the three banners.

## Rulings of 2026-10-03 (item sources from what W20 found)

**557. Event boxes, Limited Specials, event minigames, item uses and random
event bosses are item sources (the maintainer).** `ItemSourceRepo` takes them
as routes: `TimelySourceRepo` (boxes, minigames, Limited Specials),
`ItemUseOutcomeRepo` and `RandomEventRewardRepo`, each with an entry in
`item_routes.toml` and its own `SourceKind`.

**558. A named route replaces what it now states (the maintainer).** A code
grant compiled into the behaviour the route reads -- the inventory's
(`scripts.ActorEvents_38`) for a box or an item use, the event screen's
(`scripts.ActorEvents_670`) for a minigame -- is left out where the route gives
the item. A `custom_sources.toml` entry is removed where every item it lists
has a source naming the same box, the same item used, or an edition of the same
event: Summer Cooler, Guild Giftbox, Beach Oyster, Giftmas Event, Valenslimes
Day Event, Easter Event, Summer Break Event. 2021 Giftmas Box keeps the three
items the game's 2021 box does not give (FoodEvent6 to 8); Choco Box and
Giftmas Box describe editions no build holds and stay. Chosen over adding the
routes beside both.

**559. Every edition is a source, and one the current build no longer gives
says so (the maintainer).** `TimelySourceRepo` reads each edition of
`event_editions.toml` from the build that ran it, out of a third history file,
`exported/history/event_prizes.json` (each capture's box tables and live
minigame tiers; a box unchanged from the record before is written as the same,
367 KB for 220 captures). A row carries the editions or periods it ran in
(`when`) and whether the current build still gives the item that way
(`available`): the box still gives it, the minigame still pays it, the current
lineup still sells it. Chosen over the current build only.

**560. Box folding is a repository (the maintainer's sign-off).**
`EventBoxTableRepo` folds each box's leaves (`repos/misc/event_box_fold.py`,
`event_box_rules.py`, `event_box_counts.py`, moved from the wiki layer), ids
only; the event pages and the history both read it. `Module:Events/data.json`
is unchanged in meaning.

## Written (2026-10-03, item sources)

**561. The new sources are live (the maintainer's go).**
`Template:ItemSourceStore` 99115 -> 99651 -> 99655 declares `RanIn` (the
editions or periods, from the `when` parameter; `When` is an SQL keyword, the
maintainer's catch) and `Gone`; `Module:ItemSource` 99116 -> 99652 stores them;
`Module:ItemSource/data.json` 99177 -> 99653 (5,846 -> 6,367 rows, 93 items with
a first published source; the Skull Shop rows move with main's Killroy work,
merged before). The table was recreated with `action=cargorecreatetables` (the
maintainer's choice, after Recreate data from the special page left the old
columns). With the two columns, 2,000 rows no longer expand -- the request
dies at once with an empty answer -- and 1,500 do: `Data:ItemSource 1` to `4`
re-sliced at 1,500 and `Data:ItemSource 5` created for row 6,001 on; 6,367
rows stored. `Module:ItemSources` 99119 -> 99663: labels for the five kinds,
box, item-used and boss names linked, the editions or periods and "no longer
available" after a source's name, a chance drawn for any row with one, and a
list's limited flag for the timely kinds; the draft rendered on eight items at
`Module:ItemSources/sandbox` first, with no error. Every page using the module
was purged.

**562. Events/Shop is W20's and drawn from the game (the maintainer,
2026-10-03).** W16 handed the page over (`a9a66872`) with its draft on the
sandbox, whose Source column was 44 notes (12 upgrades had none, 26 notes
missed editions) and whose price tooltip showed build labels and server keys.
W20 took the code from W16's branch at `8fbbf006` and W16 was asked to drop it
from its branch. `Module:EventShop/data.json` 99342 -> 99957 lists every
edition that sold each upgrade by the wiki's edition name and year, with its
price and name there; `Module:EventShop` 99343 -> 99958 draws the Source
column (each edition linked to its page, "(as More Storage)" where the name
differed) and the earlier prices on hover; `Data:Event Shop Notes` 99344 ->
99956 loses the 44 source notes and keeps the two "Works like Sacred Methods
Pack" lines, the Tiny Cog Twins description and two picture names.
`Events/Shop` 93674 -> 99959 keeps its intro and draws all 56 upgrades: 15 the
article lacked, More Storage as Storage Chest's earlier name, twelve prices at
the current build's with the old ones on hover (Higgs Boson's 200 has no
edition behind it: 150 in every one), the game's descriptions (the links to
The Tome and Equinox Valley dropped). No error, internal name, missing
picture or red link.
