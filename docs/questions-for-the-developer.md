# Questions for the developer

Everything here is something the bundle does not say, or says ambiguously. Where
the data suggests an answer we say so — **confirming a guess is faster than
explaining from scratch.**

Generated in part by `python -m tools.questions`. Measured on 1.19.

---

## 1. Save containers — which are real save data?

`getGameAttribute` reaches 121 containers. We prefix them all `save.`, meaning
"the player's saved state". AJ has confirmed that is wrong for at least one.

- **`DNSM` is a cache, not save data.** Confirmed by AJ. It is 2,409 sites across
  302 of 997 rules — our single largest mislabelling.
- **Do all `DN` / `zDN` suffixed keys mean "do not save"?** 1,040 of DNSM's 262
  distinct keys end that way. A yes settles most of the 2,409 at once.
- **Are `DNSM` and `DummyNumbersStatManager` the same object?** The bundle uses
  both as `getGameAttribute` keys — 6,329 and 994 call sites. We render them as
  two containers because that is what it says.
- **Which of these are saved, and which are derived?** Top by usage:
  `PixelHelperActor` (325), `OptionsListAccount` (298), `Holes` (239),
  `PlayerDATABASE` (108), `UserInfo` (106), `DummyList` (105), `Ninja` (102),
  `OtherPlayers` (99), `Research` (86), `Spelunk` (82), `Lv0` (80),
  `Sailing` (51), `GemItemsPurchased` (48), `CurrentMap` (45), `AFKtarget` (38).

## 2. Numbered save slots — what does each hold?

**52 containers, 1,794 sites, read with a literal index and nothing anywhere names
them.** Slot lists are what we actually see used, not the full width.

- `PixelHelperActor` — 325 sites, slots 0–9, 11, 21–27
- `OptionsListAccount` — 262 sites, 120 distinct slots in 26..607
- `Holes` — 235 sites, 23 slots in 0..31
- `UserInfo[0]` — 105 sites, only slot 0
- `DummyList` — 105 sites, slots 1, 2
- `Spelunk` — 81 sites, 19 slots in 0..46
- `Lv0` — 80 sites, slots 0–4, 11–20
- `Sailing` — 51 sites, slots 1, 2, 3
- `GemItemsPurchased` — 48 sites, 24 slots in 2..139
- `Ninja` — 38 sites, slots 100, 102, 103, 105, 106, 107
- `AnvilPAstats` — 32 sites, slots 1–5
- `Tasks` — 31 sites, slots 0, 2, 3, 4
- `Sushi` — 29 sites, slots 0–5, 7
- `DungUpg` — 28 sites, slots 0, 1, 2, 4, 5
- `GamingSprout` — 27 sites, slots 28, 29, 32, 33
- `Bubba` — 25 sites, slots 0–5
- `SailChests[0]` — 25 sites, only slot 0
- `Gaming` — 24 sites, slots 0–3, 7, 8, 12
- `NONdummies` — 23 sites, 14 slots in 8..68
- `Compass` — 22 sites, slots 0–4

**Why we will not guess.** Three of these share a name with a shipped table, and
the slots used land *inside* that table's row count 13 times out of 14 —
`Research` 10 of 10, `TowerInfo` 2 of 3, `DungItems` 1 of 1. So matching by name
gives confident wrong labels that only trip a bounds check once.

Note this list may shrink once question 1 is answered — some are likely caches.

## 3. Ragged section indices — 24 unknown, and they block 28 repository ports

Each is one entry of a ragged section. **These are the single biggest unblocker in
the project**: `docs/still-to-port.md` lists 28 repositories blocked on exactly
these. Our guess is from the data at that index; the width is the row count.

**`Spelunky` — blocks `BubbaGiftRepo`, `BubbaMegafleshRepo`, `BubbaCharismaBonusRepo`, `ClamworksBonusRepo`, `DancingCoralBonusRepo`, `TomeEpilogueBonusRepo`, `ElixirRepo`**

- `[36]` w6 — `Hustle, Rizz, Joy, Courage, Mindful, Savvy`. **Charisma trait names?** `[37]` is already `CharismaBonus`.
- `[35]` w6 — `}x____, -$%_Costs, }x_Happiness, +{%_Dice_luk, +{%_2x_LVs, +{%_Coins`. **Bonus text for those six traits?**
- `[39]` w6 — `Beeg_Slice, Beach_Ball, Numbahs, Red_Die, Slabcakes, Surprise_Box`. **Bubba gift names?** `[41]` is already `GiftPassiveBonus`.
- `[40]` w6 — `}x_extra_Meat_Slice_production…`. **Bonus text for those six gifts?**
- `[38]` w12 — `+1%_Meat_Slices_produced_per_total_upgrade_level…`, `Bubba's_Idl…`. **Bubba upgrade descriptions?** `[33]` is `Bubbastuff`, `[34]` `SmokeMeat_Multi`.
- `[6]` w15 — `Pebble_Cove, Sedimeadow, Rustbelt_03, Blushpit, Chucklemire, Lunarheim…`. **Spelunking island names?**
- `[7]` w15 — `6, 10, 19, 29, 39, 49, 69, 99, 54, 59, 64, 69, 79, 100…`. **Per-island cost or depth threshold?** Note it is not monotonic — it resets at the 9th entry.
- `[14]` w15 — `World's_End_island_&_Omnipotent_Artifact_tier_unlocked_in_Sailing!`. **Per-island unlock text?**
- `[16]` w12 — `For_the_current_player,_{%_of_all_stamina_used_is_given_right_back!…`. **Elixir effects?** `[17]` is `ElixirEffectQTY`.
- `[23]` w9 — `+{%_Daily_Reef_Coral, +{%_Spelunking_POW, +{%_Spelunking_Amber_gain…`. **Coral reef bonuses?** `[22]` is `DancingCoralCOST`, `[24]` `DancingCoralBonus`.
- `[27]` w9 — `Pearls_you_find_are_worth_$_instead_of_just_1…`. **Clamworks bonuses?** `[28]` is `ClamBonuses`, `[29]` `Clam_Cost`.

**`SummonEnemies` — blocks `SummonEnemyBonusRepo`**

- `[4]` w133 — `Jonesy_and_his_Lil_Mushies, Lex_and_her_Hoppy_Frogs, _, _, TP_Pete_Jr…`. **Summon battle names?** Note the blanks.
- `[1]`, `[2]`, `[3]` all w133, all numeric — `26,27,20,21…` / `41,18,21,17…` / `8,9,10,11…`. **Three per-enemy stats. Which three?**
- `[6]` w32 — `<x_Total_DMG, <x_Jade_Gain, <x_Farming_SPD, <x_Artifact_Find…`. **Endless-mode bonus text?**

**`NinjaInfo` — blocks `EventShopBonusRepo`, `MeritocratyBonusRepo`, `VoteBonusRepo`**

- `[37]` w42 — `1, 5, 20, 30, 60, 80, 125, 180, 250, 400…`. **Rank thresholds?** `[36]` is `LankRankUpgBonus`.
- `[39]` w102 — `Golden_Tome_@_Adds_a_new_DMG_Multi_bonus_type…`, `35`, `Stamp…`. **Event shop stock?** Width 102 with mixed types suggests rows of several fields flattened.

**`HolesInfo` — blocks 12 hole repositories**

- `[54]` w77 — `+{%_VILLAGER|EXP_GAIN, +{%_BRAVERY|SWORD_MAX_DMG, +{%_BELL_RING|访_PING_RATE`. **Measurement bonus text?** `[55]` is `MeasurementBaseBonus`, `[52]` `MeasurementBonusTOTAL`.

**Others**

- `PlayerCapacities[0]` w40 — `["0","1","InvBag1"], ["1","1","InvBag2"]…`. **Inventory bag capacity table?**
- `PlayerCapacities[1]` w50 — same shape with `InvStorage1…`. **Storage chest capacities?**
- `WeeklySHOP[0]` w12 — `["Galaxy_UI","50","UImain_a","filler","0"]…`. **UI skin shop stock?** Blocks `WeeklyShopRepo`.
- `EmperorBon[0]` w12 — `}x_Ninja_Stealth, }x_Deathbringer_Extra_Bones, $%_cheaper_Farming_Upgrades`. **Emperor bonus text?** `[1]` and `[2]` are both already `EmperorBon`. Blocks `EmperorBonusRepo`.
- `CosmoUpgrades[0]` w9 — `[["25","0","Monumental_Vibes","All_of_your_Monument_Bonuses_are_}x_higher!…"]]`. **The upgrade table itself?** Blocks `CosmoUpgradeRepo`.

## 4. Three suspected off-by-ones

Bindings currently rest on rule evidence alone. Deferred by AJ, not urgent.

- `Spelunky[34] = SmokeMeat_Multi` — right index, or off by one?
- `Spelunky[37] = CharismaBonus` — right index, or off by one?
- `HolesInfo[52] = MeasurementBonusTOTAL` — right index, or off by one?

## 5. Asset families

- **325 families unnamed**; only 53 have any evidence beyond a row count, so our
  proposal loop stops after about three rounds.
- **272 have nothing but a size**, and 127 families match some repository's row
  count exactly — which we treat as no evidence at all, having been burned twice.
- **What we ask:** a mapping from asset-file prefix to what the family is.
  17,936 assets catalogued, 4,898 named (27.3%).

## 6. Small confirmations

- **Scene-name typos** — `Junglej`, `GrasslandaTown`, `zDesertaTown`. Intentional?
  We publish verbatim.
- **`scenes[15]`** — banned players go to `fb.get().scenes[15]`, which reads like
  `PlayerSelect`. Every scene file's own string pool says `SewerB`, 159 of 159.
  Confirm.
- **Row naming** — which shipped tables have canonical row names the wiki should
  use, where we currently key on a name taken from the row itself?

---

## Ours, not his

- **`2.32` reports 14,196 assets; `2.28`, `2.35` and `1.18` report none.** The
  asset manifest comes from the OpenFL manifest inside `N.js`, not from
  `default.pak`, so a codefile bundle *can* carry one — but then the other three
  should too. Check before quoting it.

## Answered

Nothing yet. Strike entries here with a line saying whether the answer went to
`overrides/` or `context/decisions_log.md`.
