# Update checklist: 1.25 -> 1.26

Read first: C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/.claude/context/updates/1.24.md (what broke, was slow and was missed last time).

- NOT RUN 2b-2c. cost rules: MissingIndex: no picture index for 1.26 at C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.26\pictures.json: run `wiki-pictures --version 1.26`
- NOT RUN 6c. rows with no picture: MissingIndex: no picture index for 1.26 at C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\exported\1.26\pictures.json: run `wiki-pictures --version 1.26`
- NOT RUN 4-7. wiki parts: --offline

## 1. Gained and read by no repository (44)
- section: GiftsSets
- section: ResourceFund
- section: GiftsPlushies
- section: GiftCodes
- section: OreMunch
- section: ResourceFundInfo
- code: packed of 16 in ActorEvents_713._customEvent_InsideCavernStuff
- code: chain of 12 in Design_23_23_EveryScene.init
- code: chain of 12 in ActorEvents_481._event_killDNQT
- code: packed of 10 in ActorEvents_510.init
- code: chain of 8 in ActorEvents_148._customBlock_CastAttack2
- code: chain of 8 in ActorEvents_124._customBlock_MonsterKill
- code: chain of 8 in ActorEvents_38._event_InvItem4custom
- code: packed of 8 in ActorEvents_623._event_13
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_672._event_Click, ActorEvents_672.init
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_672.init
- code: packed of 7 in ActorEvents_148._customBlock_CastAttack2, ActorEvents_203._customEvent_AFKclaim, ActorEvents_266._customBlock_OnPlayStart4
- code: packed of 7 in ActorEvents_672.init
- code: chain of 6 in ActorEvents_203._customEvent_AFKclaim
- code: chain of 6 in ActorEvents_481.init
- code: chain of 6 in Design_23_23_EveryScene.init
- code: chain of 6 in ActorEvents_232._event_4
- code: chain of 6 in ActorEvents_498._customEvent_DungeonStuffs, ActorEvents_498._customEvent_DungeonStuffs2
- code: array of 5 in ActorEvents_116._event_SkillsInfo
- code: array of 5 in ActorEvents_116._event_SkillsInfo
- code: array of 5 in ActorEvents_116._event_STAMPS3
- code: array of 5 in ActorEvents_786._event_DailyGifts
- code: array of 5 in ActorEvents_116._event_MenuDrawing2, ActorEvents_713._event_
- code: array of 5 in ActorEvents_116._event_STAMPS3
- code: array of 5 in ActorEvents_116._event_STAMPS3
- code: array of 5 in ActorEvents_116._event_STAMPS3
- code: array of 5 in ActorEvents_786._event_3
- code: array of 4 in ActorEvents_116._event_SkillsInfo
- code: array of 4 in ActorEvents_203._customEvent_AFKclaim, ActorEvents_670._customEvent_CavernStuffz, ActorEvents_670._customEvent_CavernStuffz2
- code: array of 4 in ActorEvents_786._customEvent_DailyGifts
- code: array of 4 in ActorEvents_786._event_3
- code: array of 4 in ActorEvents_786._event_3
- code: array of 4 in ActorEvents_116._event_MenuDrawing2, ActorEvents_312._event_3, ActorEvents_670._event_GrimoireVault
- code: array of 4 in ActorEvents_786._event_3
- code: array of 4 in ActorEvents_786._event_3
- code: constant of 1 in DailyGifts.SetsAvailable
- code: constant of 1 in DailyGifts.PlushieLvMax

## 1b. Sections whose row width changed (0)
none

## 1c. Entries marked as padding by hand: confirm each is still padding (0)
none

## 2. Facts that read before and fail now (1)
- tiny_cog_bonus: labels: piece 1 (holes: labels) matches 2 times, at bytes 4107540, 8776015; holes differing: labels (['Flaggy', 'Build', 'XP'] / ['x_Total_Flaggy_Rate', 'x_Total_Build_Rate', 'x_Total_Construction_XP_']); read by Module:Construction/data.json

## 2a. Facts whose rule the game removed (retired, not broken) (1)
- clamworks_class_exp: retired in 1.23: the game removed this rule (piece 1 (holes: above, per) matches nothing; holes not found: above, per; nearest at byte 4304185 (31% alike): `DNSM.h.AlchVials.h["7classexp"] / 100 + 1`; differs: `max(0, (OptionsListAccount[464] - $above) * $per)` where the code has `DNSM.h.AlchVials.h["7classexp"]`)

## 3. Repositories short of rows (3)
- TinyCogBonusFacts: 33 -> 0 (no rows exported)
- SushiKnowledgeBonusRepo: 64 -> 64 (its section grew by 1 rows)
- SushiRepo: 64 -> 64 (its section grew by 1 rows)

## 2b. Pages priced from a cost rule that do not build (0)
none

## 2c. Cost rules new on this build that no page reads (0)
none

## 2d. Claims about the game this build contradicts (0)
none

## 3b. Bonus rows no code asks for, new on this build (1)
- stale verdict: CompanionRepo 'r0d'

## 3c. Repositories the changelog holds back: fix each before publishing it (0)
none

## 3d. Bonus text against effect: judge each in text_effect.toml (29)
- BallotBonusRepo 5 (own multiplier summed with others): '}x Kill per Kill, making monster kills worth more for portals and Deathnote', reaches Tundra Killer Ring, Nebula Killer Ring, Dune Killer Ring, Magma Killer Ring, Spirit Killer Ring, Emerald Nametag, Advice on Murder One, Wonderful 5th Year Nametag, Singed Nametag, DEATH BRINGER
- CompassUpgrade Circle Supremacy (own multiplier summed with others): 'All Circle shaped Compass bonuses give }x higher bonuses!', reaches Abomination Slayer XXI
- EmperorBonusRepo 1 (own multiplier summed with others): '}x Deathbringer Extra Bones', reaches BONE BUBBLE
- EmperorBonusRepo 4 (own multiplier summed with others): '}x Windwalker Extra Dust', reaches DUST BUBBLE
- EmperorBonusRepo 6 (own multiplier summed with others): '}x Arcane Cultist Extra Tachyons', reaches TACHYON BUBBLE
- EmperorBonusRepo 8 (own multiplier summed with others): '}x Summoning Winner Bonuses', reaches 31
- EquipmentSetRepo GODSHARD_SET (own multiplier summed with others): '}x Higher Winners Bonuses from Summoning', reaches The Winz Lantern, Spectre Stars, Regalis My Beloved
- EquipmentSetRepo TROLL_SET (own multiplier summed with others): '}x Higher Bonuses from Tome', reaches Grey Tome Book
- GamingShopUpgradeRepo King Rat of Olde (Upgrade 3) (own multiplier summed with others): '}x chance to find Crowns', reaches Bonus 65
- GrimoireUpgradeRepo Grey Tome Book (own multiplier summed with others): '}x higher bonuses from the Tome', reaches TROLL_SET
- GrimoireUpgradeRepo Superior Crop Research (own multiplier summed with others): '}x higher bonuses from the Crop Scientist', reaches SCIENTERRIFIC, Properly Funded Research
- JarCollectible 16 (own multiplier summed with others): '}x Faster study rate for villager Bolaia', reaches Study Hall Stamp, Study All Nighter
- JellyObstructionRepo 14 (own multiplier summed with others): '}x Drop Rate', reaches Unagi Nigiri
- JellyObstructionRepo 28 (own multiplier summed with others): 'All earned Emperor Bonuses are }x bigger than before!', reaches Vicar of the Emperor, Bonus 51
- LabJewelRepo Black Diamond Rhinestone (own multiplier summed with others): "All meals now give a 1.}x higher bonus! Go ahead and check it out at the Dinner Menu! @ Doesn't apply to the meal that gives Line Width bonus.", reaches Red Mushroom, Sheepie
- LabJewelRepo Pyrite Pyramite (own multiplier summed with others): 'All players deal 1.}x more damage. This bonus is applied TWICE if all 4 Orange Jewels are active.', reaches Gilded Sword, Purple Salt, Chizoar Helmet, Skulled Helmet of the Divine, Knuckle Sabers, Molten Core Knucklers, Crackled Skull Destroyer, Pentastud Slapper, Mittens of the Gods, Slimsharp Fin, Diabolical Flesh Ripper, Magma Maul, Skull Lance, Elegant Spear, Massive Godbreaker, Shardsure Leif, Diabolical Continuit, Sediment Core Grunkler, Spine Tingler Sniper, Pristine Longbow, Doublestring Godshooter, Skullslip Hallow, Diabolical Opticule, Cattle Core Soothsayer Staff, Staff of the Undead Plague, Sparky Marble Staff, Magnifique Godcaster, Chizoar Bodyplate, Magma Core Wavemaille, Serrated Chest of the Divine, Magma Core Battleskirt, Spiked Leggings of the Divine, Magma Core Lavarunners, Devious Slippers of the Divine, Chaotic Amarok Pendant, Chizoars Blankie, Chizoars Caustic Scarf, Strung Tooth of the Divine, Slimy Necklace, Tenacity Ring, Neutron Ice Ring, Easter Egg Backpack, Blighted Chizoar Shard Cape, Riftwalker Wings, Hyper Obol of Supa Damagio, Hyper Obol of Mega Damagio, Frozen Obol of Chizoar's Rage, Molten Obol of Dead Divine, Dreadnaught Skull, Megalodon, Frost Prince, One of the Divine, Tome Expert Nametag, Gingerbread Nametag, Cactus Chain, Star Blobulyte Galaxy Chain, Beefy For Real, Animal Farm, Unadulterated Banking Fury, Opera Mask, The True Lantern, Sanctum of DMG, Bonus 46
- LegendTalentRepo Davey Jones Returns (own multiplier summed with others): "}x bonus to all the same stats that 'Davey Jones Training' gives, check it in W5 Gemshop. Also, -{% Minimum Travel Time", reaches SIEGE BREAKER, Dog, Bonuses/World 5/2
- ResearchGridBonusRepo 149 (own multiplier summed with others): 'You can now speak to Glimbo, and make trades with him! Also boosts coins dropped by monsters by }x!', reaches Glimbo BOGO Offer
- SneakingItemRepo NjTrP6 (own multiplier summed with others): '}x Kill per Kill', reaches Monster Decimator, KILL PER KILL, Fibers of Absence, POTENT HEMLOCK, Thanatos's Teachings, Skulltrick, Multikill
- SneakingUpgradeRepo Looting Ambition (own multiplier summed with others): 'Successfully sneaking now has a small chance of finding items. }x Item Find Chance.', reaches Meteorite
- SneakingUpgradeRepo Thick Skin (own multiplier summed with others): 'When detected, getting Knocked Out lasts for }x less time.', reaches Taunting Mark
- SpelunkingUpgradeRepo Uncanny Ability to Find Narrow Passages (own multiplier summed with others): 'You are now }x more likely to find the hole to the next Depth, making it easier to descend! Most of these are barely big enough to squeeze into... which is PERFECT!', reaches DEEP DEPTH
- Sushi Caviar Supreme (own multiplier summed with others): '}x bonuses from ALL Research upgrades', reaches Pirate Deckhand, 71, 72, 76
- Sushi Unagi Nigiri (own multiplier summed with others): '}x Drop Rate', reaches Gold Bangle
- TesseractUpgradeRepo Gambit Grandmaster (own multiplier summed with others): '}x higher total PTS in the Gambit Cavern', reaches 13, The Sicilian, 2:7, DEEP BLUE SQUARE, MURKY FABREGE EGG
- TesseractUpgradeRepo Vicar of the Emperor (own multiplier summed with others): 'All bonuses from defeating The Emperor are }x higher', reaches Bonus 51, Strabbury
- stale verdict: KillroySkullShopRepo 16
- stale verdict: TalentRepo 237
- stale verdict: VaultUpgradeRepo 60

## 3e. Reads refused, by row: bind the term or declare it the player's state (0)
none

## 3f. Save reads taken at a new account's value: confirm each in core/logic/new_account.py (3)
- JellyUpgradeFillRepo: read Spelunk[53] as a new account's value
- MineheadUpgradeFillRepo: read Spelunk[51] as a new account's value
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

## 6c. Rows with no picture and no recorded reason (0)
none

## 7. Notes that match no row (0)
none

## 7b. Bonus-list notes that repeat a bonus the game's data draws (0)
none

## 7c. Stats with bonuses that no page draws (0)
none

## 8. Patch notes against the changelog (0)
no patch notes were given (--patch-notes FILE)
