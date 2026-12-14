# Summoning2

27 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusAmountcook](#bonusamountcook)
- [BonusMultiCook](#bonusmulticook)
- [EnemyDMG](#enemydmg)
- [EnemyHP](#enemyhp)
- [EnemySpd](#enemyspd)
- [ExpRateCook](#expratecook)
- [ExpReqCook](#expreqcook)
- [fillerio](#fillerio)
- [isMasteryUnlocked](#ismasteryunlocked)
- [MeritocBonusz](#meritocbonusz)
- [MeritocBonuszMulti](#meritocbonuszmulti)
- [MeritocCanVote](#meritoccanvote)
- [OpponentDifficulty](#opponentdifficulty)
- [OwlBonuses](#owlbonuses)
- [OwlFeatherRate](#owlfeatherrate)
- [OwlFeatherShinyGen](#owlfeathershinygen)
- [OwlMegafeather](#owlmegafeather)
- [OwlNextUpgReq](#owlnextupgreq)
- [PtsLeftCook_P](#ptsleftcook_p)
- [PtsLeftCook_Y](#ptsleftcook_y)
- [RankREQcook](#rankreqcook)
- [SummRockEssGen](#summrockessgen)
- [SummRockUnlocked](#summrockunlocked)
- [UnitTypeDraw](#unittypedraw)
- [VotingBonusz](#votingbonusz)
- [VotingBonuszMulti](#votingbonuszmulti)
- [VotingButtonColour](#votingbuttoncolour)

---

### BonusAmountcook

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
if i == 99:
    if t == 0:
        return getLOG(save.CookMaster[1][3])
            * Summoning2("BonusAmountcook", t, 0)
    if t == 1:
        if cache.DNSM.CkMst_AcLvT is not set:
            cache.DNSM.CkMst_AcLvT = 0
            for index in range(len(save.GetPlayersUsernames)):
                temp = cache.DNSM.CkMst_AcLvT
                temp += save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].Lv0[10]
                cache.DNSM.CkMst_AcLvT = temp
        return max(0, cache.DNSM.CkMst_AcLvT - 1000)
            * Summoning2("BonusAmountcook", t, 0)
    if t == 2:
        return max(0, save.Meals[0][73] - 75)
            * Summoning2("BonusAmountcook", t, 0)
    if t == 3:
        return Summoning2("BonusAmountcook", t, 0)
            / (25 + Summoning2("BonusAmountcook", t, 0)) * 250
    if t == 4:
        if cache.DNSM.CkMst_RbLvT is not set:
            cache.DNSM.CkMst_RbLvT = 0
            for index2 in range((len(save.Ribbon) - 28)):
                cache.DNSM.CkMst_RbLvT += save.Ribbon[28 + index2]
        return cache.DNSM.CkMst_RbLvT
            * Summoning2("BonusAmountcook", t, 0)
    return (save.CookMaster[1][0] + 1)
        * Summoning2("BonusAmountcook", t, 0)
return CustomLists.RandoListo2[8 = BonusAmountcook][floor(t)]
    * save.CookMaster[2][floor(t)]
```

**Uses:** `Summoning2`, `getLOG`  
**Reads:** `CookMaster`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Meals`, `PlayerDATABASE`, `Ribbon`  

### BonusMultiCook

**Inputs:** `t`

```python
1 + 100
    * save.CookMaster[0][floor(t)]
    / (save.CookMaster[0][floor(t)] + 5) / 100
```

**Reads:** `CookMaster`  

### EnemyDMG

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 3 then 2.2
    * (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.11, Summoning("OpponentDifficulty", 0, 0))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 1 then 0.8
    * (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.11, Summoning("OpponentDifficulty", 0, 0))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 5
    then (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.115, Summoning("OpponentDifficulty", 0, 0))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 6
    then (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.13, Summoning("OpponentDifficulty", 0, 0))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9 then 25000
    * pow(1.12, save.OptionsListAccount[319])
    * (1 + 2 * floor(save.OptionsListAccount[319] / 20))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 10
    then (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.14, Summoning("OpponentDifficulty", 0, 0))
    * pow(1.3, floor(min(5, save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
      / 30)))
    * pow(
        1.05,
        floor(
            min(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 2.31, 60)
            + max(0, (save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] - 138.6)
              / 4.91)
        )
    )
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 11 then 0.8
    * CustomLists.SummonEnemies[13 = SummoningStoneBossDamage][floor(Thingies("SumStoneType", 0, 0))]
    * pow(
        4000,
        Thingies(
            "SumStoneTrialz",
            Thingies("SumStoneType", 0, 0), 0
        )
    )
    else (1 + Summoning("OpponentDifficulty", 0, 0))
    * pow(1.11, Summoning("OpponentDifficulty", 0, 0))
```

**Uses:** `Summoning`, `Thingies`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### EnemyHP

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 1 then 2.3
    * Summoning("EnemyDMG", 0, 0)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 3 then 0.8
    * Summoning("EnemyDMG", 0, 0)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9 then 2
    * Summoning("EnemyDMG", 0, 0)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 10 then 2.5
    * Summoning("EnemyDMG", 0, 0)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 11 then 2
    * CustomLists.SummonEnemies[14 = SummoningStoneBossHp][floor(Thingies("SumStoneType", 0, 0))]
    * pow(
        4000,
        Thingies(
            "SumStoneTrialz",
            Thingies("SumStoneType", 0, 0), 0
        )
    )
    else (1.5 + save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] / 10)
    * Summoning("EnemyDMG", 0, 0)
```

**Uses:** `Summoning`, `Thingies`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### EnemySpd

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 2
    then 5.7 + floor(Summoning("OpponentDifficulty", 0, 0) / 50)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 4
    then 8.2 + floor(Summoning("OpponentDifficulty", 0, 0) / 50)
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9
    then (7 + floor(save.OptionsListAccount[319] / 25))
    * (1 + -0.4 * Summoning("EndlessModifierID", 0, 99))
    * (1 + 0.7 * Summoning("EndlessModifierID", 1, 99))
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 11 then 0.3
    else 7 + floor(Summoning("OpponentDifficulty", 0, 0) / 50)
```

**Uses:** `Summoning`  
**Reads:** `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ExpRateCook

```python
2
    * (1 + Summoning2("BonusAmountcook", 0, 99) / 100)
    * (1 + Summoning2("BonusAmountcook", 1, 99) / 100)
    * (1 + Summoning2("BonusAmountcook", 2, 99) / 100)
    * (1 + MenagerieStuff("BoostQTY", 21, 0) / 100)
    * (1 + Summoning2("BonusAmountcook", 4, 99) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 190, 0) / 100)
    * (1 + 40 * GamingStatType("SuperBitType", 68, 0) / 100)
    * (1 + Summoning2("BonusAmountcook", 5, 99) / 100)
    * (1 + 2 * Companions(87 = Rift Spooker))
    * (1 + Holes2("Fountain_BonTOT", 2, 17) / 100)
    * (1 + OreMunch("UpgBonus", 2, 3) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials["7cookmastery"]
            + ArcadeBonus(69 = +{% Cook Mastery EXP)
            + SaltLick(10 = +{% Cooking Mastery EXP gain a feature un…)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `Companions`, `GamingStatType`, `Holes2`, `MenagerieStuff`, `OreMunch`, `ResearchStuff`, `SaltLick`, `Summoning2`  
**Reads:** `DNSM`  

### ExpReqCook

```python
100
    * pow(2.5, save.CookMaster[1][0])
    * pow(5, max(0, save.CookMaster[1][0] - 40))
```

**Reads:** `CookMaster`  

### fillerio

```python
0
```

### isMasteryUnlocked

```python
if save.Rift[0] > 58
    or Companions(87 = Rift Spooker) > 0.1 then 1 else 0
```

**Uses:** `Companions`  
**Reads:** `Rift`  

### MeritocBonusz

**Inputs:** `t`

```python
if "GemShop" == getCurrentSceneName()
    or "Tutorial" in getCurrentSceneName()
    or "PlayerSelect" == getCurrentSceneName() then 0
    else if t == save.OptionsListAccount[453]
    then CustomLists.NinjaInfo[41 = MeritocBonusz][round(1 + 3 * t)]
    * Summoning("MeritocBonuszMulti", 0, 0) else 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### MeritocBonuszMulti

```python
if save.KillsLeft2Advance[250][0] <= 0
    then (1 + Companions(161 = Poppy) / 100)
    * (
        min(1, max(0.25, 0.25 + Summoning2("MeritocCanVote", 0, 0)))
        + (
            5 * Thingies("ClamWorkBonus", 3, 0)
            + Companions(39 = Pufferblob)
            + Thingies("LegendPTS_bonus", 24, 0)
            + ArcadeBonus(59 = +{% Meritocracy Bonus)
            + 20 * Summoning("EventShopOwned", 23, 0)
            + SushiStuff("RoG_BonusQTY", 51, 0)
            + JellyOperation("RoG_BonusQTY", 33, 0)
        ) / 100
    ) else 0
```

**Uses:** `ArcadeBonus`, `Companions`, `JellyOperation`, `Summoning`, `Summoning2`, `SushiStuff`, `Thingies`  
**Reads:** `KillsLeft2Advance`  

### MeritocCanVote

```python
if save.OptionsListAccount[472 = Meritocracy vote available] == 1 then 1 else 0
```

**Reads:** `OptionsListAccount`  

### OpponentDifficulty

```python
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9
    then 40 + floor(1.5 * save.OptionsListAccount[319])
    else if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 10
    then 42 + floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] / 10)
    else CustomLists.SummonEnemies[8 = SummoningBattleDifficulty][floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[132])]
```

**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### OwlBonuses

**Inputs:** `t`

```python
if t != -1:
    e = cache.DNSM.OwlBonus is not set
else:
    e = true
if e:
    Thingies_value = 1 + Thingies("LegendPTS_bonus", 26, 0) / 100
    cache.DNSM.OwlBonus = []
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonus.push(0)
    cache.DNSM.OwlBonusAll = 100
        * Summoning("OwlMegafeather", 1, 0)
          + (100 * Summoning("OwlMegafeather", 3, 0)
          + (100 * Summoning("OwlMegafeather", 5, 0)
          + (100 * Summoning("OwlMegafeather", 7, 0)
          + (100 * min(1, Summoning("OwlMegafeather", 9, 0)) + 50 * max(0, Summoning("OwlMegafeather", 9, 0) - 1)))))
    cache.DNSM.OwlBonus[0] = 5 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil(save.OptionsListAccount[255] / 6))
    cache.DNSM.OwlBonus[1] = 10 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 1) / 6))
    cache.DNSM.OwlBonus[2] = 2 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 2) / 6))
    cache.DNSM.OwlBonus[3] = 4 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 3) / 6))
    cache.DNSM.OwlBonus[4] = Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 4) / 6))
    cache.DNSM.OwlBonus[5] = 2 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.OwlBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[255] - 5) / 6))
return if t == -1 then 0 else cache.DNSM.OwlBonus[floor(t)]
```

**Uses:** `Companions`, `Summoning`, `Thingies`, `push`  
**Reads:** `DNSM`, `OptionsListAccount`  

### OwlFeatherRate

```python
(1 + 9 * Summoning("OwlMegafeather", 0, 0))
    * (1 + Holes2("Fountain_BonTOT", 0, 18) / 100)
    * (1 + OreMunch("UpgBonus", 4, 2) / 100)
    * (1 + 4 * Breeding("PetArenaCrucBonus", "0", 1 = 5X ORION FEATHER GAINS, 0))
    * (1 + Summoning("VaultUpgBonus", 21, 0) / 100)
    * (1 + Summoning2("MeritocBonusz", 12, 0) / 100)
    * (1 + Holes("GambitBonuses", 8, 0) / 100)
    * (
        save.OptionsListAccount[254]
        + 5 * save.OptionsListAccount[259]
        + 2 * Summoning("OwlMegafeather", 4, 0) * save.OptionsListAccount[257]
        + 4 * Summoning("OwlMegafeather", 4, 0) * save.OptionsListAccount[261]
    )
    * (1 + 5 * save.OptionsListAccount[256] / 100)
    * pow(
        3 + 2
        * Summoning("OwlMegafeather", 6, 0),
        save.OptionsListAccount[258]
    )
    * (
        1
        + save.OptionsListAccount[264 = Orion shiny feathers owned]
        * save.OptionsListAccount[260] / 100
    )
```

**Uses:** `Breeding`, `Holes`, `Holes2`, `OreMunch`, `Summoning`, `Summoning2`  
**Reads:** `OptionsListAccount`  

### OwlFeatherShinyGen

**Inputs:** `t`

```python
if save.OptionsListAccount[260] > 0
    and randomFloat() * (pow(1.1, save.OptionsListAccount[264 = Orion shiny feathers owned]) / max(1, Summoning("OwlFeatherRate", 0, 0) * t)) < 0.000001:
    save.OptionsListAccount[264 = Orion shiny feathers owned] += 1
return 0
```

**Uses:** `Summoning`  
**Reads:** `OptionsListAccount`  

### OwlMegafeather

**Inputs:** `t`

```python
if save.OptionsListAccount[262] > t then if t == 9
    then save.OptionsListAccount[262] - 9 else 1 else 0
```

**Reads:** `OptionsListAccount`  

### OwlNextUpgReq

```python
CustomLists.Owlz[floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[0])][3]
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### PtsLeftCook_P

```python
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[2])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[2][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning("EventShopOwned", 54, 0)
            + 5 * Companions(87 = Rift Spooker)
            + JellyOperation("RoG_BonusQTY", 13, 0)
        )
        - cache.DNSM.CookMastDN
    )
)
```

**Uses:** `Companions`, `JellyOperation`, `Summoning`  
**Reads:** `CookMaster`, `DNSM`  

### PtsLeftCook_Y

```python
cache.DNSM.CookMastDN = 0
for index in range(len(save.CookMaster[0])):
    cache.DNSM.CookMastDN = round(
        cache.DNSM.CookMastDN
        + save.CookMaster[0][index]
    )
return max(
    0,
    round(
        save.CookMaster[1][0]
        + (
            1
            + 5 * Summoning("EventShopOwned", 54, 0)
            + 5 * Companions(87 = Rift Spooker)
            + JellyOperation("RoG_BonusQTY", 5, 0)
        )
        + ResearchStuff(
            "Grid_Bonus", 190, 1
        ) - cache.DNSM.CookMastDN
    )
)
```

**Uses:** `Companions`, `JellyOperation`, `ResearchStuff`, `Summoning`  
**Reads:** `CookMaster`, `DNSM`  

### RankREQcook

**Inputs:** `t`

```python
"0 1 5 10 25 100 150 250 500".split(" ")[floor(t)]
```

**Uses:** `split`  

### SummRockEssGen

**Inputs:** `t`

```python
StampBonus_value = 1 + (
    StampBonus("123Ess")
    + Summoning("VaultUpgBonus", 87, 0)
) / 100
StampBonus_value2 = 1 + (
    StampBonus("456Ess")
    + Summoning("VaultUpgBonus", 87, 0)
) / 100
cache.DNSM.SumAllEss = (1 + Summoning("WinBonus", 5, 0) / 100)
    * (1 + Holes("LampBonuses", 2, 2) / 100)
    * (1 + OreMunch("UpgBonus", 3, 3) / 100)
    * (1 + Holes("GambitBonuses", 5, 0) / 100)
    * (1 + MenagerieStuff("BoostQTY", 14, 0) / 100)
    * pow(1.4, save.GemItemsPurchased[137])
    * (1 + Ninja("PristineBon", 12, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 1, 17) / 100)
    * (1 + Holes("MonumentROGbonuses", 1, 4) / 100)
    * (1 + 10 * RiftStuff("RiftSkillBonus,17", 1) / 100)
    * (
        1
        + Summoning("SummUpgBonus", 62, 0)
        * save.OptionsListAccount[319] / 100
    )
    * (
        1
        + (
            cache.DNSM.AlchBubbles.M10AllCharz
            + MealBonus("zSumEss")
            + GamingStatType("MSA_Bonus", 8, 0)
            + Sailing("SlabboBonus", 5, 0)
        ) / 100
    )
    * (
        1
        + (
            5
            * AchieveStatus(372 = Best Bloomie) + 5
            * AchieveStatus(374 = This is Summoning!)
        ) / 100
    )
    * (1 + Summoning("VotingBonusz", 28, 0) / 100)
if Summoning("SummRockUnlocked", t, 0) == 0:
    return 0
elif t == 0:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 65, 0)
            * save.Lv0[18] / 100
        )
        * (
            1
            + Summoning("SummVictories", 0, 0)
            * Summoning("SummUpgBonus", 0, 0) / 100
        )
        * (
            1
            + (
                cache.DNSM.AlchVials["6WhiteEss"]
                + ArbitraryCode("StatueBonusGiven27")
                + ArcadeBonus(34 = +{% W Ess gain)
                + Summoning("VaultUpgBonus", 83, 0)
            ) / 100
        )
        * (1 + StampBonus("WhiteEss") / 100)
elif t == 1:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 66, 0)
            * save.Lv0[18] / 100
        )
        * (1 + cache.DNSM.AlchBubbles.A7AllCharz / 100)
        * (
            1
            + Summoning("SummVictories", 1, 0)
            * Summoning("SummUpgBonus", 11, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 4, 0) / 100) * StampBonus_value
elif t == 2:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 67, 0)
            * save.Lv0[18] / 100
        )
        * (1 + cache.DNSM.AlchBubbles.Y7 / 100)
        * (
            1
            + Summoning("SummVictories", 2, 0)
            * Summoning("SummUpgBonus", 18, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 13, 0) / 100) * StampBonus_value
elif t == 3:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 30, 0)
            * save.Lv0[18] / 100
        )
        * (
            1
            + Summoning("SummVictories", 3, 0)
            * Summoning("SummUpgBonus", 27, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 23, 0) / 100) * StampBonus_value
elif t == 4:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 40, 0)
            * save.Lv0[18] / 100
        )
        * (1 + cache.DNSM.AlchBubbles.M8AllCharz / 100)
        * (
            1
            + Summoning("SummVictories", 4, 0)
            * Summoning("SummUpgBonus", 38, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 33, 0) / 100) * StampBonus_value2
elif t == 5:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 52, 0)
            * save.Lv0[18] / 100
        )
        * (1 + cache.DNSM.AlchBubbles.W9AllCharz / 100)
        * (
            1
            + Summoning("SummVictories", 5, 0)
            * Summoning("SummUpgBonus", 46, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 44, 0) / 100) * StampBonus_value2
elif t == 6:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 58, 0)
            * save.Lv0[18] / 100
        )
        * (
            1
            + Summoning("SummVictories", 6, 0)
            * Summoning("SummUpgBonus", 54, 0) / 100
        )
        * (1 + Summoning("SummUpgBonus", 53, 0) / 100) * StampBonus_value2
elif t == 7 and Spelunk("DoWeHaveLoreN1", 4, 0) == 1:
    return 10
        * cache.DNSM.SumAllEss
        * (
            1
            + Summoning("SummUpgBonus", 80, 0)
            * save.Lv0[18] / 100
        )
        * (
            1
            + Summoning("SummVictories", 7, 0)
            * Summoning("SummUpgBonus", 73, 0) / 100
        )
        * (1 + Summoning("VaultUpgBonus", 87, 0) / 100)
else:
    return 0
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `ArcadeBonus`, `GamingStatType`, `Holes`, `Holes2`, `MealBonus`, `MenagerieStuff`, `Ninja`, `OreMunch`, `RiftStuff`, `Sailing`, `Spelunk`, `StampBonus`, `Summoning`  
**Reads:** `DNSM`, `GemItemsPurchased`, `Lv0`, `OptionsListAccount`  

### SummRockUnlocked

**Inputs:** `t`

```python
if t == 0 or t == 1
    and save.Summon[0][4] >= 1 or t == 2
    and save.Summon[0][13] >= 1 or t == 3
    and save.Summon[0][23] >= 1 or t == 4
    and save.Summon[0][33] >= 1 or t == 5
    and save.Summon[0][44] >= 1 or t == 6
    and save.Summon[0][53] >= 1 or t == 7
    and Spelunk("DoWeHaveLoreN1", 4, 0) == 1 then 1 else 0
```

**Uses:** `Spelunk`  
**Reads:** `Summon`  

### UnitTypeDraw

```python
if randomFloat() < 0.07
    * (1 + Summoning("SummUpgBonus", 19, 0) / 100)
    and save.Summon[0][9] >= 1 then 4 else if randomFloat() < 0.04
    * (1 + Summoning("SummUpgBonus", 19, 0) / 100)
    and save.Summon[0][17] >= 1 then 3 else if randomFloat() < 0.05
    * (1 + Summoning("SummUpgBonus", 19, 0) / 100)
    and save.Summon[0][26] >= 1 then 5
    else if randomFloat() < 0.03 and save.Summon[0][36] >= 1 then 2
    else if randomFloat() < 0.05 and save.Summon[0][45] >= 1 then 1
    else if randomFloat() < 0.04 and save.Summon[0][69] >= 1 then 6
    else if randomFloat() < 0.02 and save.Summon[0][71] >= 1 then 7 else 0
```

**Uses:** `Summoning`  
**Reads:** `Summon`  

### VotingBonusz

**Inputs:** `t`

```python
if "GemShop" == getCurrentSceneName() then 0 else if t == 1
    then if save.PixelHelperActor[25].ActorEvents_670._GenINFO[36] == 1
    or save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < CustomLists.NinjaInfo[38 = VotingBonusz][round(2
      + 3 * max(1, save.PixelHelperActor[25].ActorEvents_670._GenINFO[36]))]
    then CustomLists.NinjaInfo[38 = VotingBonusz][round(1 + 3 * t)]
    * Summoning("VotingBonuszMulti", 0, 0) else 0
    else if t == save.PixelHelperActor[25].ActorEvents_670._GenINFO[36]
    then CustomLists.NinjaInfo[38 = VotingBonusz][round(1 + 3 * t)]
    * Summoning("VotingBonuszMulti", 0, 0) else 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### VotingBonuszMulti

```python
(1 + Companions(161 = Poppy) / 100)
    * (1 + Summoning2("MeritocBonusz", 9, 0) / 100)
    * (
        1
        + (
            Companions(41 = Crystal Cuttlefish)
            + save.Dream[13]
            + Holes("CosmoBonusQTY", 2, 3)
            + Summoning("WinBonus", 22, 0)
            + 17 * Summoning("EventShopOwned", 7, 0)
            + 13 * Summoning("EventShopOwned", 16, 0)
            + Companions(19 = Mashed Potato)
            + GamingStatType("PaletteBonus", 32, 0)
            + Thingies("LegendPTS_bonus", 22, 0)
            + SushiStuff("RoG_BonusQTY", 50, 0)
        ) / 100
    )
```

**Uses:** `Companions`, `GamingStatType`, `Holes`, `Summoning`, `Summoning2`, `SushiStuff`, `Thingies`  
**Reads:** `Dream`  

### VotingButtonColour

```python
if Summoning("EventShopOwned", 16, 0) == 1 then 2
    else if Summoning("EventShopOwned", 7, 0) == 1 then 1 else 0
```

**Uses:** `Summoning`  
