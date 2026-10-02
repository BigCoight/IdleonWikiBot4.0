# Task 14: Killroy repositories for the Skull Shop and the room upgrades

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Touches:**
`repos/misc/skull_shop_item_repo.py`, `models/misc/skull_shop_item.py`, new
Killroy repositories, `overrides/`, `tests/`

## What and why

The maintainer wants every table on
[Killroy's Slaughterhouse](https://idleon.wiki/wiki/Killroy%27s_Slaughterhouse)
drawn from game data and shown through modules (2026-10-02). Repositories come
first: the wiki agent builds the page from repositories, never from sections. Its
W task follows once this task merges.

The page has three tables. Here is what each has today:

| Table | Rows | Repository today | Missing |
|---|---:|---|---|
| Skull Shop | 20 | `SkullShopItemRepo`: description, cost, cost step, reward item, quantity | the unlock tier, the bonus each row grants (formula, cap, save slot), the description's placeholders filled, the reward as an item |
| Room Upgrades | 6 | none | everything. The text is on the sprites; the effects are in the code |
| Killroy Prime | 350 | `KillroyPrimeRepo`, run from the game's `KillroyDMG` rule | nothing; the page only needs to read it |

### The Skull Shop's bonuses (1.22, measured)

`RandomEvent("KillroyBonuses", t)` holds the formulas for rows 11, 13 to 17 and
19. `L` is the purchase count kept in `OptionsListAccount[slot]`:

| Row | t | Slot | Formula | Kind | Read by |
|---:|---:|---:|---|---|---|
| 11 Artifact Find | 0 | 228 | `1 + L/(300+L)` | multiplier | `max(1, v)` in `BoatArtiMulti` |
| 13 Crop Evolution | 1 | 229 | `1 + L/(300+L)·9` | multiplier | `max(1, v)` in `NextCropChance` |
| 14 Jade | 2 | 230 | `1 + L/(300+L)·2` | multiplier | `max(1, v)` |
| 15 Gallery | 3 | 467 | `L/(200+L)·10` | amount | Gallery multiplier sum; `min(2, v)` for podiums |
| 16 Masterclass drops | 4 | 468 | `1 + L/(200+L)·1.3` | multiplier | **`1 + v/100`** in `AllMasterclassDropz` |
| 17 World 7 skill EXP | 5 | 469 | `1 + L/(150+L)·0.8` | multiplier | **`1 + v/100`** in Research EXP; **`+v`** in Spelunking EXP's percent sum |
| 18 Coral | 6 | 470 | `L/(250+L)·25` | percent | Reef daily gain sum |
| 19 "coming soon" | 7 | 471 | `1 + L/(200+L)·2` | multiplier | nothing |

**Rows 16 and 17 are a game bug** (`C:\Users\AJZul\Desktop\IdleonWork\killroy-skull-shop-multiplier-bug.md`).
The shop shows 1.44x, but the game applies ×1.0144. The repository records what
the game does, not what it says.

## What to build

1. **The Skull Shop's rows in full.** For each row, the repository records:
   - its unlock tier (rows 0–9 from the start, 10–14 Killroy Prime, 15–19 Plastic
     Basin and Billroy), found from code;
   - its reward as an item where it is one (`Timecandy#`, `Pearl4`, `LootDice` and
     the rest);
   - the formula, its cap and its save slot, run from the game's rule, not copied
     by hand;
   - **how the game reads it**: each reader that consumes the value, and whether
     the reader agrees with the shop's text.

   The bug is data: rows 16 and 17 carry both the shown and the applied value,
   and the export names the disagreement. Rows that grant an item or an action
   (0–10, 12) need no formula.
2. **A room upgrades repository**: the six upgrades the room offers after a
   fight. For each upgrade:
   - its effect, found from the code;
   - its save slot;
   - its cap (Bonus Skulls caps at 900, so the page says);
   - its sprite (`Killroy_Upgrade_1…6`).

   Also record the Killroy Mob spawn rule the page gives as
   `1000·(0.05 + 0.15·n^1.3)`, with 300 spawns, if the code holds it.
3. **Check the page's other claims against the code.** List every figure on the
   page's Skull Shop and Room Upgrades sections that the code contradicts. The
   per-level figures ("+0.01x per level" and the rest) are already known to be
   wrong; the formulas diminish. Write the list into the state file for the wiki
   agent; do not edit the wiki.

## Questions for the round

- The applied value of rows 16 and 17: one field per reader, or one "applied"
  field with the readers listed? Show both on row 16.
- Do the room upgrades join an existing Killroy repository, or stand as their
  own?

## Already decided

- Repositories first; the wiki reads repositories.
- The bot publishes what the game says, and labels the wiki's own answers.
- Naming follows Task 8: system plus thing, e.g. `KillroySkullShopRepo`. Keep
  `overrides/names/renamed.toml` continuous if the repository is renamed.

## Acceptance

- The Skull Shop export holds the tier, the formula and the readers for every
  row. Rows 16 and 17 show 1.44x shown against ×1.0144 applied at 100 purchases,
  run from the rule.
- The room upgrades export holds six rows, each traced to the code.
- The page claims the code contradicts are listed in
  `.claude/context/state/killroy.md`.
- Tests, `ruff`, `mypy --strict` on what you touch; the export of 1.22 checked
  for keys before and after.
