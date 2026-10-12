# Task W40 — Gaming speed and evolution bonus lists, and Lab jewel and chip links

**Model:** Opus · **Size:** S · **Touches:** `StatBonusRepo` and `core/bonuses/` (two new stats), `Module:Bonuses/data.json`, the Gaming article's bonus tabs, `wiki/Module_ItemUsedIn.lua`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**


**Starts after W34 merges** (the maintainer, 2026-10-06): a subject this task
writes or changes follows W34's final form in `idleonwikibot/subjects/`. W34's
direction changed on 2026-10-07: the data page keeps data only, and the layout
lives in `Module:<Subject>`, generated once by the bot and then the wiki's
(`Module:GameTable` a library). Read W34's decisions and `Help:Bot Data/Modules`
when it merges, and merge `main` first.

**Facts and repositories use Task 21's pattern** (merged 2026-10-06): a new
fact is one declaration in `idleonwikibot/facts/<system>/` (`name`, `at=`,
`read=`, `gives=`), found automatically; a repository reads it with
`self.fact(DECL)`, `self.rule(DECL, key)` or `self.rules(DECL)`; a class built
only from facts and rules is named `…Facts` (`renamed.toml` records a rename).
`docs/adding-a-data-type.md` has the worked example; try one fact with
`extract --version 1.22 --facts-only --only <fact>`.

**A new fact is declared as a shape first** (Task 25, merged 2026-10-07): a
JavaScript pattern with typed `$holes`, anchored on a string, block or name and
matched once on the canonical tree; `Pieces` reads several patterns into one
record, `Chain` runs a threshold chain. Draw the code with
`/capture?find=<a string>` in the app, click the pieces, name the holes and
save (it writes the declaration and its test); `/facts` shows a fact's value
over every archived build after `facts-history`. A hand reader is the fallback
where no shape fits. `docs/adding-a-data-type.md` ("Shapes") describes both.

## Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 3)",
two items added 2026-10-06 by tomxc. Quoted as given.

> Under Gaming Bonuses, add two more bonus tables: Gaming Speed (how often a
> sprout grows), Gaming Evolution Chance (for Gaming sprouts to evolve to the
> next tier/stage)
>
> For all "what item is used in" sources that are Lab jewels or chips, include
> a link to the correct page and the image of the jewel or chip

## What there is, measured 2026-10-06

- **`Module:Bonuses/data.json`** (W32, merged) holds 147 stat lists drawn from
  the game's stat formulas; for Gaming it has "Gaming Bits" and "Gaming EXP",
  and nothing for sprout growth speed or evolution chance. The Gaming article's
  bonus tabs are `{{BonusModifiers}}` lists since W32's rollout.
- **`Module:ItemUsedIn`** labels a jewel row `Jewel Spinner Purchase` and a
  chip row `Chip Repository Purchase` (`KINDS`, lines 17–18), with no link to
  the jewel or chip and no picture.

## What it builds

1. **Two new stats in `StatBonusRepo`**, read from the game's formulas the way
   W32 reads the others: how often a sprout grows (Gaming Speed) and the chance
   a sprout evolves (Gaming Evolution Chance), each with every bonus that feeds
   it and its curve.
2. **Two new tabs under Gaming Bonuses** on the Gaming article, as
   `{{BonusModifiers}}` lists of those stats.
3. **Jewel and chip rows in "Used in"** name the jewel or chip with its picture
   and link to its place on the Laboratory pages (the anchor checked against
   the live headings), the way other kinds link their source.

## Added 2026-10-07 (issue #4, tomxc)

> On `Module:Bonuses/data.json`, any entry with `system =` "Companions" and
> `page =` "Companions" needs to have both values changed to "Pets" from
> "Companions"

**Builds:** the companion bonuses' system and page named Pets, at the source
(`overrides/wiki/bonus_systems.toml` or the subject), so the data page and
every list drawing them say Pets and link the Pets page; the entries counted
before and after.

## Added 2026-10-08 (issue #4, tomxc)

> In Glimbo Bonuses, the automated data is missing the fact Dreadnaught
> Captain pet also provides a discount to the price.

> Link up Glimbo's Swap Meet (https://idleon.wiki/wiki/Glimbo%27s_Swap_Meet)
> items to display in `Module:ItemUsedIn` automatically

**Builds:** the Dreadnaught Captain pet traced into the Glimbo price formula
in `StatBonusRepo`, so the Glimbo list shows it; and Glimbo's Swap Meet trades
as "Used in" rows on the items they take, read from the game, linking the
Swap Meet page.

## Added 2026-10-12 (issue #4, tomxc), quoted in short

- Gaming, Imports: Bog Log Time Forward gets a column of the bit multiplier per highest round (Pro Log Flipper, Zuperbits).
- Gaming, Imports, King Rat of Olde row: its three upgrades (King Tokens/hr, Palette Luck multi, crown chance) with a per-level calculator; how crown-back chance and King Tokens/hr are computed (every source, the formula) and any hidden or soft caps.
- Gaming, Imports, Squirrel row: a calculator for each of the 3 acorn upgrades (bit multi, faster growth, palette luck).
- Gaming, Imports: a column of upgrade costs with a calculator for the bit cost of every Import's levels.
- `Template:Skillingbonus`: no list drawn with a heading and no rows (`/Breeding`, `/Forging`, `stat=Agility|exponly=t`, and any other); `/Sneaking` gains a Sneaking EXP list.
- `Module:Bonuses/data.json`: Winner Bonus texts starting `<x` lose the `<`.
- Hole Bonuses, Bucket Fill Rate: "Anotha One" (The Caverns) uses the Guild Bonus picture of the same name; it gets its own.

## How it runs

1. **Read-only, a stop**: the two formulas with their code lines and what feeds
   them; the jewel and chip anchors on the live pages; both drafted on the
   sandbox at 375 px and desktop.
2. **Published with the maintainer's go**.

## Coordination

W34 (subjects declared) is converting every subject and owns
`Module:GameTable`; W39 owns the trap tables and Journeyman. W43 (every game fact on a notes page from the code) traces the bonus lists'
"From the notes" rows into `StatBonusRepo` after W40 merges, so keep W40's
change to its two stats. **`StatBonusRepo`,
the Gaming bonus tabs and `Module:ItemUsedIn`'s jewel and chip rows are
W40's** until it merges; W34 converts them after. Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

## Acceptance

- Gaming Bonuses has the two tabs, each matching the game's formula.
- Every jewel and chip in "Used in" shows its picture and links to the right
  place.
- **CHECK, DON'T RECALL**: every value re-read from its source.
