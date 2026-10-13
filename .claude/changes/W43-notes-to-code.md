---
task: W43
bump: minor
format: true
renderer: false
---
- **Game facts the notes pages stated are read from the game's code.** New
  facts and the data they feed: `achievement_tasks` (each world's achievement
  task, the achievements it can count), `shop_task_purchases` (a task counting a
  shop purchase: each tier's and the running cost), `star_sign_drops` (the Time
  Candy a claim rolls, the item a kill drops), `talent_cap_boosters` (the
  talents raising a talent's highest level), `talent_book_conditions` (the
  miniboss, island and chat books: monsters, merit row, chance, phrase),
  `talent_enhancement_thresholds` (the bonus turning each enhancement on),
  `justice_rules` (the Justice case picker, its redraws and every change a
  case, speaker, verdict or mark makes), `emporium_unlocks` (a Jade Emporium
  upgrade's lab bonus, raised island count and jewels), `bubble_caps` (the most
  a bubble's bonus counts for where it is read), `coral_kid_swaps` (the Coral
  Kid text a companion's owner sees). Earlier in the work: `upgrade_vault_hints`,
  `equinox_upgrade_max`, `flurbo_shop_locks`, `talent_max_routes`,
  `library_book_max`, `merit_recipe_unlocks`, `starting_star_signs`.
- **A rule read from the code is published as structured fields**: each test
  an atom (a currency, a mark, a case, a speaker, a verdict, a chance as the
  game's expression), worded by the subject's module.
- **New repositories**: `AchievementTaskFacts`, `ShopTaskPurchaseFacts`,
  `TalentCapBoosterFacts`, `TalentEnhancementThresholdFacts`,
  `JusticeRuleFacts`, `EmporiumUnlockFacts`, `BubbleCapFacts`,
  `CoralKidSwapFacts`; `StarSign`, `TalentBook` and others gain fields.
- **Data pages**: Tasks (`tier_cost`, `total_cost`, `achievements`), Star Signs
  (`candy`, `candyHours`, `drop`, `dropOneIn`), Talent (`capRaisedBy`, `feeds`
  from the traced stat formulas, `enhancedAt`, book conditions), Caverns
  (`appears`, `redrawn`, `changes`, table `justiceChanges`), Sneaking (emporium
  unlocks), Card Pack (`states`: a card's rate under each player state), Alchemy
  (`cap`), Orion and Poppy (`repeat_step`), Coral Reef (`withCompanion`,
  `textWithCompanion`). Sailing reads The Edge's raised count from the code.
- **`core.extract.guards`**: the tests guarding a node, shared by the readers.
- **The notes check (`notes_audit.py`) fails on a note that is the game's own
  string or a bonus row the game already lists**, over every live notes page
  and the declared subjects' notes rule; a note kept on purpose is listed with
  its reason.
