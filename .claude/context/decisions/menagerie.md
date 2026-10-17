# Luminous Menagerie page (build 1.23)

The maintainer's answers of 2026-10-17 on the survey of the Menagerie's
missions, unlocks, boosts, rank and Lumi.

## Where the game holds it

- Missions: `Research[52]` text, `[53]` step per claim, `[54]` base
  requirement, `[55]` unit; 33 rows. Pictures `MenaIconY<i>`.
- Unlocks: `Research[56]` text, `[62]` hover text (`_` for none); 25 rows.
  Pictures `MenaIconO<i>`.
- Boosts: `Research[57]` text, `[58]` bonus per level; 25 rows. Pictures
  `MenaIconP<i>`.
- Rules in the logic `MenagerieStuff`: `Cost` (mission requirement, unlock
  cost, boost cost), `CostExponent`, `UpgUnlocked` (missions shown, unlocks
  and boosts open by rank), `ShellEXPreq` (shells for the next rank),
  `LumiGainRate`, `BoostQTY`.
- `Research[59]`, `[60]`, `[61]` (the upgrades a Doubler applies to) belong to
  Minehead, Sushi Station and Jelly Operator, not to this page.

## Decisions

1. **A mission opens by slot, not by rank.** The table has a Slot column (the
   mission's position in the game's order); the slot sources (the "+N more
   Menagerie Missions" boost, Research Grid "Menagerie Missionary", Jade
   Emporium "Menagerie Maxxing", the Gem Shop bundle) are listed once above it.
   The game holds no rank per mission.
2. **The Missions table states each mission's requirement and its increment
   per claim**: base requirement and step as their own columns, with a
   claims box giving `base + step × claims`. The reward, 1 Shell per claim,
   is stated once above the table. A digits mission (Copper Sample, Gaming
   Bits) is drawn as the game draws it.
3. **An unlock's category is its picture.** The game holds the category
   (Sailing, Spelunk, Divinity, Jelly, Musselini, ...) only in the
   `MenaIconO` art. The notes page may link the picture to a relevant page.
4. **An unlock's hover text is a second line on its card**; rows whose text is
   `_` have none.
5. **A boost's calculator gives, at a level: the bonus, the cost of the next
   level, and the total cost from level 0.** The game sets no maximum level;
   there is no To Max line.
6. **A Rank section**: a calculator (rank in; shells for the next rank, total
   shells from rank 0, unlocks and boosts open) and one table of ranks 0-45
   with shells to next, total shells and what each rank opens. From rank 45 the
   requirement stays 14. Shell sources outside missions are listed.
7. **A Lumi section**: a table of the sources in `LumiGainRate`, each saying
   whether it multiplies the rate or adds to the additive percentage; base
   10/hr from rank 1, none at rank 0.
8. **Names**: article `Luminous Menagerie`; `Module:Menagerie`,
   `Module:Menagerie/data.json`, `Data:Menagerie Notes`. Pictures uploaded as
   `Menagerie Mission N.png`, `Menagerie Unlock N.png`,
   `Menagerie Boost N.png`, N from 1 in the game's order, each upload with
   its own go.
9. **Bonus lists**: this branch adds the 25 boosts to the bonus data code; the
   1.23 rollout publishes `Module:Bonuses/data.json`.

## After the build (the maintainer, 2026-10-17)

10. **Unlock 25 keeps its row with no picture.** Its icon, `MenaIconO24`, is
    the game's blank slot (107 bytes, identical to the unused mission slots);
    it is not uploaded, and the row draws a red link until the game ships one.
11. **The Lumi sources are a bonus list.** The 1.23 rollout adds
    `MenagerieStuff` to the stat blocks after this branch merges; that lists
    the Lumi rate's sources and puts the boosts in the stat lists they raise.
    The Lumi section then gets the bonus-list call.
12. **The Main Page tile is the editors'**: it needs a curated
    `Mainpage <name>.png`.
13. `wiki-data --only` builds every subject before narrowing; on 1.23
    Construction fails, so the new data page is created from the subject's
    own page text with an edit that refuses if the page exists.
