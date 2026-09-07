# Item sources and used-in: how it would be built

Companion to [sources-and-uses-on-the-item-pages](sources-and-uses-on-the-item-pages.md),
which holds the survey this plan rests on. **Measured 2026-09-07. Nothing here
is built.**

The end state: the bot maintains sources and used-in from `SourceRepo` and
`UsesRepo`; editors add what the game cannot say on the item's own page; the two
never duplicate; and the ninety-odd article pages reading the present tables
keep working throughout.

## Stage 1 -- Settle the item key

**Measured 2026-09-07, so this stage is largely done.** `scratch/unmatched.py`
holds it.

Comparing on the raw display name gave 570 unmatched. **Normalising first --
HTML entities, both kinds of apostrophe, whitespace -- takes it to 548**; the
other 22 were punctuation rather than different items. Do that before believing
any name comparison here.

Of the 548:

| | |
| --- | --- |
| Cards | 255 |
| Stamps | 9 |
| Fishing accessories | 2 |
| **Items -- the real gap** | **282** |

So the families explain 266, not the 433 first assumed. The 282 splits again,
and the split is the useful part:

* **247 we know from `ItemRepo` but derived no source for.**
* **35 we have never heard of** -- `Anvil Tab 8`, `Liquid Nitrogen`,
  `IOU One Blue Crystal`, `Birthday Candle`. Some read like real items; worth a
  look on their own.

Still to settle: the 90 items with no display name and the ~270 names shared by
more than one item. Both need a key that is not the name.

## Stage 2 -- `Unobtainable`, and the 126 gaps behind it

**Of the 247 we derived no source for, the wiki marks 121 `Unobtainable`.** So
*"we found no source"* and *"a player cannot get it"* agree 121 times -- a
starting point for the rule, not the rule itself, because the disagreement is
the interesting half:

* **126** we found no source for, the wiki says are obtainable. **Our gaps.**
* **82** the wiki calls unobtainable, we found a source for -- 31 of them a
  `Code` source, which is the game granting itself an item.

**The 126 gaps sort by whether the wiki DERIVES its answer or was told it**, and
that is the only split that matters. An item the wiki knows because somebody
typed an `ExtraSourceData` row is not a hole in our derivation -- the game's
files do not say it, and no route will ever reach it.

| | |
| --- | --- |
| the wiki also knows it **only by hand** | **106** -- manual for good |
| the wiki **derives** it from its own tables | **20** -- ours to close |

**A first pass sorted them by the name the wiki shows and got this wrong.** By
that reading "Gem Shop 24" looked like the cheapest win, because the route
exists and yields 110 sources. It is the opposite: all 27 Gem Shop items have a
hand-written row, 27 of them written on the `Gem Shop` page itself, and none is
in `MTXinfo`. They are real-money cosmetics the game's own shop grid does not
carry. Sort by the wiki's *name* and you chase the largest pile first; sort by
whether it is derived and that pile disappears.

**The 20 that remain are not routes either.** Both were chased to the game data
and neither is there:

| Claimed route | What the game actually holds |
| --- | --- |
| **The Tome**, 7 nametags | `EquipmentNametag22`..`28` exist in `ItemRepo`, and **no repo awards them**. The five that name them -- ItemDetail, ItemSet, Asset, Bonus, SlabItemSort -- are item metadata, not sources. `TomeRepo` is the Tome's 121 scoring lines, not a reward table |
| **13 spirit and critter hats** | typed on the enemy's own page as `{{DropTable\|Wig Bandana\|0.00000034000000000000003\|1}}`. Sprout Spirit's real drops are Leafy Droplet, a card, a recipe and `DropTable29` -- and following `DropTable29` through its sub-tables yields twelve items, none of them a hat |

The float noise in that rate -- `0.00000034000000000000003` -- is the tell. A
person did not type that; a person pasted the output of a calculation done
somewhere else, and it now lives on the page as a literal.

So the answer to *"write as many routes as we can"* is that **there are none to
write here**. Against the population measured -- items the wiki sources and we
do not -- `SourceRepo` already holds everything the game's own files say. All
126 are human knowledge.

**This is not a claim that `SourceRepo` is complete.** It says nothing about the
set where both sides have a source and the two disagree, which is untouched and
is where a derivation bug would actually live. That set is the next thing worth
measuring, and a wrong source is worse than a missing one.

Deliverable stays the diff against their 203, not the rule.

## Where the two sides disagree, measured

The other half of the question: not what we are missing, but what we say that
they do not. `scratch/disagree.py` and `disagree2.py` hold it.

**1,493 items are described by both sides.** Compared on names alone, 800 look
like disagreements. **They are mostly not.** Two systematic differences of
naming account for the bulk:

* the wiki links the **hub page for a system** -- `Vendors` 134, `Obols` 72,
  `Alchemy` 65, `Gem Shop` 64, `Post Office` 47 -- where we name the particular
  map or shop;
* we write `gem shop: marvelous obol stack` where the wiki writes the tail
  alone, which put the same source on both "only ours" and "only theirs" lists.

Folding both -- a source counts as matched if its own name or its kind's hub is
among their links -- leaves **801 items fully accounted for and 657 with at
least one source unmatched**. That residue is still dominated by granularity
rather than fact: crystal monsters (carrot 75, cattle 61, crabal 60, capybara
43, candalight 34, custard 32), bosses (amarok, chaotic amarok, baba yaga,
chizoar, efaunt) and the W2/W3 chests. **We name each crystal monster; the wiki
names the shared table once.** Ours is the more specific answer, not the wrong
one.

**So this comparison cannot adjudicate by name, and no number from it should be
read as a bug count.** Settling it means comparing our drop derivation against
their drop tables on monster and item, not on rendered names -- a separate and
larger measurement.

What it does surface, both worth a decision:

**238 sources we publish that we cannot name.** The model already separates the
two reasons, which is why this is readable at all: `namedBy=Kind` means no name
was ever needed -- 410 Recipe, 15 FlurboShop, 14 AnvilProduce, 10 SkullShop, 9
Refinery, where the kind is the whole answer. `namedBy=Unnamed` means nothing
spells it out: **103 Drop, 85 Code, 50 Bundle**. The 103 drops are the ones to
look at -- a drop from a monster we could not name.

**53 items are kind `Code` and named for the weekly boss's shop**, while only 9
carry the `WeeklyShop` kind. Both are defensible -- those 53 come through
`CodeGrantRepo` with `namedBy=Handler`, so the route really is a code grant and
the handler really is that shop -- but a reader seeing `Code` will read
*unobtainable* where the truth is *a shop*. Worth settling before either kind
reaches a page.

## The drop comparison, which is the one that adjudicates

Names could not settle anything. Monster and item can, and a rate is a number
both sides computed from the same game. `scratch/drops.py`.

Direct drops only, which is the shape both sides hold -- the wiki keeps a
sub-table as its own `{{DropTable/append}}` row rather than flattening it, and
following ours through instead closed **none** of the gap, which is how that was
established rather than assumed.

**Ours 1,056 pairs, theirs 1,361, over 193 monsters both describe.**

| | |
| --- | --- |
| pairs both sides have | 369 |
| **agree on the rate to within 2%** | **368** |
| disagree | **1** -- eldritch croaker to dungeon credits, ours 0.04, theirs 0.06 |

**So where both sides describe the same drop, our number is their number.** That
is the strongest evidence yet that the derivation is sound, and it is worth
more than any of the name comparisons that preceded it.

The 660 they list and we do not decomposes, and most of it is not a gap:

| | |
| --- | --- |
| sub-table rows we keep as a reference | 209 |
| cards | 195 -- **a fault in the measurement**, not the data: card keys do not resolve through `ItemRepo`, so they read as absent |
| a currency, which we do not treat as an item | 152 |
| **something else** | **104** |

Of the 104, **57 are rarer than 1 in 100,000** -- the cosmetic shape already
traced to hand-typed rows on enemy pages. **47 are commoner and are the real
candidates**: `lava slimer` to `decomposing skull` at 1 in 8, `mutated mush` to
`dawn stopwatch` at 1 in 50, `bored to death` from five different early
monsters. Those are frequent enough that a player would notice, so they are
worth opening one at a time.

Not yet looked at: the 275 pairs we list and they do not, and the 117 monsters
only we describe.

## The weekly boss's shop, and the Special Talent Book

**Settled 2026-09-07 with the maintainer.** `Weekly Battles` is the shop:
defeating a boss difficulty gives Trophies, and the shop's stock rotates weekly.
Players buy from it, so it is not a code grant in any sense a reader would
recognise.

**Our two routes are one shop at two resolutions**, not a mis-kinding.
`WeeklySHOP` holds nine rows of `[label, cost, item, description, flag]` and
three of them name a *category* rather than an item -- `FoodG` is "100 Gold Food
of the type shown to the left", `EquipmentStatues` is "1000 Statues of the type
shown". `CodeGrantRepo` then resolves those into the 53 concrete items: 32
statues, 16 golden foods, 3 stamps, a Talent Book and a nametag. `Special Talent
Book` appears on both lists, which is what proves they are the same shop.

Three things to fix, in order of how wrong they are now:

**1. The kind.** 53 items are `Code`, which reads as *the game granted it to
itself*. They are shop purchases. `origin` already records that the route ran
through `CodeGrantRepo`, so re-kinding them `WeeklyShop` loses nothing and stops
32 wiki pages from excluding every statue and every golden food if
`Unobtainable` ever keys on `Code`.

**2. The name.** The route names each entry by the ITEM's display name, so the
shop's two talent books both came out as `Special Talent Book`. The shop's own
label -- column 0 -- is the answer: `Trophy Starbook`, `Death Starbook`,
`Gold Food`, `Statues`. What you buy is not always what you receive, and the
label is the half a reader is looking for.

**3. The Special Talent Book's quantity is an INDEX, not a count.** The
maintainer's point. The game holds five talent trees flagged `special: true` --
`Special Talent 1` to `Special Talent 5` -- and a book's quantity picks one.
Publishing it as a quantity would say *"you get 3 of these"* where the game
means *"this is the third one"*.

**Deciphered 2026-09-07 from the bundle's purchase branch.** The branch keys on
the shop's row index, and rows 5 and 6 landing on `FoodG` and
`EquipmentStatues` is what confirms the mapping rather than assuming it.

| Row | What buying it does |
| --- | --- |
| 2 `Trophy_Starbook` | grants `TalentBook1`, quantity `3655` with a rolled max level appended |
| 3 `Death_Starbook` | grants `TalentBook1`, quantity `3657` with a rolled max level appended |
| 5 `Gold_Food` | grants `FoodG` + a runtime slot, times 100 |
| 6 `Statues` | grants `EquipmentStatues` + a runtime slot, times 1000 |

So a Talent Book's quantity is **two facts glued together**: a constant naming
which book it is -- 3655 or 3657, the shop's only two -- and a max level rolled
between 4 and 100 in steps of four, which is the "random Max LV" the shop's own
description promises. Publishing it as a quantity would state a five-digit count
of books. The constant is publishable; the roll is not, being a different number
every purchase.

**The food and statue TYPE is not publishable at all.** Both come from a runtime
slot filled elsewhere, and the maintainer's note says what fills it: the world
you have reached, matching what that world's crystal mob drops. That is a
property of the save, not of the shop, so the honest published answer is the
rule and not a type -- which is what the wiki already does, by telling a reader
to look up the crystal mob for their world.

What is publishable for those two rows is what the shop guarantees regardless:
100 golden food, 1000 statues.

## Talent books want their own sources, later

**The maintainer's decision, 2026-09-07, and not to be built now.** A talent
book is not a thing you collect; it is a wrapper around a talent. *"Where does
Special Talent Book come from"* is a question with eleven answers and no use,
where *"where do I get the Trophy Star talent"* is the question a reader has.
So talent books come out of item sources and get a table of their own, keyed by
the talent rather than by the book.

Sized, so it is a known quantity when it is picked up:

| | |
| --- | --- |
| talent-book and talent-point items | 11 |
| source rows that would move | **23** -- Code 13, TaskUnlock 4, Quest 3, WeeklyShop 2, FlurboShop 1 |
| carried by `TalentBook1` alone | 11 |
| books with no sources today | 4 -- Beginner, Warrior, Archer and Wizard already show nothing |

**Low risk either way**: nothing on the wiki queries a talent book's sources, so
the mis-kinding recorded above can wait for the same piece of work rather than
being fixed on its own.

## `Unobtainable` is settled: no source row

**The maintainer's rule, 2026-09-07.** An item is unobtainable when the table
holds no source for it. No judgement about kinds, and it falls out of the data
rather than being maintained.

Two things it needs to be right about. It is counted over the **union of the
bot's rows and the editors' manual ones** -- an item with a hand-written source
is obtainable however little the game's files say -- and `Code` does not count,
because the game handing itself an item is not a way a player gets one.

Measured against the 203 the wiki marks today:

| Counting | We would mark | Agreeing with their 203 | They mark, we would not | We would mark, they do not |
| --- | --- | --- | --- | --- |
| any source at all | 238 | 168 | 35 | 70 |
| **only sources a player can use** | 262 | **185** | **18** | 77 |

Excluding `Code` is the better rule on both counts that matter: agreement rises
and the items the wiki calls unobtainable that we would not falls by half.

**The last column is not yet a disagreement.** It is counted over all 2,041
cached items, and those include Cards, Stamps and Fishing -- families
`SourceRepo` does not cover. Re-take it once the table's coverage is settled;
until then it measures scope rather than correctness.

This also depends on the weekly shop fix above. Re-kinding those 53 out of
`Code` is what makes `Code` mean what the rule assumes it means.

## The tables

**No prefix.** Our published tables carry none -- `SpelunkingShop`,
`ArcadeShop`, `Companions`, `Talents` -- and where the plain name was already
taken we used a `Data` suffix, as `NPCData` and `QuestData` do. `Items` and
`ItemSources` are taken, so that precedent covers both.

Every name below is free on the wiki today, checked.

| Table | Rows | Behind it | Replaces |
| --- | --- | --- | --- |
| `ItemData` | ~2,461 | `ItemRepo`, **keyed by internal name**, names from `specific` | the typed `{{InfoItem}}` arguments; parallel to `Items` (1,689) |
| `ItemSourceData` | **6,284** | `SourceRepo`, one row per source | -- |
| `ItemUses` | 1,813 | `UsesRepo` | the live `{{Usedin}}` query |
| `ItemRecipeSteps` | 3,404 | `RecipeRepo.detailedRecipe.steps`, carrying the `indent` and a raw flag | `{{detrecipe}}`; totals derived from it |
| `ItemSets` | 420 | `ItemSetRepo` | -- |
| `CardDropChances` | 228 | `CardDropChanceRepo` | -- |
| `Statues`, `TrapBoxes` | 32, 7 | their repos | -- |

About **14,400 rows**, after folding detailed drops into sources and deriving
the recipe totals.

**There is no `ItemNotes` table, and that is a decision rather than an
omission.** Every other subject has one -- `CompanionNotes`, `TalentNotes`,
`TomeNotes`, `GemShopNotes`, `SpelunkingNotes` -- because those subjects are one
page showing many rows, and a note about a single companion has nowhere to live
except a table keyed to it. **An item has its own page.** Prose about Copper Ore
goes on Copper Ore, and `{{InfoItem}}` already takes a `notes=` argument.

That gives the rule for every future subject: **a notes table exists only where
the thing it describes has no page of its own.**

It also settles what `{{InfoItem}}` becomes. The page keeps calling it, and the
call keeps the editorial arguments -- `notes`, and anything else a person
writes. What moves into `ItemData` is only what the game says: type, level,
stats, sell price. The infobox reads one and is handed the other.

Items keep two more manual halves that already exist and work:
`{{Sources/datarow}}` into `ExtraSourceData` and `{{Usedin/datarow}}` into
`UsedinExtraData`. **Those templates do not change.** Editors know them, and 102
pages already use them.

### The key is the internal name, and there is no summary table

**Measured:** 2,461 items carry only 2,322 distinct display names. **83 names
are shared by 222 items** -- `Strung Jewels` and `Infinite Forge` twenty-three
times each, `Marvelous Obol Stack` six, `Wooden Spear` four, `Platinum Ore` two.
A display name cannot be a key.

Taking names from `specific` fixes the other half at the same time: **no item is
left unnamed**, where the base layer left 90.

**And that removes `ItemSourceSummary`.** It only ever existed so the wiki's
present queries -- `join on=Items._pageName=ItemSources.Item` -- would keep
working untouched. Two things make it unnecessary:

* Those joins are **on the page name**, so a table keyed by internal name does
  not serve them anyway without carrying a second key. The drop-in was never as
  drop-in as it looked.
* Under parallel tables **every consumer is rewritten when it moves**, and a
  rewritten one can read the normalised table through a module -- which is how
  `{{Usedin}}` already works across 1,849 pages. The summary was scaffolding for
  a swap we are not doing.

The one thing the blob was uniquely needed for was
`WHERE NOT SourcesList LIKE "%Unobtainable%"`, on 32 pages. That becomes an
**`Obtainable` boolean on `ItemData`**, which is better than matching a
substring against rendered wikitext: it is a field with a meaning, and the rule
behind it is already settled -- no source row, bot or manual, `Code` excluded.

So a denormalised blob that had to be regenerated whenever a source changed,
and could drift from the table under it, is gone. One less table and one less
thing to keep true.

## Which items deserve a page, and which must never get one

**Measured 2026-09-07 against the wiki itself** -- asking which titles exist,
rather than inferring from a Cargo table, because stamps and cards have pages
without being in `Items`.

**2,085 of our 2,322 distinct item names are already pages.** 274 items, under
237 names, are not -- and they are systematic families rather than scattered
gaps:

| | |
| --- | --- |
| dungeon weapons, procedurally varied | **120** |
| dungeon, other | 38 |
| resources with no page anywhere -- see below | 31 |
| gem shop services, which are not items | 26 |
| recipe scrolls | 7 |
| everything else | 52 |

**The 31 are not junk, and grouping them with the dungeon weapons was wrong.**
They are current resources that simply have no pages:

| Keys | Items | Where they stand |
| --- | --- | --- |
| `Tach0`-`5` | Singulon, Doubulon, Verdon, Bludon, Massivon, Aurion | mentioned on 15 pages, no page of their own and no hub page |
| `Dust0`-`4` | Stardust, Moondust, Solardust, Cooldust, Novadust | mentioned on 19 pages, same |
| `HoleGshape0`-`11` | the Gooey and Quartz shapes | the `Hole` page exists; these do not |
| `RGshard0`-`7` | Leafy, Sandy, Frosty, Sparkly, Toasty, Wispy, Briny and NoNotYety Marble | **on no page at all** |

The marbles are the sharp end: `Marble Drop Rate` is arcade shop bonus 72, the
newest row in that table, so this is live content the wiki has not caught up
with. `NoNotYety Marble` reads as the developer's own placeholder for one not
yet released, and wants excluding on that basis rather than because of its
family.

So the genuine page-creation list is nearer **sixty than thirty**, and these 31
are the better half of it: they are named, they are referenced from other
pages, and a reader following a link to `Singulon` today finds nothing.

That last group of 52 is itself half junk: eight rows named `FILLER`, four `Filler`,
one `Filler bc I messed up`, plus `ERROR`, `Error Item` and `Garbage`. What
survives is perhaps thirty genuine items -- `Arctic Furcoat`, `Clam Pearl`,
`Fudd Hat`, `Crystal Cuttlefish Card`.

### The game marks what never enters your inventory -- and that is a note, not an exclusion

`ItemDetailRepo.Type` carries **`Dungeon Evaporate` on 52 items**. The
maintainer confirms what it means: those never go into your inventory. Every one
of the Tachyons, the Dusts and the Hole shapes carries it -- 23 of 23.

**But it does not mean "a dungeon item".** `Prisma Bubble` and `Rift Tear` carry
it and belong to other systems entirely. So the mark answers one question only,
and answers it well: it is the source of a **note on the page** saying the thing
never reaches your bag. Whether an item deserves a page at all is a separate
judgement the data does not carry.

**`Royal Usable` is a different thing and not this.** The eight Marbles carry
it and they *do* go into your inventory, so they are ordinary items needing no
note. An earlier draft grouped the two marks together; that was wrong.

The 52 marked items, by family:

| | |
| --- | --- |
| resources, confirmed: Hole shapes 12, Tachyons 6, Dusts 5 | **page, with the note** |
| `Fish1D`, `Fish3D`, `PlatD`, `PalmTreeD` -- dungeon copies of Goldfish, Jellyfish, Platinum Ore, Palm Tree Log | **no page**; the name already belongs to the real item |
| `Quest*` -- Skull Coin, Meat Cube, Sand Pile, Buried Treasure, Coin, Shovel, Temple Torch, Skull, and also Prisma Bubble and Rift Tear | **mixed, needs deciding** |
| `Genetic*` gene spirals 4, `Bone*` 4, `ClamPearl*` 2, `Island*` 2, `Tree`, `Dung`, `WWcoin` | **needs deciding** |

**The Slab does not help, and it was worth testing.** `ItemRepo.slabOrder` is
the game's own collection list, so membership looked like it should mean *a
real item you can hold*. Measured: **52 of 52** `Dungeon Evaporate` items are in
the Slab, and 120 of 123 dungeon weapons -- a thing can be registered there and
still evaporate from your bag. The other direction is no better: of the 534
items outside the Slab, **449 of 470 names already have pages**, those being
cards and nametag and trophy replicas.

Its one decisive use is **gem shop services, 2 of 37**, which confirms from the
game's own data what `PLACEHOLDER_IDS` asserts by hand.

**The maintainer's decision: give every evaporating item a page.** There is no
harm in it, provided no two pages want the same title. Checked, and the
clashes are almost none:

| | |
| --- | --- |
| unique name, no page yet -- safe to create | **41** |
| a page already exists, so nothing to create | **8** -- Buried Treasure, Coin, Meat Cube, Palm Tree Log, Sand Pile, Shovel, Skull Coin, Temple Torch |
| **shares a name with another item** | **3** |

The three are one shape, a dungeon twin of an item you can keep. **All three
are in the Slab**, and the game groups them at its very end:

| | the item | its twin |
| --- | --- | --- |
| Platinum Ore | `Plat`, position 3 | `PlatD`, **1769** |
| Goldfish | `Fish1`, position 49 | `Fish1D`, **1770** |
| Jellyfish | `Fish3`, position 51 | `Fish3D`, **1771** |

So they cannot simply be dropped: the Slab lists all 1,927 and would show
**Goldfish twice**, at 49 and 1770, with the same text and the same link -- the
second pointing at the wrong item.

**The twin is named `<name> (Dungeon)`.** That is a display-name decision and
belongs in the naming layer beside `CardRepo`'s work, not a patch in the Slab
template: every page that lists items has the same duplicate otherwise, and one
fix in one place serves them all.

An earlier draft called `PalmTreeD` a fourth copy, reading the `D` off its key.
It is not -- no other item is called Palm Tree Log. **Read the names, not the
keys.**

So the filters shrink to: the key family for procedurally varied rows, three
named twins, and a person for whatever is genuinely unreleased.

 the key
family for procedurally varied rows, the dungeon copies by their shared name,
and a person for the rest. `Dungeon Evaporate` is not one of them -- it is what
the page says once it exists.

**The exclusion cannot be by name alone.** `placeholder_names()`
catches 12 of these 274, because it matches names like `FILLER` and the real
offenders are named perfectly sensibly -- a procedurally varied dungeon weapon
has a plausible name and no reason to exist as a page. The rule wants
`DungWeapon*` and the gem shop's service prefixes excluded by key, the way
`PLACEHOLDER_IDS` already excludes `GemP`, `GemQ` and `Pdaily` for the gem shop
page.

**So page creation is a small job wearing a large number.** Not 2,461 pages, nor
274: about thirty, once the families are excluded. Worth doing by hand, or worth
a list for a person to approve, rather than a bot creating pages unattended.
Which also means the namespace gate in `handover.py` need not be widened yet --
see below.

## The Slab, which `ItemData` gives for free

`The Slab` is 604 bytes: one `#cargo_query` over `SlabOrder`, ordered by its
number. **`SlabOrder` is the stalest table on the wiki** -- 1,847 rows, stored
from a single page, last edited **2023-01-20**.

`ItemRepo` already carries `slabOrder`, so the page needs no new work beyond
`ItemData`: the same query, against our table, filtered to rows that have one.

| | |
| --- | --- |
| ours | **1,927** items with a slab order |
| theirs | 1,847 rows |
| we would add | **84** |
| they have that we do not | **1** -- `Pet Egg`, at position 1631 |

**`Pet Egg` was a rename, not a loss.** The internal key is still `PetEgg` and
it sits at slab order 1710; the game now calls it **Mob Egg**. The wiki's
`SlabOrder` has said `Pet Egg` since 2023-01-20 and simply never heard.

So the Slab revamp is **84 added, 0 lost** -- purely additive, nothing
disappears.

It is also the best argument for the key we had already chosen on other
grounds: **the internal name survived a rename the display name did not.** Keyed
on the display name this would read as a deletion and an insertion rather than
one row with a new label, and the same is true of every rename to come.

**This is why `ItemData` carries every slab item, not only the ones we make
pages for.** Table coverage and page coverage are different questions: the Slab
lists all 1,927, and page creation stays the selective handful decided above.

One consequence to handle rather than discover: the page renders each row as
`[[Item]]`, so an item with no page is a red link. Adding 84 rows adds red
links unless the pages are made first or the link is made conditional on the
page existing. **Count them before the switch, not after.**

### The game renamed the player's words, not the data's

**The maintainer, 2026-09-07:** the old breeding *Pet* is now a **Mob**, and a
*Companion* is now a **Pet**. A swap, where the new name for one thing is the
old name of another.

**The game's own data did not follow.** 1.21 still ships `CompanionDB`,
`CompanionDefLANG` and `CompanionSetsInfo` for what players now call Pets, and
`PetStats`, `PetGenes`, `PetUpgradeINFO` for what they now call Mobs. Our repos
mirror those section names and are therefore right to keep them.

`PetEgg` is the pattern in one row: **internal key `PetEgg`, display name `Mob
Egg`.** The internal vocabulary is the old one; the display vocabulary is the
new one.

So the rule is a boundary rather than a rename:

* **repos and keys keep the game's internal words** -- `CompanionRepo`,
  `pet_repo.py` -- because they mirror the sections and a rename would
  disconnect them from the data they read;
* **anything a reader sees takes the new words**, which means the published
  `Companions` Cargo table and its 94 rows now describe Pets, and the wiki's
  `Pets` page now means what `Companions` holds.

That is a live inconsistency in something already published, not a hypothetical.
It wants its own task rather than riding along with the item work.

### Redesigning the Slab as a grid

**The maintainer wants the game's own shape**: an icon grid with the item's name
under each in small text, in the wiki's styling.

**A flex grid, not a table.** Cargo's `format=template` concatenates its results
with nothing between them, so a table needs a row break every N cells and Cargo
cannot count -- that is what forced Lua on the spelunking elixir grid. Flex
needs no breaks: the cells wrap themselves, and the grid reflows to whatever
width the reader has. So this needs **no module at all**, just a query and a
cell template.

One cell, prototyped and rendered:

    <div class="slab-item">[[File:NAME.png|48px|link=NAME]]<br>
    <small>[[NAME|NAME]]</small></div>

and the query behind it:

    tables=ItemData | where=SlabOrder >= 0 | order by=SlabOrder
    | format=template | template=SlabGrid/cell

**Weight is not a problem, measured rather than assumed.** A cell renders to
about 440 bytes, so all 1,927 come to roughly **0.8 MB** of HTML -- and the page
as it stands today already renders **799,975 bytes** for its 1,702 rows. Same
weight, 225 more items, so the pagination the current dynamic table uses can go.

Two things to settle before it is built, both already scoped above: the three
dungeon twins want their `(Dungeon)` names or the grid shows Goldfish twice, and
the 84 newly-listed items want their red links counted.

**And this is the consumer to move first.** It is a single 604-byte page that
nothing else depends on, so it proves `ItemData` is right before anything harder
reads it.

## The execution plan

**Stage 1 -- the key.** Mostly measured already. What is left: the 90 items with
no display name and the ~270 names shared by more than one item, both of which
want a key that is not the name. **And every join reads `specific`, never the
base layer** -- that mistake cost 195 cards in the drop comparison.

**Stage 2 -- `ItemData` alone, and nothing else.** It is the spine; every other
table joins to it. Publish it, rebuild it, and compare it against `Items` row by
row: 2,461 of ours against their 1,689. Understand every difference before a
second table exists. Nothing reads it yet.

**Stage 3 -- sources.** The hard one, and the only one with a load-bearing blob
under it. `ItemSourceData` and `ItemSourceSummary` together, because the summary
is what the 24 joins and 32 filters need. `Unobtainable` falls out here: no
source row, counting bot and manual together, `Code` excluded.

**Stage 4 -- the cheap ones, in any order.** `ItemUses`, `ItemRecipeSteps`,
`ItemSets`, `CardDropChances`, `Statues`, `TrapBoxes`. None has a blob, none is
joined against, none has a consumer to keep happy. They are the same work five
times.

**Stage 5 -- leave the manual halves alone.** No notes table; the two
`datarow` templates keep working as they are.

**Stage 6 -- move the consumers, one at a time**, cheapest first:
`Module:SourcesQuery`, then `Module:Usedin`, then the `DropTable` template
families -- eight pages, no article touched. Then the 24 joining articles, then
the rest. Each passes the render-diff gate before it moves: render as it
stands, render under TemplateSandbox against the new table, require zero
difference.

**Stage 7 -- retire** `item_sources`, the six `{{{Item}}}` rows, and whatever
nothing reads once stage 6 lands.

### Across every stage

* **One data page per table, and that is enough.** Measured 2026-09-07 on four
  data pages we already publish, from their own limit reports:

  | page | rows | nodes/row | ms/row |
  | --- | --- | --- | --- |
  | `Data:Arcade` | 73 | 43 | 0.55 |
  | `Data:Companions` | 94 | 83 | 0.74 |
  | `Data:Spelunking` | 244 | 45 | 0.53 |
  | `Data:Talents` | 681 | 63 | 0.66 |

  **Lua time binds first**, at roughly **10,600 rows** on one page. Nodes would
  allow about 16,700. **Post-expand include size is not the constraint** -- 243
  rows used 1,499 bytes of 2,097,152 -- because `p.store` builds its calls
  inside Lua instead of expanding templates, so almost nothing counts against
  it. An earlier draft of this plan said the opposite; it was wrong.

  So every table planned here fits on a page of its own. `ItemSourceData` at
  6,284 rows is the only one worth watching: about 4.1 seconds of the 7-second
  budget, leaving room for roughly 69% growth. Split it when a build gets close,
  not before. What does **not** fit is all of them together -- 14,400 rows is
  about 9.5 seconds, over the limit -- so the rule is one page per table rather
  than one page for items.

* **Build the null-edit map as the tables are built.** Which pages store rows
  derived from which data page. `purge` with `forcelinkupdate` and
  `cargorecreatedata` are both available to the bot; knowing what to name is the
  missing half.
* **No item, NPC or enemy page is edited** until the maintainer says the data is
  right. Stages 1 to 5 touch none.

### `ItemRepo` nearly subsumes `ItemDetailRepo`, and where it differs it is better

Both hold 2,461 rows on the same keys, and `ItemRepo.specific` carries almost
everything `ItemDetailRepo` does. **Two fields it never carries**: `ID` and
`levelReqToCraft`. Those are the only reason to read the second repo at all.

Where the two hold the same field with different values, `specific` is the
better answer both times:

* **`Type`, 128 items, all stamps.** `ItemDetailRepo` says `Stamp`; `specific`
  says `Skills Stamp`, `Combat Stamp` or `Misc Stamp`. The wiki queries the
  specific type -- `where=type="Fisticuff"` -- so the finer one is the one a
  page needs.
* **`displayName`, 280 items, all cards.** `ItemDetailRepo` holds `DONTFILL` --
  the game's own word for a row nobody has written -- or the raw key;
  `specific` holds the real name.

**This is the layering working, not a fault.** The maintainer's rule:
`ItemDetailRepo` is the base layer and anything we want to *do* moves to
`SpecificItemRepo`/`ItemRepo`. So `DONTFILL` at the base is right -- it is what
the game ships -- and the good name is `CardRepo`'s work, reached through
`specific`. That work is real: a card is `"{monster} Card"`, a resource node's
card is named after what it yields, and two monsters sharing a name are
disambiguated. It agrees with all 275 of the wiki's card page names.

`ItemRepo`'s own `displayName` is the base name **by configuration** --
`names_from = NameSource.ITEM` -- and `ItemRepo.build` never sets a name at all;
it assembles joins. Nothing to fix.

What this does mean is that **a join on `displayName` reads the base layer**,
and that is why 195 cards read as absent when our drops were compared with the
wiki's. The names were never missing. The join was one level too high, and any
future comparison has to take names from `specific`.

**Nothing else about the shape changes.** Parallel tables, split storing,
consumers moved one at a time, each proved by a render-diff before it moves.
Sources was the hard case -- it is the only one with a load-bearing blob under
it. Recipes and detailed drops have nothing like that.

## What an item page wants beyond sources

**The maintainer, 2026-09-07:** an item page should carry everything an item
page could have -- detailed drops, used-in, recipes, and the rest -- so each
wants a table. The repos already exported, any of which could back one:

`AnvilRepo`, `CardDropChanceRepo`, `CritterRepo`, `DetDropsRepo`,
`FishingToolkitRepo`, `ItemDetailRepo`, `ItemEquipNoteRepo`, `ItemSetRepo`,
`ObolRarityRepo`, `ObolShapeRepo`, `RecipeRepo`, `SpecificItemRepo`,
`StampBonusIndexRepo`, `StampDescriptionRepo`, `StatueRepo`,
`StorageOrderRepo`, `TrapBoxRepo`, `UsesRepo`, `VendorRepo`.

Two things carry over from everything measured above and should not be
re-learned per table: **the storing has to be split** -- sources alone are 6,284
rows and will not fit one page -- and **each new table is parallel, with its
consumers moved one at a time**. Nothing else about the shape changes.

## Stage 3 -- Two tables, both generated, both parallel to the old ones

`Module:ItemSource/data.json` is the single truth. Two tables come out of it:

* **`BotItemSources`** -- one row per source. `Item, ItemKey, Kind, SourceName,
  SourceKey, Quantity, Chance, Origin`. Queryable, sortable, filterable.
* **`BotItemSourceSummary`** -- one row per item: `Item` and one rendered text
  field, the same shape as `ItemSources`. **Generated from the first, never
  typed.**

The summary is not a convenience. 24 pages join `Items` to `ItemSources` and 32
filter it with `LIKE`; a normalised table cannot serve either, and all three
failure modes are silent -- see the survey.

**8,097 stores will not fit on one page.** Keep one JSON truth and split only
the storing: `{{#invoke:ItemSource|store|from=1|to=1500}}` across several
`Data:` pages, which is what the wiki's own four stubs do.

**They live beside the old ones, permanently, not as a temporary sandbox.** The
maintainer's shape: parallel tables, and consumers moved one at a time. Nothing
has to be right on the day it is built, because nothing reads it yet -- and a
table that is wrong is a table with no readers rather than ninety broken pages.

Built from a slice first, then whole. Verified with `action=cargorecreatedata`
and row counts, which the bot may now run itself.

## Stage 4 -- The per-consumer gate

Because the tables are parallel, this is not one big proof before one big
switch. **Each consumer moves on its own, and carries its own.** For the
consumer being moved -- `Fisticuffs` first, as the simplest of the 24 joins:

1. Render it as it stands today.
2. Render it under **TemplateSandbox** against a version reading
   `BotItemSourceSummary` instead. Nothing is saved.
3. Diff the two.

**The bar is zero difference** -- the same rows, in the same order, with the
same content. Not "looks right". A page that differs is either a bug in our
table or a real correction, and it is named as one or the other before it moves.

Two things to assert every time, because both fail silently:

* **The row count is identical.** A join to the normalised table by mistake
  multiplies rows and raises nothing.
* **Every item in `Items` has a summary row.** Cargo's `join on` is an inner
  join and all 2,041 have one today, so an item missing from ours does not
  render blank -- it disappears from the page.

Nothing is edited to run this gate. Passing it is what earns a consumer the
right to move.

## Stage 5 -- Used-in, same shape

`UsesRepo` -> `BotItemUses`, 1,813 rows, one per use. There is no cache to
match here: `{{Usedin}}` runs a live query on 1,849 articles, so the drop-in
test is against `Module:Usedin`'s output, page by page, under TemplateSandbox.

## Stage 6 -- The manual half, which is where the care goes

**No bot row and manual row may duplicate** -- the maintainer's rule. That
cannot be done at render time: a hidden row is one nobody can find to delete.
So each category is *owned*. Where the bot covers Vendor, PostOffice, GemShop
and Quest, the manual rows in those categories go.

Deliverable first: a per-category count of manual rows the bot would now cover,
so the maintainer decides what the bot owns before anything is deleted.

Then the move, and the two halves differ:

* `{{Sources/datarow}}` is **store-only** -- a hidden span. Moving a row changes
  nothing on the page it leaves. 1,230 rows off Gem Shop, the event pages,
  Alchemy, Obols.
* `{{Usedin/datarow}}` **also draws a row**. Those 118 calls on `Post Office`
  *are* the Post Office table. Each such hub page is converted to query the
  table **before** its rows move, or the page empties.

## Stage 7 -- Move the consumers, one at a time

Parallel tables make the order free, so take it cheapest-and-safest first. Each
one passes stage 4's gate before it moves, and each is a separate edit that can
be reverted on its own.

| Order | What moves | Why here |
| --- | --- | --- |
| 1 | `Module:SourcesQuery` | one page, and every article reads sources through it |
| 2 | `Module:Usedin` | one page, and 1,849 articles read uses through it |
| 3 | the `Template:DropTable/*` and `RareDropTable/*` families | templates, not articles |
| 4 | the 24 joining article pages | the first that touch hand-written work |
| 5 | the rest of the 41 on `tables=Items`, then the 54 on the drop tables | last, and only once the four above have held |

The first three are eight pages between them and no article is touched. **No
item, NPC or enemy page moves before the maintainer says the data is right.**

## Stage 8 -- Retire what is now duplicated

`item_sources`, 233 rows, one consumer, a shape nothing else uses. The six
`ExtraSourceData` rows storing a literal `{{{Item}}}`. Whatever of the old
tables nothing reads once stage 7 lands.

## Two things that cut across every stage

**Which pages to null-edit.** A Cargo row is rewritten only when its storing
page is re-parsed. `action=purge` with `forcelinkupdate` and
`action=cargorecreatedata` both exist and the bot may use them -- what is
missing is the dependency: which pages store rows derived from which data page.
Build it as the tables are built, not after, because it is the difference
between a run that lands and a run that appears to do nothing.

**Creating pages for new enemies and NPCs.** `handover.py` refuses every
namespace but `Template:`, `Module:` and `Data:`, and that refusal is the only
thing bounding `--overwrite`, since handed-over pages carry no marker. Widening
it is a decision about what the bot may write, and it wants its own task rather
than being slipped in here.

## What to build first if the plan is cut short

Stages 1 and 2. They are measurement, they publish nothing, and every later
stage is wrong without them. Stage 4 is the gate that makes the rest safe; if
there is no appetite for the whole thing, stopping after 4 leaves the bot's
tables built, proved and unused, which is a fine place to stop.
