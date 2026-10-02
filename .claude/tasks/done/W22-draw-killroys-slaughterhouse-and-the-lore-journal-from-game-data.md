# Task W22 — Draw Killroy's Slaughterhouse and Spelunking's Lore Journal from game data

**Model:** Opus · **Size:** L · **Touches:** `repos/misc/skull_shop_item_repo.py`, `models/misc/skull_shop_item.py`, new Killroy repositories, `overrides/`, `tests/`, `core/wiki/subjects/`, `wiki/`, the Killroy's Slaughterhouse and Spelunking articles

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

**This task builds its own repositories.** The maintainer merged the
Architect's Task 14 (the Killroy repositories) into this one, 2026-10-02: one
wiki task, repositories first, then the page. Task 14's brief is kept at
[`done/14-killroy-repositories-for-the-skull-shop-and-room-upgrades.md`](done/14-killroy-repositories-for-the-skull-shop-and-room-upgrades.md)
for its measurements.

## What and why

The maintainer wants every table on
[Killroy's Slaughterhouse](https://idleon.wiki/wiki/Killroy%27s_Slaughterhouse)
drawn from game data and shown through modules (2026-10-02).

## What there is, measured 2026-10-02 on 1.22

| Table | Rows | Repository today | Missing |
| --- | ---: | --- | --- |
| Skull Shop | 20 | `SkullShopItemRepo`: description, cost, cost step, reward item, quantity | the unlock tier, the bonus each row grants (formula, cap, save slot), the description's placeholders filled, the reward as an item |
| Room Upgrades | 6 | none | everything: the text is on the sprites, the effects in the code |
| Killroy Prime | 350 | `KillroyPrimeRepo`, run from the game's `KillroyDMG` rule | nothing; the page only needs to read it |

**The Skull Shop's bonuses.** `RandomEvent("KillroyBonuses", t)` holds the
formulas for rows 11, 13 to 17 and 19; `L` is the purchase count in
`OptionsListAccount[slot]`:

| Row | t | Slot | Formula | Kind | Read by |
| ---: | ---: | ---: | --- | --- | --- |
| 11 Artifact Find | 0 | 228 | `1 + L/(300+L)` | multiplier | `max(1, v)` in `BoatArtiMulti` |
| 13 Crop Evolution | 1 | 229 | `1 + L/(300+L)·9` | multiplier | `max(1, v)` in `NextCropChance` |
| 14 Jade | 2 | 230 | `1 + L/(300+L)·2` | multiplier | `max(1, v)` |
| 15 Gallery | 3 | 467 | `L/(200+L)·10` | amount | Gallery multiplier sum; `min(2, v)` for podiums |
| 16 Masterclass drops | 4 | 468 | `1 + L/(200+L)·1.3` | multiplier | **`1 + v/100`** in `AllMasterclassDropz` |
| 17 World 7 skill EXP | 5 | 469 | `1 + L/(150+L)·0.8` | multiplier | **`1 + v/100`** in Research EXP; **`+v`** in Spelunking EXP's percent sum |
| 18 Coral | 6 | 470 | `L/(250+L)·25` | percent | Reef daily gain sum |
| 19 "coming soon" | 7 | 471 | `1 + L/(200+L)·2` | multiplier | nothing |

**Rows 16 and 17 are a game bug**
(`C:\Users\AJZul\Desktop\IdleonWork\killroy-skull-shop-multiplier-bug.md`): the
shop shows 1.44x at 100 purchases, the game applies ×1.0144. Row 17 reaches
only Research EXP and Spelunking EXP. **The page's per-level figures** ("+0.01x
per level" and the rest) **are wrong**: every upgrade from row 11 diminishes as
`L/(k+L)`.

## How it runs

1. **Part 1, read-only: the code and the page.** The unlock tiers, the readers
   of each bonus, the six room upgrades' effects, slots, caps and sprites, and
   every figure on the page the code contradicts, written into
   `.claude/context/state/killroy.md`. **A stop**, with the questions.
2. **Part 2, the repositories** (bot side, in this task):
   - **The Skull Shop's rows in full**: unlock tier (rows 0–9 from the start,
     10–14 Killroy Prime, 15–19 Plastic Basin and Billroy, found from code);
     the reward as an item (`Timecandy#`, `Pearl4`, `LootDice` and the rest);
     the formula, cap and save slot, run from the game's rule; **each reader of
     the value and whether it agrees with the shop's text**. Rows 16 and 17
     carry the shown and the applied value, and the export names the
     disagreement.
   - **A room upgrades repository**: the six upgrades, each with its effect from
     code, save slot, cap (Bonus Skulls caps at 900, the page says) and sprite
     (`Killroy_Upgrade_1…6`); the Killroy Mob spawn rule the page gives as
     `1000·(0.05 + 0.15·n^1.3)` with 300 spawns, if the code holds it.
   - Names follow Task 8 (system plus thing, e.g. `KillroySkullShopRepo`), with
     `overrides/names/renamed.toml` kept continuous on a rename.
3. **Part 3, the page, with the maintainer's go**: the data page and module on
   the sandbox beside the live page, then the article; every wiki-only fact
   carried word for word; rows 16 and 17 state the bug.

## Already answered

- **The Skull Shop's layout** (the maintainer, in W16's question round): drawn
  as `Module:GameTable` cards, W13's board standard (decisions 501–502), all 20
  offers, grouped by unlock tier. Recorded in W16's
  `.claude/context/state/hand-written-tables-residue.md` (`4cbc1cc0`).

## Open questions

1. **The applied value of rows 16 and 17**: one field per reader, or one
   "applied" field with the readers listed? Shown on row 16.
2. **The room upgrades**: join an existing Killroy repository, or their own?
3. **The bug on the page**: both values (the shop's and the game's) with a note
   naming the bug?
4. **Killroy Prime**: drawn first, ahead of the rest?

## Acceptance

- The Skull Shop export holds the tier, the formula and the readers for every
  row; rows 16 and 17 show 1.44x shown against ×1.0144 applied at 100
  purchases, run from the rule.
- The room upgrades export holds six rows, each traced to the code.
- `.claude/context/state/killroy.md` lists every page claim the code
  contradicts.
- The page's three tables are drawn by module calls; every contradicted value
  is corrected; no render shows an error, `<BAD NUMBER>` or `1 in INF`.
- Tests, `ruff` and `mypy --strict` on what this task touches; the 1.22 export
  checked for keys before and after.

## Part 4: Spelunking's Lore Journal bonuses (was W21, merged 2026-10-02)

> Add another table to Spelunking page describing the bonuses you get from
> reading Spelunking Pages (the bonuses that show up under Lore Journal).
> Display the minimum required page and chances to unlock each bonus for each
> Chapter from 1 through 6.
> Example: 12.5% chance to unlock the fourth bonus type from Chapter 4 pages,
> with a minimum requirement of (number) pages per stack read.

- **What there is**: the Spelunking article's "Lore Journal" section is two
  sentences: chapter bonuses are earned by using Spelunky Pages from Cave
  Nodes. "Cave Nodes" lists the six chapters' nodes (Chapter One 'The Fear
  Within' to Chapter Six 'Kelp Primeval'); five batches of pages may be read a
  day by default. No repository is named for the lore bonuses
  (`SpelunkingTunnelRepo` and `TomeEpilogueBonusRepo` mention lore; neither is
  known to hold them). W17 traced Spelunking's Auto mode the same way:
  `context/decisions/forge_cards_and_auto_mode.md`.
- **The finding (read-only, a stop)**: per chapter 1 to 6, each bonus type, its
  unlock chance and the minimum pages per stack read, and what changes them,
  traced to the code that reads a stack (function, branch, offset) and checked
  against a value from the game.
- **The table, with the maintainer's go**: under "Lore Journal", chances through
  `{{Chancedisplay}}`, page counts through `{{Numdisplay}}`, drawn from data
  (this task may add the code fact and repository it needs).
- **Acceptance**: every chance and page count traced to the code with its
  offset; chapters 1 to 6 and every bonus type in them; renders at 375px and
  desktop with no error.

