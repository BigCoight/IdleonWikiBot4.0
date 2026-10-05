# Task W30 — Royal Guardian, Statue flairs, Birthday Card drops, Darts wind, and the Killroy multiplier

**Model:** Opus · **Size:** L · **Touches:** new repositories and code facts, `core/wiki/subjects/` (new or extended subject modules), new or extended bot modules, the articles Royal Guardian, Statues, Birthday Card, Minigames; a report on Killroy

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**This task builds its own repositories and code facts** (the maintainer,
2026-10-04).

## Source

GitHub issues on `BigCoight/IdleonWikiBot4.0`, filed by tomxc: #3 "Claude
To-Do List (Part 2)" (items 1, 3, 4, 7) and #2 "Bugs to report directly to
Lava" (Part 2, Killroy). The issue text is quoted below as given.

## What was asked

1. **Birthday Card** ([page](https://idleon.wiki/wiki/Birthday_Card)):
   > `Birthday Card` item needs its own special table showing what it can drop
   > and the chances on the item page
2. **Royal Guardian**, two new sections:
   > Royal Statues should contain data about the statues inside royal castle
   > [...] Claude can hide the unreleased ones (only show world 1 through 4 for
   > now). The statues have names that should be displayed instead of numbers:
   > Statue 0 = Heracles the Mighty, Statue 1 = Plutus the Prosperous, Statue 2
   > = Ymir the Frostborne, Statue 3 = Minerva the Resolute
   >
   > In Orblet Shop, Glorification upgrade needs special text to indicate first
   > time purchase price of 25 then 32 for all subsequent attempts, and then
   > what the description would show after you successfully glorify an outpost
3. **Statues**, a new section:
   > Royal Guardian's statue flairs system, where you turn in marbles for each
   > statue to upgrade their EXP multi. Need to show type of marble for statue
   > and amount needed for each tier
4. **Minigames, Darts**:
   > which throw or game progression has what possible values of wind range,
   > perhaps include a table listing throw number range and how it corresponds
   > to minimum and maximum possible wind speed range, or if it's based on your
   > score (most likely not)
5. **Killroy** ([page](https://idleon.wiki/wiki/Killroy%27s_Slaughterhouse)):
   > some bonuses such as `boosts the drops of Masterclasses` and `boosts EXP
   > gain for all World 7 skills` that actually give far less boost than what
   > the in-game UI displays. For example: [...] might say boosting by 1.42x,
   > but in reality the game code is only boosting by 1.042x

## What there is, measured 2026-10-04

- **Repositories already present**: `repos/world7/royal_statue_repo.py`,
  `repos/world7/orblet_market_upgrade_repo.py` (section `OrbletMarket`),
  `repos/world6/royal_resource_repo.py`, `repos/item/statue_repo.py`,
  `repos/misc/minigame_upgrade_repo.py`, and the three Killroy repositories
  (`killroy_prime_repo`, `killroy_room_upgrade_repo`,
  `killroy_skull_shop_repo`). Read each before building anything new.
- **Royal Guardian** (2,029 bytes), **Statues** (2,997 bytes), **Birthday
  Card** (418 bytes): no `#invoke`, no table.
- **Minigames** (2,384 bytes): four hand-written wikitables, no `#invoke`.
  W28 draws its two bonus tables from data and adds their calculators; the
  Darts table here is this task's.
- **Killroy's Slaughterhouse**: every table is already drawn by
  `Module:Killroy` (`prime`, `rooms`, `shop`); no hand-written table is left.
  The conversion asked for in #2 is done; the multiplier is not.
- The statue names in the issue are the wiki's, not the game's, unless the
  game's text holds them: check, and label them as the wiki's if not
  (`bot-publishes-what-the-game-says`).

## What it builds

1. **Birthday Card drops**: the item's roll table (items, quantities, odds)
   from the game's open-item code, drawn on the item page through
   `Module:GameTable`, probabilities through `{{Chancedisplay}}`.
2. **Royal Statues** on Royal Guardian: each statue of worlds 1–4 (the rest
   left out until released, by a rule the data can state), its bonus and
   levels, under the names above.
3. **Lil Orblet Shop** on Royal Guardian: every upgrade, with Glorification's
   first and later prices (25, then 32) and its text after glorifying, all
   read from the game.
4. **Statue flairs** on Statues: each statue's marble type and the amount per
   tier, and the EXP multiplier each tier gives.
5. **Darts wind**: the wind range by throw (or whatever the game keys it on),
   as a table on Minigames.
6. **Killroy multiplier**: the code path from each Killroy bonus to the value
   the game applies, against the value its UI shows, for every affected
   bonus. Written to `reports/killroy-multiplier.md` in plain terms the
   maintainer can pass to the developer; the wiki shows what the game
   **applies**, with the UI's figure noted where they differ, after the
   maintainer's go.

## How it runs

1. **Read-only, a stop**: for each of the six, the source in the game's code
   or lists, what the repository holds today, and what is new; the Killroy
   trace in full. Shown with the questions.
2. **The repositories and code facts**, named by Task 8's rule, with
   docstrings.
3. **The tables**, drafted on the sandbox at 375 px and desktop; each page
   published with the maintainer's go.

## Shared pages with W28 (agreed 2026-10-04)

- **Minigames**: W28 replaces the two bonus tables; this task adds the Darts
  table and touches nothing else.
- **`Module:Killroy`**: W28 adds a Total Kills box over Killroy Prime; this
  task's Killroy work is the room bonuses' multipliers.
- Every edit is built on the live revision under a revision guard, so the
  second writer rebuilds on the first's save.

## Open questions

1. **Unreleased statues**: hidden by a rule (world above 4) kept in the
   subject module, or by a list on the notes page?
2. **Killroy**: show the applied value only, or both with a note?
3. **Darts**: its own table, or a column on an existing Minigames table?

## Added from issue #3, 2026-10-05 (the maintainer: "file them into the current or future tasks")

7. **Royal Guardian, Outposts**: a new section listing every outpost map by
   name and the kills needed to clear it, which unlocks the outpost on the
   Royal Guardian masterclass.
   > On Royal Guardian page, create new section Outposts, that lists the map
   > name of every outpost map and the amount of kills needed to clear the map
   > to unlock the outpost on Royal Guardian masterclass
8. **The Royal Armory's Command Rank card (Shelf 29)**: a small table inside
   the card giving the unit type at each command rank from 1 to 8, and, if
   the game repeats a pattern, the pattern marked from rank 9's row.
   > add a small table inside of this card that displays what unit type is
   > given at each command rank from 1 to 8, and if there's a repeating
   > pattern, indicate that starting on command rank 9's row in the table

Both from the game's code, through `Module:RoyalArmory` and the Royal
Guardian page this task already owns.

## Coordination (W30, W31 and W32 run together, 2026-10-05)

The dispatch prompt's COORDINATION section is the rule: who owns each shared
file, that a request to the owner waits for the answer, and that every message
copies the wiki agent. In short: **W31** owns `Module:GameTable` and the
notes modules, and W32 publishes no table until W31's GameTable change is
live; **W32** owns `core/bonuses/`, `StatBonusRepo` and `bonus_fields.toml`,
and W30 tells it each new field that states a bonus; **W30** owns Minigames'
Darts table and its new repositories.

## Acceptance

- Each of the four pages shows its new table, drawn from data, with no error
  at 375 px and desktop.
- `reports/killroy-multiplier.md` names every affected bonus, the shown and
  applied values at three levels, and the code lines.
- No table stands on its notes page (`notes_audit.py`).
- **CHECK, DON'T RECALL**: every count and name above re-read from its source
  before it is relied on.
