# Task 20: Read the Birthday talent's gift roll from the code

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S · **Touches:**
`core/extract/` (a new code fact and its registration in `facts_pass.py`), a new
repository and model, `overrides/tables/ability_drops.toml`, `tests/`

## What and why

Journeyman's talent **It's Your Birthday!** (talent 25) drops a gift. The
droptable lives only in `overrides/tables/ability_drops.toml`, typed by hand.
The maintainer chose **code fact first** (2026-10-06, relayed by W39). The bot
reads the roll from the game's code into a repository, and wiki task W39 then
converts the Journeyman page from that repository. `Module:BirthdayCard` is a
different table and is not part of this task.

The roll on 1.22 is the `"Gift" == this._Ani` branch of the actor's animation
handler, run 450 ms after the cast:

```js
var t = c.randomFloatBetween(0, 100);
DummyNumber = t,
4  > DummyNumber ? DummyText = "ResetFrag"  :
10 > DummyNumber ? DummyText = "Timecandy1" :
13 > DummyNumber ? DummyText = "Timecandy2" :
14.5 > DummyNumber ? DummyText = "Timecandy3" :
15 > DummyNumber ? DummyText = "Timecandy4" :
30 > DummyNumber ? DummyText = "FoodPotYe2" :
40 > DummyNumber ? DummyText = "ExpBalloon1" :
46 > DummyNumber ? DummyText = "ExpBalloon2" :
                   DummyText = "PremiumGem",
t = c.randomFloatBetween(0, 100),
DummyNumber = 20 > t ? 2 : 1          // then drops DummyText DummyNumber times
```

That gives these chances: ResetFrag 4%, Timecandy1 6%, Timecandy2 3%,
Timecandy3 1.5%, Timecandy4 0.5%, FoodPotYe2 15%, ExpBalloon1 10%,
ExpBalloon2 6%, PremiumGem 54%. Each gift is doubled 20% of the time.

## What to build

1. **A code fact** that finds the `Gift` branch by its `_Ani` comparison, never
   by offset. It reads the bands in code order as `(upper bound, item)`, plus
   the fallback item and the double-drop threshold and count. It refuses with
   `FactNotFound` when the chain's shape changes. Register it in `facts_pass.py`.
   It costs one small query; don't scan the whole tree more than once.
2. **A repository**, named under Task 8's rule (system plus thing; the round
   settles the name). One row per item, giving:
   - its chance, as the band's width;
   - its band;
   - the double-drop chance and count, carried once on the repository or on
     each row; the round decides.

   Items are named by their item ids, and the export names them as other drop
   repositories do.
3. **The override steps aside.** The Birthday rows in
   `overrides/tables/ability_drops.toml` are removed. Anything that read them
   reads the repository instead, notably the item sources: an item's "dropped
   by It's Your Birthday!" source stays, now drawn from game data. Compare the
   item-source export before and after; it must not change, or every change is
   explained.
4. **Older builds:** the fact reads on the event builds facts are regenerated
   for (1.00 … 1.19b), or refuses by name where the talent's code differs.
   Report which builds have it.

## Acceptance

- The fact reads 1.22 as above. A test runs it on a fixture holding the branch's
  shape.
- The repository exports nine rows, plus the double drop, on 1.22. The chances
  add up to 100.
- `ability_drops.toml` has no Birthday rows. The item sources are unchanged or
  every difference is accounted for.
- `_customblocks.json` gains the fact and nothing else changes: compare it
  before and after on 1.22.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
