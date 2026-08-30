# DamageDealed

4 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Mastery](#mastery)
- [Max](#max)
- [Min](#min)
- [RNG](#rng)

---

### Mastery

```
min(
    0.8, 0.35
    - Talent(2, 113 = BLIND ADRENALINE) / 100
    + (
        cache.DNSM.AlchBubbles.Mastery
        + CardBonus(21 = +{% Minimum Damage)
        + Talent(1, 123 = MASTERY UP)
        + EtcBonus("21" = % MASTERY)
    ) / 100
)
```

**Uses:** `CardBonus`, `EtcBonus`, `Talent`  
**Reads:** `DNSM`  

### Max

```
t = cache.DNSM.TotStatMAP
if cache.DNSM.TotStatMAP.MaxDmg812 is not set:
    t = cache.DummyNumbersStatManager
    i = CustomMaps.ClassStatTypes
    i = TotalStats(str(i[str(ReturnClasses(save.CharacterClass)[0])][0]))
        * (
            1
            + (
                Talent(1, 95 = STRENGTH IN NUMBERS)
                + (
                    Talent(1, 455 = KNOWLEDGE IS POWER)
                    + Talent(1, 20 = LUCKY HIT)
                )
                + cache.DNSM.AlchBubbles.W6
                + cache.DNSM.AlchBubbles.A6
                + cache.DNSM.AlchBubbles.M6
            ) / 100
        )
    t.DamageDealtSTATtype = i
    i = []
    t = cache.DummyNumbersStatManager
    cache.DummyNumbersStatManager.DamageDealtLIST = i
    cache.DummyNumbersStatManager.DamageDealtLIST.push(
        pow(
            (
                TotalStats("Weapon_Power")
                * (
                    1
                    + (
                        Talent(1, 97 = CARRY A BIG STICK)
                        + Talent(1, 277 = HIGH POLYMER LIMBS)
                        + Talent(1, 457 = POWER OVERWHELMING)
                        + Holes("CosmoBonusQTY", 2, 4)
                    ) / 100
                )
                + Talent(1, 5 = SHARPENED AXE)
            ) / 3, 2
        )
        + (
            cache.DummyNumbersStatManager.DamageDealtSTATtype
            + GoldFoodBonuses("BaseDamage")
            + min(
                150, 2
                * TotalStats("Weapon_Power")
                + cache.DummyNumbersStatManager.DamageDealtSTATtype
            )
        )
        + ArcadeBonus(0 = +{ Base Damage)
        + Summoning("OwlBonuses", 1, 0)
        + Summoning("VaultUpgBonus", 0, 0)
        + Summoning("VaultUpgBonus", 20, 0) * Summoning("VaultKillzTotal", 5, 0)
    )
    cache.DummyNumbersStatManager.DamageDealtLIST[0] += (StampBonus("BaseDmg")
      + EtcBonus("16" = BASE DAMAGE)
      + ArbitraryCode("StatueBonusGiven0")
      + (cache.DNSM.BoxRewards.basedmg
      + (cache.DNSM.AlchBubbles.bdmgHP
      * getLOG(max(PlayerHPmax() - 250, 1))
      + cache.DNSM.AlchBubbles.bdmgSPD
      * (Log2(max(PlayerSpeedBonus() - 0.1, 0)) / 0.25)
      + (cache.DNSM.AlchBubbles.bdmgMP * getLOG(max(PlayerMPmax() - 150, 1)) + (CardBonus(4 = +{ Base Damage) + Labb("SigilBonus", "Blank", 4, 0))))))
    if cache.DummyNumbersStatManager.DamageDealtLIST[0] > 4000:
        cache.DummyNumbersStatManager.DamageDealtLIST[0] = 4000
          + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[0] - 4000, 0.91), 0)
        if cache.DummyNumbersStatManager.DamageDealtLIST[0] > 15000:
            cache.DummyNumbersStatManager.DamageDealtLIST[0] = 15000
              + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[0]
              - 15000, 0.84), 0)
    cache.DummyNumbersStatManager.DDoTdn = 0
    t = cache.DummyNumbersStatManager
    i = new StringMap()
    t.DDoTmap = i
    for index in range(floor(save.FoodSlotsOwned)):
        if "Blank" != save.EquipmentOrder[2][index]
            and save.EquipmentQuantity[2][index] != 0:
            t = save.ItemDefinitionsGET
            if "BaseDmgBoosts" == t[str(save.EquipmentOrder[2][index])].Effect:
                i = cache.DummyNumbersStatManager
                t = save.ItemDefinitionsGET
                i.DDoTmap = t[str(save.EquipmentOrder[2][index])]
                t = cache.DummyNumbersStatManager
                t.DDoTdn = cache.DummyNumbersStatManager.DDoTdn
                  + cache.DummyNumbersStatManager.DDoTmap.Amount
                    * FoodBonuses(
                        cache.DummyNumbersStatManager.DDoTmap.Effect + "EffectBonus"
                    )
    cache.DummyNumbersStatManager.DamageDealtLIST[0] += cache.DummyNumbersStatManager.DDoTdn
    cache.DummyNumbersStatManager.DamageDealtLIST.push(
        1
        + (
            pow(cache.DummyNumbersStatManager.DamageDealtSTATtype, 0.7)
            + Summoning("VaultUpgBonus", 27, 0) * Summoning("VaultKillzTotal", 6, 0)
            + Summoning("VaultUpgBonus", 15, 0) * save.OptionsListAccount[338]
            + (
                0.4
                * Summoning("VaultUpgBonus", 10, 0)
                + GetBribeBonus("30" = Muscles on Muscles)
            )
            + GetBribeBonus("20" = Photoshopped Dmg Range)
            + (
                StampBonus("PctDmg")
                + FarmingStuffs("LankRankUpgBonus", 14, 0)
                + ArbitraryCode("StatueBonusGiven22")
                + Talent(1, 113 = BLIND ADRENALINE)
            )
            + getLOG(PlayerHPmax()) * Talent(1, 86 = MEAT SHANK)
            + getLOG(PlayerMPmax()) * Talent(1, 446 = OVERCLOCKED ENERGY)
            + Summoning("OwlBonuses", 2, 0)
            + Summoning("RooBonuses", 4, 0)
            + Bubbastuff("BubbaRoG_Bonuses", 4, 0)
            + Summoning("VaultUpgBonus", 80, 0)
            + Spelunk("ShopUpgBonus", 64, 0)
        ) / 100
    )
    cache.DummyNumbersStatManager.DamageDealtLIST[1] *= (1
      + Talent(1, 284 = VEINS OF THE INFERNAL)
      * (min(100, save.Lv0[2]) / 10)
      / 100)
        * (1 + Summoning("WinBonus", 0, 0) / 100)
        * (
            1
            + (
                Talent(2, 463 = CHOPPIN IT UP EZ)
                  * floor(save.FamilyValuesMap.MinigameHiscores[0] / 25)
                + cache.DNSM.AlchBubbles.W12
                + (
                    cache.DNSM.AlchBubbles.A12
                    + cache.DNSM.AlchBubbles.M12
                )
                + TalentCalc(31 = SKILLAGE DAMAGE)
                + TalentCalc(110 = APOCALYPSE ZOW)
                + Talent(1, 125 = PRECISION POWER) * TalentCalc(125 = PRECISION POWER)
                + TalentCalc(485 = VIRILE VIALS)
                + (
                    TalentCalc(305 = LOOTY MC SHOOTY) / 50
                    + TalentCalc(470 = PAPERWORK GREAT...) / 10
                    + Holes("B_UPG", 57, 0)
                )
                + Talent(1, 290 = SPEEDNA)
                  * floor(min(PlayerSpeedBonus() - 1, 10) / 0.15)
                + (
                    TalentCalc(656 = DREAMER DAMAGE)
                    + getLOG(save.OptionsListAccount[161])
                      * Talent(1, 649 = FILTHY DAMAGE)
                    + getLOG(save.OptionsListAccount[71])
                      * Talent(1, 638 = DUNGEONIC DAMAGE)
                    + min(
                        ArbitraryCode("TotalQuestsComplete"),
                        Talent(1, 658 = QUEST KAPOW!)
                    )
                )
                + Divinity(
                    "Bonus_Minor",
                    save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 7
                )
            ) / 100
        )
        * GoldFoodBonuses("Damage")
    cache.DummyNumbersStatManager.DamageDealtLIST.push(
        WorkbenchStuff("AdditionExtraDMG", 0, 0)
        * (1 + cache.DNSM.AlchVials["7dmg"] / 100)
        * (1 + RiftStuff("eclipseSkulls", 0) / 100)
        * (1 + GamingStatType("PaletteBonus", 34, 0) / 100)
        * (1 + save.Dream[6] / 10)
        * (1 + Ninja("PristineBon", 0, 0) / 100)
        * (1 + Summoning("SummUpgBonus", 79, 0) / 100)
        * (1 + Holes2("Cglunko_upgBon", 19, 0) / 100)
        * (
            1
            + (
                GetBuffBonuses(108, 2)
                + Thingies("FriendBonusStatz", 0, 0)
                + cache.DNSM.StarSigns.PctDmg
                + max(0, save.Divinity[25] - 10) * getbonus2(1, 507, -1)
                + floor(max(0, save.Lv0[0] - 200) / 50) * getbonus2(1, 50, -1)
            ) / 100
        )
        * (
            1
            + (
                Summoning("GrimoireUpgBonus", 35, 0)
                + GetSetBonus("LUSTRE_SET", "Bonus", 0, 0)
                + Shrine(0 = Woodular Shrine)
                + Holes("MonumentROGbonuses", 0, 6)
                + (
                    cache.DNSM.BoxRewards["12c"]
                    + (
                        cache.DNSM.BoxRewards["21c"]
                        + cache.DNSM.BoxRewards["23c"]
                    )
                    + cache.DNSM.FamBonusQTYs[20]
                )
                + Sailing("ArtifactBonus", 25, 0)
                + AtomCollider("AtomBonuses", 9, 0)
                + Breeding("ShinyBonusS", "Nah", 5, -1)
                + GamingStatType("MSA_Bonus", 0, 0)
                + save.OptionsListAccount[178] * Dreamstuff("AllShimmerBonuses", 0)
                + FarmingStuffs("CropSCbonus", 0, 0)
                + Summoning("VaultUpgBonus", 41, 0)
                  * getLOG(save.OptionsListAccount[346])
            ) / 100
        )
        * (
            1
            + (
                RiftStuff("RiftSkillETC", 0)
                + cache.DNSM.AlchBubbles.pctDmg1
                + cache.DNSM.AlchBubbles.pctDmg2
                + cache.DNSM.AlchBubbles.pctDmg3
                + Sailing("ArtifactBonus", 2, 0)
                + Sailing("ArtifactBonus", 8, 0)
                + cache.DNSM.AlchBubbles.W5 * floor(
                    max(
                        TotalStats("STR"),
                        TotalStats("LUK")
                    ) / 250
                )
                + cache.DNSM.AlchBubbles.A5 * floor(
                    TotalStats("AGI") / 250
                )
                + cache.DNSM.AlchBubbles.M5 * floor(
                    TotalStats("WIS") / 250
                )
                + WorkbenchStuff("ConstMasteryBonus", 1, 0)
                + Summoning("TomeBonus", 0, 0)
                + Windwalker("CompassBonus", 48, 0)
                + FarmingStuffs("ExoticBonusQTY", 41, 0)
                + save.OptionsListAccount[419]
            ) / 100
        )
        * (
            1
            + (
                Talent(1, 6 = GILDED SWORD)
                + (
                    SaltLick(9 = +{% Total Damage dealt.)
                    + EtcBonus("45" = % TOTAL DAMAGE)
                    + prayersReal(15, 0)
                )
                + MainframeBonus(0)
                + (
                    MainframeBonus(11)
                    + MainframeBonus(110)
                )
                + Sailing("ArtifactBonus", 27, 0)
                + Sailing("ArtifactBonus", 29, 0)
                + Holes("B_UPG", 84, 100)
                + ArcadeBonus(46 = +{% Total Damage)
                + save.OptionsListAccount[435]
            ) / 100
        )
        * (
            1
            + (
                Companions(10 = Frog)
                + Companions(156 = Valenslime)
                + CardBonus(42 = +{% Total Damage)
                + CardSetBonuses(0 = {% EXP if below Lv 50, "5")
            ) / 100
        )
        * (
            1
            + (
                20 * Breeding("PetArenaBonus", "0", 2, 0)
                + 40 * Breeding("PetArenaBonus", "0", 15, 0)
                + (
                    chipBonuses("dmg")
                    + MealBonus("TotDmg")
                )
                + 2 * AchieveStatus(58 = Big Frog Angry)
                + 3 * AchieveStatus(59 = Big Frog Furious)
                + (
                    5
                    * AchieveStatus(60 = Big Frog Big Sad) + 5
                    * AchieveStatus(62 = Big Frog Big Mad)
                )
                + 2 * AchieveStatus(119 = Tomb Raider)
                + 3 * AchieveStatus(120 = Tomb Defiler)
                + 5 * AchieveStatus(121 = Tomb Completionist)
                + 4 * AchieveStatus(189 = Equinox Visitor)
                + 2 * AchieveStatus(185 = Boss Defeated)
                + 3 * AchieveStatus(186 = Manager Defeated)
                + 5 * AchieveStatus(187 = Kingpin Defeated)
                + (
                    AchieveStatus(240 = The True Pirate)
                    + AchieveStatus(280 = Maple Logger)
                )
                + 3 * AchieveStatus(297 = Chemical Collector)
                + (
                    2 * AchieveStatus(303 = Legendary Flag)
                    + 2 * AchieveStatus(364 = Legumulucky)
                    + 4 * AchieveStatus(354 = Leet Lanterns)
                    + 3 * AchieveStatus(375 = Summoning CM)
                )
                + Divinity("BlesssBonus", 7, 0)
                + Divinity("BlesssBonus", 8, 0)
            ) / 100
        )
        * max(
            (1 - Talent(1, 24 = CURSE OF MR LOOTY BOOTY) / 100)
            * (1 - GetBuffBonuses(124, 2) / 100)
            * max(
                0.01, 1
                - (
                    prayersReal(6, 1)
                    + prayersReal(13, 1)
                ) / 100
            ), 0.05
        )
    )
    cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1
      + Minehead("BonusQTY", 0, 0) / 100)
        * (1 + Minehead("WepPowDmgPCT", 0, 0) / 100)
        * (1 + RoyalG("StatueBon", 0, 0) / 100)
    t = save.WeeklyBoss
    if "g" in save.WeeklyBoss:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1
          + min(150, save.WeeklyBoss.g)
          / 100)
    if save.QuestComplete.Cactolyte3 == 0
        and save.CharacterClass == 2
        and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Quest47 >= 1:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 0.5
          * cache.DummyNumbersStatManager.DamageDealtLIST[2]
    if cache.DummyNumbersStatManager.DamageDealtLIST[1] > 100:
        cache.DummyNumbersStatManager.DamageDealtLIST[1] = 100
          + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[1] - 100, 0.86), 0)
    if cache.DummyNumbersStatManager.DamageDealtLIST[1] > 2000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[1] = 2000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[1] / 2000000, 0.5)
    if cache.DummyNumbersStatManager.DamageDealtLIST[1] > 100000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[1] = 100000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[1] / 100000000, 0.3)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 100:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 100
          + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] - 100, 0.86), 0)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 20000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 20000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] / 20000000, 0.8)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 500000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 500000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] / 500000000, 0.6)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 2000000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 2000000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] / 2000000000, 0.45)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 15000000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 15000000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] / 15000000000, 0.36)
    if cache.DummyNumbersStatManager.DamageDealtLIST[2] > 60000000000:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 60000000000
          * pow(cache.DummyNumbersStatManager.DamageDealtLIST[2] / 60000000000, 0.28)
    cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1
      + EtcBonus("72" = % DAMAGE MULTI)
      / 100)
        * (1 + EtcBonus("75" = % DAMAGE BONUS) / 100)
        * (1 + EtcBonus("104" = % BIGGER DAMAGE) / 100)
        * (1 + Summoning("VotingBonusz", 1, 0) / 100)
        * (1 + Holes2("Fountain_BonTOT", 1, 16) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 49, 0) / 100)
        * (1 + 0.1 * GamingStatType("SuperBitType", 64, 0))
        * (1 + 10 * floor((96 + save.OptionsListAccount[232]) / 100) / 100)
        * (1 + CardBonus(96 = +{% Total Damage Multi) / 100)
        * max(1, FarmingStuffs("StickerDMGmulti", 0, 0))
        * (
            1
            + (
                Summoning("TomeBonus", 6, 0)
                + AchieveStatus(371 = Straw Hat Stacking)
                + AchieveStatus(384 = W6 is Donezo)
            ) / 100
        )
        * (1 + max(0, min(2, RiftStuff("KillroyDMG", 0) / 100)))
    cache.DummyNumbersStatManager.DamageDealtLIST[2] *= max(1, (1
      + Companions(12 = Ancient Golem))
      * (1 + Companions(33 = Chippy))
      * (1 + 2 * Companions(160 = Glunko The Massive))
      * (1 + 0.5 * Companions(168 = Crystal Glunko))
      * (1 + Companions(170 = Magician Grub)))
        * (1 + min(1.5 * RunCodeOfTypeXforThingY("CardLv", "Crystal6"), 15) / 100)
        * (1 + Summoning2("MeritocBonusz", 5, 0) / 100)
    if save.BundlesReceived.bon_a == 1:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = 1.5
          * cache.DummyNumbersStatManager.DamageDealtLIST[2]
    cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1
      + cache.DNSM.FamBonusQTYs[80]
      / 100)
    if Thingies("ReliquariumInPosession", 0, 0) == 1:
        cache.DummyNumbersStatManager.DamageDealtLIST[2] = pow(cache.DummyNumbersStatManager.DamageDealtLIST[2], 4
          / (5 + save.OptionsListAccount[473]))
    t = cache.DNSM.TotStatMAP
    t.MaxDmg812 = cache.DummyNumbersStatManager.DamageDealtLIST[0]
        * cache.DummyNumbersStatManager.DamageDealtLIST[1]
        * cache.DummyNumbersStatManager.DamageDealtLIST[2]
return cache.DNSM.TotStatMAP.MaxDmg812
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `AtomCollider`, `Breeding`, `Bubbastuff`, `CardBonus`, `CardSetBonuses`, `Companions`, `Divinity`, `Dreamstuff`, `EtcBonus`, `FarmingStuffs`, `FoodBonuses`, `GamingStatType`, `GetBribeBonus`, `GetBuffBonuses`, `GetSetBonus`, `GoldFoodBonuses`, `Holes`, `Holes2`, `Labb`, `Log2`, `MainframeBonus`, `MealBonus`, `Minehead`, `Ninja`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `ReturnClasses`, `RiftStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `Sailing`, `SaltLick`, `Shrine`, `Spelunk`, `StampBonus`, `Summoning`, `Summoning2`, `SushiStuff`, `Talent`, `TalentCalc`, `Thingies`, `TotalStats`, `Windwalker`, `WorkbenchStuff`, `chipBonuses`, `getLOG`, `getbonus2`, `indexOf`, `prayersReal`, `push`  
**Reads:** `BundlesReceived`, `CharacterClass`, `CustomMaps`, `DNSM`, `Divinity`, `Dream`, `DummyNumbersStatManager`, `EquipmentOrder`, `EquipmentQuantity`, `FamilyValuesMap`, `FoodSlotsOwned`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `Lv0`, `OptionsListAccount`, `PixelHelperActor`, `QuestComplete`, `UserInfo`, `WeeklyBoss`  

**Engine residue:** `engine-behavior`, `index-search`

### Min

```
DamageDealed("Max")
    * DamageDealed("Mastery")
```

**Uses:** `DamageDealed`  

**Follows on to:** [Mastery](#mastery), [Max](#max)

### RNG

```
cache.DNSM.DamageDealtMAX = DamageDealed("Max")
if cache.DNSM.DamageDealtMAX < 1000000000:
    cache.DNSM.DamageDealtMAX = ceil(cache.DNSM.DamageDealtMAX)
    return if save.dummyCritDmgMulti == 1
        then max(
            randomInt(
                ceil(
                    cache.DNSM.DamageDealtMAX
                    * DamageDealed("Mastery")
                ),
                ceil(cache.DNSM.DamageDealtMAX)
            ), 1
        )
        else max(
            randomInt(
                floor(
                    cache.DNSM.DamageDealtMAX
                    * min(DamageDealed("Mastery") + 0.35, 1)
                ),
                floor(cache.DNSM.DamageDealtMAX)
            ), 1
        )
else:
    return cache.DNSM.DamageDealtMAX
        * randomFloatBetween(DamageDealed("Mastery"), 1)
```

**Uses:** `DamageDealed`  
**Reads:** `DNSM`, `dummyCritDmgMulti`  

**Follows on to:** [Mastery](#mastery), [Max](#max)
