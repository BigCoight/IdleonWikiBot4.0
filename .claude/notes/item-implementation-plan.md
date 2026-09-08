# Items on the wiki: how it would be built

Companion to [sources-and-uses-on-the-item-pages](sources-and-uses-on-the-item-pages.md),
which holds the survey this plan rests on. **Measured 2026-09-07, revised
2026-09-08.**

It began as a plan for sources and used-in, which is why the survey beside it is
named that way. It is not that any more: an item page carries what an item *is*
as much as where it comes from, and the tables below cover the lot.

The end state: the bot maintains everything an item page can say -- what an item
is, where it comes from, what it is used for, what it is made of -- from
`ItemRepo` and its neighbours; editors add what the game cannot say, on the
item's own page; the two never duplicate; and the ninety-odd article pages
reading the present tables keep working throughout.

**One piece is built: naming.** Everything else here is unbuilt and no item page
has been touched.

**The plan is first, the evidence after.** Every number below was measured, and
the sections from *The drop comparison* onward are where each came from --
including the claims corrected on measurement, which are marked as such so
nobody acts on the version that was wrong.

## Naming, which is built

**Two layers, answering two questions.** Landed 2026-09-08.

`DisplayNameRepo` holds what the **game** calls a thing -- 3,258 rows across
four namespaces: items, monsters, NPCs and cards, the last filed twice because
the game says both `A0` and `CardsA0`. It is the only thing that resolves a
name; `ShippedNames` is deleted and the 27 repositories that opt in with
`names_from` all read this.

`Source.named` holds what the **wiki** calls it: the resolver's answer with
`wiki_names` applied over it, keyed by `namespace:id`. Every naming method on
the renderer goes through it, so a page and the exported data can differ without
either being wrong -- the export says `Goldfish` for both fish because that is
what the game says, and the page says `Goldfish (Dungeon)` for the copy.

**Why it had to come first.** The correction used to be written three times and
each reached a different set of readers: cards escaped `DONTFILL` in `CardRepo`,
so the item export got real names while **684 rows across four other
repositories printed the placeholder**. `ItemData` would have inherited that.

**What it settles for the tables below:**

* **Every Slab item has a title of its own.** 1,926 items, 1,926 distinct wiki
  names, no collisions. Across all 2,461 items 71 names are still shared by 191
  items, but every one of those involves a non-Slab item -- gem shop services
  (`Infinite Forge` and `Strung Jewels`, 23 apiece), trophy and nametag
  replicas, `TestObj1`, `REPLACE ME`. Exactly the things that get no page.
* **No item is unnamed**, where the base layer left 90.
* `name_conflicts` is gone, folded into `wiki_names`. Its key was the *name*, so
  it could not express any of this: one replacement served both halves of a
  collision, and `Ghost = "Ghost (Event)"` renamed both monsters called Ghost
  rather than the one that wanted it.

## The tables

**No prefix.** Our published tables carry none -- `SpelunkingShop`,
`ArcadeShop`, `Companions`, `Talents` -- and where the plain name was already
taken we used a `Data` suffix, as `NPCData` and `QuestData` do. `Items` and
`ItemSources` are taken, so that precedent covers both.

Every name below is free on the wiki today, checked.

| Table | Rows | Behind it | Replaces |
| --- | --- | --- | --- |
| `ItemData` | ~2,461 | `ItemRepo`, **keyed by internal name**, **`Name` from the renderer** | the typed `{{InfoItem}}` arguments; parallel to `Items` (1,689) |
| `ItemSourceData` | **6,284** | `SourceRepo`, one row per source | -- |
| `ItemUses` | 1,813 | `UsesRepo` | the live `{{Usedin}}` query |
| `ItemRecipeSteps` | 3,404 | `RecipeRepo.detailedRecipe.steps`, carrying the `indent` and a raw flag | `{{detrecipe}}`; totals derived from it |

About **13,960 rows**, after folding detailed drops into sources and deriving
the recipe totals.

**Four tables, not eight.** An earlier draft listed `ItemSets` (420),
`CardDropChances` (228), `Statues` (32) and `TrapBoxes` (7) beside these. They
are gone, because **all four are already on the item** -- checked on 1.21:

| would-be table | where it already is |
| --- | --- |
| `CardDropChances` | `specific.dropChance`, on all 280 `CardItem` rows |
| `Statues` | `specific.statueData`, on all 32 `StatueItem` rows |
| `TrapBoxes` | `specific.trapBox`, on all 11 `TrapBoxItem` rows |
| `ItemSets` | `Item.itemSet`, on all 420 items in a set |

`StatueRepo` is keyed `0`, `1`, `2` -- the game's own filing, not an item id --
which is what made it look like a subject of its own. The statue an item *is*
rides on `EquipmentStatues1`, and `SpecificItemRepo` already joined the two.
Publishing both would put the same numbers on the wiki twice with nothing
keeping them equal.

**So the rule is cardinality.** One row per item -> a column on `ItemData`. Many
rows per item -> its own table. That is exactly what separates the four above
from the three that remain: sources are 6,284 rows over 1,977 items, uses 1,813
over 613, recipe steps 3,404 over 410.

**And it avoids a join that would silently drop rows.** Cargo's `join on` is an
inner join, which is the trap already recorded under the Slab and the source
blob: a page joining `ItemData` to a `Statues` table would list only statues,
and an item page joining it would render nothing at all for the 2,429 items that
are not one. A column is null for those, which is what a reader should see.
`ItemData` is already wide and sparse by design -- `specific` is one of twenty
models chosen by `typeGen` -- so this is the shape it has, not a new one.

**There is no `ItemNotes` table, and that is a decision rather than an
omission.** Every other subject has one -- `CompanionNotes`, `TalentNotes`,
`TomeNotes`, `GemShopNotes`, `SpelunkingNotes` -- because those subjects are one
page showing many rows, and a note about a single companion has nowhere to live
except a table keyed to it. **An item has its own page.** Prose about Copper Ore
goes on Copper Ore, and `{{InfoItem}}` already takes a `notes=` argument.

That gives the rule for every future subject: **a notes table exists only where
the thing it describes has no page of its own.**

### New templates beside the old ones, and the item pages move

**The maintainer, 2026-09-08: do not overwrite the existing templates. Write new
ones and change the item pages to call them.** The same rule the tables already
follow, applied one level up -- `{{InfoItem}}`, `{{Usedin}}` and
`{{Detrecipe}}` are untouched and keep working for as long as anything calls
them.

Names settled at the same time, no prefix, as the tables: **`ItemInfobox`,
`ItemSources`, `ItemUsedIn`, `ItemRecipe`**, and **`ItemSections`** for the block
that draws whichever of them the data says this item has. `ItemPage` was the
name while it was one wrapper; it is two calls now, so nothing is called that.

**What it costs, measured 2026-09-08.** Not overwriting means every item page is
edited rather than none:

| template | article pages calling it |
| --- | --- |
| `Usedin` | 1,849 |
| `InfoItem` | 1,689 |
| `Detrecipe` | 411 |
| `InfoCard` | 275 |
| `InfoStamp` | 130 |

**2,094 distinct item pages.** So the mainspace job is *create 227 and edit
2,094*, not *create 227*. That is the price of leaving the old templates alone,
and it is worth paying -- an overwritten `{{InfoItem}}` changes 1,689 pages at
once with no way to move one at a time and no way back.

### An empty section is omitted, heading and all

**Which is already the convention.** `Dreadlo Ore` and `Copper Ore` do not call
`{{Usedin}}` at all; there is no empty heading anywhere on an item page. So each
part template carries its own heading and suppresses the heading with the
content.

**Emptiness is the normal case, not the exception.** Of the 1,926 items that get
a page:

| section | has it | empty on |
| --- | --- | --- |
| sources | 1,577 (81.9%) | 349 |
| used-in | 606 (31.5%) | 1,320 |
| detailed drops | 580 (30.1%) | 1,346 |
| recipe | 410 (21.3%) | 1,516 |

| sections on a page | pages |
| --- | --- |
| none -- infobox and notes only | 317 (16.5%) |
| one | 526 (27.3%) |
| two | 611 (31.7%) |
| three | 463 (24.0%) |
| **all four** | **9 (0.5%)** |

**This is the argument for letting the data decide.** Which sections a page has
is one of sixteen combinations, it is a fact the data already holds, and **it
changes with patches**. A page that called each section itself would hard-code
its combination, and an item that gained a recipe would need a hand edit before
the page showed one -- the table right and the page wrong.

### Two calls, and the note goes between them

    {{ItemInfobox}}
    Ordinary wikitext. Tables, lists, links, newlines, pipes -- all of it.
    {{ItemSections}}

**Not one wrapper**, because prose has to sit between the infobox and the
tables, and `{{InfoItem}}` shows what happens when it cannot. That template is
already a wrapper: after `</infobox>` it emits `{{{notes|}}}` and then queries
`VendorItems`, `AnvilCraft` and the rest. So a note is a template parameter
today, and the parameter is buckling:

| | |
| --- | --- |
| longest note | **7,988 characters**, on `Eternal Card Pack` |
| notes containing a table | **8**, every one written as single-line `<table>` HTML |
| notes containing a pipe | **29 of 54** |
| notes containing a newline | **0** |

Wiki table markup needs `|` at the start of a line, and inside a template
parameter that starts a new parameter -- so editors wrote HTML instead. Splitting
the call is what makes a note ordinary wikitext again.

### Keyed by the page's title, with the internal name as an override

**The maintainer, 2026-09-08.** `{{ItemInfobox}}` with no argument looks the
item up by `{{PAGENAME}}`; `{{ItemInfobox|TestObj1}}` overrides that and looks
up by internal name.

**Measured: 1,861 of 1,926 titles resolve to exactly one item.** So 96.6% of
pages carry no argument at all, and 65 carry one -- 61 of them a trophy or
nametag whose replica shares the name, plus `TestObj1`, `Quest66`,
`DungEquipmentShoes1` and `DungEquipmentPendant0`.

**It needs two guards, and without them the default is worse than no default.**

**One: the lookup must find exactly one row, and say so when it does not.**
Both failures are silent otherwise. Nothing found means a page goes blank --
which is what a rename does, and `Pet Egg` -> `Mob Egg` is the one this game has
already produced. More than one found means the page shows another item's
numbers, which is `Flap Flops` showing the shoes it copies. So the module counts
rows and renders a visible message and a tracking category for 0 or 2+, naming
the internal names to choose between: the error tells the editor exactly what to
type.

The count also moves with patches -- a new item sharing a title turns a working
zero-argument page ambiguous -- so the guard is what keeps the default safe
rather than a nicety. The bot knows which titles are ambiguous and can write the
argument on exactly those pages, and re-check every run.

**Two: query a `NameKey` column, not `Name`.** 24 item titles carry an
apostrophe, and that is not a mismatch but a **failed query**: Cargo strips
backslashes before building SQL, so an apostrophe cannot be escaped and ends the
string. `_name_key` already solves this for talents and companions by removing
them, and it is safe here -- checked across all 2,461 items, **no two names
share a key**. Use `=` rather than `LIKE` while there: no item name contains
`_` or `%` today, but those are LIKE wildcards and `LIKE` is what
`{{InfoItem}}` uses.

The infobox keeps the editorial arguments a person writes. What comes from
`ItemData` is only what the game says: type, level, stats, sell price.

Items keep two more manual halves that already exist and work:
`{{Sources/datarow}}` into `ExtraSourceData` and `{{Usedin/datarow}}` into
`UsedinExtraData`. **Those templates do not change.** Editors know them, and 102
pages already use them.

### The key is the internal name, and there is no summary table

**Measured:** a display name cannot be a key. Before the naming layer, 2,461
items carried 2,322 distinct names and 83 of those were shared by 222 items.

**Both halves of that are now fixed, and neither by this table.** `Name` is
asked of the renderer, so no item is unnamed and the wiki's own renames are
applied: 71 shared names over 191 items remain and every one involves an item
that gets no page. Within the Slab there are none at all. The key is still the
internal name -- a name that is unique today is not a key, and `Pet Egg` became
`Mob Egg` without its id moving.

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

## The execution plan

**Stage 1 -- the key and the names. Done, 2026-09-08.** The 90 unnamed items
and the shared names were the content of it, and both are answered by the naming
layer above rather than by anything in this table design. **Every join reads
`specific`, never the base layer** -- that mistake cost 195 cards in the drop
comparison -- and a name is now asked of the renderer rather than read off
either.

**Stage 2 -- `ItemData` alone, and nothing else.** It is the spine; every other
table joins to it. Publish it, rebuild it, and compare it against `Items`.
Nothing reads it yet.

**Do not read that comparison as coverage.** 2,461 of ours against their 1,689
looks like 772 items the wiki is missing, and it is not: `Items` is filled by
`{{InfoItem}}` alone, while cards use `{{InfoCard}}` and stamps `{{InfoStamp}}`.
Measured against page existence rather than against the table, 2026-09-08:

| | |
| --- | --- |
| our items whose name is not in their `Items` | 735 |
| of those, **having a page** under another infobox | **456** -- cards and stamps, almost all of it |
| of those, **having no page at all** | **279** -- 227 in the Slab, 52 outside |

So the real gap is 279 items the wiki has never written about, and the Slab
switch is what surfaces 227 of them. The rest of the difference is which
template a page happens to call.

Which also says what stage 2's comparison is *for*: not counting rows, but
checking that the 1,731 items on both sides agree field by field.

**Stage 3 -- sources.** The hard one. `ItemSourceData` alone: the summary table
an earlier draft paired with it is gone, for the reasons under *The key is the
internal name*. `Unobtainable` falls out here -- no source row, counting bot and
manual together, `Code` excluded -- as an `Obtainable` boolean on `ItemData`.

**Stage 4 -- the cheap ones, in any order.** `ItemUses` and
`ItemRecipeSteps`. Neither has a blob, neither is joined against, neither has a
consumer to keep happy. The four small tables an earlier draft put here are not
tables at all -- they are columns on `ItemData` and land with stage 2.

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

## What to build first if the plan is cut short

Stages 1 and 2. Stage 1 is done -- naming was its whole content. Stage 2
publishes `ItemData` and nothing reads it, so it is measurement too, and every
later stage is wrong without it.

Stopping after stage 4 leaves the bot's tables built, proved and unused, which
is a fine place to stop: stage 6 is where anything a reader sees changes.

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

The three were a dungeon twin of an item you can keep, grouped at the Slab's
very end -- `Plat` at 3 against `PlatD` at 1769, `Fish1` at 49 against `Fish1D`
at 1770, `Fish3` at 51 against `Fish3D` at 1771. So they could not simply be
dropped: the Slab would show **Goldfish twice**, with the same text and the same
link, the second pointing at the wrong item.

**Three was an undercount, and the method is why.** It came from scanning the
`Dungeon Evaporate` items. Scanning the *Slab* instead found **ten names shared
by twenty items** -- the three above, plus `Nomwich` (a Health Food against a
Dungeon Food), `The Crow Perch` (a Premium Helmet against a `DUNGEON` one), and
the five `Eclectic Ordeal` fisticuffs, which are a different shape again: both
halves are dungeon weapons, so `(Dungeon)` separates nothing. The game shipped
its sixth tier under the fifth's name while the power curve ran on unbroken, so
those continue the numerals instead -- VI to X.

**Done 2026-09-08**, in `wiki_names`, read by the renderer. Every page that
lists items gets the same answer.

An earlier draft called `PalmTreeD` a fourth copy, reading the `D` off its key.
It is not -- no other item is called Palm Tree Log, and `Tree7D` is the same
story. **Read the names, not the keys**, which is also how the ten were found
and the three were missed.

### The rule is Slab membership, and it replaced all of the above

**The maintainer, 2026-09-08: every item in the Slab gets a page, dungeon items
included.** That un-excludes the 120 procedurally varied dungeon weapons the
draft above spent its effort excluding, and it replaces a family list with one
condition -- `SlabOrder >= 0`.

`Dungeon Evaporate` is not a filter either; it is what the page *says* once it
exists.

**So the page-creation list is 227.** Measured against the live wiki,
2026-09-08: 1,926 Slab items hold 1,926 distinct titles -- one each, none shared
-- of which 1,699 exist and **227 do not**. That is the number of item pages
this rule has somebody create. `scratch/pages_to_create.py` prints it and writes
the list.

Of the 227: 153 are `Dung*` families across 34 of them, and 64 are elsewhere --
12 Gooey hole shapes, 7 smithing recipes, 6 Tachyons, 6 marbles, 5 dusts and a
tail.

**Only 36 of them are red links the switch adds**, because the Slab page links
every row it holds today and 191 of the 227 are already red on it. The two
numbers answer different questions and both are worth having: 227 is the page
backlog, 36 is what changes the day the table is swapped.
`scratch/slab_new_red.py` separates them.

### A head-on collision goes to the dungeon side

**The maintainer's rule, 2026-09-08: where a dungeon item and an ordinary one
ship the same name, the dungeon one takes `(Dungeon)`.** The plain name belongs
to the item you can keep.

Checked across all 2,461 items -- by `craftCategory = DUNGEON`, a `Dungeon`
type, or a `Dung` key -- **eight names collide that way**, and all eight are now
in `wiki_names`. Two were found only by this sweep, and both were pages showing
another item's numbers:

| Slab item | sells for | was titled | page describes | which sells for |
| --- | --- | --- | --- | --- |
| `DungEquipmentShoes1` | 175 | Flap Flops | `EquipmentShoes10` | 200 |
| `DungEquipmentPendant0` | 175 | Quartz Pendant | `EquipmentPendant13` | 6,500 |

Now `Flap Flops (Dungeon)` and `Quartz Pendant (Dungeon)`, so both get a page of
their own and the existing pages are left alone. **Slab items linking to another
item's page: 0.** Pages to create rises 227 -> **229**, which is those two.

**`Wooden Spear` is the ninth of the shape and takes no entry.** Its dungeon
side is three items -- `DungWeaponSword1`, `DungWeaponWand1`, `DungWeaponBow1`
-- so one suffix cannot separate them from each other, and none is in the Slab,
so none gets a page. `TestObj1` holds the plain name and the wiki's page already
describes it: level 4, weapon power 10.

**And where both sides are dungeon items the suffix says nothing** -- that is
the five `Eclectic Ordeal` fisticuffs, which continue the numerals instead.

**A shared title is not a wrong link, and assuming it was over-reported this by
a factor of two.** 64 Slab titles are also wanted by an item outside the Slab.
60 are trophy and nametag replicas, where the Slab item is the original and the
page is already about it -- confirmed on `Riftwalker Nametag`, whose infobox
says `type=Nametag` where the replica is `Replica Nametag`. Of the remaining
four, reading the pages cleared two:

* **`Strung Jewels`** is `Quest66`'s, and the page proves it: `type=Lab
  Addition`, `sellprice=2500000`, matching `Quest66` exactly. The other 22
  claimants are unwritten slots -- every `SailTr*`, every `W7item*`, ten of
  eleven `W6item*` -- which all carry this name as a default and sell for 1.
  None is in the Slab. Nothing to fix.
* **`Wooden Spear`** is `TestObj1`'s: the page says `level=4` and
  `weaponpower=10`, which is `TestObj1` and not the three dungeon weapons at
  power 7. Its `sellprice=7` matches no item in 1.21 -- ours says 265 -- so
  that is a value for stage 2's comparison to adjudicate, not a naming problem.

**The method that matters**: decide by reading the page, not by comparing
titles. `{{InfoItem}}` carries `sellprice`, `level` and `weaponpower`, and those
separate a dungeon copy from the item it copies.

These were invisible to the first collision scan, which compared Slab items only
with each other.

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

One consequence, counted rather than discovered: the page renders each row as
`[[Item]]`, so an item with no page is a red link. **36 of them are new**; 191
of the 227 our Slab would show are red on the page already. See *The rule is
Slab membership* for the working.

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

**Both things this waited on are settled.** The dungeon copies have their
`(Dungeon)` names, so the grid no longer shows Goldfish twice -- ten names over
twenty items, not the three an earlier draft counted, because reading the Slab
rather than the `D` suffix found `Nomwich`, `The Crow Perch` and the five
`Eclectic Ordeal` fisticuffs the game shipped under the previous tier's name.
And the red links are counted: **36 added**, against 191 already on the page.

**And this is the consumer to move first.** It is a single 604-byte page that
nothing else depends on, so it proves `ItemData` is right before anything harder
reads it.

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

What this does mean is that **a join on `displayName` read the base layer**,
and that is why 195 cards read as absent when our drops were compared with the
wiki's. The names were never missing; the join was one level too high.

**That whole class of mistake is closed.** There is one resolver now and no
second place to read a name from, so a future comparison asks `DisplayNameRepo`
for the game's answer or the renderer for the wiki's, and cannot accidentally
get the base layer's.

**Nothing else about the shape changes.** Parallel tables, split storing,
consumers moved one at a time, each proved by a render-diff before it moves.
Sources was the hard case -- it is the only one with a load-bearing blob under
it. Recipes and detailed drops have nothing like that.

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

