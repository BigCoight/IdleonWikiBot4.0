# Item sources and used-in: how it would be built

Companion to [sources-and-uses-on-the-item-pages](sources-and-uses-on-the-item-pages.md),
which holds the survey this plan rests on. **Measured 2026-09-07. Nothing here
is built.**

The end state: the bot maintains sources and used-in from `SourceRepo` and
`UsesRepo`; editors add what the game cannot say on the item's own page; the two
never duplicate; and the ninety-odd article pages reading the present tables
keep working throughout.

## Stage 1 -- Settle the item key. Nothing else can start.

**The join we have been assuming does not hold.** Joining our items to theirs on
display name, measured:

| | |
| --- | --- |
| our items | 1,977 |
| **with no display name at all** | **90** |
| distinct display names among the rest | 1,619, so roughly 270 names are shared by more than one item |
| on the wiki, absent from `SourceRepo` | **570** |
| in `SourceRepo`, absent from the wiki | **148** |

The 570 is the number to take apart first. `ItemSources` covers four families --
Items, Cards, Stamps, Fishing -- and those last three are 433 rows that
`SourceRepo` is not expected to hold. If that accounts for them the real
shortfall is around 137; if it does not, the premise is wrong. **Check it before
believing any later count.**

Deliverable: a resolved key per item, an override file for what no route
reaches, and a report naming every unresolved one with the reason. Nothing is
published in this stage.

**Why first:** every count in every later stage is computed through this join. A
plan built on a broken key produces confident, wrong numbers.

## Stage 2 -- Decide what `Unobtainable` means

203 of the wiki's 2,041 carry it, and for those it is the whole blob. **We
cannot derive it today: not one of our 1,977 items has an empty source list.**
Of the 203, only 35 appear in `SourceRepo` at all, and we give 31 of those a
`Code` source.

So the rule is probably *"the only ways to get it are ones a player cannot
use"* -- `Code` and some of `Custom` -- rather than *"it has no sources"*. That
is a decision about kinds, and it needs the maintainer.

Deliverable: a rule, and its diff against their 203 -- ours-only, theirs-only,
agreed. **The diff is the deliverable, not the rule**: a rule that quietly
disagrees with 40 of their items is worse than no rule, because 32 pages filter
on it.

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
