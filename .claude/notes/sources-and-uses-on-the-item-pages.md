# Sources and Used-in, on the item pages

**Measured 2026-09-07 against the live wiki and a 1.21 build.** Read-only
throughout: `cargotables`, `cargofields`, `cargoquery`, `list=search`,
`prop=revisions|transcludedin`, `action=parse`. Nothing was written.

**Not to be built yet.** The maintainer parked it with the NPC work: items,
enemies and NPCs are each large, and there is a want for an offline wiki to test
against first. This is the survey, so none of it has to be measured twice.

## What the wiki already has

**The automatic half is not on the item pages.** Four query stubs drive all of
it. `Data:SourcesGenerated\Items Table` is 109 bytes:

    {{#cargo_query:tables=Items|fields=_pageName=name
     |format=template|template=SourceCargoStore|limit=5000}}

That walks every item page and calls `{{SourceCargoStore}}`, which stores one
`ItemSources` row per item whose `SourcesList` is
`{{#invoke:SourcesQuery|Main}}`. Four stubs -- **Items, Cards, Stamps,
Fishing** -- fill all 2,041 rows. `Module:SourcesQuery` builds each from seven
feeds: smithing, normal drops, rare drops, quests, vendors, post office, custom.

So **`ItemSources` is a cache**, not a source of truth, and it is current: five
items checked against a live `SourcesQuery` call came back identical. The truth
is `NormalDropTables` (1,376), `RareDropTables` (490), `AnvilCraft` (412),
`VendorItems` (149), `PORewards` (88), `Quests` (347).

**Used-in has no cache at all.** `{{Usedin}}` is transcluded on **1,849
articles** and runs a live compound query on each.

**The manual half** is `{{Sources/datarow}}` on 64 articles feeding
`ExtraSourceData` (1,230 rows) and `{{Usedin/datarow}}` on 38 articles feeding
`UsedinExtraData` (581 rows). The first template's own documentation says it is
for "sources that aren't covered by other tables".

| Also found | |
| --- | --- |
| `item_sources` | 233 rows, lowercase, `vendor` and `post_office` only, stored from two pages, in a shape nothing else uses. A dead parallel table. |
| `ExtraSourceData` | six rows store the literal `{{{Item}}}`, all from `Gold Food Coupon` |

## What we have to put beside it

| | items | rows |
| --- | --- | --- |
| `SourceRepo` | 1,977 | **6,284** |
| `UsesRepo` | 613 | **1,813** |

Source kinds: Drop 4,153, Quest 595, Recipe 410, Code 319, Custom 305, Vendor
149, GemShop 110, PostOffice 88, and six smaller. Use kinds: Recipe 1,067,
Quest 216, Bubble 203, PostOffice 118, Vial 86, and five smaller.

Ours is structured where theirs is a rendered blob, so a bot table can be
queried, filtered and sorted per source. Theirs cannot.

## Four things that decide the design

**1. 8,097 stores will not fit on one page.** Spelunking's 250 were
comfortable; this is thirty times that and would pass MediaWiki's post-expand
limit. The wiki hit the same wall and answered with four stubs. Keep **one**
JSON data page as the truth and split only the storing --
`{{#invoke:ItemSource|store|from=1|to=1500}}` across a handful of `Data:` pages.

**2. A bot row and a manual row must never duplicate.** The maintainer's
decision. It has a consequence: the display cannot simply union the two tables.
Whatever covers a category -- Vendor, PostOffice, GemShop, Quest -- has to own
it, and the manual rows in that category have to go rather than being hidden at
render time. A hidden row is one nobody can find to delete.

**3. Every manual row is on a hub page, and the two halves move differently.**
**0 of 1,811** sit on the item they describe.

| | rows | where they are |
| --- | --- | --- |
| `ExtraSourceData` | 1,230 | Gem Shop 156, Events/Giftmas 111, Events/Anniversary 87, Alchemy 73, Obols 72 |
| `UsedinExtraData` | 581 | Post Office 118, Alchemy/Vials 84, Kazam Cauldron 63, Laboratory 43 |

`{{Sources/datarow}}` is **store-only** -- its body is a hidden span -- so
moving one changes nothing on the page it leaves. `{{Usedin/datarow}}` also
**draws a row**: it ends `{{#if:{{{1|}}}|{{Row|...}}}}`, so those 118 calls
on `Post Office` *are* the Post Office table. Moving those empties the page
unless it is converted to query the table first.

**4. Their keys are page names and ours are game references.** A monster's
registration key, a shop's map index. Our `page` field is filled only by hand,
for custom sources. So any comparison joins on display name, and the unmatched
remainder is the bulk of the noise until a name mapping exists.

## Who reads each table, which is the migration cost

New tables are not an addition: every query against an old table has to move
too. Measured by `insource:` across articles, templates, modules and Data
pages, so a page here writes the table's name in its own wikitext.

| Table | Read on | What those pages are |
| --- | --- | --- |
| `NormalDropTables` | **54** | `DropTable1`..`DropTable34`, `SuperDropTable1`..`7`, and the `Template:DropTable/*` family |
| `ItemSources` | **39** | hub articles listing items -- Storage, Obols, Resources, Mining, Fishing, Food, Statues, Breeding, Quest Items |
| `RareDropTables` | **15** | the same SuperDropTables, `Module:SourcesQuery`, `Template:RareDropTable/*` |
| `UsedinExtraData` | **5** | all templates and modules: `Module:Usedin`, `Template:Usedin`, `/datarow`, `/print`, `TypeUsedIn` |
| `ExtraSourceData` | **3** | `Module:SourcesQuery`, `Template:Sources/datarow`, and the `Fishing` article |
| `item_sources` | **1** | `Template:ItemSource`. Confirms it is dead |

**The asymmetry decides the order.** The two manual tables have eight consumers
between them and seven are templates or modules -- so replacing what feeds them
is a handful of edits, not a sweep. `ItemSources` and the drop tables are read
by ninety-odd article pages, and those are the hand-written work not to be gutted
until the bot's tables are right.

So the cheap half and the safe half are the same half: build the bot tables,
point `Module:SourcesQuery` and `Module:Usedin` at them, and leave the ninety
article pages reading exactly what they read now until they are ready to move.

## The blob is load-bearing, and this is the hard constraint

`Fisticuffs` is the example to keep. It is a LIST page, not an item page, and
it joins the base table to the cache:

    {{#cargo_query:tables=Items,ItemSources
     |join on=Items._pageName=ItemSources.Item
     |fields=... SourcesList=source ...
     |where=type="Fisticuff" AND NOT SourcesList LIKE "%Unobtainable%"

So `SourcesList` is used **twice**: shown as the source column, and filtered on.
Measured 2026-09-07: **24 pages join `Items` to `ItemSources`** and **32 filter
on the blob with `LIKE`**. `tables=Items` appears on **41 pages** in all.

**A normalised table cannot replace this**, and the failures are silent rather
than loud:

* **A join to one-row-per-source multiplies rows.** `Fisticuffs` would list
  every weapon once per source it has. No error -- just a longer table.
* **`LIKE "%Unobtainable%"` needs one text field per item.** 203 of the 2,041
  cached items carry `Unobtainable`, and for those it is the whole blob. Lose
  it and 32 pages quietly start listing items they were built to exclude.
* **Cargo's `join on` is an inner join and no item has an empty
  `SourcesList`** -- all 2,041 have a row. An item missing from a replacement
  summary table does not show up blank; it **disappears from the list page**.

So the bot has to publish **both shapes**: a per-item summary row of the same
shape as `ItemSources`, so those 24 joins and 32 filters keep working untouched,
and a normalised per-source table for anything that wants to query properly.
The summary is a rendering of the normalised one, generated, never typed.

And `Unobtainable` is a **state, not a source**. `SourceRepo` has no concept of
it today. Whatever expresses it has to be settled before the summary table is
built, because a wrong answer there is 203 items appearing on pages that spent
years excluding them.

## Two capabilities the bot does not have yet

**Creating article pages.** New enemies and NPCs need pages made, not just
templates and data. `handover.py` refuses every namespace but `Template:`,
`Module:` and `Data:`, and that refusal is the only thing bounding
`--overwrite` -- so widening it is a deliberate decision about what the bot may
write, not a flag change.

**Knowing what to null-edit.** A Cargo row is only rewritten when its storing
page is re-parsed, so publishing a data page does not refresh the tables that
read it. The bot needs the dependency the other way round: which pages store
rows derived from which data page, so a run can refresh exactly those.

**What it does NOT need is a way to do it.** Measured 2026-09-07: the wiki
exposes `action=purge` with `forcelinkupdate`, which is the null edit, and
`action=cargorecreatedata` (`template`, `table`, `offset`, `replaceOldRows`),
which is the *Create data* button. Every `Special:RecreateCargoData` the
maintainer has run by hand this far was a step the API could have taken. What
is missing is only the knowledge of which pages to name.

## Staging without an offline wiki

There is no need for one, and standing it up would cost more than it returns:
the value of a test here is that it runs against the wiki's own 42 Cargo
tables, 1,689 item pages and real modules, none of which a fresh MediaWiki has.

| Technique | What it covers |
| --- | --- |
| `action=parse` with `text=` | any wikitext against the real templates, modules and Cargo. Saves nothing |
| **TemplateSandbox** | render a REAL page as if a template or module held different code. Verified working; the saved page is untouched |
| `Module:X/sandbox` pages | Scribunto validates Lua on save, so a broken module is refused rather than published. Three silent faults in the number formatter were found this way |
| A sandbox Cargo table | declare `...Sandbox` from a sandbox store template, fill it from a slice, exercise the whole pipeline, drop it after |
| `action=cargorecreatedata` | rebuild a table without asking anybody to click anything |

What it does not cover, and what to be careful with instead: creating articles
in bulk, anything irreversible, and load. Those want a small live rehearsal on
a handful of pages rather than a second wiki.

## Reproducing the survey

`.claude/scratch/fetch_wiki_sources.py` pulls all 5,951 rows of the six tables into
`.claude/scratch/wiki_tables/`, paged 500 at a time. The dump itself is not committed:
it is a snapshot, and the script re-takes it in about a minute.
