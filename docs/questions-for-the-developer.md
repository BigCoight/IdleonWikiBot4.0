# Questions about Legends of Idleon's data

Questions about the game's own data, from reading the shipped bundle. Where the
data suggests an answer it is offered as a guess — **confirming or correcting one
is quicker than explaining from scratch.**

Section and index names are the game's own. All measurements are from build
`1.19` / Steam `23860451`.

---

## 1. Which `getGameAttribute` containers are saved, and which are runtime?

- **Is `DNSM` a save value or a cache?** *(Believed a cache of calculated values.)*
- **Do the `DN` and `zDN` key suffixes mean "not saved"?** 1,040 of DNSM's 262
  distinct keys end that way.
- **Are `DNSM` and `DummyNumbersStatManager` the same object?** Both appear as
  `getGameAttribute` keys — 6,329 and 994 call sites.
- **Which of these are saved, and which are derived at runtime?**
  `PixelHelperActor`, `OptionsListAccount`, `Holes`, `PlayerDATABASE`, `UserInfo`,
  `DummyList`, `Ninja`, `OtherPlayers`, `Research`, `Spelunk`, `Lv0`, `Sailing`,
  `GemItemsPurchased`, `CurrentMap`, `AFKtarget`.

## 2. What does each numbered slot hold?

52 containers are indexed with a literal number somewhere in the game's formulas,
and nothing in the shipped data names the slots. Listed slots are the ones
actually used, not the full width.

- `PixelHelperActor` — 0–9, 11, 21–27
- `OptionsListAccount` — 120 slots between 26 and 607
- `Holes` — 23 slots between 0 and 31
- `Spelunk` — 19 slots between 0 and 46
- `Lv0` — 0–4, 11–20
- `GemItemsPurchased` — 24 slots between 2 and 139
- `NONdummies` — 14 slots between 8 and 68
- `Ninja` — 100, 102, 103, 105, 106, 107
- `Gaming` — 0–3, 7, 8, 12
- `Sushi` — 0–5, 7
- `Bubba` — 0–5
- `DungUpg` — 0, 1, 2, 4, 5
- `AnvilPAstats` — 1–5
- `Compass` — 0–4
- `Tasks` — 0, 2, 3, 4
- `GamingSprout` — 28, 29, 32, 33
- `Sailing` — 1, 2, 3
- `UserInfo` — 0 only
- `SailChests` — 0 only
- `DummyList` — 1, 2

A partial answer is still worth having. `Research`, `TowerInfo` and `DungItems`
also share a name with a shipped table, and their slots fall inside that table's
row count — but not always, so the tables are assumed **not** to be the key.

## 3. What is at these ragged-section indices?

Each is one entry of a section whose entries have differing widths. `w` is the
number of rows in that entry.

**`Spelunky`**

- `[36]` w6 — `Hustle, Rizz, Joy, Courage, Mindful, Savvy`. *Charisma trait names?*
- `[35]` w6 — `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`. *Bonus text for those six?*
- `[39]` w6 — `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`. *Gift names?*
- `[40]` w6 — `}x_extra_Meat_Slice_production…`. *Bonus text for those six gifts?*
- `[38]` w12 — `+1%_Meat_Slices_produced_per_total_upgrade_level…`, `Bubba's_Idl…`. *Bubba upgrade descriptions?*
- `[6]` w15 — `Pebble_Cove, Sedimeadow, Rustbelt_03, Blushpit, Chucklemire, Lunarheim…`. *Island names?*
- `[7]` w15 — `6, 10, 19, 29, 39, 49, 69, 99, 54, 59, 64, 69, 79, 100…`. *Per-island cost or threshold?* It is not monotonic — it resets at the 9th entry.
- `[14]` w15 — `World's_End_island_&_Omnipotent_Artifact_tier_unlocked_in_Sailing!`. *Per-island unlock text?*
- `[16]` w12 — `For_the_current_player,_{%_of_all_stamina_used_is_given_right_back!…`. *Elixir effects?*
- `[23]` w9 — `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain…`. *Coral reef bonuses?*
- `[27]` w9 — `Pearls_you_find_are_worth_$_instead_of_just_1…`. *Clamworks bonuses?*
- `[34]` is read as `SmokeMeat_Multi` and `[37]` as `CharismaBonus`. **Are those the right indices, or off by one?**

**`SummonEnemies`**

- `[4]` w133 — `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr…`. *Battle names?* Some entries are blank.
- `[1]`, `[2]`, `[3]` — all w133, all numeric: `26,27,20,21…` / `41,18,21,17…` / `8,9,10,11…`. *Three per-enemy stats — which three?*
- `[6]` w32 — `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find…`. *Endless-mode bonuses?*

**`NinjaInfo`**

- `[37]` w42 — `1, 5, 20, 30, 60, 80, 125, 180, 250, 400…`. *Rank thresholds?*
- `[39]` w102 — `Golden_Tome_@_Adds_a_new_DMG_Multi_bonus_type…`, `35`, `Stamp…`. *Event shop stock?* The mixed types suggest several fields flattened into one list.

**`HolesInfo`**

- `[54]` w77 — `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE`. *Measurement bonus text?*
- `[52]` is read as `MeasurementBonusTOTAL`. **Right index, or off by one?**

**Others**

- `PlayerCapacities[0]` w40 — `["0","1","InvBag1"], ["1","1","InvBag2"]…`. *Bag capacities?*
- `PlayerCapacities[1]` w50 — same shape with `InvStorage1…`. *Storage chest capacities?*
- `WeeklySHOP[0]` w12 — `["Galaxy_UI","50","UImain_a","filler","0"]…`. *UI skin shop stock?*
- `EmperorBon[0]` w12 — `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades`. *Emperor bonus text?*
- `CosmoUpgrades[0]` w9 — `[["25","0","Monumental_Vibes","All_of_your_Monument_Bonuses_are_}x_higher!…"]]`. *The upgrade table itself?*

## 4. Asset file names — what does each family count through?

17,936 files are catalogued from the OpenFL manifest; **325 filename prefixes
cannot be matched to what they depict.** Each of these is built by name somewhere
in the code, so the number in the filename indexes *something* — the question is
which table.

Format: `prefix` — how many files, the numbering, and where the game builds the
name.

- `Titan` — 35 files, 0–34. Built where the game reads `Titans`. **The Titan
  table?** This one looks answered by the code itself and wants only a yes.
- `NPCtoken` — 41 files, 1–41. Built in `OnPlayStart3`.
- `EquipmentNametag` — 37 files, numbered 1–41 (so four gaps). Built in
  `Gallery.InitializeNametagBonuses`.
- `EquipmentStatues` — 32 files, 1–32. Built in `RandomEvent.BossKilledNice` and
  `WeeklySHOP`, reading `InventoryOrder` and `CurrentMap`.
- `StatueG` — 33 files, 1–33. Built in `QuestComplete`, `initialize2`.
- `EquipmentKeychain` — 30 files, 0–29. Built in `GiveItem`.
- `StampC` — 29 files, numbered 1–121. Built in `RunCodeOfType.StampNames` and
  `StampDetails`. **Why 29 files across a range of 121?**
- `Ribbon` — 28 files, 0–27. Built in `initialize3`, `ActionBlock`.
- `CardsZ` — 27 files, 0–26. Built in `performETCaction`, reading
  `ItemDefinitionsGET` and `Cards`.
- `CardsJ` — 25 files, numbered 1–99. Built in `OnPlayStart3`, `initialize2`.
- `CardsX` — 23 files, 0–22. Built in `dungeonKill`.
- `Trophy` — 25 files, 1–25. Built in `Gallery.InitializeTrophyBonuses`.
- `NjItem` — 15 files, 0–14. Built in `performETCaction` and `Ninja.GenerateItem`.
- `Fish` — 14 files, 1–14. Built in `CreateMonster`, `ResourceGather`.
- `FishingRod` — 13 files, 1–13. Built in `AFKgains`, `AFKfoodsTimeRedux`.
- `WorshipSkull` — 12 files, 1–12. Built in `SkillStats`, `skillstats2`.
- `CritterCard` — 11 files, 1–11. Built in `TrappingStuffs`.
- `PetEgg` — 11 files, 1–11. Built in `SkullShopDesc`, `MonsterDrops`.
- `Dung` — 8 files, 1–8. Built in `TotalStats`.
- `SoulCard` — 8 files, 1–8. Built in `CastAttack2`.

**Three sub-questions the numbering raises:**

- **`CardsZ`, `CardsJ`, `CardsX`** — three separate card families at 27, 25 and
  23 files. What distinguishes them?
- **`StampC` and `CardsJ`** are numbered far beyond their file count — 29 files
  across 1–121, 25 across 1–99. Are the gaps deliberate, or unused slots?
- **`EquipmentNametag`** is 37 files across 1–41. Which four are missing, and why?

The remaining **305 prefixes have nothing but a file count**, which is not enough
to identify them. A prefix-to-content mapping for those would be the single
largest naming win — 4,898 of 17,936 files are named today, 27.3%.

## 5. Small confirmations

- **Scene name spellings** — `scenes.mbs` gives `Junglej`, `GrasslandaTown` and
  `zDesertaTown`. Intentional?
- **`scenes[15]`** — banned and kicked players are sent here. It reads as though
  it should be a player-select screen; the scene's own name is `SewerB`. Correct?
- **Row names** — do the shipped tables have canonical row names, where the only
  name available is one taken from inside the row?
