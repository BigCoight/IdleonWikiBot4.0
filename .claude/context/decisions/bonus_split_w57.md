# Bonus stats split by branch and item, notes page names (W57)

Answered by the maintainer on 2026-10-15, after the survey (build 1.22 and the live wiki).

1. **Talent Max Level is one list, the raised talent named in each row.** 23 bonuses raise a
   talent's max level: 14 are plain sums into `SkillLevelsMAX[n]`, 9 are written through
   `Math.max(100 + Math.min(...), ...)` (talents 114, 129, 294, 309, 474, 489, 39, Buncha Banana,
   Quest KAPOW!). A term is a store by the assignment target it sits in, not by its stacking tag,
   so the 9 leave Talent Points as well.
   *Reason*: one list is found at once and keeps every row; the target talent is a field of the row.
2. **`ExpMulti` and `ForgeStats` split by their numeric branches.** The `stat_formulas` fact reads
   `N == e` branches. Class EXP loses its Alchemy-only terms to an Alchemy EXP stat; Forge splits
   into Capacity, Speed and Extra Bar Chance, with `ForgeSpeeed` and `ForgeEtcDetails` added as
   stat blocks; the oil barrels come from `ItemRepo`, so their hand rows go.
   *Reason*: the speed and extra-bar bonuses live in those two functions and the branch has no
   other home.
3. **A stat's total over equipped items and obols is listed item by item.** The `TotalStats`
   running total over `EquipmentOrder` becomes one grant per item or obol that carries the stat;
   the unresolved `EtcBonuses`/`TotalStats` terms resolve the same way.
4. **All Skill AFK Gains is a stat** holding the terms `AFKgainrates` shares across skills
   (`AFKgainzzALL`, `AFKgainzzALLmulti`); each skill's list includes it instead of repeating
   them. Default, not overruled.
5. **Mechanic rows get `Data:Skilling Mechanics Notes`**, read by `Module:Bonuses` as a second notes
   page.
6. **Notes pages are moved to `Notes`**: `Data:Companion Notes`, `Data:Gem Shop Notes` (Title Case,
   as the guide says), `Data:Talent Notes`, `Data:Tome Notes`. `Data:NPCNotes` is the guide's
   acronym spelling and stays. Redirects are left; readers are repointed first.
7. **The Mutation card's Chance To Evolve chip shows level 0** (`first_effect`, 13%), as the Cost
   column does with `first_cost`.

## Measured on build 1.22 (2026-10-15)

- **Stores** are read by the entry written into, not by the stacking tag. Through `Math.max` and
  `Math.min` into the same entry, through a test that guards only the store (`0 < x && (S[658] = x)`),
  and by computed key (`DNSM.L[i] = DNSM.L[i] + x` is read by any read of `L`). A rule that returns a
  constant sets values and stores nothing. Result: 21 max-level bonuses (talents 81, 143, 51, 293, 368,
  52, 488, 533, 53, 38 twice, 54, 114, 129, 294, 309, 474, 489, 39, Buncha Banana, Quest KAPOW!), none
  left under Talent Points; FAST BOI TALENT, BUFF BOI TALENT and SMART BOI TALENT, which add into
  `TalentDLbonus[i]`, return to Talent Points (the previous rule had dropped them as stored).
- **Numeric branches**: `ExpMulti` 0, 5, 19, 999 and 1–14; `ForgeStats` 0–5. Class EXP loses the 11
  Alchemy-only bonuses and the six `SkillStats` includes that belonged to other branches; `ExpMulti.5`
  is Alchemy EXP (11 bonuses). `ForgeSpeeed` and `ForgeEtcDetails.BarsMade` are stat blocks: Forge Speed
  has 4 oil barrels, the Brimstone Forge Slot and the Godshard card; Extra Bar Chance has 3 barrels and
  the Brimstone Forge Slot. `FoodBonuses(·)` returns 1 for any `…ForgeEffectBonus`, so a barrel adds its
  `Amount` percent unchanged.
- **All Skill AFK Gains** is the Mining branch's shared statements (`AFKgainzzALL`, `AFKgainzzALLmulti`):
  97 grants, 80 bonuses. Each skill's list keeps those rows, since an include draws a sentence, not rows.
- **Worn items**: `TotalStats` sums `ItemDefinitions[item][stat]` over `EquipmentOrder` rows 0 and 1 into
  `TotalStatsDN` before the stat's rule runs. Six totals (STR, AGI, WIS, LUK, Defence, Weapon Power) are
  read: 390, 379, 334, 265, 283 and 383 items, 783 new bonuses (one per item, its stat line as text); a
  bonus a list already named keeps its name and the item's stat line is `Name (Stats)`. Not read: the
  obols (no obol reaches this loop), Accuracy, Dung_Power and the six skill Power stats (the loop tests the
  equipped item's internal name against `PowerSuffixes`, which no repository holds).
- **The data page** grows from 1,458,318 to 1,740,333 bytes of the 2,097,152 the wiki allows. Worn items are plain names: a hover card for each filled the include size of eight skill articles.
- **Mechanic rows** (31) move to `Data:Skilling Mechanics Notes`; 15 hand rows go because their list now
  draws the bonus from the data (Sharing Some Smarts, the Brimstone Forge Slot, 7 barrels, 6 AFK rows).
  Two lists switch to the new stats: Alchemy EXP Gain and Forging. Skill AFK stays on its own rows: drawn from All Skill AFK Gains (88 rows, 18 before) it filled the template include size of the Spelunking article (1.90 MB of 2.10 MB before); the six rows dropped for it are restored.
