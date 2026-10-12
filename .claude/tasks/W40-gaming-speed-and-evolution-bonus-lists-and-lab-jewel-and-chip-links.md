# Task W40 — Bonus lists: Gaming stats and Imports, stacking and growth tags, Lab links, Glimbo and Skillingbonus fixes

**Merged 2026-10-12** (the maintainer: fewer, larger tasks): this brief now also holds W44, each below as it was written. One survey stop covers all of it; the parts may be built in any order.

**Model:** Opus · **Size:** XL · **Touches:** `StatBonusRepo` and `core/bonuses/` (two new stats), `Module:Bonuses/data.json`, the Gaming article's bonus tabs, `wiki/Module_ItemUsedIn.lua`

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


---

## Merged in: W44 — Every bonus tagged with how it stacks in each stat it feeds

**Model:** Opus · **Size:** L · **Touches:** `core/bonuses/` (the stat-formula reader), `StatBonusRepo`, `Module:Bonuses/data.json` and `Module:Bonuses` (`{{BonusModifiers}}`), the subjects and modules whose cards carry a buff type, the notes that state one today

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"notes are not a data source" rule.
**This task builds on the code facts and `StatBonusRepo`**, the work W32 merged;
it may add fields, rules and facts there.

**Starts after W40 merges** (the maintainer, 2026-10-07): W40 adds two Gaming
stats to `StatBonusRepo`, and W40 waits for W34. A subject this task writes or
changes follows W34's final form in `idleonwikibot/subjects/`: the data page
keeps data only, and the layout lives in `Module:<Subject>`, generated once by
the bot and then the wiki's (`Module:GameTable` a library). Read W34's decisions
and `Help:Bot Data/Modules` when it merges, and merge `main` first.

**Facts and repositories use Task 21's pattern**: a new fact is one declaration
in `idleonwikibot/facts/<system>/` (`name`, `at=`, `read=`, `gives=`), found
automatically; a repository reads it with `self.fact(DECL)`,
`self.rule(DECL, key)` or `self.rules(DECL)`. `docs/adding-a-data-type.md` has
the worked example.

**A new fact is declared as a shape first** (Task 25, merged 2026-10-07): a
JavaScript pattern with typed `$holes`, anchored on a string, block or name and
matched once on the canonical tree; `Pieces` reads several patterns into one
record, `Chain` runs a threshold chain. Draw the code with
`/capture?find=<a string>` in the app, click the pieces, name the holes and
save (it writes the declaration and its test); `/facts` shows a fact's value
over every archived build after `facts-history`. A hand reader is the fallback
where no shape fits. `docs/adding-a-data-type.md` ("Shapes") describes both.

### What the maintainer asked

> Id like a task to dive into the code and tag every single bonus (per level I
> guess) with a tag of additive/multiplicative or whatever it is, there may be
> more

Added the same day:

> Can we add to to the bonus task ... to tag each bonus as either liner or
> diminishing. Actually, that can be derived from what lava function is being
> used right?

Answers to the scoping round (2026-10-07):

- **The tag is per bonus per stat**: one tag for each pair of a bonus and a
  stat it feeds, read from that stat's formula. A bonus can stack one way in
  one stat and another way in the next.
- **Every kind**: added into the stat's sum; its own factor (`1 + x/100`, or
  `x`); added within a group that then multiplies the stat (the group named);
  caps, floors and overrides (`min`, `max`, a value set or replaced); powers;
  and any other shape the code holds, reported with its code line before it
  is named.
- **Shown everywhere**: on every bonus list and on the subject cards that carry
  a buff type. The maintainer: "we have to think of a smart, compact way to
  display it". The display is a stop of its own.
- **Its own task after W40**; W43 takes the tags from it for the buff-type
  notes rather than tracing them again.

### What there is, measured 2026-10-07

- **`Module:Bonuses/data.json`** (W32): 147 stats, 4,225 bonuses, 3,982
  bonus–stat pairs. 123 stats have a `percent` list (2,215 pairs) of the
  bonuses their formula multiplies by as a percentage; each stat also carries
  `rule`, `includes`, `places`, `only` and `groups`.
- **`core/bonuses/terms.py`** reads each term of a stat formula from the parse
  tree. `_in_percent` already tells a term inside a `1 + (…)/100` factor from
  one added into the sum; it stops at the first product and has no other
  kinds.
- **A worked example: the Caverns monuments** (`MonumentROGbonuses`).
  `Data:Caverns Notes` has 30 `type=` notes, one per reward, drawn as a
  Buff Type tag. The game's text marks (`}x`, `+{%`) do not say how a reward
  stacks:
  - reward 10, Bonuses Multi (`}x`), is summed with Cosmo's bonus,
    `1 + multi/100 + CosmoBonusQTY/100`, and that sum then multiplies the
    monument's other nine rewards, so the notes say Additive;
  - reward 6, the Opal chance (`+{%`), is its own factor on the base chance
    (`Bravery_OpalRewardChanceDEC` and its Justice and Wisdom twins), so the
    notes say Multiplicative.

  The other 24 notes match the marks. The cards are the check for this task's
  "within a group" kind.

### What it builds

1. **The reader**: each term of each stat formula classified by its place in
   the formula's tree, with the code line, and named groups where several
   terms are summed before they multiply. A shape the reader cannot classify
   is listed, never guessed.
2. **The tags in `StatBonusRepo`** per bonus–stat pair, and in
   `Module:Bonuses/data.json`.
3. **Buff types on subject cards** read from the same tags where a card's
   bonus feeds a traced stat (the Caverns monuments first). A note stating a
   buff type that the code holds is deleted once the card draws it from data.
4. **A growth tag per bonus**: how it grows with its level, mapped from the
   kind of the game's scaling function its curve is read from
   (`LevelCurve.kind`, `models/common/level_curve.py`), not fitted from
   values. A first mapping to check at the survey stop:
   - **Flat**: `constant`.
   - **Linear**: `add` and `reduce`.
   - **Stepped**: `intervalAdd` and `ceil`.
   - **Diminishing**, approaching a cap: `decay`, `decayMulti`, `cheaper`,
     `charm` and `addDecay`.
   - **Accelerating**: `addRising`, `double` and `power`.

   A curve fitted from values rather than read from the function
   (`fitted_curve`) is listed, not tagged. A bonus with no level has no growth
   tag. On cards, this tag replaces hand-written scale columns such as the
   Caverns monuments' old Scale Type.
5. **The display**, after its stop: compact on a phone and on desktop. To weigh
   at the stop, on real rows: a small `+` / `×` chip with a tooltip naming the
   group; a bonus list grouped by how its rows stack; one line above a list
   giving the stat's shape (`(base + Σ added) × (1 + group) × …`).

### How it runs

1. **Read-only, a stop**: every kind found, with counts and three real
   examples each with their code lines; the bonuses whose tag differs by stat;
   the shapes not yet classified.
2. **The reader and the repository**, with tests (the Caverns monuments among
   them).
3. **The display**, a stop: two or three options drafted in the sandbox on
   real lists and cards, at 375 px and desktop.
4. **Publish**, with the maintainer's go per change: the data page, then
   `Module:Bonuses`, then the subject modules and the notes.

### Coordination

- **W40** owns `StatBonusRepo` until it merges; this task starts after.
- **W43** (notes from the code) traces the bonus lists' "From the notes" rows
  into `StatBonusRepo`: agree the order. The buff-type notes are this task's;
  W43 leaves them.
- **W34**: subjects and modules are converted to its final form; a module this
  task changes is agreed with W34 first, and `Module:GameTable` is W34's.
- Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

### Acceptance

- Every bonus–stat pair has a tag, or is listed as unclassified with its code
  line.
- Every levelled bonus has a growth tag from its scaling function's kind, or is
  listed (a fitted curve, or a kind not yet mapped).
- The Caverns monument cards draw Bonuses Multi as added with Cosmo's bonus
  and the Opal chance as its own factor, from data, with their notes gone.
- Every bonus list and buff-type card shows the tag, without errors at 375 px
  or desktop.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
