# Update checklist: 1.23b -> 1.24

Read first: C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.claude/context/updates/1.23.md (what broke, was slow and was missed last time).

- NOT RUN 4-7. wiki parts: --offline

## 1. Gained and read by no repository (0)
none

## 1b. Sections whose row width changed (0)
none

## 1c. Entries marked as padding by hand: confirm each is still padding (0)
none

## 2. Facts that read before and fail now (0)
none

## 2a. Facts whose rule the game removed (retired, not broken) (1)
- clamworks_class_exp: retired in 1.23: the game removed this rule (piece 1 (holes: above, per) matches nothing; holes not found: above, per; nearest at byte 4246435 (31% alike): `DNSM.h.AlchVials.h["7classexp"] / 100 + 1`; differs: `max(0, (OptionsListAccount[464] - $above) * $per)` where the code has `DNSM.h.AlchVials.h["7classexp"]`)

## 3. Repositories short of rows (0)
none

## 2b. Pages priced from a cost rule that do not build (0)
none

## 2c. Cost rules new on this build that no page reads (0)
none

## 2d. Claims about the game this build contradicts (0)
none

## 3b. Bonus rows no code asks for, new on this build (3)
- CompanionRepo w7c3: Guppy got memory of goldfish... Guppy forgot what his bonus is, for now...
- EventShopUpgradeRepo Menagerie Shell: Instantly get +5 Shells for the Luminous Menagerie
- stale verdict: CompanionRepo 'r0d'

## 3c. Repositories the changelog holds back: fix each before publishing it (0)
none

## 3d. Bonus text against effect: judge each in text_effect.toml (0)
none

## 3e. Reads refused, by row: bind the term or declare it the player's state (0)
none

## 3f. Save reads taken at a new account's value: confirm each in core/logic/new_account.py (6)
- JellyUpgradeFillRepo: read Companions(...) as a new account's value
- JellyUpgradeFillRepo: read Spelunk[53] as a new account's value
- MineheadUpgradeFillRepo: read Companions(...) as a new account's value
- MineheadUpgradeFillRepo: read Spelunk[51] as a new account's value
- SushiUpgradeFillsRepo: read Companions(...) as a new account's value
- SushiUpgradeFillsRepo: read Spelunk[52] as a new account's value

## 4. Pages that would change (0)
none

0 pages are unchanged.

## 5. Renamed rows and the page moves they need (0)
none

## 6. Pictures the wiki lacks (0)
none

## 6b. Animations the wiki holds an older copy of, or lacks (0)
none

## 6c. Rows with no picture and no recorded reason (69)
- AchievementRepo: 1 row(s) (Mobless)
- AlchemyBubbleRepo: 88 row(s) (Liquid Shop: LUMINOUS SHELL, Vials: 40-40 PURITY, Vials: ANEARFUL, Vials: ASH AGUA, Vials: BALL PICKLE JAR, ...)
- AlchemyLiquidShopCostRepo: 80 row(s) (13:0, 13:1, 13:10, 13:11, 13:12, ...)
- ArmoryUpgradeRepo: 14 row(s) (Command Rank, Compounding Outposting, Farmer Joe, Intel Rank, Military Rank, ...)
- BallotBonusRepo: 35 row(s) (0, 1, 10, 11, 12, ...)
- BellBonusRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- BellMethodRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- BigFishBonusRepo: 7 row(s) (Advice on Being Smart, Advice on Being Tired, Advice on Life and Death, Advice on Materialism, Advice on Murder One, ...)
- BolaiaStudyRepo: 18 row(s) (0, 1, 10, 11, 12, ...)
- BreedingArenaBonusRepo: 32 row(s) (0, 1, 10, 11, 12, ...)
- BreedingPetRepo: 51 row(s) (Pet0, Pet1, Pet10, Pet11, Pet3, ...)
- BreedingUpgradeRepo: 13 row(s) (Blooming Axe, Breedability Mobs, Egg Capacity, Failsafe Restitution Cloud, Fence Extension, ...)
- BribeRepo: 41 row(s) (AFKeylogging, Artifact Pilfering, Artificial Demand, Bottle Service, Bottomless Bags, ...)
- BubbaUpgradeRepo: 28 row(s) (1st Slice, 2X Smoke, 2nd Slice, 3rd Slice, Bargain, ...)
- CardSetBonusRepo: 13 row(s) (0, 1, 10, 11, 12, ...)
- ClamworksPromotionRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- CompanionRepo: 6 row(s) (bubbab, caveA, ghost, shovel, slimmer, ...)
- CompassUpgrade: 2 row(s) (Grumblo's Guarantee, Stop Drop and Roll)
- CookingMasteryRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- CoralKidUpgradeRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- CosmoUpgradeRepo: 33 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- CoveUpgradeRepo: 24 row(s) (0, 1, 10, 11, 12, ...)
- DancingCoralUpgradeRepo: 9 row(s) (0, 1, 2, 3, 4, ...)
- DungeonFlurboShopRepo: 6 row(s) (EquipmentRings18, Key0, Key1, Key2, Key3, ...)
- DungeonPassiveRepo: 2 row(s) (Dungeon, Flurbo)
- EmperorBonusRepo: 12 row(s) (0, 1, 10, 11, 2, ...)
- EquinoxChallengeRepo: 77 row(s) (0, 1, 10, 11, 12, ...)
- EquinoxUpgradeRepo: 14 row(s) (0, 1, 10, 11, 12, ...)
- EquipmentSetRepo: 19 row(s) (AMAROK_SET, CHIZOAR_SET, COPPER_SET, DEMENTIA_SET, DIABOLICAL_SET, ...)
- ExoticMarketUpgradeRepo: 60 row(s) (4 LEAF CLOVER, 5 LEAF CLOVER, BETTER DAY I, BETTER DAY II, BETTER EXOTIC, ...)
- FarmingCropScientistRepo: 10 row(s) (0, 1, 2, 3, 4, ...)
- FarmingMarketUpgradeRepo: 16 row(s) (BIOLOGY BOOST, EVOLUTION GMO, EXP GMO, LAND PLOTS, LAND RANK, ...)
- FractalIslandBonusFacts: 8 row(s) (0, 1, 2, 3, 4, ...)
- GambitBonusRepo: 19 row(s) (0, 1, 10, 11, 12, ...)
- GameClassRepo: 4 row(s) (CALM BASICS, INFINILYTE, RAGE BASICS, SAVVY BASICS)
- GamingPalette: 37 row(s) (Babby Blue, Balmy Red, Bleu Royale, Bold Teal, Bright Cyan, ...)
- GamingShopUpgradeRepo: 8 row(s) (Bog Log (Highest Round), Immortal Snail (Bits Multiplier), Immortal Snail (Reset Chance If It Fails), Immortal Snail (Success Chance), King Rat of Olde (Crown Chance), ...)
- GamingSuperbit: 72 row(s) (+1 LV for all Talents per 100 Class LV over 500.      Total Bonus: +{ LV, +1 Max Evolution for all plants. This is 10Mx rarer than normal evolutions, +1 Max Evolution for all plants. This is 20x rarer than normal evolutions, +1 Max Evolution for all plants. This is 250Kx rarer than normal evolutions, +1 Max Evolution for all plants. This one is 250x rarer than normal, ...)
- GemShopItemRepo: 111 row(s) (Bonuses/World 1&2/1, Bonuses/World 1&2/2, Bonuses/World 1&2/3, Bonuses/World 1&2/4, Bonuses/World 1&2/5, ...)
- GrimoireUpgradeRepo: 1 row(s) (Ripped Page)
- HarpStringRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- HoleBuildingRepo: 1 row(s) (NameNameName)
- HoleMeasurementRepo: 17 row(s) (0, 1, 10, 11, 12, ...)
- ItemRepo: 6 row(s) (CardsC13, CardsC14, CardsC15, CardsD12, CardsD13, ...)
- KillroySkullShopRepo: 20 row(s) (0, 1, 10, 11, 12, ...)
- LampWishRepo: 12 row(s) (1000000 Opals, A Moderate Discount, Another Try, Bring Them Back, Infinite Resources, ...)
- MeritocracyBonusRepo: 28 row(s) (0, 1, 10, 11, 12, ...)
- MineheadOpponent: 1 row(s) (21)
- MonumentRewardRepo: 28 row(s) (3:0, 3:1, 3:2, 3:3, 3:4, ...)
- MsaBonusFacts: 11 row(s) (0, 1, 10, 2, 3, ...)
- NamedBonusRepo: 7 row(s) (ArcMultBon, ConstBuildBONUSES:3, Have_ban_k, Have_ban_l, Have_ban_m, ...)
- OrbletMarketUpgrade: 10 row(s) (BARGAIN, EMULSION, FULL CLEAR, GLORIFICATION, HYDRATION, ...)
- OrionBonusRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- PoppyBonusRepo: 7 row(s) (0, 1, 2, 3, 4, ...)
- PostOfficeBox: 24 row(s) (Blacksmith Box, Box of Gosh, Box of Unwanted Stats, Bug Hunting Supplies, Carepack From Mum, ...)
- ResearchGridBonusRepo: 238 row(s) (0, 1, 10, 100, 101, ...)
- RiftSkillMasteryFacts: 133 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- RoyalStatueRepo: 8 row(s) (0, 1, 2, 3, 4, ...)
- SailingCaptainBonusRepo: 5 row(s) (0, 1, 2, 3, 4)
- SpelunkingChapterRepo: 7 row(s) (Burning Crusade, Decay surrounds, Kelp Primeval, No escape, Sunken Plunder, ...)
- SpelunkingElixirRepo: 12 row(s) (1, 10, 11, 12, 2, ...)
- StarSignRepo: 94 row(s) (Activelius, Agitagi, All Rounder, All Rounderi, Artifosho, ...)
- SummoningUpgradeRepo: 81 row(s); 81 with a sprite the wiki lacks (Allstar, Another Slot, Beefier Units, Bloomy, Blue Essence Ballin', ...)
- SummoningWinBonusRepo: 32 row(s) (0, 1, 10, 11, 12, ...)
- TalentRepo: 280 row(s) (126, 128, 134, 150, 151, ...)
- TaskShopUpgradeRepo: 49 row(s) (0:0, 0:1, 0:2, 0:3, 0:4, ...)
- TomeBonusRepo: 6 row(s) (0, 1, 2, 3, 4, ...)
- TomeEpilogueBonusRepo: 10 row(s) (0, 1, 2, 3, 4, ...)
- ZenithMarketUpgradeRepo: 12 row(s) (BUBBLE BOOST, CLASSY GOGO, DOUBLE CLUSTER, GIGA SYMBOLS, KINGDOMERCIAL, ...)
python -m idleonwikibot wiki-files --version 1.24 --pictures

## 7. Notes that match no row (0)
none

## 7b. Bonus-list notes that repeat a bonus the game's data draws (0)
none

## 7c. Stats with bonuses that no page draws (0)
none

## 8. Patch notes against the changelog (12)
- # Halloween Event v1.24 (in-game patch notes, 22 October 2026)
    in the changelog: 1.24, 2026
    not in it: Halloween Event, October
- ## New Content
    in the changelog: nothing
    not in it: New Content
- Halloween Event is LIVE! Ends November 9th
    in the changelog: nothing
    not in it: Halloween Event, LIVE, Ends November
- Collect 50 Treats from monsters every day, and open them for rare event goodies, hats, gems and more! There's TWO new unique hats to collect, the Witch Hat and the Stiltmole Mask, as well as previous event hats you may have missed!
    in the changelog: Witch Hat, Stiltmole Mask
    not in it: Collect, Treats, There's TWO
- Spin the Event Wheel in town to earn Event PTS, Nametags, and Research gains! You can get free wheel plays by collecting 50 treats daily, and by leaving IdleOn open. FYI, this event game gives 2.45 PTS on avg.
    in the changelog: Research, You, PTS
    not in it: Spin, Event Wheel, Event PTS, Nametags, IdleOn, FYI, 2.45
- Spend Event PTS in the Halloween Pumpkin's Event Shop for permanent bonuses! There's lots of new goodies to add to your event collection!
    in the changelog: nothing
    not in it: Spend Event PTS, Halloween Pumpkin's Event Shop, There's
- Pipsqueak now gives their bonus, granting +2 Omnijade for Ninja Knowledge, as well as boosting the effect of Omnijade to +2 LVs per day without raising cost. Omnijade are also earned via Luminous Menagerie, so Pipsqueak is not the only source.
    in the changelog: Luminous Menagerie
    not in it: Pipsqueak, Omnijade, Ninja Knowledge, LVs
- Raised the Max LV of Superior Sushi Skillz upgrade at Sushi Station by +10
    in the changelog: Sushi Station
    not in it: Raised, Max LV, Superior Sushi Skillz
- Don't forget to get your Gemshop Freebie from the Limited Time section!
    in the changelog: nothing
    not in it: Don't, Gemshop Freebie, Limited Time
- New Halloween Bundle in the gemshop!
    in the changelog: nothing
    not in it: New Halloween Bundle
- ## Quality Improvements
    in the changelog: nothing
    not in it: Quality Improvements
- Nothing this time around.
    in the changelog: nothing
    not in it: Nothing
