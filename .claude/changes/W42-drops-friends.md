---
task: W42
bump: minor
format: true
renderer: false
---
- **Masterclass drops by monster.** `Module:MasterclassDrops/data.json`: each
  fighting monster's Death Bringer bone and Arcane Cultist tachyon, by world,
  from the existing class-drop rules.
- **Verminous's Parchments.** New fact `royal_parchment_drops` and
  `RoyalParchmentDropsFacts`: a Royal Guardian drops a Parchment of Enchantment
  at 0.1% before bonuses, every other class a Parchment of Cease and Desist on
  every kill (1.20 onward). Verminous's class drops and both items' sources
  carry them.
- **The It's Your Birthday! gift from the code.** New fact `birthday_gift` and
  `BirthdayGiftDropFacts` (nine items, twice at 20%); the hand-typed rows leave
  `ability_drops.toml`, and the item sources read the repository (unchanged
  but for their origin). `Module:BirthdayCard/data.json` gains a `talent` table.
- **Skeleton Key.** `Module:SkeletonKey/data.json`: its prizes, the gold balls'
  ten amounts expanded from the code's formula.
- **Friend bonuses and event pet gambles across every build.** New facts
  `friend_bonuses` and `event_pet_gambles`, and two history files,
  `friend_bonuses.json` and `event_pets.json` (220 captures), with
  `FriendBonusHistoryRepo` and `EventPetHistoryRepo`.
  `Module:FriendBonuses/data.json` dates each bonus by the builds that offered
  it and publishes both level curves for the calculator;
  `Module:EventPets/data.json` gives each event edition's gamble.
- **Talent Book Library.** New fact `talent_book_levels` and
  `TalentBookLevelFacts`: both level formulas and the Summoning winner bonus's
  eight multipliers; `Module:TalentBookLibrary/data.json` publishes each figure
  (least 195, most 409 on 1.22).

Tests: the touched files and every test importing a changed module, run in the
task's worktree against a copy of 1.22's sections with the four new facts
extracted (528 passed, 40 skipped: builds this checkout does not hold, and the
real corpus). The whole suite was not run.
