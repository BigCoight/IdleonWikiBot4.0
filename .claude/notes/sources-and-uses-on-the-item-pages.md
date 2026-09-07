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

## Two capabilities the bot does not have yet

**Creating article pages.** New enemies and NPCs need pages made, not just
templates and data. `handover.py` refuses every namespace but `Template:`,
`Module:` and `Data:`, and that refusal is the only thing bounding
`--overwrite` -- so widening it is a deliberate decision about what the bot may
write, not a flag change.

**Knowing what to null-edit.** A Cargo row is only rewritten when its storing
page is re-parsed, so publishing a data page does not refresh the tables that
read it -- which is why every change so far has needed a
`Special:RecreateCargoData` by hand. The bot needs the dependency the other way
round: which pages store rows derived from which data page, so it can null-edit
exactly those after a run and no others.

## Reproducing the survey

`scratch/fetch_wiki_sources.py` pulls all 5,951 rows of the six tables into
`scratch/wiki_tables/`, paged 500 at a time. The dump itself is not committed:
it is a snapshot, and the script re-takes it in about a minute.
