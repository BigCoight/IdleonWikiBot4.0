# ExpMulti

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ExpMulti](#expmulti)

---

### ExpMulti

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
if e == 0:
    t = cache.DNSM
    i = TotalStats("LUK")
    t.ExpGainLUK = i
    cache.DNSM.ExpGainLUK2 = 0
    cache.DNSM.ExpGainLUK3 = 0
    if cache.DNSM.ExpGainLUK < 1000:
        t = cache.DNSM
        i = (pow(cache.DNSM.ExpGainLUK + 1, 0.37) - 1) / 30
    else:
        t = cache.DNSM
        i = (cache.DNSM.ExpGainLUK - 1000)
            / (cache.DNSM.ExpGainLUK + 2500) * 0.8 + 0.3963
    t.ExpGainLUK = i
    if save.Tasks[2][0][2] > 0:
        for index in range(len(save.GetPlayersUsernames)):
            if save.UserInfo[0] != save.GetPlayersUsernames[index]:
                t = save.PlayerDATABASE
                t = save.Lv0[0] < t[str(save.GetPlayersUsernames[index])].Lv0[0]
            else:
                t = true
            if not t:
                break
            if round(index + 1) == len(save.GetPlayersUsernames):
                t = cache.DNSM
                t.ExpGainLUK2 = 3
                    * save.Tasks[2][0][2] + Summoning("VaultUpgBonus", 12, 0)
                if GamingStatType("SuperBitType", 19, 0) == 1:
                    cache.DNSM.ExpGainLUK3 = 50
    if save.Lv0[0] < 50:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + CardSetBonuses(
            0 = {% EXP if below Lv 50, "0"
        )
    if save.Lv0[0] < 120:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + MealBonus("Clexp")
    t = save.WeeklyBoss
    if "c" in save.WeeklyBoss:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + min(
            150,
            save.WeeklyBoss.c
        )
    if save.Lv0[0] < 10:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + 150
    elif save.Lv0[0] < 30:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + 100
    elif save.Lv0[0] < 50:
        t = cache.DNSM
        t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + 50
    t = cache.DNSM
    t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + Divinity(
        "Bonus_Minor",
        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 4
    )
    t = cache.DNSM
    t.ExpGainLUK2 = cache.DNSM.ExpGainLUK2 + CardSetBonuses(
        0 = {% EXP if below Lv 50, "5"
    )
    if save.BundlesReceived.bun_q == 1:
        t = cache.DNSM
        t.ExpGainLUK3 = cache.DNSM.ExpGainLUK3 + 20
    t = cache.DNSM
    t.ExpGainLUK4 = Windwalker("CompassBonus", 51, 0)
      + (Holes("B_UPG", 47, 0) + (ExpMulti(999)
      + (Summoning("GrimoireUpgBonus", 24, 0)
      + (Summoning("VaultUpgBonus", 3, 0) + (Summoning("VaultUpgBonus", 35, 0) * getLOG(save.OptionsListAccount[345]) + Holes("B_UPG", 83, 40))))))
    cache.DNSM.ExpGainLUK5 = 1
    if save.PixelHelperActor[26].ActorEvents_713._GenINFO[17] == 1:
        t = cache.DNSM
        t.ExpGainLUK5 = cache.DNSM.ExpGainLUK5
            * max(1, getbonus2(1, 429, -1))
    t = cache.DNSM
    t.ExpGainLUK5 = cache.DNSM.ExpGainLUK5
        * max(
            1,
            (1 + 9 * Companions(37 = Whallamus))
            * (1 + Companions(33 = Chippy))
            * (1 + 4 * Companions(160 = Glunko The Massive))
            * (1 + Companions(32 = Whale))
            * (1 + 0.2 * Breeding("PetArenaCrucBonus", "0", 15 = 1.20X CLASS EXP, 0))
            * (1 + MenagerieStuff("BoostQTY", 23, 0) / 100)
            * Stuff2("CelestialSkullBonus", 0, 0)
            * (1 + 0.4 * Companions(168 = Crystal Glunko))
            * (1 + Companions(34 = Bunny))
            * (1 + Companions(145 = Eggroll))
            * (1 + JellyOperation("RoG_BonusQTY", 30, 0) / 100)
            * (1 + JellyOperation("RoG_BonusQTY", 62, 0) / 100)
            * (
                1
                + min(0.5, Companions(128 = Baby Troll))
                + 0.25 * CompLV2(128)
            )
            * (
                1
                + (
                    ResearchStuff("Grid_Bonus", 130, 0)
                    + ResearchStuff("Grid_Bonus", 131, 0)
                    + ResearchStuff("Grid_Bonus", 132, 0)
                    + ResearchStuff("Grid_Bonus", 152, 0)
                ) / 100
            )
            * (1 + FarmingStuffs("StickerBonus", 0, 0) / 100)
            * (1 + 0.1 * GamingStatType("SuperBitType", 63, 0))
            * (1 + Thingies("ZenithMarketBonus", 9, 0) / 100)
            * max(1, min(1.01, 1 + Companions(50 = Santa Snake) / 2500))
        )
        * (1 + EtcBonus("84" = % BONUS CLASS EXP) / 100)
        * (1 + CardBonus(100 = +{% Class EXP Multi) / 100)
        * (1 + ArcadeBonus(60 = +{% Class XP multi) / 100)
        * (1 + cache.DNSM.AlchVials["7classexp"] / 100)
        * pow(
            max(1, getbonus2(1, 434, -1)),
            Windwalker("TotalTitanKills", 0, 0)
        )
    t = cache.DNSM
    t.ExpGainLUK5 = cache.DNSM.ExpGainLUK5
        * (1 + ArcaneType("ArcaneMapMulti_bon", 1, 0) / 100)
        * (1 + Spelunk("BigFishBonuses", 4, 0) / 100)
        * (1 + Thingies("DancingCoralBonus", 3, 0) / 100)
        * pow(
            1
            + Thingies("CoralKidUpgBonus", 2, 0) / 100,
            max(0, save.Divinity[25] - 10)
        )
        * (1 + CardSetBonuses(0 = {% EXP if below Lv 50, "12") / 100)
        * (1 + Bubbastuff("BubbaRoG_Bonuses", 6, 0) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 15, 0) / 100)
        * (1 + StampBonus("classxp") / 100)
        * (1 + 5 * Dreamstuff("CloudBonus", 70) / 100)
        * (1 + Holes2("Fountain_BonTOT", 0, 16) / 100)
        * (1 + RoyalG("StatueBon", 3, 0) / 100)
    t = cache.DNSM
    t.ExpGainLUK5 = cache.DNSM.ExpGainLUK5
        * max(
            1,
            pow(1.03, len(save.Spelunk[6]))
            * GamingStatType("SuperBitType", 24, 0)
            * (1 + Summoning2("MeritocBonusz", 27, 0) / 100)
        )
    t = cache.DNSM
    t.ExpGainLUK6 = 2
        * RunCodeOfTypeXforThingY("CardLv", "springEvent1") + 2
        * RunCodeOfTypeXforThingY("CardLv", "xmasEvent5")
          + (Companions(3 = Crystal Custard)
          + Companions(50 = Santa Snake)
          + (save.OptionsListAccount[179]
          * Dreamstuff("AllShimmerBonuses", 0)
          + (GoldFoodBonuses("ClassEXPz")
          + (Summoning("OwlBonuses", 0, 0) + (Summoning("VotingBonusz", 15, 0) + (Holes("MonumentROGbonuses", 1, 6) + (cache.DNSM.ExpGainLUK4 + (GetSetBonus("IRON_SET", "Bonus", 0, 0) + (FarmingStuffs("ExoticBonusQTY", 50, 0) + (save.OptionsListAccount[421] + (Thingies("FriendBonusStatz", 1, 0) + (Companions(47 = Baby Boa) + (Companions(111 = Clammie) + (Minehead("Button_Bonuses", 8, 0) + Companions(128 = Baby Troll)))))))))))))))
    return WorkbenchStuff("AdditionExtraEXPnDR", 0, 0)
        * (1 + cache.DNSM.ExpGainLUK3 / 100)
        * cache.DNSM.ExpGainLUK5
        * (1 + EtcBonus("78" = % CLASS EXP MULTI) / 100)
        * (
            cache.DNSM.ExpGainLUK * (
                1
                + Talent(1, 35 = LUCKY CHARMS) / 100
            ) / 1.8
            + (
                EtcBonus("4" = % XP FROM MONSTERS)
                + cache.DNSM.BoxRewards.monsterExp
                + TotalFoodBonuses("ClassEXP")
                + cache.DNSM.StarSigns.MainXP
                + cache.DNSM.AlchVials.MonsterEXP
                + cache.DNSM.AlchBubbles.expACTIVE
                + CardBonus(44 = +{% EXP from monsters)
                + cache.DNSM.ExpGainLUK2
                + ArbitraryCode("StatueBonusGiven10")
                + Talent(1, 632 = JUST EXP)
                + Shrine(5 = Summereading Shrine)
                + SaltLick(3 = +{% Class EXP and Skill EXP. Not really s…)
                + prayersReal(0, 0)
                + prayersReal(2, 0) - prayersReal(9, 1)
                + FlurboShop(2 = Deluxe Keychain)
                + AchieveStatus(57 = Dungeon Pinch)
                + 20 * AchieveStatus(357 = Unreal Overgrowth)
                + 3 * AchieveStatus(61 = 2 minute meal)
                + 2 * AchieveStatus(124 = Dungeon Slap)
                + 5 * AchieveStatus(188 = Capitalist Win)
                + ArcadeBonus(12 = +{% Class EXP gain)
                + Labb("SigilBonus", "Blank", 8, 0)
                + 25 * AchieveStatus(286 = No Krakens? :)
                + Breeding("ShinyBonusS", "Nah", 1, -1)
                + GamingStatType("MSA_Bonus", 4, 0)
                + getbonus2(1, 55, -1)
                + cache.DNSM.ExpGainLUK6
            ) / 100 + 1
        )
if e == 999:
    return Summoning("WinBonus", 23, 0)
else:
    cache.DNSM.AllSkillxpz = 0
    if e == 1:
        return SkillStats("MiningEXPmulti")
    elif e == 2:
        return SkillStats("SmithingEXPmulti")
    elif e == 3:
        return SkillStats("ChoppinEXPmulti")
    elif e == 4:
        return SkillStats("FishingEXPmulti")
    elif e == 5:
        return 1 + SkillStats("AllSkillxpz")
            / 100 + (
                cauldronp2wbonuses("CauldronBonus", 3, 1, "0")
                + (
                    StampBonus("AlchExp")
                    + Talent(1, 75 = HAPPY DUDE)
                    + (
                        cache.DNSM.BoxRewards.AlchEXP
                        + ArbitraryCode("StatueBonusGiven12")
                    )
                    + EtcBonus("98" = % ALCHEMY EXP)
                )
                + (
                    Talent(1, 492 = BUBBLE BREAKTHROUGH)
                    + TalentCalc(493 = SHARING SOME SMARTS)
                    + 25 * RiftStuff("RiftSkillBonus,4", 0)
                )
                + cache.DNSM.AlchBubbles.ChopAlchEXP
                + cache.DNSM.AlchBubbles.AlchemyACTIVE
                + Summoning("VaultUpgBonus", 28, 0)
            ) / 100
    elif e == 6:
        return SkillStats("CatchingEXPmulti")
    elif e == 7:
        return SkillStats("TrappingEXPmulti")
    elif e == 8:
        return SkillStats("ConstructionEXPmulti")
    elif e == 9:
        return SkillStats("WorshipEXPmulti")
    elif e == 10:
        return SkillStats("CookingEXPmulti")
    elif e == 11:
        return SkillStats("BreedingEXPmulti")
    elif e == 12:
        return SkillStats("LaboratoryEXPmulti")
    elif e == 14:
        return SkillStats("DivinityEXPmulti")
    elif e == 19:
        return Spelunk("SpelunkingExpMulti", 0, 0)
    else:
        return 1
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `ArcaneType`, `Breeding`, `Bubbastuff`, `CardBonus`, `CardSetBonuses`, `CompLV2`, `Companions`, `Divinity`, `Dreamstuff`, `EtcBonus`, `ExpMulti`, `FarmingStuffs`, `FlurboShop`, `GamingStatType`, `GetSetBonus`, `GoldFoodBonuses`, `Holes`, `Holes2`, `JellyOperation`, `Labb`, `MealBonus`, `MenagerieStuff`, `Minehead`, `ResearchStuff`, `RiftStuff`, `RoyalG`, `RunCodeOfTypeXforThingY`, `SaltLick`, `Shrine`, `SkillStats`, `Spelunk`, `StampBonus`, `Stuff2`, `Summoning`, `Summoning2`, `SushiStuff`, `Talent`, `TalentCalc`, `Thingies`, `TotalFoodBonuses`, `TotalStats`, `Windwalker`, `WorkbenchStuff`, `cauldronp2wbonuses`, `getLOG`, `getbonus2`, `indexOf`, `prayersReal`  
**Reads:** `BundlesReceived`, `DNSM`, `Divinity`, `GetPlayersUsernames`, `Lv0`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `Spelunk`, `Tasks`, `UserInfo`, `WeeklyBoss`  

**Follows on to:** [AllSkillxpz](SkillStats.md#allskillxpz), [CatchingEXPmulti](SkillStats.md#catchingexpmulti), [ChoppinEXPmulti](SkillStats.md#choppinexpmulti), [FishingEXPmulti](SkillStats.md#fishingexpmulti), [LUK](TotalStats.md#luk), [MiningEXPmulti](SkillStats.md#miningexpmulti), [SmithingEXPmulti](SkillStats.md#smithingexpmulti)

**Engine residue:** `engine-behavior`, `index-search`
