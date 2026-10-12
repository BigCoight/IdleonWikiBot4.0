# Task W42 — Drops and pets from the code: masterclass drops, Friend Bonuses, droptables (Birthday, Skeleton Key), Talent Book Library, event pets, Tournaments, Pet Mart

**Merged 2026-10-12** (the maintainer: fewer, larger tasks): this brief now also holds W41, W46, each below as it was written. One survey stop covers all of it; the parts may be built in any order.

**Model:** Opus · **Size:** XL · **Touches:** new repositories and code facts (masterclass drops, friend bonuses), new subject modules and data pages, two new `Death Bringer/Enemies Drops` and `Arcane Cultist/Enemies Drops` pages, a new `Friend Bonuses` page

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

> Add an Enemies Drops subpage for Death Bringer and Arcane Cultist that lists
> information about masterclass specific drops (bones, tachyons) for each of
> the two masterclasses when in those special modes, similar to how Wind Walker
> has a page at `/wiki/Wind_Walker/Enemies_Drops`
>
> Create a new page called `Friend Bonuses` that list out each possible friend
> bonus with a calculator that lets you see how much each bonus stat is worth
> at any account level up to what the game deems as maximum. Also display dates
> for when each friend bonus is available, such as when the Coins friend bonus
> stopped being available and when the Extra Kills bonus started being
> available (display date ranges) (this will require referring to older builds
> of the game)

## What there is, measured 2026-10-06

- **`Wind Walker/Enemies Drops`** (2,580 bytes) is drawn by `Module:WindWalker`
  `p.drops`: one world's fighting monsters and what each drops in Tempest
  mode, in `{{Special/FeaturesBox}}` boxes. The model for the two new pages.
- **No repository** reads the Death Bringer's bones or the Arcane Cultist's
  tachyons per monster, and none reads the friend bonuses. `Death Bringer/Enemies
  Drops`, `Arcane Cultist/Enemies Drops` and `Friend Bonuses` do not exist.
- **Older builds** are in the archive (W20 read event-shop history across them);
  the friend bonuses' date ranges come from comparing builds the same way.

**Repositories (the maintainer, 2026-10-06: "Go")**: this task builds its own
repositories and code facts.

## What it builds

1. **Masterclass drops**: for the Death Bringer (bones) and the Arcane Cultist
   (tachyons), what each monster drops in that class's special mode, read from
   the game's code into repositories, drawn on the two new subpages in Wind
   Walker's shape.
2. **Friend Bonuses**: every friend bonus the game has offered, its value by
   account level from the game's formula up to the game's maximum, a
   calculator (a level box) per bonus, and the date range each was available,
   read across the archived builds (with the build each changed in).
3. The new pages linked from their parents (Death Bringer, Arcane Cultist, and
   wherever the game's friend screen is written up).

## Added 2026-10-07 (issue #4, tomxc)

> The Droptable on enemy page `Verminous` needs special additions for
> `Parchment of Enchantment` and `Parchment of Cease and Desist` describing
> how each item can drop from the Verminous enemy (it's not a normal drop
> table, but still include it in the drop table cards besides the other
> drops). Then automatically update the relevant source information so that
> the two Parchment items' own pages display that their source comes from
> Verminous.

**Builds:** how the two Parchments drop from Verminous, read from the code,
drawn in Verminous's drop cards beside its other drops with a line saying how
they drop; and the item sources (W35's `ItemSourceRepo`) giving Verminous as
their source, so both Parchments' pages show it.

## How it runs

1. **Read-only, a stop**: the drop rules and the friend-bonus formula with
   their code lines, the builds each friend bonus appears and disappears in,
   and the three pages drafted on the sandbox at 375 px and desktop.
2. **The repositories and facts**, named by Task 8's rule.
3. **The pages created**, with the maintainer's go (new pages need their own go).

## Coordination

W34 (subjects declared) converts every subject; the new subjects here are
W42's until it merges. Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

## Acceptance

- Both drops pages list every monster with its masterclass drop, as the game
  gives it.
- Friend Bonuses gives every bonus's value at any account level, with its date
  range, checked against the game at three levels.
- **CHECK, DON'T RECALL**: every figure re-read from its source.


---

## Merged in: W41 — Journeyman's "It's Your Birthday" droptable from the game

**Model:** Opus · **Size:** S · **Touches:** a new repository and code fact for the talent's drop table, a subject or the existing `Module:BirthdayCard`, the Journeyman article's "It's Your Birthday Droptable" section

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**This task builds its own repository and code fact** (the maintainer,
2026-10-06: "W41 can create the repo needed too"); it does not wait for bot
Task 20.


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

### Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, filed by tomxc; the part of
W39 left over when W39 merged.

> Convert on Journeyman page, the table under `It's Your Birthday Droptable`
> section from manual to automatically generated from game code (and format as
> a proper wikitable)

### What there is, measured 2026-10-06

- **Journeyman**: the "It's Your Birthday Droptable" section is a bare table of
  9 hand-typed rows (Talent Point Reset Fragment 4%, 1/2/4/12 HR Time Candy,
  Average EXP Potion 15%, Small and Medium Experience Balloon, Gem 54%),
  followed by a note.
- **`Module:BirthdayCard`** (W30) draws the Birthday Card item's drops from the
  game's open-item code. W39 found the talent's table is read by different
  code and asked the Architect for it as Task 20; this task builds it instead.
- **Bot Task 20's brief has the groundwork**:
  [`tasks/done/20-read-the-birthday-talents-gift-roll-from-the-code.md`](done/20-read-the-birthday-talents-gift-roll-from-the-code.md)
  holds the 1.22 code quote, the nine bands and the double-drop rule. Read it
  first, and check each against the code again.

### What it builds

1. **The talent's drop table read from the game's code** into a repository,
   with its code fact, named by Task 8's rule.
2. **The section drawn from it** through `Module:GameTable`, chances through
   `{{Chancedisplay}}`, the note kept where it says what the game does not.

### Added 2026-10-07 (issue #4, tomxc)

> On `Talent Book Library` page, automatically generate the information about
> minimum and maximum talent book levels and their breakdown information from
> game code, but keep the text and visual appearance of the information the
> same as how it looks currently (so don't put it into a table or any other
> format)

**Builds:** the least and most talent book levels and their breakdown read
from the game's code (`TalentBookRepo` holds the books, W37), drawn into the
page's existing text and look, not a table: the figures become data, the
wording and appearance stay. The page compared before and after.

### Added 2026-10-08 (issue #4, tomxc)

> On the `Skeleton Key` item page, create a drop table from game code that
> shows the chances of what the key can give including arcade gold balls of
> different amounts, prisma fragments, cosmic balls etc.

**Builds:** the Skeleton Key's rewards and their chances read from the code
that opens it, drawn as a drop table on its item page (the same route as the
Birthday Card's open-item drops).

### How it runs

1. **Read-only, a stop**: the talent's drop code with its lines, the table it
   gives against today's 9 rows, drafted on the sandbox at 375 px and desktop.
2. **The repository and fact**, then the page with the maintainer's go.

### Coordination

Tell the Architect that bot Task 20 is taken over here. W34 converts subjects;
the Journeyman section is W41's until it merges. Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

### Acceptance

- The droptable matches the game's roll, drawn from data, with no error at
  375 px or desktop.
- **CHECK, DON'T RECALL**: every value re-read from its source.


---

## Merged in: W46 — Pets: the event pet gambles, and the Tournaments pages

**Model:** Opus · **Size:** L · **Touches:** new repositories and code facts (event pet gambles across builds, tournaments, raids and pet combat), new subjects and data pages, an "Event Pet" section on five event pages, new `Tournaments` and `Tournaments/Raids` pages with a raid calculator

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**This task builds its own repositories and code facts** (the maintainer,
2026-10-07, filing it as one task that reads the pet systems from the code).

A subject this task writes follows W34's form (merged 2026-10-07): a subject
class in `idleonwikibot/subjects/`, a data page of tables, `Module:<Subject>`
written once by `wiki-module` and then the wiki's; `docs/adding-a-wiki-table.md`
and `Help:Bot Data/Modules` are the guides.

**Facts and repositories use Task 21's pattern**: a new fact is one declaration
in `idleonwikibot/facts/<system>/`; a repository reads it with `self.fact(DECL)`,
`self.rule(DECL, key)` or `self.rules(DECL)`. **A new fact is declared as a
shape first** (Task 25): draw the code with `/capture?find=<a string>` in the
app; a hand reader only where no shape fits. `/facts` shows a fact over every
archived build after `facts-history`.

### Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 3)",
two items added by tomxc and found 2026-10-07. Quoted as given.

> Look through old builds and figure out when each of the 5 event exclusive
> pets were released in a gamble format where you spend green gems to try and
> win the pet, and there's a pity system where you are guaranteed the pet
> after a certain number of attempts. The 5 pets are RIP Tide, Glunko the
> Massive, Poppy, Bin Goosey, and Verminous. RIP Tide was on a one-off format
> using a green candle interface during Giftmas 2025. The other 4 pets were
> also each released during an event some time in 2026. For each pet, add a
> section to their corresponding event page titled 'Event Pet' with
> information on how many Pet Crystals (green gems) it cost per try, the
> minimum amount of Pet Crystals you must own to make attempts at the pet, the
> odds for each attempt, and the amount of attempts to reach pity for
> guarantee, and the fact that pity carries over to the next event.
>
> Create a new page called `Tournaments` with information about the Tournament
> system, the divisions, how to join, the rewards etc. Also create a subpage
> under `Tournaments/Raids` with information about each raid difficulty, and
> the list of opponents and their tournament power for each raid, and list the
> rewards too. In the Raids subpage, add a calculator that lets you input a
> total pet power value and then display the chance of you winning each of the
> raid difficulty (estimate average chance using the tournament pet combat
> math formulas)

### What it builds

1. **Event pet gambles**, read across the archived builds: for each of the
   five pets, the build and event it appeared in, its cost per try in Pet
   Crystals, the least held to try, the odds per try, the tries to pity, and
   that pity carries to the next event (all from the code, with the code line
   for each); RIP Tide's Giftmas 2025 green-candle format read as the game
   wrote it. An "Event Pet" section on each pet's event page, drawn from data.
2. **Tournaments**: the system, divisions, joining and rewards, from the code,
   on a new `Tournaments` page.
3. **Tournaments/Raids**: each raid difficulty, its opponents and their
   tournament power, its rewards; and a calculator (the GameCalculator gadget,
   a page box for total pet power) giving the chance to win each difficulty
   from the game's pet combat formulas, an estimate stated as one, with the
   method on the page.

### Added 2026-10-12 (issue #4, tomxc)

> Find and generate a list of Pet Mart bundles with their cost and contents (gems, pet crystals, pet) and added it as a Pet Mart section in `Gem Shop` page.

**Builds:** the Pet Mart bundles read from the code (cost and contents) as a Pet Mart section on Gem Shop.

### How it runs

1. **Read-only, a stop**: the gamble code and its builds per pet, the
   tournament and raid code, the combat formula with its lines, and the pages
   drafted in the sandbox at 375 px and desktop.
2. **Repositories, facts and subjects**, with tests.
3. **Pages**, with the maintainer's go (new pages need their own go; the
   event pages' sections are one-off article edits).

### Coordination

W43 (notes from the code) and W45 (sections) may touch the same event pages:
agree the order. Messages to the wiki agent only when it must act (ready to
merge, a clash, a blocker).

### Acceptance

- Each of the five pets' event pages has an Event Pet section matching the
  game in the build it ran.
- `Tournaments` and `Tournaments/Raids` exist, every figure from the code; the
  calculator's estimate is checked against the formula at three powers.
- **CHECK, DON'T RECALL**: every figure re-read from its source.
