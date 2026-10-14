# Bonus list hand rows and unread stacks (W55)

Answered by the maintainer on 2026-10-14, after the survey (`.claude/scratch/W55/survey.md`):
167 hand rows in 62 lists, 631 `?` stack pairs in 124 stats.

1. **A hand row the data already draws is deleted** (27 rows). This covers a copy beside the
   list's own data row (`Mining EXP Gain | Mining EXP` beside `Arcade Bonus (Mining EXP)`) and a
   row filed under a stat the game does not add it to: the % All Stat items are read inside
   STR/AGI/WIS/LUK through `EtcBonuses('46')`, and Wild Boar's `MealBonus('PxLine')` is read by
   Connection Range.
   *Reason*: a copy or a misfiled row is wrong. A list then loses that copy, never a bonus, so the
   brief's "same or more rows" check counts distinct game bonuses.
2. **A list with no stat gets one** (32 rows). The unnamed rule that computes the list's subject
   is named in `overrides/names/stat_names.toml` (`Summoning.WinBonus`,
   `CookingR.CookingMealBonusMultioo`, `Breeding.TotalEggCapacity`, `Labb.BonusLineWidth`, the
   prowess rules, …). Each list's call on its `Template:Skillingbonus/<Skill>` subpage gets
   `stat=`, as a one-off template edit with its own go. The hand rows then go.
   *Reason*: the game computes these lists. "Bonuses Multipliers" has 2 hand rows, and
   `Summoning.WinBonus` reads 8 bonuses.
3. **A mechanic no stat formula reads moves to its own notes page** (28 rows: slots, automation,
   active skills, instant purchases, unlocks, carry capacity). This needs a new page that the
   lists read as a second notes page, which is a `Module:Bonuses` change beyond this brief, so it
   is filed as a new task. In this task these rows stay where they are, each recorded with its
   reason ("a mechanic, not a bonus to <stat>").
   *Reason*: they are true and no data can draw them, and they are not bonuses to the list's stat.
4. **A term the formula reads without a source gets one** (A, 34 rows), and so does **a save read
   the repository skips** (B, 9 rows). Both go in `bonus_terms.toml` against existing
   repositories, system by system. A widened source that renames a drawn bonus waits for the
   articles naming it (the guide).
5. **Rows not yet found** (F, 37) are traced system by system. A row whose bonus the code does not
   hold is deleted. A row whose source cannot be read stays, with its reason.
6. **`?` stacks are read from the code by cause.** There are three:
   - the `.h` step of a map read, not looked through (420 grants, 122 stats);
   - a term held in a local that no later line of the rule reads (140 grants, 18 stats);
   - a DNSM cache value read back in a test (70 grants, 4 stats).

   A `?` stays only where the stat has no formula in the code.

## Later answers (2026-10-14)

7. **A term whose value only goes to a store the rule never reads back is not a bonus to
   that stat.** It leaves the stat's list. This affects 58 talents in Talent Points: the
   Talent Points routine also writes each talent's max level (`SkillLevelsMAX[n] = 100 +
   …`), which its sum never reads. A **Talent Max Level** stat that draws them in a list of
   their own is a new task, beyond this brief.
   *Reason*: listing them under Talent Points says they add points, which they do not.
