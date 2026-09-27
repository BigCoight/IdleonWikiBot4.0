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

* **Every Slab item has a title of its own.** 1,927 items, 1,927 distinct wiki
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

**Eleven tables.** An earlier draft of this section said four, and argued that
`CardDropChances`, `Statues`, `TrapBoxes` and `ItemSets` should be columns on
`ItemData` because they are "already on the item". They are -- **in the
repository, where a field can hold an object**. Cargo has no nesting, and that
is the fact the argument missed.

**The line is not size, it is shape: a scalar is a column, a nested object is a
table.** Measured across the twenty kinds `typeGen` chooses between: 34 scalar
fields, which every kind draws from, and seven nested blocks, which Cargo cannot
store in a field at all.

| table | rows | the block | its fields |
| --- | --- | --- | --- |
| `ItemData` | 2,461 | the 31 scalars, plus name, slab order, obtainable | ~35 columns |
| `ItemSourceData` | 6,284 | `SourceRepo`, one row per source | |
| `ItemRecipeSteps` | 3,404 | `RecipeRepo`, one row per step | |
| `ItemUses` | 1,813 | `UsesRepo` | |
| `ItemSets` | 420 | `itemSet` | 4 |
| `CardData` | 273 | `cardData`, plus `dropChance` | 9 |
| `StampData` | 128 | `stampData`, plus `itemId` and `bonus` | 13 |
| `StatueData` | 32 | `statueData`, plus `bonus` | 5 |
| `FishingToolkits` | 28 | `fishingToolkit` | 9 |
| `GoldenFoods` | 17 | `goldenFoodData` | 2 |
| `TrapBoxes` | 11 | `trapBox` | 2 |

Every name is free on the wiki, checked against its 42 tables.

**The alternative is 74 columns.** Flattening the seven blocks adds 40 fields to
`ItemData`, and each is null on between 83% and 99.5% of rows -- `stampData` on
2,333 of 2,461. A row would use at most 21 of the 74. The declaration stops
being readable and a query for statues becomes a filter over 2,461 rows instead
of a table of 32.

**And the join objection does not apply.** An earlier draft argued for folding on
the grounds that Cargo's `join on` is an inner join, so an item page joining a
`StatueData` table would render nothing for the 2,429 items that are not
statues. True, and irrelevant: `{{ItemSections}}` runs **a query per section**
rather than a join, because that is what suppressing an empty section requires.
It never joins, so it never drops a row.

**The rule is not really about scalars: a field belongs to the table whose
subject it describes.** Cargo forces a nested object into a table. A scalar
follows its kind -- to that kind's table where the kind has one, and to
`ItemData` otherwise. Stated as *scalar means column* it gave the wrong answer
for three fields:

| field | non-empty on | belongs to |
| --- | --- | --- |
| `dropChance` | 227 | `CardData` -- a card's drop chance is the card's |
| `itemId` | 128 | `StampData` |
| `bonus` | 160 | `StampData` **and** `StatueData` |

`bonus` is the one that shows why. It appears on `StampItem` and `StatueItem`
and nothing else, so a single `ItemData` column would hold a stamp's bonus and a
statue's bonus under one name -- two different quantities that would then be
queried and compared as though they were one. Split across the two tables they
stop pretending to be the same field.

Five single-kind scalars stay on `ItemData` because their kind has no table and
one column does not justify inventing one: `family` and `rarity` on obols,
`reach` on weapons, `tier` on stones, `maxCharge` on skulls.

So `ItemData` carries 31 scalars, not 34. What made `CardDropChances` look like
a table of its own was `CardDropChanceRepo` existing -- and a repository is not
a table, which is the same mistake in the other direction.

**Seven tables need not be seven pipelines.** One data page can carry all seven
blocks and one `Data:` page can make seven store calls, so the cost is a handful
of small store templates and declarations rather than seven of everything.

## The pages this puts on the wiki

**Five data pages, not eleven.** A data page is JSON the bot rewrites every run;
one module reads one of them and can fill any number of tables from it, which is
what `Data:Spelunking` does for seven. So the table count and the page count are
different questions.

| data page | fills | size | of the 2 MB limit | store templates |
| --- | --- | --- | --- | --- |
| `Module:Item/data.json` | `ItemData` | 909 KB | 44% | 1 |
| `Module:ItemSource/data.json` | `ItemSourceData` | ~1,143 KB | 56% | 1 |
| `Module:ItemRecipe/data.json` | `ItemRecipeSteps` | ~419 KB | 21% | 1 |
| `Module:ItemUses/data.json` | `ItemUses` | ~197 KB | 10% | 1 |
| `Module:ItemExtras/data.json` | the seven nested blocks | 197 KB | 10% | 7 |

**`ItemData` and `ItemSourceData` cannot share a page**: 44% and 56% is 100%, so
the split is forced by size and not only by tidiness. The seven small blocks
share one because together they are 909 rows and 197 KB.

Each data page brings a `Module:X` that reads it and a `Data:X` that runs the
module. So the bot's side comes to **26 pages**: 5 data, 5 modules, 5 `Data:`,
11 store templates. Plus the five display templates -- `ItemInfobox`,
`ItemSections`, `ItemSources`, `ItemUsedIn`, `ItemRecipe` -- for **31 in all**.

**Stage 1 is four of them**: `Template:ItemDataStore`, `Module:Item`,
`Data:Item`, and `Module:Item/data.json`. The first three are written once by a
person and created by `wiki-pages`; the fourth is the bot's and is rewritten by
`wiki-data` on every run.

## The execution plan

Ten stages. **Stages 1 to 5 touch no article**, and nothing goes near an item
page until the maintainer says the data is right.

### Stage 0 -- groundwork. Done, 2026-09-11

The naming layer, which was the whole content of what an earlier draft called
stage 1: 90 items had no name and 83 names were shared, and both are answered by
`DisplayNameRepo` and the renderer rather than by anything in this table design.
**Every join reads `specific`, never the base layer** -- that mistake cost 195
cards in the drop comparison -- and a name is now asked of the renderer rather
than read off either.

With it: `main` merged in, so the branch no longer regresses `Data:Spelunking`;
and the four pieces the first upload needs -- `item_data()`, `Template:
ItemDataStore`, `Module:Item`, `Data:Item` -- written, checked against each
other by a test, and dry-run. **Nothing uploaded.**

### Stage 1 -- `ItemData` alone, and nothing else

The spine; every other table joins to it. Publish the three pages, publish the
data, recreate the table, and compare it against `Items`. **Nothing on the wiki
reads it**, so it is reversible by blanking one page.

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

### Stage 2 -- the Slab. Done, 2026-09-11

Live. The page renders **1,927 cells** across four tabs, 0 expensive parser
functions, 57% of the post-expand limit, and `Copper Ore` at slab order 0 is on
it -- which is the off-by-one reaching the wiki. 229 red page links and 79 red
images, as measured before the edit.

**One operational gap this exposed, since closed.** `wiki-data --upload`
rewrote `Module:Item/data.json` and **nothing re-stored the Cargo rows**, so a
run left the wiki serving the previous build while the JSON beside it said
otherwise -- and nothing looked wrong. `purge` with `forcelinkupdate` does not
do it on this wiki.

`wiki-data` now finishes the job: after writing a data page it asks the wiki
which `Data:` pages embed that module and null-edits each one. The storing
pages are discovered rather than listed, because items take four and a subject
that outgrows a page gains another. A run now reports them:

    wrote Module:Item/data.json
      re-stored Data:Item 1
      re-stored Data:Item 2
      re-stored Data:Item 3
      re-stored Data:Item 4

**The first consumer, and the smallest one that exists**: a 604-byte page, one
`#cargo_query`, nothing else depending on it. One article edit through
`wiki-edit-once`. It proves `ItemData` before anything harder reads it.

Costs **36 new red links** -- the other 191 of the 227 missing titles are red on
that page already -- so it does not wait on page creation.

### Stage 3 -- sources. Done, 2026-09-11

`ItemSourceData`, 6,284 rows across four storing pages, every field verified
against the data page. The summary table an earlier draft paired with it is
gone, for the reasons under *The key is the internal name*.

**`Obtainable` does not fall out here. It waits for stage 7**, and the reason is
a dependency rather than an ordering preference: the rule counts the editors'
sources as well as the bot's, and **the bot cannot see the editors' rows when it
builds a data page**. They are on the wiki, in `ExtraSourceData`.

Measured what publishing it anyway would cost, 2026-09-11:

| | |
| --- | --- |
| items the bot alone calls unobtainable | 678 |
| **of those, ones editors have already given a source** | **192** |

So a stored column would be wrong on 192 items and wrong in the damaging
direction: 32 pages filter unobtainable items out of their lists, so each of
those 192 would disappear from a list it belongs on.

Two ways out, and neither is available before stage 7. Either the bot reads
`ExtraSourceData` at build time, which makes a data page depend on the wiki's
current state -- circular, and it would publish a different answer depending on
when it ran. Or the manual rows land on the item pages in the same shape as the
bot's, and the question becomes a single-table one. The second is what stage 7
is for, so `Obtainable` belongs after it.

### Stage 4 -- uses and recipes. Done, 2026-09-11; the seven blocks remain

`ItemUses` 1,813 rows, `ItemRecipes` 410, `ItemRecipeSteps` 3,404, every field
verified against its data page. `Module:ItemRecipe` fills two tables from one
page, the way `Data:Spelunking` fills seven.

**No slicing, and that is measured.** The preprocessor's cliff is about 3,000
rows at eleven fields and scales with the *field* count rather than the row
count, so 1,813 rows at six fields and 3,814 at five fit one page each.

**Neither recipe totals nor components are stored**, because both are the steps
read differently -- the components are the steps at indent 0, the totals are the
leaf steps summed -- and that was checked on **410 of 410** rather than assumed.

**`ItemRecipes.LevelRequired` is not `ItemData.LevelReqToCraft`.** They disagree
on **267 of 410**: Boxing Gloves is 1 in the recipe and 2 on the item. Two
quantities sharing a name in the game's files, given separate columns so the
wiki does not inherit the ambiguity. **One of the two models is probably
misnamed on our side**, and that is a question for the bot rather than the wiki.

### Stage 4b -- the seven nested blocks. Done, 2026-09-11

954 rows over seven tables from one 169 KB data page, every field verified:
`ItemSets` 420, `CardData` 273, `StampData` 128, `StatueData` 32,
`FishingToolkits` 28, `GoldenFoods` 17, `TrapBoxTiers` 56.

**Seven tables, not eight, and opening the blocks is what said so.**
`trapBox.times` is a list of *objects* rather than scalars, so `List (,) of X`
cannot hold it: four to six tiers per box is a many-per-item relationship and
takes a table. Which then left the box holding nothing but `displayName` --
already `ItemData.Name` -- so **there is no `TrapBoxes` table**.

**A constant is not a column.** A stamp's material carries `quantity: -1` on all
128 and `kind: Item` on all 128. The real cost is `materialCostBase` and
`materialCostGrowth`, and -1 is the sentinel saying so, so only the material's
item is published. `scaling` became `ScalingFunc`, `ScalingX1`, `ScalingX2` --
the shape `ArcadeShop` already uses for a growth function and its arguments.

**`bonus` meant two things for the third time.** On a statue the item's `bonus`
is the sentence *Base Damage* and the block's is the number 3. Before it was a
stamp's bonus against a statue's, and a recipe's craft level against an item's.
Three collisions on names the game's files reuse, each found by checking rather
than by reading the name. **The models want a pass.**

### Stage 4 -- the remaining nine tables

`ItemUses`, `ItemRecipeSteps`, and the seven nested blocks: `ItemSets`,
`CardData`, `StampData`, `StatueData`, `FishingToolkits`, `GoldenFoods`,
`TrapBoxes`. None is joined against, none has a consumer to keep happy, and the
seven share one data page.

### Stage 5 -- the new templates

`ItemInfobox`, `ItemSections`, and the three parts. `Template:` namespace, so
the bot may already write them. **Gate:** TemplateSandbox renders a real item
page under the new templates with no difference a reader would notice.

Still no article touched.

### Item sets: the wiki's are partly editorial, and that is not a gap

**The maintainer, 2026-09-11: the sets the wiki has and the game does not are
not from the game.** So `ItemSets` is not missing them -- it holds what the game
records, and the rest is somebody's work.

Measured while comparing infoboxes:

| | ours | the wiki's |
| --- | --- | --- |
| memberships | **420** | 188 |
| sets | **51** | 19 |
| sets the wiki has and we do not | -- | 4: Godshard, Kattlekruk, Secret, Troll |
| sets where the wiki names more members | -- | 7: Marbiglass 14 against our 8, Prehistoric 15 against 8, Lustre, Magma, Void, Diabolical, Emperor |

The game's own `members` field says 8 for Marbiglass and the wiki's fourteen
include `TrapBoxSet9`, which the game does not put in that set.

**So these belong with the manual source rows, not with the bot's tables.** They
are editorial, the bot cannot derive them and must not invent them, and **moving
a page to `{{ItemInfobox}}` would drop the ones the wiki adds**. Stage 7 already
carries 1,811 manual rows onto their items; these are the same shape of problem
and want the same answer -- harvested before a page is rewritten, put back after.
Counted at the time: roughly 50 memberships across 11 sets.

### Stage 6 -- the item pages

**229 created and 1,698 edited**, in small batches, each proved by a render
diff. Two calls per page with the note between them as ordinary wikitext.

**Slab membership decides this, with two named exceptions.**
`TrophyReplica0` and `EquipmentNametagReplica0` -- *Replica Trophy* and
*Replica Nametag* -- are in no Slab and **do want a page**: they are the items
sold in shops, the ones a player buys in order to cycle through whichever
trophies or nametags they own, for cosmetics. Both pages already exist, so
neither is a creation; they are listed here so a later pass does not read the
Slab rule and delete them.

**Every replica above index 0 does not.** `TrophyReplica1`..`25` and
`EquipmentNametagReplica1`..`42` are the cosmetic entries that index-0 item
cycles through, and 67 of the 69 replicas are exactly the shared-title rivals
that made the templates look as though they needed an argument. They get no
page.

**No template needs an internal name on an item page.** 69 titles are shared,
and in 63 exactly one rival is in the Slab, in six none are, and in none are
two -- so `Module:ItemLookup` picks the Slab member and every call on every one
of the 1,927 pages can be bare. The earlier claim that 63 pages would need the
argument was mine and was wrong: it came from resolving on the title alone,
which this file had already said was not enough.

**This is the stage that needs a decision that has not been taken**:
`handover.py` allows `Template:`, `Module:` and `Data:` only, and that refusal
is the only thing bounding `--overwrite`. `wiki-edit-once` is the right shape --
one named page, no ownership marker, the diff shown first -- and is not yet
pointed at a list.

### Stage 7 -- the manual rows, onto the items they describe

The maintainer, 2026-09-11. **1,811 rows, and not one of them sits on its own
item**: 1,230 `{{Sources/datarow}}` calls across 63 hub pages and 581
`{{Usedin/datarow}}` across 38. Gem Shop holds 156, Events/Giftmas 111, Post
Office 118, Alchemy/Vials 84.

**The two halves move differently, and the difference is in the templates.**

`{{Sources/datarow}}` is **store-only** -- its whole body is a hidden span
around `#cargo_store` -- so moving a call changes nothing on the page it leaves.

`{{Usedin/datarow}}` **stores and draws**. It ends
`{{#if:{{{1|}}}|{{Row|...}}}}`, so the 118 calls on `Post Office` *are* the Post
Office table. Moving those empties the page unless it is first converted to
query `UsedinExtraData` for what it used to draw itself.

**The trap: both templates default `Source` to `{{PAGENAME}}`.** A row written
on `Gem Shop` and left blank stores `Gem Shop`, and the same row moved to
`Amarok Slab` would silently store `Amarok Slab` -- the item as its own source.
Measured 2026-09-11:

| | rows relying on the default |
| --- | --- |
| `ExtraSourceData` | **630 of 1,230** |
| `UsedinExtraData` | **58 of 581** |

So **688 rows must have `Source=` written out explicitly as part of the move**,
and the bot can do it: the value it has to write is the one already stored.

Order, then: read the stored rows, rewrite each call with `Source=` and `Link=`
explicit, place it on the item's page, and only then delete it from the hub --
and for a `Usedin` hub, convert the page to a query before removing anything it
draws.

### Stage 8 -- move the consumers, one at a time

Cheapest first: `Module:SourcesQuery`, then `Module:Usedin`, then the
`DropTable` template families -- eight pages, no article touched. Then the 24
joining articles, then the rest. Each passes the render-diff gate before it
moves: render as it stands, render under TemplateSandbox against the new table,
require zero difference.

### Stage 9 -- retire

`item_sources`, the six `{{{Item}}}` rows, and whatever nothing reads once
stage 8 lands.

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

**So the page-creation list is 229.** Measured against the live wiki,
2026-09-11: 1,927 Slab items hold 1,927 distinct titles -- one each, none shared
-- of which 1,698 exist and **229 do not**. That is the number of item pages
this rule has somebody create. `.claude/scratch/pages_to_create.py` prints it and writes
the list.

Of the 229: **161 are `Dung*` families** across 35 of them, and 68 are elsewhere
-- 12 Gooey hole shapes, 7 smithing recipes, 6 Tachyons, 6 marbles, 5 dusts, 4
bones, 4 gene spirals and a tail.

**The Slab holds 1,927 items, not 1,926.** Every count here said 1,926 until
2026-09-11, because the measuring scripts asked `(slab_order or -1) >= 0` and
Python reads a slab order of **0** as false -- so Copper Ore, which the game
lists first, was excluded from every one of them. The production code never had
the fault: Cargo's `SlabOrder >= 0` has no such notion. Copper Ore already has a
page, so the creation list is unaffected.

**The switch adds 177 red links, not 36.** An earlier count here said 36, got
by asking which of our red names were absent from their `SlabOrder` table. That
is not what a reader sees, and the difference is that **the page truncates
itself**: its query carries `limit=1700` against a table of 1,847 rows, so it
renders 1,702 and hides the rest. `Bandage Wraps I` is at position 1708 and has
never appeared.

Measured by parsing both, 2026-09-11:

| | renders | red page links | red images |
| --- | --- | --- | --- |
| the page today | 1,702 items | 52 | 16 |
| the grid | **1,927** | **229** | **79** |

So the switch shows **225 more items** and the extra red links are that tail
becoming visible, not junk being added. Every one of the 229 is in the
page-creation list already.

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
both sides computed from the same game. `.claude/scratch/drops.py`.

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
they do not. `.claude/scratch/disagree.py` and `disagree2.py` hold it.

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

