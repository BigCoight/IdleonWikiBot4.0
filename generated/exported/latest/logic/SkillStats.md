# SkillStats

37 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllBaseSkillEff](#allbaseskilleff)
- [AllEfficiencies](#allefficiencies)
- [AllSkillxpMULTI](#allskillxpmulti)
- [AllSkillxpz](#allskillxpz)
- [CatchingEfficiency](#catchingefficiency)
- [CatchingEXPmulti](#catchingexpmulti)
- [CatchingMaxOre](#catchingmaxore)
- [CatchingMinigame](#catchingminigame)
- [CatchingMultiOre](#catchingmultiore)
- [CatchingNestTime](#catchingnesttime)
- [CatchingOreValue](#catchingorevalue)
- [CatchingSpeed](#catchingspeed)
- [ChoppinEfficiency](#choppinefficiency)
- [ChoppinEXPmulti](#choppinexpmulti)
- [ChoppinMaxOre](#choppinmaxore)
- [ChoppinMinigame](#choppinminigame)
- [ChoppinMultiOre](#choppinmultiore)
- [ChoppinOreValue](#choppinorevalue)
- [ChoppinSpeed](#choppinspeed)
- [FishingEfficiency](#fishingefficiency)
- [FishingEXPmulti](#fishingexpmulti)
- [FishingMaxOre](#fishingmaxore)
- [FishingMinigame](#fishingminigame)
- [FishingMultiOre](#fishingmultiore)
- [FishingOreValue](#fishingorevalue)
- [FishingSpeed](#fishingspeed)
- [MiningEfficiency](#miningefficiency)
- [MiningEXPmulti](#miningexpmulti)
- [MiningMaxOre](#miningmaxore)
- [MiningMinigame](#miningminigame)
- [MiningMultiOre](#miningmultiore)
- [MiningOreValue](#miningorevalue)
- [MiningSpeed](#miningspeed)
- [SmithingEfficiency](#smithingefficiency)
- [SmithingEXPmulti](#smithingexpmulti)
- [SmithingSpecCraftPCT](#smithingspeccraftpct)
- [TownProdSpeedPCT](#townprodspeedpct)

---

### AllBaseSkillEff

```python
Breeding("ShinyBonusS", "Nah", 22, -1)
  + StampBonus("BaseAllEff") + Divinity("BlesssBonus", 2, 0)
  + cache.DNSM.BoxRewards["20b"]
  + chipBonuses("eff") + (Talent(1, 636 = SUPERSOURCE) + MainframeBonus(112))
```

**Uses:** `Breeding`, `Divinity`, `MainframeBonus`, `StampBonus`, `Talent`, `chipBonuses`  
**Reads:** `DNSM`  

### AllEfficiencies

```python
(
    1
    + (
        cache.DNSM.FamBonusQTYs[42]
        + EtcBonus("48" = % SKILL EFFICIENCY)
        + cache.DNSM.AlchVials["6SkillEff"]
        + Sailing("ArtifactBonus", 15, 0)
        + min(
            0.1
            * ArbitraryCode("TotalQuestsComplete"),
            Talent(1, 617 = STUDIOUS QUESTER)
        )
    ) / 100
)
    * (
        1
        + (
            MealBonus("Seff")
            + Talent(1, 646 = ANCIENT MULTITOOL)
            + (
                Summoning("TomeBonus", 1, 0)
                + GamingStatType("PaletteBonus", 10, 0)
            )
            + (
                chipBonuses("toteff")
                + 3 * RunCodeOfTypeXforThingY("CardLv", "Crystal4")
                + Thingies("FriendBonusStatz", 2, 0)
            )
            + RiftStuff("RiftSkillETC", 2)
            + (
                Holes("B_UPG", 49, 15)
                + save.OptionsListAccount[422]
            )
            + save.OptionsListAccount[180] * Dreamstuff("AllShimmerBonuses", 0)
        ) / 100
    )
    * (
        1
        + (
            CardBonus(84 = +{% All Skill Efficiency)
            + Companions(5 = Molti)
        ) / 100
    )
    * (1 + Summoning("WinBonus", 14, 0) / 100)
    * (
        1
        + (
            GuildBonuses(6 = Multi Tool)
            + CardSetBonuses(0 = {% EXP if below Lv 50, "2")
            + prayersReal(1, 0)
        ) / 100
    )
    * max(
        1
        - (
            GetBuffBonuses(40, 2)
            + prayersReal(17, 1)
        ) / 100, 0.01
    )
```

**Uses:** `ArbitraryCode`, `CardBonus`, `CardSetBonuses`, `Companions`, `Dreamstuff`, `EtcBonus`, `GamingStatType`, `GetBuffBonuses`, `GuildBonuses`, `Holes`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `Summoning`, `Talent`, `Thingies`, `chipBonuses`, `prayersReal`  
**Reads:** `DNSM`, `OptionsListAccount`  

**Follows on to:** [TotalQuestsComplete](ArbitraryCode.md#totalquestscomplete)

### AllSkillxpMULTI

```python
(1 + Summoning2("MeritocBonusz", 10, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 20, 0) / 100)
    * (1 + Companions(32 = Whale))
    * (1 + CardSetBonuses(0 = {% EXP if below Lv 50, "13") / 100)
```

**Uses:** `CardSetBonuses`, `Companions`, `Summoning2`, `Thingies`  

### AllSkillxpz

```python
cache.DNSM.StarSigns.SkillEXP + (
    2 * RunCodeOfTypeXforThingY("CardLv", "springEvent2")
    + (
        CardBonus(50 = +{% Skill EXP)
        + ArcadeBonus(18 = +{% Skill EXP gain)
        + GoldFoodBonuses("SkillExp")
    )
    + Labb("BubonicGreen", "0", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
      * min(1, TalentEnh(536 = GREEN TUBE))
    + CardSetBonuses(0 = {% EXP if below Lv 50, "3")
    + 5 * RunCodeOfTypeXforThingY("CardLv", "w5a4")
    + (
        min(150, 100 * TalentEnh(35 = LUCKY CHARMS))
        + Shrine(5 = Summereading Shrine)
    )
    + ArbitraryCode("StatueBonusGiven17")
    + prayersReal(2, 0)
    + prayersReal(17, 0) - prayersReal(1, 1) - prayersReal(9, 1)
    + EtcBonus("27" = % SKILL EXP)
    + GetBuffBonuses(40, 1)
    + SaltLick(3 = +{% Class EXP and Skill EXP. Not really s…)
    + FlurboShop(2 = Deluxe Keychain)
    + cache.DNSM.BoxRewards["20c"]
    + Divinity(
        "Bonus_Minor",
        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 1
    )
    + 10 * AchieveStatus(283 = Supernatural Gamer)
    + 25 * AchieveStatus(284 = Smokin' Stars)
    + 10 * AchieveStatus(294 = Long Live Bagur)
    + 15 * AchieveStatus(359 = Cob Enjoyer)
    + RiftStuff("RiftSkillETC", 1)
    + RiftStuff("RiftSkillETC", 4)
    + Breeding("ShinyBonusS", "Nah", 2, -1)
    + GamingStatType("MSA_Bonus", 5, 0)
    + Companions(9 = Bloque)
    + Summoning("WinBonus", 12, 0)
    + GuildBonuses(14 = Skilley Skillet)
    + Summoning("OwlBonuses", 3, 0)
    + Holes("B_UPG", 49, 10)
    + GetSetBonus("CHIZOAR_SET", "Bonus", 0, 0)
    + Thingies("FriendBonusStatz", 4, 0)
)
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `Breeding`, `CardBonus`, `CardSetBonuses`, `Companions`, `Divinity`, `EtcBonus`, `FlurboShop`, `GamingStatType`, `GetBuffBonuses`, `GetSetBonus`, `GoldFoodBonuses`, `GuildBonuses`, `Holes`, `Labb`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SaltLick`, `Shrine`, `Summoning`, `TalentEnh`, `Thingies`, `indexOf`, `prayersReal`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `UserInfo`  

**Engine residue:** `index-search`

### CatchingEfficiency

```python
cache.DNSM.TotStatSkMAP[e] = (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow(TotalStats("AGI") * (1 + Talent(1, 296 = BRIAR PATCH RUNNER) / 100), 0.6)
  * (1 + Talent(1, 367 = SKILL AMBIDEXTERITY) / 100)
  + (StampBonus("BaseCatchEff") + SkillStats("AllBaseSkillEff"))))
    * (1 + save.Lv0[6] / 200)
    * (
        1
        + pow(
            TotalStats("AGI")
            * (1 + Talent(1, 296 = BRIAR PATCH RUNNER) / 100) / 100, 0.35
        )
        * (1 + Talent(1, 367 = SKILL AMBIDEXTERITY) / 100)
    )
    * (
        1
        + (
            CardBonus(32 = +{% Total Catching Efficiency)
            + (
                cache.DNSM.AlchVials.CatchEff
                + Holes("MonumentROGbonuses", 1, 0)
                + 10 * RiftStuff("RiftSkillBonus,5", 1)
                + Summoning("VotingBonusz", 10, 0)
                + GetSetBonus("PLATINUM_SET", "Bonus", 0, 0)
            )
            + EtcBonus("18" = % CATCH EFFICINCY)
            + 10 * AchieveStatus(351 = Scorin' the Ladies)
        ) / 100
    )
    * (
        1
        + (
            cache.DNSM.BoxRewards.CatchEffPct
            + cache.DNSM.CalcTalentMAP[43][5]
            + cache.DNSM.StarSigns.CatchingEff
        ) / 100
    )
    * (
        1
        + Talent(1, 295 = TELEKI'NET'IC LOGS)
        * (
            AtomCollider("AtomBonuses", 1, 0)
            + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.OakTree)
        ) / 100
    )
    * (
        1
        + (
            cache.DNSM.SkillStatsDN
            + min(5, 5 * AchieveStatus(74 = Golden Fly))
        ) / 100
    )
    * SkillStats("AllEfficiencies")
    * (1 + Talent(1, 263 = ELUSIVE EFFICIENCY) / 100)
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `AtomCollider`, `CardBonus`, `EtcBonus`, `GetSetBonus`, `Holes`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `TotalStats`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`, `PixelHelperActor`  

**Follows on to:** [AGI](TotalStats.md#agi), [AllBaseSkillEff](#allbaseskilleff), [AllEfficiencies](#allefficiencies)

**Engine residue:** `engine-behavior`

### CatchingEXPmulti

```python
cache.DNSM.TotStatSkMAP[e] = max(0.1, SkillStats("AllSkillxpMULTI")
  * (1 + (Talent(1, 265 = FOCUSED SOUL)
  + (Talent(1, 297 = BUG ENTHUSIAST) + (CardBonus(40 = +{% Catching EXP) + (StampBonus("CatchExp") + Talent(1, 75 = HAPPY DUDE) + (ArcadeBonus(9 = +{% Catching EXP gain) + (AchieveStatus(107 = Threadin' the Needle) + (25 * RiftStuff("RiftSkillBonus,5", 0) + (Summoning("VotingBonusz", 10, 0) + Summoning("VaultUpgBonus", 29, 0)))))))))
  / 100 + (SkillStats("AllSkillxpz")
  + cache.DNSM.CalcTalentMAP[42][5])
  / 100))
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `CardBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`  
**Reads:** `DNSM`  

**Follows on to:** [AllSkillxpMULTI](#allskillxpmulti), [AllSkillxpz](#allskillxpz)

### CatchingMaxOre

```python
8
```

### CatchingMinigame

```python
cache.DNSM.TotStatSkMAP[e] = 1
  + (cache.DNSM.StarSigns.Minigame + prayersReal(10, 0))
  / 100
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `prayersReal`  
**Reads:** `DNSM`  

### CatchingMultiOre

```python
cache.DNSM.SkillageDN = StampBonus("DoubleCatch") + 100
    * (pow(cache.DNSM.SkillStatsDN, 0.5)
      / (4 * pow(cache.DNSM.SkillStatsDN, 0.5) + 50)
      + 0.15 * save.Lv0[6] / (save.Lv0[6] + 40))
      + (cache.DNSM.AlchBubbles.CatchingACTIVE
      + cache.DNSM.StarSigns.MultiBug)
return if cache.DNSM.AlchBubbles.CatchingACTIVE < 20
    then min(
        100
        + Holes("CosmoBonusQTY", 2, 2),
        cache.DNSM.SkillageDN
    )
    else min(
        300
        + Holes("CosmoBonusQTY", 2, 2),
        cache.DNSM.SkillageDN
    )
```

**Uses:** `Holes`, `StampBonus`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`  

### CatchingNestTime

```python
5
```

### CatchingOreValue

```python
t = save.MonsterDefinitionsGET
if "CATCHING" == t[save.AFKtarget].AFKtype:
    t = cache.DNSM.TotStatSkMAP
    i = SkillStats("CatchingEfficiency")
    t[e] = floor(max(pow(i / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25
      + ArbitraryCode("CatchProwess")), 1))
    return cache.DNSM.TotStatSkMAP[e]
else:
    return 1
```

**Uses:** `ArbitraryCode`, `SkillStats`  
**Reads:** `AFKtarget`, `DNSM`, `MonsterDefinitionsGET`  

**Follows on to:** [CatchProwess](ArbitraryCode.md#catchprowess), [CatchingEfficiency](#catchingefficiency)

### CatchingSpeed

```python
t = save.ItemDefinitionsGET
if t[str(save.EquipmentOrder[1][3])].Speed < 3:
    t = cache.DNSM.TotStatSkMAP
    i = max(
        5.7
        + pow(
            4
            - save.ItemDefinitionsGET[str(save.EquipmentOrder[1][3])].Speed, 2.2
        )
        - (
            0.9
            * pow(save.Lv0[6], 0.5)
            / (pow(save.Lv0[6], 0.5) + 250) + 0.6
            * save.Lv0[6]
            / (save.Lv0[6] + 40)
        ), 0.57
    )
        * (
            2
            / (
                1
                + (
                    TotalFoodBonuses("CatchingSpeedBoosts")
                    + CardBonus(75 = +{% Catching Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + min(5, 5 * AchieveStatus(113 = Fruit Salad))
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            )
        )
else:
    t = cache.DNSM.TotStatSkMAP
    i = max(
        5.7
        - (
            0.2 * pow(
                save.ItemDefinitionsGET[str(save.EquipmentOrder[1][3])].Speed, 1.3
            )
            + 0.9 * pow(save.Lv0[6], 0.5) / (pow(save.Lv0[6], 0.5) + 250)
            + 0.6 * save.Lv0[6] / (save.Lv0[6] + 40)
        ), 0.57
    )
        * (
            2
            / (
                1
                + (
                    TotalFoodBonuses("CatchingSpeedBoosts")
                    + CardBonus(75 = +{% Catching Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            )
        )
t[e] = i
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `CardBonus`, `EtcBonus`, `MainframeBonus`, `Talent`, `TotalFoodBonuses`  
**Reads:** `DNSM`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  

### ChoppinEfficiency

```python
if "Blank" != save.EquipmentOrder[1][1]:
    t = save.EquipmentMap[1][1]
    if "Weapon_Power" in save.EquipmentMap[1][1]:
        t = cache.DNSM
        i = cache.DNSM.SkillStatsDN
        i += save.ItemDefinitionsGET[str(save.EquipmentOrder[1][1])].Weapon_Power
          + save.EquipmentMap[1][1].Weapon_Power
    else:
        t = cache.DNSM
        i = cache.DNSM.SkillStatsDN
        i += save.ItemDefinitionsGET[str(save.EquipmentOrder[1][1])].Weapon_Power
    t.SkillStatsDN = i
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN
    * (1 + cache.DNSM.AlchBubbles.ToolM / 100) + 4
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN + TotalStats("Choppin_Power")
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN
cache.DNSM.TotStatSkMAP[e] = 8
  + (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow((TotalStats("WIS") + 2)
  * (1 + Talent(1, 462 = DEFORESTING ALL DOUBT) / 100)
  * (1 + Talent(1, 532 = SKILL WIZ) / 100), 0.6)
  + (StampBonus("BaseChopEff") + SkillStats("AllBaseSkillEff"))))
    * (1 + save.Lv0[3] / 200)
    * (
        1
        + (
            cache.DNSM.BoxRewards.ChopEffPct
            + cache.DNSM.CalcTalentMAP[43][2]
            + cache.DNSM.StarSigns.ChopEff
        ) / 100
    )
    * (
        1
        + (
            cache.DNSM.AlchBubbles.ChopEff
            + Holes("MonumentROGbonuses", 2, 0)
        ) / 100
    )
    * (
        1
        + pow(
            TotalStats("WIS")
            * (1 + Talent(1, 462 = DEFORESTING ALL DOUBT) / 100) / 100, 0.35
        )
        * (1 + Talent(1, 532 = SKILL WIZ) / 100)
    )
    * (
        1
        + (
            Talent(1, 445 = SMART EFFICIENCY)
            + EtcBonus("11" = % CHOP EFFICIENCY)
            + 10 * RiftStuff("RiftSkillBonus,2", 1)
            + Summoning("VotingBonusz", 9, 0)
            + GetSetBonus("COPPER_SET", "Bonus", 0, 0)
        ) / 100
    )
    * (
        1
        + (
            CardBonus(27 = +{% Total Choppin Efficiency)
            + cache.DNSM.AlchVials.ChopEff
            + 10 * AchieveStatus(352 = Effervess Enthusiess)
        ) / 100
    )
    * (1 + cache.DNSM.SkillStatsDN / 100)
    * (
        1
        + Talent(1, 461 = LEAF THIEF)
        * getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Leaf1)
          / 100
    )
    * SkillStats("AllEfficiencies")
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `CardBonus`, `EtcBonus`, `GetSetBonus`, `Holes`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `TotalStats`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`, `PixelHelperActor`  

**Follows on to:** [AllBaseSkillEff](#allbaseskilleff), [AllEfficiencies](#allefficiencies), [Choppin_Power](TotalStats.md#choppin_power), [WIS](TotalStats.md#wis)

**Engine residue:** `engine-behavior`

### ChoppinEXPmulti

```python
cache.DNSM.TotStatSkMAP[e] = SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            Talent(1, 464 = INNER PEACE)
            + StampBonus("ChopExp")
            + cache.DNSM.AlchBubbles.ChopAlchEXP
            + CardBonus(28 = +{% Choppin EXP)
            + Talent(1, 75 = HAPPY DUDE)
            + AchieveStatus(4 = Hitting the Mark)
            + 25 * RiftStuff("RiftSkillBonus,2", 0)
            + Summoning("VotingBonusz", 9, 0)
        ) / 100
        + (
            SkillStats("AllSkillxpz")
            + cache.DNSM.CalcTalentMAP[42][2]
        ) / 100
    )
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `CardBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`  
**Reads:** `DNSM`  

**Follows on to:** [AllSkillxpMULTI](#allskillxpmulti), [AllSkillxpz](#allskillxpz)

### ChoppinMaxOre

```python
8
```

### ChoppinMinigame

```python
cache.DNSM.TotStatSkMAP[e] = 1
  + (cache.DNSM.StarSigns.Minigame + prayersReal(10, 0))
  / 100
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `prayersReal`  
**Reads:** `DNSM`  

### ChoppinMultiOre

```python
if "Tutorial" in getCurrentSceneName():
    return 100
else:
    t = cache.DNSM
    i = StampBonus("DoubleChop") + EtcBonus("6" = % MULTI-LOG CHANCE) + 100
        * (pow(cache.DNSM.SkillStatsDN, 0.5)
          / (4 * pow(cache.DNSM.SkillStatsDN, 0.5) + 50)
          + 0.15 * save.Lv0[3] / (save.Lv0[3] + 40))
          + (cache.DNSM.AlchBubbles.MultiLogACTIVE
          + cache.DNSM.StarSigns.MultiLog)
    t.SkillageDN = i
    if cache.DNSM.AlchBubbles.MultiLogACTIVE < 20:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            100
            + Holes("CosmoBonusQTY", 2, 2),
            cache.DNSM.SkillageDN
        )
    else:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            300
            + Holes("CosmoBonusQTY", 2, 2),
            cache.DNSM.SkillageDN
        )
    t[e] = i
    return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `EtcBonus`, `Holes`, `StampBonus`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`  

### ChoppinOreValue

```python
t = save.MonsterDefinitionsGET
if "CHOPPIN" == t[save.AFKtarget].AFKtype:
    t = cache.DNSM.TotStatSkMAP
    i = SkillStats("ChoppinEfficiency")
    t[e] = floor(max(pow(i / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25
      + ArbitraryCode("ChopProwess")), 1)
      * (1 + GetBuffBonuses(460, 2)
      / 100))
    return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `ArbitraryCode`, `GetBuffBonuses`, `SkillStats`  
**Reads:** `AFKtarget`, `DNSM`, `MonsterDefinitionsGET`  

**Follows on to:** [ChopProwess](ArbitraryCode.md#chopprowess), [ChoppinEfficiency](#choppinefficiency)

### ChoppinSpeed

```python
t = save.ItemDefinitionsGET
if t[str(save.EquipmentOrder[1][1])].Speed < 3:
    t = cache.DNSM.TotStatSkMAP
    i = max(
        (
            5.7
            + pow(
                4
                - save.ItemDefinitionsGET[str(save.EquipmentOrder[1][1])].Speed, 2.2
            )
            - (
                0.9
                * pow(save.Lv0[3], 0.5)
                / (pow(save.Lv0[3], 0.5) + 250) + 0.6
                * save.Lv0[3]
                / (save.Lv0[3] + 40)
            )
        )
        / (
            1
            + (
                TotalFoodBonuses("ChoppinSpeedBoosts")
                + CardBonus(37 = +{% Choppin Speed)
                + Talent(1, 637 = ACTION FRENZY)
                + EtcBonus("61" = % ALL SKILL SPEED)
                + round(MainframeBonus(112) / 20)
            ) / 100
        ), 0.57
    )
else:
    t = cache.DNSM.TotStatSkMAP
    i = max(
        (
            5.7
            - (
                0.2 * pow(
                    save.ItemDefinitionsGET[str(save.EquipmentOrder[1][1])].Speed, 1.3
                )
                + 0.9 * pow(save.Lv0[3], 0.5) / (pow(save.Lv0[3], 0.5) + 250)
                + 0.6 * save.Lv0[3] / (save.Lv0[3] + 40)
            )
        )
        / (
            1
            + (
                TotalFoodBonuses("ChoppinSpeedBoosts")
                + CardBonus(37 = +{% Choppin Speed)
                + Talent(1, 637 = ACTION FRENZY)
                + EtcBonus("61" = % ALL SKILL SPEED)
                + round(MainframeBonus(112) / 20)
            ) / 100
        ), 0.57
    )
t[e] = i
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `CardBonus`, `EtcBonus`, `MainframeBonus`, `Talent`, `TotalFoodBonuses`  
**Reads:** `DNSM`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  

### FishingEfficiency

```python
if "Blank" != save.EquipmentOrder[1][2]:
    t = save.EquipmentMap[1][2]
    if "Weapon_Power" in save.EquipmentMap[1][2]:
        t = cache.DNSM
        i = cache.DNSM.SkillStatsDN
        i += save.ItemDefinitionsGET[str(save.EquipmentOrder[1][2])].Weapon_Power
          + save.EquipmentMap[1][2].Weapon_Power
    else:
        t = cache.DNSM
        i = cache.DNSM.SkillStatsDN
        i += save.ItemDefinitionsGET[str(save.EquipmentOrder[1][2])].Weapon_Power
    t.SkillStatsDN = i
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN
    * (1 + cache.DNSM.AlchBubbles.ToolW / 100) + (3 + FishingToolkit("POW"))
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN + (
    TotalStats("Fishing_Power")
    + min(
        save.FamilyValuesMap.MinigameHiscores[1],
        Talent(2, 116 = BOBBIN' BOBBERS)
    )
)
t = cache.DNSM
t.SkillStatsDN = cache.DNSM.SkillStatsDN
cache.DNSM.TotStatSkMAP[e] = (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow(TotalStats("STR"), 0.6)
  * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100)
  + (StampBonus("BaseFishEff") + SkillStats("AllBaseSkillEff"))))
    * (1 + save.Lv0[4] / 200)
    * (
        1
        + pow(TotalStats("STR") / 100, 0.35)
        * (
            1
            + (
                Talent(1, 142 = SKILL STRENGTHEN)
                + (
                    10 * RiftStuff("RiftSkillBonus,3", 1)
                    + Summoning("VotingBonusz", 8, 0)
                    + GetSetBonus("PLATINUM_SET", "Bonus", 0, 0)
                )
                + 15 * GetBribeBonus("29" = Fishermaster)
                + StampBonus("FishEffPerLv") * save.Lv0[4]
            ) / 100
        )
    )
    * (
        1
        + (
            cache.DNSM.BoxRewards.FishEffPct
            + cache.DNSM.CalcTalentMAP[43][3]
        ) / 100
    )
    * (1 + cache.DNSM.SkillStatsDN / 100)
    * SkillStats("AllEfficiencies")
    * GoldFoodBonuses("FishingEff")
    * (
        1
        + (
            CardBonus(30 = +{% Total Fishing Efficiency)
            + cache.DNSM.AlchVials.FishEff
            + EtcBonus("19" = % FISHIN EFFICINCY)
            + Summoning("RooBonuses", 0, 0)
        ) / 100
    )
    * (1 + Talent(1, 85 = BRUTE EFFICIENCY) / 100)
    * (1 + cache.DNSM.StarSigns.FishEff / 100)
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `CardBonus`, `EtcBonus`, `FishingToolkit`, `GetBribeBonus`, `GetSetBonus`, `GoldFoodBonuses`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `TotalStats`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `EquipmentMap`, `EquipmentOrder`, `FamilyValuesMap`, `ItemDefinitionsGET`, `Lv0`  

**Follows on to:** [AllBaseSkillEff](#allbaseskilleff), [AllEfficiencies](#allefficiencies), [Fishing_Power](TotalStats.md#fishing_power), [POW](FishingToolkit.md#pow), [STR](TotalStats.md#str)

### FishingEXPmulti

```python
cache.DNSM.SkillageDN = 0
if save.Lv0[4] < save.Lv0[1]:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + 2
        * cache.DNSM.AlchBubbles.MinFishEXP
else:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + cache.DNSM.AlchBubbles.MinFishEXP
t.SkillageDN = i
t = cache.DNSM.TotStatSkMAP
t[e] = max(0.1, SkillStats("AllSkillxpMULTI")
  * (1 + (FishingToolkit("EXP") + (Talent(1, 117 = ALL FISH DIET) + (Talent(1, 104 = TEMPESTUOUS EMOTIONS) + (cache.DNSM.SkillageDN + (CardBonus(31 = +{% Fishing EXP) + (StampBonus("FishExp") + (Talent(1, 75 = HAPPY DUDE) + (ArcadeBonus(4 = +{% Fishing EXP gain) + (AchieveStatus(117 = Fish Aint Biting) + (EtcBonus("49" = % FISHING XP GAIN) + (25 * RiftStuff("RiftSkillBonus,3", 0) + (25 * GetBribeBonus("29" = Fishermaster) + (Summoning("RooBonuses", 2, 0) + (Summoning("VotingBonusz", 8, 0) + Summoning("VaultUpgBonus", 30, 0)))))))))))))))
  / 100 + (SkillStats("AllSkillxpz") + cache.DNSM.CalcTalentMAP[42][3])
  / 100))
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `CardBonus`, `EtcBonus`, `FishingToolkit`, `GetBribeBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`  
**Reads:** `DNSM`, `Lv0`  

**Follows on to:** [AllSkillxpMULTI](#allskillxpmulti), [AllSkillxpz](#allskillxpz), [EXP](FishingToolkit.md#exp)

### FishingMaxOre

```python
8
```

### FishingMinigame

```python
cache.DNSM.TotStatSkMAP[e] = 1
  + (Talent(1, 116 = BOBBIN' BOBBERS)
  + (cache.DNSM.StarSigns.Minigame + prayersReal(10, 0)))
  / 100
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `Talent`, `prayersReal`  
**Reads:** `DNSM`  

### FishingMultiOre

```python
t = cache.DNSM
i = StampBonus("DoubleFish") + 100
    * (pow(cache.DNSM.SkillStatsDN, 0.5)
      / (4 * pow(cache.DNSM.SkillStatsDN, 0.5) + 50)
      + 0.15 * save.Lv0[4] / (save.Lv0[4] + 40))
      + (cache.DNSM.AlchBubbles.FishingACTIVE
      + cache.DNSM.StarSigns.MultiFish)
t.SkillageDN = i
if cache.DNSM.AlchBubbles.FishingACTIVE < 20:
    t = cache.DNSM.TotStatSkMAP
    i = min(
        100
        + Holes("CosmoBonusQTY", 2, 2),
        cache.DNSM.SkillageDN
    )
else:
    t = cache.DNSM.TotStatSkMAP
    i = min(
        300
        + Holes("CosmoBonusQTY", 2, 2),
        cache.DNSM.SkillageDN
    )
t[e] = i
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `Holes`, `StampBonus`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`  

### FishingOreValue

```python
t = save.MonsterDefinitionsGET
if "FISHING" == t[save.AFKtarget].AFKtype:
    t = cache.DNSM.TotStatSkMAP
    i = SkillStats("FishingEfficiency")
    t[e] = floor(max(pow(i / CustomMaps.FishPools[save.AFKtarget][3][2], 0.25
      + ArbitraryCode("FishProwess")), 1))
    return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `ArbitraryCode`, `SkillStats`  
**Reads:** `AFKtarget`, `CustomMaps`, `DNSM`, `MonsterDefinitionsGET`  

**Follows on to:** [FishProwess](ArbitraryCode.md#fishprowess), [FishingEfficiency](#fishingefficiency)

### FishingSpeed

```python
t = save.ItemDefinitionsGET
if t[str(save.EquipmentOrder[1][2])].Speed < 3:
    t = cache.DNSM.TotStatSkMAP
    i = 5.7 - (
        min(
            SkillStats("FishingEfficiency")
            / (SkillStats("FishingEfficiency") + 300) * 1.7, 0.8
        )
        + min(
            SkillStats("FishingEfficiency")
            / (SkillStats("FishingEfficiency") + 1000) * 2, 1.7
        )
    )
    i = max(
        i
        + pow(
            4
            - save.ItemDefinitionsGET[str(save.EquipmentOrder[1][2])].Speed, 2.2
        )
        - (
            0.9
            * pow(save.Lv0[4], 0.5)
            / (pow(save.Lv0[4], 0.5) + 250) + 0.6
            * save.Lv0[4]
            / (save.Lv0[4] + 40)
        ), 0.57
    )
        * (
            15
            / (
                1
                + (
                    TotalFoodBonuses("FishingSpeedBoosts")
                    + FishingToolkit("SPEED")
                    + CardBonus(45 = +{% Fishing Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            )
        )
    t[e] = i
    if Dungon() == 2:
        t = cache.DNSM.TotStatSkMAP
        t[e] = cache.DNSM.TotStatSkMAP[e]
            / max(10 - DungeonStat("PartySize"), 2)
    elif Dungon() == 3:
        t = cache.DNSM.TotStatSkMAP
        t[e] = cache.DNSM.TotStatSkMAP[e] / 7
else:
    t = cache.DNSM.TotStatSkMAP
    i = 5.7 - (
        min(
            SkillStats("FishingEfficiency")
            / (SkillStats("FishingEfficiency") + 300) * 1.7, 0.8
        )
        + min(
            SkillStats("FishingEfficiency")
            / (SkillStats("FishingEfficiency") + 1000) * 2, 1.7
        )
    )
    i = max(
        i
        - (
            0.2 * pow(
                save.ItemDefinitionsGET[str(save.EquipmentOrder[1][2])].Speed, 1.3
            )
            + 0.9 * pow(save.Lv0[4], 0.5) / (pow(save.Lv0[4], 0.5) + 250)
            + 0.6 * save.Lv0[4] / (save.Lv0[4] + 40)
        ), 0.57
    )
        * (
            15
            / (
                1
                + (
                    TotalFoodBonuses("FishingSpeedBoosts")
                    + FishingToolkit("SPEED")
                    + CardBonus(45 = +{% Fishing Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            )
        )
    t[e] = i
    if Dungon() == 2:
        t = cache.DNSM.TotStatSkMAP
        t[e] = cache.DNSM.TotStatSkMAP[e]
            / max(10 - DungeonStat("PartySize"), 2)
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `CardBonus`, `DungeonStat`, `Dungon`, `EtcBonus`, `FishingToolkit`, `MainframeBonus`, `SkillStats`, `Talent`, `TotalFoodBonuses`  
**Reads:** `DNSM`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  

**Follows on to:** [FishingEfficiency](#fishingefficiency), [PartySize](DungeonStat.md#partysize), [SPEED](FishingToolkit.md#speed)

### MiningEfficiency

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
cache.DNSM.SkillStatsDN *= (
    1
    + Talent(1, 103 = TOOL PROFICIENCY)
    * (save.Lv0[1] / 10) / 100
)
    * (1 + cache.DNSM.AlchBubbles.ToolW / 100)
cache.DNSM.SkillStatsDN += 4
cache.DNSM.SkillStatsDN += TotalStats("Mining_Power")
cache.DNSM.TotStatSkMAP[e] = 12
  + (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow(TotalStats("STR") + 1, 0.6)
  * (1 + Talent(1, 142 = SKILL STRENGTHEN)
  / 100) + (StampBonus("BaseMinEff")
  + SkillStats("AllBaseSkillEff")
  + Stuff2("ResFund_BonTOT", 0, 0))))
    * (1 + save.Lv0[1] / 200)
    * max(1, 1 + Summoning("EventShopOwned", 68, 0))
    * (
        1
        + (
            cache.DNSM.BoxRewards.MinEffPct
            + cache.DNSM.CalcTalentMAP[43][0]
        ) / 100
    )
    * (
        1
        + pow(TotalStats("STR") / 100, 0.35)
        * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100)
    )
    * GoldFoodBonuses("MiningEff")
    * (
        1
        + (
            Talent(1, 85 = BRUTE EFFICIENCY)
            + EtcBonus("10" = % MINING EFFICINCY)
            + 10 * RiftStuff("RiftSkillBonus,0", 1)
            + Summoning("VotingBonusz", 7, 0)
            + GetSetBonus("COPPER_SET", "Bonus", 0, 0)
            + Stuff2("ResFund_BonTOT", 0, 1)
        ) / 100
    )
    * (
        1
        + (
            CardBonus(24 = +{% Total Mining Efficiency)
            + cache.DNSM.StarSigns.MiningEff
            + cache.DNSM.AlchVials.MinEff
            + Holes("MonumentROGbonuses", 0, 0)
        ) / 100
    )
    * (1 + cache.DNSM.SkillStatsDN / 100)
    * (1 + Stuff2("ResFund_BonTOT", 0, 2) / 100)
    * (1 + 0.25 * RunCodeOfTypeXforThingY("CardLv", "Ore1"))
    * (1 + EtcBonus("110" = % MINING EFF MULTI) / 100)
    * (1 + EtcBonus("112" = % EXTRA MINING EFF) / 100)
    * (1 + 0.5 * RunCodeOfTypeXforThingY("CardLv", "Ore3"))
    * (1 + ArcadeBonus(75 = }x Mining Efficiency) / 100)
    * (1 + 0.75 * RunCodeOfTypeXforThingY("CardLv", "Ore6"))
    * (1 + RunCodeOfTypeXforThingY("CardLv", "Ore7"))
    * (1 + 1.5 * RunCodeOfTypeXforThingY("CardLv", "Ore11"))
    * (1 + 2 * RunCodeOfTypeXforThingY("CardLv", "Ore13"))
    * (1 + OreMunch("UpgBonus", 1, 0) / 100)
    * (1 + OreMunch("UpgBonus", 3, 0) / 100)
    * (1 + DailyGifts("BonusQtyTOTAL", 0, 0) / 100)
    * (1 + OreMunch("UpgBonus", 5, 0) / 100)
    * (1 + OreMunch("UpgBonus", 6, 0) / 100)
    * cache.DNSM.ExtraMinEff
    * (1 + cache.DNSM.AlchBubbles.MinEff / 100)
    * (
        1
        + Talent(1, 101 = COPPER COLLECTOR)
        * (
            AtomCollider("AtomBonuses", 1, 0)
            + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Copper)
        ) / 100
    )
    * SkillStats("AllEfficiencies")
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `CardBonus`, `DailyGifts`, `EtcBonus`, `GetSetBonus`, `GoldFoodBonuses`, `Holes`, `OreMunch`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Stuff2`, `Summoning`, `Talent`, `TotalStats`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`, `PixelHelperActor`  

**Follows on to:** [AllBaseSkillEff](#allbaseskilleff), [AllEfficiencies](#allefficiencies), [Mining_Power](TotalStats.md#mining_power), [STR](TotalStats.md#str)

**Engine residue:** `engine-behavior`

### MiningEXPmulti

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
if save.Lv0[1] < save.Lv0[4]:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + 2
        * cache.DNSM.AlchBubbles.MinFishEXP
else:
    t = cache.DNSM
    i = cache.DNSM.SkillageDN + cache.DNSM.AlchBubbles.MinFishEXP
t.SkillageDN = i
t = cache.DNSM.TotStatSkMAP
t[e] = max(0.1, SkillStats("AllSkillxpMULTI")
  * (1 + EtcBonus("109" = % MINING XP MULTI)
  / 100) * (1 + Stuff2("ResFund_BonTOT", 0, 6)
  / 100) * (1 + 0.8 * RunCodeOfTypeXforThingY("CardLv", "Ore2"))
  * (1 + 1.5 * RunCodeOfTypeXforThingY("CardLv", "Ore5"))
  * (1 + 2.5 * RunCodeOfTypeXforThingY("CardLv", "Ore8"))
  * (1 + 3 * RunCodeOfTypeXforThingY("CardLv", "Ore10"))
  * (1 + 5 * RunCodeOfTypeXforThingY("CardLv", "Ore12"))
  * (1 + ArcadeBonus(74 = }x Mining EXP Gain)
  / 100) * (1 + OreMunch("UpgBonus", 0, 0)
  / 100) * (1 + OreMunch("UpgBonus", 2, 0)
  / 100) * (1 + OreMunch("UpgBonus", 4, 0)
  / 100) * (1 + DailyGifts("BonusQtyTOTAL", 0, 1)
  / 100) * (1 + (Talent(1, 104 = TEMPESTUOUS EMOTIONS)
  + (StampBonus("MinExp") + (CardBonus(25 = +{% Mining EXP) + (cache.DNSM.SkillageDN + (Talent(1, 75 = HAPPY DUDE) + ArcadeBonus(3 = +{% Mining EXP gain)) + (AchieveStatus(27 = Minecart Maniac) + (EtcBonus("55" = % MINING XP GAIN) + (25 * RiftStuff("RiftSkillBonus,0", 0) + Summoning("VotingBonusz", 7, 0))))))))
  / 100 + (SkillStats("AllSkillxpz")
  + cache.DNSM.CalcTalentMAP[42][0])
  / 100))
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `CardBonus`, `DailyGifts`, `EtcBonus`, `OreMunch`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Stuff2`, `Summoning`, `Talent`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`  

**Follows on to:** [AllSkillxpMULTI](#allskillxpmulti), [AllSkillxpz](#allskillxpz)

### MiningMaxOre

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
cache.DNSM.TotStatSkMAP[e] = 8
return cache.DNSM.TotStatSkMAP[e]
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### MiningMinigame

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
cache.DNSM.TotStatSkMAP[e] = 1
  + (cache.DNSM.StarSigns.Minigame + prayersReal(10, 0))
  / 100
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `prayersReal`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### MiningMultiOre

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
if "Tutorial" in getCurrentSceneName():
    return 100
else:
    t = cache.DNSM
    i = StampBonus("DoubleMin") + 100
        * (pow(cache.DNSM.SkillStatsDN, 0.5)
          / (10 * pow(cache.DNSM.SkillStatsDN, 0.5)
          + 50) + (0.1 * save.Lv0[1] / (save.Lv0[1] + 40)
          + Talent(1, 102 = MOTHERLODE MINER)
          / 100)) + (cache.DNSM.AlchBubbles.MiningACTIVE
          + cache.DNSM.StarSigns.MultiOre)
    t.SkillageDN = i
    if str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" "):
        t = cache.DNSM.TotStatSkMAP
        i = min(
            500, 5 * RunCodeOfTypeXforThingY("CardLv", "Ore4")
            + 7 * RunCodeOfTypeXforThingY("CardLv", "Ore9")
            + 18 * RunCodeOfTypeXforThingY("CardLv", "Ore14")
        )
    elif cache.DNSM.AlchBubbles.MiningACTIVE < 20:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            100
            + Holes("CosmoBonusQTY", 2, 2),
            cache.DNSM.SkillageDN
        )
    else:
        t = cache.DNSM.TotStatSkMAP
        i = min(
            300
            + Holes("CosmoBonusQTY", 2, 2),
            cache.DNSM.SkillageDN
        )
    t[e] = i
    return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `Holes`, `RunCodeOfTypeXforThingY`, `StampBonus`, `Talent`, `split`  
**Reads:** `CurrentMap`, `DNSM`, `DummyNumbersStatManager`, `Lv0`  

### MiningOreValue

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
t = save.MonsterDefinitionsGET
if "MINING" == t[save.AFKtarget].AFKtype:
    t = cache.DNSM.TotStatSkMAP
    i = SkillStats("MiningEfficiency")
    t[e] = floor(max(pow(i / (10 * save.MonsterDefinitionsGET[save.AFKtarget].Defence), 0.25
      + ArbitraryCode("MiningProwess")), 1))
    return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `ArbitraryCode`, `SkillStats`  
**Reads:** `AFKtarget`, `DNSM`, `DummyNumbersStatManager`, `MonsterDefinitionsGET`  

**Follows on to:** [MiningEfficiency](#miningefficiency), [MiningProwess](ArbitraryCode.md#miningprowess)

### MiningSpeed

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
if str(save.CurrentMap) in "3 25 33 34 35 44 45".split(" "):
    t = cache.DNSM.TotStatSkMAP
    i = max(
        (
            5.7
            - (
                0.2 * pow(
                    save.ItemDefinitionsGET[str(save.EquipmentOrder[1][0])].Speed, 1.3
                )
                + 0.9 * pow(save.Lv0[1], 0.5) / (pow(save.Lv0[1], 0.5) + 250)
                + 0.6 * save.Lv0[1] / (save.Lv0[1] + 40)
            )
        )
        / (
            1
            + (
                TotalFoodBonuses("MiningSpeedBoosts")
                + CardBonus(34 = +{% Mining Speed)
                + Talent(1, 637 = ACTION FRENZY)
                + EtcBonus("61" = % ALL SKILL SPEED)
                + round(MainframeBonus(112) / 20)
            ) / 100
        ), 1.9949999999999999
    )
else:
    t = save.ItemDefinitionsGET
    if t[str(save.EquipmentOrder[1][0])].Speed < 3:
        t = cache.DNSM.TotStatSkMAP
        i = max(
            (
                5.7
                + pow(
                    4
                    - save.ItemDefinitionsGET[str(save.EquipmentOrder[1][0])].Speed, 2.2
                )
                - (
                    0.9
                    * pow(save.Lv0[1], 0.5)
                    / (pow(save.Lv0[1], 0.5) + 250) + 0.6
                    * save.Lv0[1]
                    / (save.Lv0[1] + 40)
                )
            )
            / (
                1
                + (
                    TotalFoodBonuses("MiningSpeedBoosts")
                    + CardBonus(34 = +{% Mining Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            ), 0.57
        )
    else:
        t = cache.DNSM.TotStatSkMAP
        i = max(
            (
                5.7
                - (
                    0.2 * pow(
                        save.ItemDefinitionsGET[str(save.EquipmentOrder[1][0])].Speed, 1.3
                    )
                    + 0.9 * pow(save.Lv0[1], 0.5) / (pow(save.Lv0[1], 0.5) + 250)
                    + 0.6 * save.Lv0[1] / (save.Lv0[1] + 40)
                )
            )
            / (
                1
                + (
                    TotalFoodBonuses("MiningSpeedBoosts")
                    + CardBonus(34 = +{% Mining Speed)
                    + Talent(1, 637 = ACTION FRENZY)
                    + EtcBonus("61" = % ALL SKILL SPEED)
                    + round(MainframeBonus(112) / 20)
                ) / 100
            ), 0.57
        )
t[e] = i
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `CardBonus`, `EtcBonus`, `MainframeBonus`, `Talent`, `TotalFoodBonuses`, `split`  
**Reads:** `CurrentMap`, `DNSM`, `DummyNumbersStatManager`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  

### SmithingEfficiency

```python
1
```

### SmithingEXPmulti

```python
cache.DNSM.TotStatSkMAP[e] = max(0.1, (1
  + (Talent(1, 265 = FOCUSED SOUL)
  + (StampBonus("SmithExp") + (Talent(1, 75 = HAPPY DUDE) + 25 * RiftStuff("RiftSkillBonus,1", 0))))
  / 100) * (1 + (4 * RunCodeOfTypeXforThingY("CardLv", "ForgeA")
  + 7 * RunCodeOfTypeXforThingY("CardLv", "ForgeB"))
  / 100) * (1 + cache.DNSM.BoxRewards.SmithExp
  / 100) + (SkillStats("AllSkillxpz")
  + cache.DNSM.CalcTalentMAP[42][1])
  / 100)
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Talent`  
**Reads:** `DNSM`  

**Follows on to:** [AllSkillxpz](#allskillxpz)

### SmithingSpecCraftPCT

```python
cache.DNSM.TotStatSkMAP[e] = Talent(1, 283 = GODLY CREATION)
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `Talent`  
**Reads:** `DNSM`  

### TownProdSpeedPCT

```python
Talent(
    1, 269 = BROKEN TIME
) + cache.DNSM.StarSigns.TownSkillSpd
```

**Uses:** `Talent`  
**Reads:** `DNSM`  
