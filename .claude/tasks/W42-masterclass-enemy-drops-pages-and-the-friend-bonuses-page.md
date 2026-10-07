# Task W42 — Masterclass enemy drops pages, and the Friend Bonuses page

**Model:** Opus · **Size:** M · **Touches:** new repositories and code facts (masterclass drops, friend bonuses), new subject modules and data pages, two new `Death Bringer/Enemies Drops` and `Arcane Cultist/Enemies Drops` pages, a new `Friend Bonuses` page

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
