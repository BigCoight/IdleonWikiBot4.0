# Items on the wiki: what we are going to do

A short read. The long version, with every measurement behind it, is
[item-implementation-plan](item-implementation-plan.md).

**Measured on 1.21 against the live wiki, 2026-09-08. Nothing is built except
the naming, and no item page has been touched.**

---

## The shape

**Eleven Cargo tables**, filled from JSON data pages the bot rewrites every run.
Every name is free on the wiki, checked against its 42 tables.

| table | rows | holds |
| --- | --- | --- |
| `ItemData` | 2,461 | the 31 scalar fields every kind draws from, plus name, slab order, obtainable |
| `ItemSourceData` | 6,284 | one row per source |
| `ItemRecipeSteps` | 3,404 | one row per recipe step |
| `ItemUses` | 1,813 | what an item is used for |
| `ItemSets` | 420 | set membership |
| `CardData` | 273 | the card block, and its drop chance |
| `StampData` | 128 | the stamp block, its `itemId` and its bonus |
| `StatueData` | 32 | the statue block and its bonus |
| `FishingToolkits` | 28 | rod and line stats |
| `GoldenFoods` | 17 | effect and amount |
| `TrapBoxes` | 11 | catch times |

**A field belongs to the table whose subject it describes.** Cargo has no
nesting -- a repository field can hold an object and a Cargo column cannot -- so
the seven nested blocks become tables. A scalar follows its kind: to that kind's
table where the kind has one, and to `ItemData` otherwise.

Flattening the seven instead would put **74 columns** on `ItemData`, each null
on 83% to 99.5% of rows, and a row would use at most 21 of them. It would also
make `bonus` mean a stamp's bonus and a statue's bonus in one column.

The first four data pages sit at 41%, 56%, 21% and 10% of the 2 MB page limit.
The seven small blocks share one.

**Five new templates, and none of the old ones change.** `{{InfoItem}}`,
`{{Usedin}}` and `{{Detrecipe}}` keep working for as long as anything calls
them.

| new | draws |
| --- | --- |
| `{{ItemInfobox}}` | the box |
| `{{ItemSections}}` | whichever of the four below the data says this item has |
| `{{ItemSources}}` `{{ItemUsedIn}}` `{{ItemRecipe}}` | callable directly, for the odd page |

---

## What an item page becomes

Two calls with the note between them, as ordinary wikitext. The infobox is
first so it floats, the prose sits where a lead paragraph belongs, and the
sections come last and **omit themselves when empty** -- which is what item
pages already do today.

### Copper Ore -- the ordinary case

**Now**

    {{InfoItem
    |type=Ore
    |hascard=yes
    |description=Smelt down 2 Ores into 1 Bar at the Forge. Smelting will take 15 Seconds...
    |sellprice=3
    |notes=
    }}
    {{detdrops/head}}
    {{detdrops|[[Dewdrop Bronze Chest]]|0.6|30}}
    |}

**After**

    {{ItemInfobox}}
    {{ItemSections}}

Two lines. Type, sell price, the drop table and its rates all come from
`ItemData` and `ItemSourceData`. The reader sees the same page; nobody retypes a
drop rate when it changes.

### 2 HR Time Candy -- all four sections

One of only **nine** items that has sources, detailed drops, used-in and a
recipe at once. The page is still two lines:

    {{ItemInfobox}}
    {{ItemSections}}

The eight `{{detdrops}}` rows and the `{{detrecipe/tab}}` block it carries today
are the bot's now.

### Red Headband -- no sections at all

**317 items are like this**: an infobox and nothing else. `{{ItemSections}}`
renders nothing, no empty headings.

    {{ItemInfobox}}
    {{ItemSections}}

### Acorn Topper -- with a note

The note is wikitext on the page, not a parameter:

    {{ItemInfobox}}
    This recipe is unlocked from the World 1
    [[Achievements#tabber-Blunder_Hills|Based Roots]] achievement.
    {{ItemSections}}

This is the change worth having. Today a note is `{{InfoItem|notes=...}}`, and
that parameter is buckling: the longest is **7,988 characters**, eight notes are
single-line `<table>` HTML because wiki table markup needs a pipe at line start,
and **not one of the 54 contains a newline**.

### Riftwalker Nametag -- one of the 63 that names the item

**1,864 of 1,927 pages carry no argument**: the title finds exactly one item.
63 do not, because a trophy or nametag replica shares the title -- 61 of them --
plus `TestObj1` and `Quest66`. Those name the item outright:

    {{ItemInfobox|EquipmentNametag1}}
    {{ItemSections|EquipmentNametag1}}

The lookup must find **exactly one** row. Nothing found means a page went blank
-- which is what a rename does, and `Pet Egg` -> `Mob Egg` is the one this game
has already produced. Two found means the page is showing another item's
numbers. Both render a visible message and a tracking category naming the
internal names to choose between, so the error says what to type.

### Flap Flops -- an item the wiki gets wrong today

`DungEquipmentShoes1` is in the Slab and sells for 175. The page called *Flap
Flops* describes `EquipmentShoes10`, which sells for 200. The Slab would link
the dungeon copy to the other item's page.

**The rule, settled 2026-09-08: where a dungeon item and an ordinary one ship
the same name, the dungeon one takes `(Dungeon)`.** So this is now `Flap Flops
(Dungeon)`, with a page of its own, and the existing page left alone. Eight
names collide that way across all 2,461 items and all eight are handled.

And because the new title is unique, the page needs no argument after all:

    {{ItemInfobox}}
    {{ItemSections}}

`Quartz Pendant (Dungeon)` is the other one this rule created. Renaming them is
what took the pages needing an argument from 65 to 63, and the Slab items
linking to another item's page from 2 to 0.

---

## The order of work

**1. `ItemData` alone.** Publish it, rebuild it, compare against `Items` field
by field on the 1,731 items both sides have. Nothing reads it. This is where
disagreements surface -- the wiki says `Wooden Spear` sells for 7 and the game
says 265, and there will be more.

**2. The Slab.** A single 604-byte page, no other consumer, so it proves
`ItemData` before anything harder reads it. The two `(Dungeon)` renames go in
first.

**3. `ItemSourceData`.** The hard one. `Obtainable` falls out of it: no source
row, counting the bot's and the editors' together, `Code` excluded.

**4. `ItemUses`, `ItemRecipeSteps` and the seven small tables.** None is joined
against and none has a consumer to keep happy; the seven share one data page.

**5. The templates**, then item pages in small batches, each batch proved by
rendering the page as it stands against the page under the new templates and
requiring no difference a reader would notice.

**5b. Move the 1,811 manual rows onto the items they describe.** None of them
sits on its own item today -- they are on 101 hub pages, 156 on Gem Shop alone.
`{{Sources/datarow}}` is store-only so moving it is invisible; `{{Usedin/datarow}}`
also *draws*, so the 118 calls on Post Office are that page's table and it has to
be converted to a query before they leave. And **688 of the 1,811 rely on
`Source` defaulting to `{{PAGENAME}}`**, so the move has to write `Source=` out
explicitly or the item becomes its own source.

**6. Retire** whatever nothing reads once the pages have moved.

Steps 1 to 4 touch no article. Nothing goes near an item page until you say the
data is right.

---

## What has to be decided, and what we cannot do yet

**The bot cannot create or edit article pages.** `handover.py` allows
`Template:`, `Module:` and `Data:` only, and that refusal is the only thing
bounding `--overwrite`. Widening it is a decision about what the bot may write.
`wiki-edit-once` already edits one named page, writes no ownership marker and
prints the diff first -- the right shape, not yet pointed at a list.

**The mainspace job is create 229 and edit 2,094.** That is the price of not
overwriting the old templates, and it is worth paying: an overwritten
`{{InfoItem}}` changes 1,689 pages the moment it is saved, with no way to move
one at a time and no way back.

**One item needs a ruling.** `TestObj1` sits at slab order 426 under the title
*Wooden Spear*, with real stats. Is it an item the Slab should list?

**Notes must be re-harvested** immediately before any page is rewritten. The
snapshot in `item-pages/` is 2,094 pages and 54 notes as of 2026-09-07 and goes
stale.

---

## The numbers

| | |
| --- | --- |
| items the game defines | 2,461 |
| items in the Slab, which is what gets a page | 1,927 |
| of those, already having a page | 1,698 |
| **pages to create** | **229** |
| red links the Slab switch *adds* | 36 (the other 191 are red on it today) |
| item pages to edit onto the new templates | 2,094 |
| pages needing the internal name as an argument | 65 |
| Slab items linking to another item's page, after the `(Dungeon)` renames | 0 |

Not a coverage gap: 2,461 against their `Items` at 1,689 looks like 772 missing
items and is not. `Items` is filled by `{{InfoItem}}` alone, so cards and stamps
have pages without being in it. Against page existence, **279 items have no page
at all** and 227 of those are in the Slab, and the two renames above bring it to 229.
