# Repositories for the hand-written tables -- decisions awaiting numbers

Settled by the maintainer on 2026-09-30, in Task 10's question round. Other
workers were live, so these carry no numbers; the architect assigns them at the
merge.

## A formula repository runs the game's own expression

**The facts pass stores the branch's return expression, found on the syntax
tree, under a named record of `_customblocks`. The repository runs that
expression with the project's evaluator**, binding the table's step and naming
every other term it holds -- player state at "none", a server variable through
`ServerVarRepo`.

- **Why:** the formula stays the game's. A patch that changes a constant or a
  term changes the stored expression, which the patch report shows, and the
  values follow with no code change. A term the evaluator cannot run is refused
  and recorded, never approximated.
- **Rejected as the rule for new work:** constants read out of a known shape
  and the formula restated in Python (the shape `jelly_rules` and
  `upgrade_vault_rules` use), and a formula written in Python with
  `sections = ()`, which no patch would ever disturb.
- **Consequence:** these repositories read `_customblocks`, so their
  `sections` is `("_customblocks",)`, not the plan's `()`.
- **Shown on:** `_customBlock_GamingStatType("ShellRankREQ")`,
  `0>=t?0:(15*t+Math.pow(5*t,1.2))*Math.pow(1.25,t)-17`, run for `t = 39`:
  6,890,064.4, the wiki's figure. `_customBlock_Sailing("NewCaptBoatSlot")` for
  a ship's slot 2: 116.25.

## Repositories carry the game's index, not the wiki's names

**Where the game names nothing -- egg rarities, kitchen spices (drawn as
`CookingSpice<n>` images), pet food tiers (`CompFood<n>`), Darts colours,
sailing chests -- the repository holds the game's index**, and the page module
holds the wiki's label as presentation.

- **Why:** the bot publishes what the game says. A label joined into a row would
  read as the game's.

## A table's rows run to the game's bound, else the wiki's range

**Where the code bounds the steps, the repository holds every step it allows**
(56 snail ranks where the wiki shows 51; 7 ship frames where it shows 6).
**Where the code states no bound**, the repository holds the wiki's current
range, as a named module constant documented as the wiki's choice (Divinity's
costs, 0 to 50 divines pleased).

## Arcade bonus costs are a repository

**`ArcadeBonusCostRepo` runs the `ArcadeCost` branch of
`_customBlock_DungeonCalc`** for the full cost and the cost at the Gold Ball
stamp's floor. The wiki side's own computation (`core/wiki/data_pages.py`,
`_ARCADE_COSTS`) is the wiki agent's to replace; this task does not touch it.

## The event shop history is one record per capture

**Each capture folder holds `event_shop.json`: the edition that build sells** --
the server key its event runs under (`EventActive`), the game's name for it
where the build states one (`Event_Game_Name`, from 1.09a), the status epochs,
and the lineup with each upgrade's name and price *in that build*
(`NinjaInfo[39]`). `archive capture` writes it for a new build; a command fills
it once for the captures filed before it existed, reading each archived bundle.

- **Why:** the record sits with the build it describes, is written once, and is
  never re-derived. The history is read from the stored records, not from the
  bundles.
- **Rejected:** one file under `overrides/archive/` beside `versions.toml`, and
  one file beside `archive/index.json`.

## A history row is one upgrade index

**`EventShopHistoryRepo` has one row per upgrade index**, holding every edition
that sold it, with that build's name and price. A returning upgrade is one row.

- **Why:** the index is the game's identity for an upgrade -- its image is
  `EventShopBuy<i>`, its ownership letter `i` of `OptionsListAccount[311]`. Names
  move: index 17 is `Extra_Page` at 22 points to 1.07 and `Another_Page` at 50
  from 1.09a, with the same effect; in 1.04c index 32 is a second
  `Plain_Showcase` (the effect of `Legend_Scroll`, its name from 1.07).

## The history is the stored editions plus the build's own

**The repository for build V shows the stored editions of the captures filed
before V, and V's own edition read from its `_customblocks`.** An edition is a
change of (server key, lineup) in capture order (`archive/index.json`); a run of
builds with the same pair is one edition, first seen at the earliest.

- **Why:** `update` exports a build before it archives it, so the export is
  right on the day, and filing the record afterwards changes nothing already
  exported.
