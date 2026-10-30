# Arcade pilot review (W115b)

Branch `task-W115b` at `eae2be4e0`, against `main` `0316588b2`.

## Verdict

Done in shape. Two small repositories still do hand work the guards cannot see yet; fix them while moving on to the Caverns rather than holding the pilot.

## What is right

- **The subject is 15 lines**: four one-line tables, two imports, nothing else.

  ```python
  from idleonwikibot.core.wiki import declare as d
  from idleonwikibot.repos.world_2.arcade import index as arcade

  class Arcade(d.Subject):
      place = d.Place("Arcade")
      table_notes = False

      bonuses = d.Table(arcade.ArcadeShop, key="order")
      buckets = d.Table(arcade.ArcadeBucketRepo, key="tier")
      odds = d.Table(arcade.ArcadeOddsTotalRepo, key="id")
      beyond = d.Table(arcade.ArcadeBeyondRepo, key="level")
  ```

- **Every Arcade subject, repository and model is on no list**: banned patterns, shortcuts (including hand joins, re-keyed loops, untyped reads and number formatting), subject shape, `Any` (mypy) and Pylance (pyright).
- **Joins with override files are declared**, with the "file names a bucket the build lacks" check carried by the declaration:

  ```python
  class ArcadeBucketRepo(Combined[ArcadeBucketRow]):
      primary = ArcadeBucketGroupRepo
      overrides = (JoinOverride(ArcadeBucketsFile, "bucket", by="tier", fields=("name",)),)
  ```

- **`ArcadeBonusRepo` has no `build`**: a declared section and its key.

  ```python
  class ArcadeBonusRepo(Repository[ArcadeBonus]):
      rows = Section(ArcadeBonus, "ArcadeShopInfo")
      place = Place("Arcade")
      row_key = "Bonus {position}"
  ```

- **Grouping is declared** (`Grouped(ArcadeBucketRewardRepo, by="tier", into="rewards")`); the level steps are a `Combined` of three required joins plus the currency override join. The old `arcade_beyond_repo` is folded into these.
- **Size**: subject + repositories + models 1,247 lines (1,307 at the first look); the subject 15.

## Left to fix (about 30 lines each)

1. **`ArcadeBucketRewardRepo` copies fields by hand.** Each row is rebuilt field by field from the draw, and a percentage is turned into a fraction by hand:

   ```python
   listed = None if one.panel_chance is None else one.panel_chance / 100
   return ArcadeBucketReward(tier=one.tier, id=one.reward, picture=picture_number(one.reward),
                             amount=one.amount, chance=one.chance, listed=listed, ...)
   ```

   Should be: a `Combined` over the draws, joined with the grant facts on the reward id; the panel's figure typed as a `Chance`, so nothing divides by 100 by hand.

2. **`ArcadeDrawRepo` picks the fact apart in `build`**: `fact.buckets`, `draws.get(str(tier))`, and a `(lower, upper) == (0, 1)` test for the jackpot. The jackpot behaviour (a bucket that grants every reward without a draw) is real game logic and may stay in a repository; reading the draws should be a declared section of the fact, not dictionary lookups.

## Guard gaps these show

The scan cannot yet see a model rebuilt field by field from another row, a `/ 100` unit conversion, or `.get` lookups on a fact's dicts inside a repository. Worth adding as shortcut kinds before the Caverns, so the same patterns are refused there.

## Next

Pass the two fixes to W115b and move on to the Caverns, with each Caverns file at zero on every list before the three pilots are shown together.
