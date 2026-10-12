**Merged into W42 on 2026-10-12**; its brief continues there.

# Task W46 — Pets: the event pet gambles, and the Tournaments pages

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

## Source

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

## What it builds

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

## Added 2026-10-12 (issue #4, tomxc)

> Find and generate a list of Pet Mart bundles with their cost and contents (gems, pet crystals, pet) and added it as a Pet Mart section in `Gem Shop` page.

**Builds:** the Pet Mart bundles read from the code (cost and contents) as a Pet Mart section on Gem Shop.

## How it runs

1. **Read-only, a stop**: the gamble code and its builds per pet, the
   tournament and raid code, the combat formula with its lines, and the pages
   drafted in the sandbox at 375 px and desktop.
2. **Repositories, facts and subjects**, with tests.
3. **Pages**, with the maintainer's go (new pages need their own go; the
   event pages' sections are one-off article edits).

## Coordination

W43 (notes from the code) and W45 (sections) may touch the same event pages:
agree the order. Messages to the wiki agent only when it must act (ready to
merge, a clash, a blocker).

## Acceptance

- Each of the five pets' event pages has an Event Pet section matching the
  game in the build it ran.
- `Tournaments` and `Tournaments/Raids` exist, every figure from the code; the
  calculator's estimate is checked against the formula at three powers.
- **CHECK, DON'T RECALL**: every figure re-read from its source.
