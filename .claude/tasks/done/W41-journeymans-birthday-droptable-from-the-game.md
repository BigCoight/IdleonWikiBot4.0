**Merged into W42 on 2026-10-12**; its brief continues there.

# Task W41 — Journeyman's "It's Your Birthday" droptable from the game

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

## Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, filed by tomxc; the part of
W39 left over when W39 merged.

> Convert on Journeyman page, the table under `It's Your Birthday Droptable`
> section from manual to automatically generated from game code (and format as
> a proper wikitable)

## What there is, measured 2026-10-06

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

## What it builds

1. **The talent's drop table read from the game's code** into a repository,
   with its code fact, named by Task 8's rule.
2. **The section drawn from it** through `Module:GameTable`, chances through
   `{{Chancedisplay}}`, the note kept where it says what the game does not.

## Added 2026-10-07 (issue #4, tomxc)

> On `Talent Book Library` page, automatically generate the information about
> minimum and maximum talent book levels and their breakdown information from
> game code, but keep the text and visual appearance of the information the
> same as how it looks currently (so don't put it into a table or any other
> format)

**Builds:** the least and most talent book levels and their breakdown read
from the game's code (`TalentBookRepo` holds the books, W37), drawn into the
page's existing text and look, not a table: the figures become data, the
wording and appearance stay. The page compared before and after.

## Added 2026-10-08 (issue #4, tomxc)

> On the `Skeleton Key` item page, create a drop table from game code that
> shows the chances of what the key can give including arcade gold balls of
> different amounts, prisma fragments, cosmic balls etc.

**Builds:** the Skeleton Key's rewards and their chances read from the code
that opens it, drawn as a drop table on its item page (the same route as the
Birthday Card's open-item drops).

## How it runs

1. **Read-only, a stop**: the talent's drop code with its lines, the table it
   gives against today's 9 rows, drafted on the sandbox at 375 px and desktop.
2. **The repository and fact**, then the page with the maintainer's go.

## Coordination

Tell the Architect that bot Task 20 is taken over here. W34 converts subjects;
the Journeyman section is W41's until it merges. Messages to the wiki agent only when it must act (ready to merge, a clash, a blocker).

## Acceptance

- The droptable matches the game's roll, drawn from data, with no error at
  375 px or desktop.
- **CHECK, DON'T RECALL**: every value re-read from its source.
