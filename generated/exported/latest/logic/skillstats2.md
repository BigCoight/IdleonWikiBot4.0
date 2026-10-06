# skillstats2

23 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BreedingEXPmulti](#breedingexpmulti)
- [CookingBaseLadlePerDay](#cookingbaseladleperday)
- [CookingEfficiency](#cookingefficiency)
- [CookingEXPmulti](#cookingexpmulti)
- [LaboratoryEfficiency](#laboratoryefficiency)
- [LaboratoryEXPmulti](#laboratoryexpmulti)
- [LaboratoryEXPmulti_DispA](#laboratoryexpmulti_dispa)
- [LaboratoryEXPmulti_DispB](#laboratoryexpmulti_dispb)
- [TrappingEfficiency](#trappingefficiency)
- [TrappingEXPmulti](#trappingexpmulti)
- [TrappingMaxOre](#trappingmaxore)
- [TrappingMinigame](#trappingminigame)
- [TrappingMultiOre](#trappingmultiore)
- [TrappingOreValue](#trappingorevalue)
- [TrappingSpeed](#trappingspeed)
- [WorshipChargeMax](#worshipchargemax)
- [WorshipEfficiency](#worshipefficiency)
- [WorshipEXPmulti](#worshipexpmulti)
- [WorshipMaxOre](#worshipmaxore)
- [WorshipMinigame](#worshipminigame)
- [WorshipMultiOre](#worshipmultiore)
- [WorshipOreValue](#worshiporevalue)
- [WorshipSpeed](#worshipspeed)

---

### BreedingEXPmulti

```python
max(
    0.1,
    SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            getbonus2(1, 372, -1)
            + MainframeBonus(105)
            + MealBonus("BrExp")
            + 2 * save.Breeding[2][0]
            + min(5 * RunCodeOfTypeXforThingY("CardLv", "w4a2"), 50)
            + StampBonus("BreedExp")
            + cache.DNSM.AlchVials.BreedXP
            + ArbitraryCode("StatueBonusGiven21")
            + 25 * RiftStuff("RiftSkillBonus,10", 0)
            + Summoning("VotingBonusz", 16, 0)
            + Summoning("VaultUpgBonus", 59, 0)
        ) / 100
    )
)
```

**Uses:** `ArbitraryCode`, `MainframeBonus`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Summoning`, `getbonus2`  
**Reads:** `Breeding`, `DNSM`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### CookingBaseLadlePerDay

```python
15
    * floor(max(pow(SkillStats("CookingEfficiency")
      / (10 * save.MonsterDefinitionsGET.Cooking.Defence), 0.25
      + ArbitraryCode("CookingProwess")), 1))
```

**Uses:** `ArbitraryCode`, `SkillStats`  
**Reads:** `MonsterDefinitionsGET`  

### CookingEfficiency

```python
cache.DNSM.TotStatSkMAP[e] = SkillStats("AllEfficiencies")
    * (
        1
        + (
            TalentCalc(146 = APOCALYPSE CHOW)
            + Talent(1, 85 = BRUTE EFFICIENCY)
            + EtcBonus("67" = % COOKING EFFICNCY)
        ) / 100
    )
    * (
        250
        + pow(TotalStats("STR"), 0.6) * (1 + Talent(1, 142 = SKILL STRENGTHEN) / 100)
        + (
            StampBonus("CookingEff")
            + EtcBonus("62" = COOKING EFFICNCY)
            + 10 * RiftStuff("RiftSkillBonus,9", 1)
            + cache.DNSM.BoxRewards["19a"]
        )
        + SkillStats("AllBaseSkillEff")
    )
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `EtcBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Talent`, `TalentCalc`, `TotalStats`  
**Reads:** `DNSM`  

**Follows on to:** [AllBaseSkillEff](SkillStats.md#allbaseskilleff), [AllEfficiencies](SkillStats.md#allefficiencies), [STR](TotalStats.md#str)

### CookingEXPmulti

```python
max(
    0.1,
    SkillStats("AllSkillxpMULTI")
    * (1 + Summoning("VaultUpgBonus", 60, 0) / 100)
    * (
        min(
            pow(
                SkillStats("CookingEfficiency")
                / (10 * save.MonsterDefinitionsGET.Cooking.Defence), 0.25
                + ArbitraryCode("CookingProwess")
            ), 1
        )
        + (
            SkillStats("AllSkillxpz")
            + cache.DNSM.CalcTalentMAP[42][9]
            + MealBonus("CookExp")
            + cache.DNSM.BoxRewards["19b"]
            + CardBonus(85 = +{% Cooking EXP gain)
            + TalentCalc(146 = APOCALYPSE CHOW)
            + Talent(1, 104 = TEMPESTUOUS EMOTIONS)
            + ArbitraryCode("StatueBonusGiven20")
            + 25 * RiftStuff("RiftSkillBonus,9", 0)
            + Summoning("VotingBonusz", 13, 0)
        ) / 100
    )
)
```

**Uses:** `ArbitraryCode`, `CardBonus`, `MealBonus`, `RiftStuff`, `SkillStats`, `Summoning`, `Talent`, `TalentCalc`  
**Reads:** `DNSM`, `MonsterDefinitionsGET`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti), [AllSkillxpz](SkillStats.md#allskillxpz)

### LaboratoryEfficiency

```python
SkillStats("AllEfficiencies")
    * (
        200
        + pow(TotalStats("WIS"), 0.6) * (1 + Talent(1, 532 = SKILL WIZ) / 100)
        + EtcBonus("63" = LAB EFFICIENCY)
        + SkillStats("AllBaseSkillEff")
        + cache.DNSM.BoxRewards["15a"]
    )
    * (
        1
        + (
            Talent(1, 538 = UPLOAD SQUARED)
            + EtcBonus("66" = % LAB EFFICIENCY)
            + 10 * RiftStuff("RiftSkillBonus,11", 1)
        ) / 100
    )
    * (1 + Talent(1, 445 = SMART EFFICIENCY) / 100)
```

**Uses:** `EtcBonus`, `RiftStuff`, `SkillStats`, `Talent`, `TotalStats`  
**Reads:** `DNSM`  

**Follows on to:** [AllBaseSkillEff](SkillStats.md#allbaseskilleff), [AllEfficiencies](SkillStats.md#allefficiencies), [WIS](TotalStats.md#wis)

### LaboratoryEXPmulti

```python
if pow(
    SkillStats("LaboratoryEfficiency")
    / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
    + ArbitraryCode("LaboratoryProwess")
) < 1
    then max(
        0.1,
        pow(
            SkillStats("LaboratoryEfficiency")
            / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
        )
        * SkillStats("AllSkillxpMULTI")
        * (1 + Companions(16 = Crystal Capybara))
        * (1 + Thingies("LegendPTS_bonus", 15, 0) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 43, 0) / 100)
        * (
            1
            + (
                cache.DNSM.BoxRewards["15b"]
                + CardBonus(79 = +{% Lab EXP gain)
                + chipBonuses("labexp")
                + Labb(
                    "BubonicGreen", "0",
                    save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                )
                + Talent(1, 538 = UPLOAD SQUARED)
                + MainframeBonus(102)
                + MealBonus("Lexp")
                + StampBonus("LabExp")
                + cache.DNSM.AlchVials.LabXP
                + cache.DNSM.AlchBubbles.LabXpACTIVE
                + min(
                    100, 4
                    * Labb(
                        "BonusLineWidth", "0",
                        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                    )
                )
                + EtcBonus("65" = % LAB EXP)
                + Labb("SigilBonus", "Blank", 19, 0)
                + 25 * RiftStuff("RiftSkillBonus,11", 0)
                + cache.DNSM.StarSigns[60]
                + ArcadeBonus(29 = +{% Lab EXP gain)
                + Summoning("VotingBonusz", 31, 0)
                + Holes("LampBonuses", 0, 2)
                + Summoning("VaultUpgBonus", 55, 0)
                + GetSetBonus("MAGMA_SET", "Bonus", 0, 0)
                + GamingStatType("PaletteBonus", 27, 0)
            ) / 100
        )
    )
    else max(
        0.1,
        floor(max(pow(SkillStats("LaboratoryEfficiency")
          / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
          + ArbitraryCode("LaboratoryProwess")), 1))
        * SkillStats("AllSkillxpMULTI")
        * (1 + Companions(16 = Crystal Capybara))
        * (1 + Thingies("LegendPTS_bonus", 15, 0) / 100)
        * (1 + SushiStuff("RoG_BonusQTY", 43, 0) / 100)
        * (
            1
            + (
                cache.DNSM.BoxRewards["15b"]
                + CardBonus(79 = +{% Lab EXP gain)
                + chipBonuses("labexp")
                + Labb(
                    "BubonicGreen", "0",
                    save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                )
                + (
                    Talent(1, 538 = UPLOAD SQUARED)
                    + Talent(1, 464 = INNER PEACE)
                )
                + MainframeBonus(102)
                + MealBonus("Lexp")
                + StampBonus("LabExp")
                + cache.DNSM.AlchVials.LabXP
                + cache.DNSM.AlchBubbles.LabXpACTIVE
                + min(
                    100, 4
                    * Labb(
                        "BonusLineWidth", "0",
                        save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                    )
                )
                + EtcBonus("65" = % LAB EXP)
                + Labb("SigilBonus", "Blank", 19, 0)
                + 25 * RiftStuff("RiftSkillBonus,11", 0)
                + cache.DNSM.StarSigns[60]
                + ArcadeBonus(29 = +{% Lab EXP gain)
                + Summoning("VotingBonusz", 31, 0)
                + Holes("LampBonuses", 0, 2)
                + Summoning("VaultUpgBonus", 55, 0)
                + GetSetBonus("MAGMA_SET", "Bonus", 0, 0)
                + GamingStatType("PaletteBonus", 27, 0)
            ) / 100
        )
    )
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `CardBonus`, `Companions`, `EtcBonus`, `GamingStatType`, `GetSetBonus`, `Holes`, `Labb`, `MainframeBonus`, `MealBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `SushiStuff`, `Talent`, `Thingies`, `chipBonuses`, `indexOf`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `MonsterDefinitionsGET`, `UserInfo`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

**Engine residue:** `index-search`

### LaboratoryEXPmulti_DispA

```python
(1 + Companions(16 = Crystal Capybara))
    * (1 + Thingies("LegendPTS_bonus", 15, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 43, 0) / 100)
    * (
        1
        + (
            cache.DNSM.BoxRewards["15b"]
            + CardBonus(79 = +{% Lab EXP gain)
            + chipBonuses("labexp")
            + Labb(
                "BubonicGreen", "0",
                save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
            )
            + (
                Talent(1, 538 = UPLOAD SQUARED)
                + Talent(1, 464 = INNER PEACE)
            )
            + MainframeBonus(102)
            + MealBonus("Lexp")
            + StampBonus("LabExp")
            + cache.DNSM.AlchVials.LabXP
            + cache.DNSM.AlchBubbles.LabXpACTIVE
            + min(
                100, 4
                * Labb(
                    "BonusLineWidth", "0",
                    save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0
                )
            )
            + EtcBonus("65" = % LAB EXP)
            + Labb("SigilBonus", "Blank", 19, 0)
            + cache.DNSM.StarSigns[60]
            + ArcadeBonus(29 = +{% Lab EXP gain)
            + Summoning("VotingBonusz", 31, 0)
            + Holes("LampBonuses", 0, 2)
            + Summoning("VaultUpgBonus", 55, 0)
            + GetSetBonus("MAGMA_SET", "Bonus", 0, 0)
            + GamingStatType("PaletteBonus", 27, 0)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `CardBonus`, `Companions`, `EtcBonus`, `GamingStatType`, `GetSetBonus`, `Holes`, `Labb`, `MainframeBonus`, `MealBonus`, `StampBonus`, `Summoning`, `SushiStuff`, `Talent`, `Thingies`, `chipBonuses`, `indexOf`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `UserInfo`  

**Engine residue:** `index-search`

### LaboratoryEXPmulti_DispB

```python
if pow(
    SkillStats("LaboratoryEfficiency")
    / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
    + ArbitraryCode("LaboratoryProwess")
) < 1
    then max(
        0.1,
        pow(
            SkillStats("LaboratoryEfficiency")
            / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
        )
    )
    else max(
        0.1,
        floor(max(pow(SkillStats("LaboratoryEfficiency")
          / (10 * save.MonsterDefinitionsGET.Laboratory.Defence), 0.25
          + ArbitraryCode("LaboratoryProwess")), 1))
    )
```

**Uses:** `ArbitraryCode`, `SkillStats`  
**Reads:** `MonsterDefinitionsGET`  

### TrappingEfficiency

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
cache.DNSM.TotStatSkMAP[e] = (10
  + (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow(TotalStats("AGI") + 1, 0.6)
  * (1 + Talent(1, 367 = SKILL AMBIDEXTERITY) / 100)
  + (StampBonus("TrappingEff") + SkillStats("AllBaseSkillEff"))))
  * (1 + save.Lv0[7] / 100) * (1
  + cache.DNSM.CalcTalentMAP[43][6]
  / 100) * SkillStats("AllEfficiencies"))
    * (
        1
        + (
            cache.DNSM.AlchBubbles.TrapACTIVE + 10
            * RiftStuff("RiftSkillBonus,6", 1)
        ) / 100
    )
    * (
        1
        + Talent(1, 311 = INVASIVE SPECIES)
        * (
            AtomCollider("AtomBonuses", 1, 0)
            + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Critter1)
        ) / 100
    )
    * (
        1
        + (
            Talent(1, 263 = ELUSIVE EFFICIENCY)
            + CardBonus(57 = +{% Trapping Efficiency)
            + cache.DNSM.StarSigns.TrapEff
            + cache.DNSM.BoxRewards["16a"]
            + TrappingStuffs("TrapMGbonus", 1)
            + TrappingStuffs("TrapMGbonus", 6)
        ) / 100
    )
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AtomCollider`, `CardBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Talent`, `TotalStats`, `TrappingStuffs`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`, `PixelHelperActor`  

**Follows on to:** [AGI](TotalStats.md#agi), [AllBaseSkillEff](SkillStats.md#allbaseskilleff), [AllEfficiencies](SkillStats.md#allefficiencies)

**Engine residue:** `engine-behavior`

### TrappingEXPmulti

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return max(
    0.1,
    SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            Talent(1, 312 = SHROOM BAIT)
            + StampBonus("TrappingExp")
            + Talent(1, 265 = FOCUSED SOUL)
            + CardBonus(58 = +{% Trapping EXP)
            + Talent(1, 75 = HAPPY DUDE)
            + cache.DNSM.BoxRewards["16b"]
            + TrappingStuffs("TrapMGbonus", 0)
            + TrappingStuffs("TrapMGbonus", 3)
            + ArcadeBonus(14 = +{% Trapping EXP)
            + 25 * RiftStuff("RiftSkillBonus,6", 0)
            + Summoning("VotingBonusz", 30, 0)
        ) / 100
        + (
            SkillStats("AllSkillxpz")
            + cache.DNSM.CalcTalentMAP[42][6]
        ) / 100
    )
)
```

**Uses:** `ArcadeBonus`, `CardBonus`, `RiftStuff`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `TrappingStuffs`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti), [AllSkillxpz](SkillStats.md#allskillxpz)

### TrappingMaxOre

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return 5
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### TrappingMinigame

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return 1 + (
    cache.DNSM.StarSigns.Minigame
    + prayersReal(10, 0)
) / 100
```

**Uses:** `prayersReal`  
**Reads:** `DNSM`, `DummyNumbersStatManager`  

### TrappingMultiOre

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return 1
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### TrappingOreValue

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return 1
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### TrappingSpeed

```python
cache.DNSM.SkillStatsDN = 0
cache.DNSM.SkillageDN = 0
return 1
```

**Reads:** `DNSM`, `DummyNumbersStatManager`  

### WorshipChargeMax

```python
floor(max(50, (CardBonus(52 = +{% Max Charge)
  + cache.DNSM.BoxRewards["18b"])
  + ((GetBuffBonuses(475, 2) + (StampBonus("WorshipMax") + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10)))
  + round(save.ItemDefinitionsGET[str(save.EquipmentOrder[1][5])].lvReqToCraft)
  * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1))))
```

**Uses:** `CardBonus`, `GetBuffBonuses`, `StampBonus`  
**Reads:** `DNSM`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  

### WorshipEfficiency

```python
cache.DNSM.TotStatSkMAP[e] = 10
  + (pow(cache.DNSM.SkillStatsDN, 1.3)
  + (pow(TotalStats("WIS") + 1, 0.6)
  * (1 + Talent(1, 532 = SKILL WIZ) / 100)
  + (StampBonus("WorshipEff") + SkillStats("AllBaseSkillEff"))))
    * (1 + save.Lv0[9] / 200)
    * (
        1
        + (
            10 * Talent(1, 445 = SMART EFFICIENCY) * RiftStuff("RiftSkillBonus,8", 1)
            + cache.DNSM.BoxRewards["18a"]
            + cache.DNSM.CalcTalentMAP[43][8]
            + cache.DNSM.StarSigns.WorshEff
        ) / 100
    )
    * SkillStats("AllEfficiencies")
    * (
        1
        + Talent(1, 476 = SOOOULS)
        * (
            AtomCollider("AtomBonuses", 1, 0)
            + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Soul1)
        ) / 100
    )
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `AtomCollider`, `RiftStuff`, `SkillStats`, `StampBonus`, `Talent`, `TotalStats`, `getLOG`  
**Reads:** `DNSM`, `DummyNumbersStatManager`, `Lv0`, `PixelHelperActor`  

**Follows on to:** [AllBaseSkillEff](SkillStats.md#allbaseskilleff), [AllEfficiencies](SkillStats.md#allefficiencies), [WIS](TotalStats.md#wis)

**Engine residue:** `engine-behavior`

### WorshipEXPmulti

```python
max(
    0.1,
    SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            save.Lv0[9] / 3
            + Talent(1, 477 = BLESS UP)
            + Talent(1, 464 = INNER PEACE)
            + Talent(1, 75 = HAPPY DUDE)
            + cache.DNSM.StarSigns.WorshExp
            + 25 * RiftStuff("RiftSkillBonus,8", 0)
            + Summoning("VotingBonusz", 30, 0)
        ) / 100
        + (
            SkillStats("AllSkillxpz")
            + cache.DNSM.CalcTalentMAP[42][8]
        ) / 100
    )
)
```

**Uses:** `RiftStuff`, `SkillStats`, `Summoning`, `Talent`  
**Reads:** `DNSM`, `Lv0`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti), [AllSkillxpz](SkillStats.md#allskillxpz)

### WorshipMaxOre

```python
5
```

### WorshipMinigame

```python
1 + (
    cache.DNSM.StarSigns.Minigame
    + prayersReal(10, 0)
) / 100
```

**Uses:** `prayersReal`  
**Reads:** `DNSM`  

### WorshipMultiOre

```python
1
```

### WorshipOreValue

```python
1
```

### WorshipSpeed

```python
t = save.ItemDefinitionsGET
if t[str(save.EquipmentOrder[1][5])].Speed < 3:
    t = cache.DNSM.TotStatSkMAP
    i = 6
        / max(
            5.7
            + pow(
                4
                - save.ItemDefinitionsGET[str(save.EquipmentOrder[1][5])].Speed, 2.2
            )
            - (
                0.9
                * pow(save.Lv0[9], 0.5)
                / (pow(save.Lv0[9], 0.5) + 250) + 0.6
                * save.Lv0[9]
                / (save.Lv0[9] + 40)
            ), 0.57
        )
        * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)
        * (
            1
            + (
                CardBonus(54 = +{% Charge Rate)
                + StampBonus("WorshipCharge")
            ) / 100
        )
        * max(Talent(1, 478 = NEARBY OUTLET), 1)
else:
    t = cache.DNSM.TotStatSkMAP
    i = 6
        / max(
            5.7
            - (
                0.2 * pow(
                    save.ItemDefinitionsGET[str(save.EquipmentOrder[1][5])].Speed, 1.3
                )
                + 0.9 * pow(save.Lv0[9], 0.5) / (pow(save.Lv0[9], 0.5) + 250)
                + 0.6 * save.Lv0[9] / (save.Lv0[9] + 40)
            ), 0.57
        )
        * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)
        * (
            1
            + (
                CardBonus(54 = +{% Charge Rate)
                + StampBonus("WorshipCharge")
            ) / 100
        )
        * max(Talent(1, 478 = NEARBY OUTLET), 1)
t[e] = i
return cache.DNSM.TotStatSkMAP[e]
```

**Uses:** `CardBonus`, `StampBonus`, `Talent`  
**Reads:** `DNSM`, `EquipmentOrder`, `ItemDefinitionsGET`, `Lv0`  
