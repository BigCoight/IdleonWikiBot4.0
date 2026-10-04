# Task W28 — Calculators for every cost and bonus the bot knows

**Model:** Opus · **Size:** L · **Touches:** `wiki/Module_GameTable.lua` (calculator blocks), the subject modules, `core/wiki/subjects/` (formula fields the data lacks), the articles that get a calculator

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, then
**W25's** brief and decisions: W25 builds the wiki's own calculator gadget
(fields scoped to their row, level boxes from `{N per level}`). This task uses
it everywhere. **Starts after W25 merges.**

## What the maintainer asked, as given

> I would like a task to scour the wiki and try and make as much calculators as
> possible. In scope are costs/bonuses, and can accompany tables like this.

Shown: Emperor showdowns, a table of showdown number, health and reward,
captioned **"The first 0 showdowns"** (a bug: the count is not filled).

## What there is, measured 2026-10-04

[`context/state/calculator-candidates.md`](../context/state/calculator-candidates.md)
lists every bot data page with the fields a calculator can compute from. The
largest:

- **Per-upgrade costs and bonuses**: Wind Walker (162 compass upgrades: cost,
  growth, max), Upgrade Vault (90), Royal Armory (83), Summoning (82), Arcade
  (73, with the game's curve `func`/`x1`/`x2`), Spelunking (68), Tesseract (59),
  Grimoire (55), Dungeon items (48), Legend Talents (40), Jelly Operator (40),
  Research (60), Sushi Station (46), Equinox, Zenith Market, Salt Lick, Atom
  Collider (cost growth), Coral Reef, Poppy, Orion, Clamworks, Bubba.
- **Curves the game runs**: Talents (680 rows of `x1`/`x2`), Alchemy bubbles
  (226 with `func`), Post Office boxes (base, growth, curve), Guilds, Classes'
  family bonuses, The Tome's 122 scaling lines.
- **Stepped costs**: the Anvil (412), Sailing (302), Limited Specials (312
  purchase steps), the Gem Shop (110), Star Signs, Divinity's offerings.
- **Tables that list a value per level, step or rank**, where a calculator
  beside them answers "at N": Emperor showdowns, Killroy Prime (252), meal
  levels (1–160), Arcane Crystal (50), Dungeon ranks (90), shell ranks (45),
  arena waves (50), refinery ranks (24), vial levels (13), Post Office streaks.

## What it builds

1. **A calculator on every upgrade a reader levels**: a level input giving the
   bonus at that level, the cost of the next level, and the total cost from
   one level to another (or to max), computed from the data page's own fields
   (the game's formula as the bot exports it, never a hand-written one).
2. **A calculator beside each per-level table**: "at N" (a showdown's health
   and reward, a meal level's cost, a rank's requirement), from the same
   formula the table is drawn from.
3. **Formula fields the data lacks** added to the subject modules (from the
   repositories that run the game's rules, `core/logic/run_rule.py`), so no
   calculator holds a formula of its own.
4. **The Emperor showdowns caption** ("The first 0 showdowns") fixed:
   `Template:EmperorShowdowns` / `Module:Bosses` (W18) fills the count.

## Modules that write per-level text themselves (from W25, 2026-10-04)

Handed over by W25 with the maintainer's agreement. These modules write their
per-level text by hand instead of through `Module:PerLevel`, so their rows get
no level box and no calculator (the maintainer found Classes' Family Bonuses
without one). Move each onto `Module:PerLevel`:

- **Module:Classes** `curve()` (live 100983): writes `{x1 × lv ÷ (x2 + lv)}`,
  `{1 + …}` and `{x1 + 1 per x2 lv}`; its level counts from `one.from`, which
  PerLevel's `offset` field can carry.
- **Module:Spelunking** (line 366): `{x1 per level}`.
- **Module:Tasks** (line 195): `{per per level}`.
- **Module:Worship** (line 32): `{v + v/10 per level past 1}`.
- **Module:Clamworks** (lines 66–70): `1 + n per level`, `2 + 1 per level, at
  most 25`, `50 + n per level`.
- **Module:Caverns** (line 638): `base (+per per level)`.

**`Module:PerLevel` lacks an `intervalAdd` kind** (`x1 + 1 per x2 levels`),
which Classes needs; the gadget already computes it as
`intervaladd(level, x1, x2)`. **W24 owns PerLevel's curve kinds**: agree the
kind with W24 (through the wiki agent) before adding it.

## Two calculators asked for in GitHub issue #3 (added 2026-10-04)

From "Claude To-Do List (Part 2)" on `BigCoight/IdleonWikiBot4.0`, filed by
tomxc:

> Gaming#Palette calculator, maybe input centered on top of each color's cell
>
> Minigames page, the 2 bonuses tables, showing what the cost is to upgrade at
> that level, maybe total cost up to that point, as well as that level's bonus
> value

- **Gaming, Palette**: a level box on each colour's cell, giving that colour's
  bonus and cost at the level entered. `repos/world5/gaming_palette_repo.py`
  and its rule, place and tip repositories exist; read them first.
- **Minigames**: the two bonus tables are hand-written wikitables (the page has
  four, no `#invoke`, measured 2026-10-04). Draw them from data first
  (`repos/misc/minigame_upgrade_repo.py`), then give each row its cost at a
  level, the total cost up to it, and its bonus. The Darts table on the same
  page is W30's.

## How it runs

1. **Read-only, a stop**: every candidate above, grouped by kind (upgrade,
   curve, stepped cost, per-level table), with the calculator each gets and
   the fields it reads; three drafted on the sandbox (one upgrade table, one
   curve, one per-level table) at 375 px and desktop.
2. **Calculators added kind by kind**, each kind published with the
   maintainer's go, checked against the game's value at three levels.
3. **The rule in the guide**: a table of costs or bonuses gets its calculator.

## Open questions

1. **Placement**: a calculator in each card, one per table above it, or both?
2. **Total cost**: from level 0, or from a level the reader enters?
3. **Player bonuses** (cost reductions, multipliers from other systems): left
   out (base values), or an optional multiplier field?

## Acceptance

- Every candidate page in the list has its calculators, or is named with why
  not.
- Each calculator agrees with the game's value at three levels.
- No calculator carries a hand-written formula; all read the data page.
- "The first 0 showdowns" reads the real count.
- Renders at 375 px and desktop with no error.
