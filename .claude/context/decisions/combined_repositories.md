# Combined repositories

Answers of the maintainer, 2026-10-22, on the pattern for joining repositories
that describe one thing.

1. **Compose, sources kept.** A combined repository joins its source
   repositories by key into one row. The sources stay in the export and the
   app as building blocks; changelog and History read the combined one.
   Reason: a source stays one game table or one code fact, so a break stays
   contained.
2. **Item and Talent are out of scope.** `ItemRepo` and `TalentRepo` were
   joined by an earlier pass and are left as they are.
3. **Key: the primary source's key.** The thing's own table keys the row
   (`ArcadeBonus` "Bonus 0", `JadeEmporiumUpgrade` by name); every other
   source joins through a declared key map (cost "0" -> "Bonus 0"; the shop
   order's `upgrade_index` -> the upgrade's name, its place a field). Stored
   history keeps today's keys.
4. **Shared tables stay their own repository.** A table that holds one row
   for the whole system, not one per thing, is not joined onto the rows.
   Arcade's level steps (levels 101 and 102 on 1.23) multiply and price every
   bonus alike, so `ArcadeLevelStepRepo` stays apart and `ArcadeBonus` joins
   only `ArcadeBonusRepo` and `ArcadeBonusCostRepo`.
5. **The audit takes two kinds, listed before any merge beyond Arcade:**
   one-to-one per-thing tables of one system (a row and its cost, an upgrade
   and its shop place), and a system's one-row rules or fill tables. Each
   group is listed with its rows and key map; merging waits for the
   maintainer's go per group.
6. **The audit's groups are combined** (go on 2026-10-22): the 15 join
   candidates of the audit on 1.24, the 3 unsure groups after they are shown
   on real rows, and one system repository per system holding two or more
   one-row rules or fill tables. Groups left apart: one game table's
   positions shared by different things (Menagerie boosts, unlocks and
   missions; Sneaking floors and twins; Bubba's lists; Spelunking tools and
   amber; Research shapes and notes), and a row naming another
   (an endless round's win bonus), which stays a reference field.
7. **Of the three unsure groups only the cog tiers combine.** The basic and
   boost cog rolls name the same tiers (tier 0 Nooby in both). A monument's
   reward and its unlock share a slot number and are different things
   (reward 0:0 "+{% Mining Efficiency", unlock 0:0 "Swords deal {~} damage");
   Orion's six bonuses are one upgrade's ("Bonuses of Orion"), a child list,
   not a row per upgrade. Both stay apart.
