# CauldronStats

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BubbleBonus](#bubblebonus)
- [CauldronCosts](#cauldroncosts)
- [CauldronLvsBrewBonus](#cauldronlvsbrewbonus)
- [CauldronLvsBrewREQ](#cauldronlvsbrewreq)
- [isBubbleSuperr](#isbubblesuperr)
- [LiquidCap](#liquidcap)
- [LiquidHRrate](#liquidhrrate)
- [MaxCauldronQTY](#maxcauldronqty)
- [NumBubblesUnlocked](#numbubblesunlocked)
- [PctChanceNewBubble](#pctchancenewbubble)
- [ResearchSpeed](#researchspeed)
- [SpecificSpdBonuses](#specificspdbonuses)
- [VialBonus](#vialbonus)
- [VialCosts](#vialcosts)

---

### BubbleBonus

**Inputs:** `t`, `i`

```
cache.DNSM.CauldStatDL1 = CustomLists.AlchemyDescription[floor(t)][floor(i)]
return if CauldronStats("isBubbleSuperr", t, i, 0) == 1
    then max(1, ArcaneType("PrismaBonusMult", 0, 0))
    * ArbitraryCode5Inputs(
        str(cache.DNSM.CauldStatDL1[3]),
        cache.DNSM.CauldStatDL1[1],
        cache.DNSM.CauldStatDL1[2],
        save.CauldronInfo[floor(t)][floor(i)], 0, 0
    )
    else ArbitraryCode5Inputs(
        str(cache.DNSM.CauldStatDL1[3]),
        cache.DNSM.CauldStatDL1[1],
        cache.DNSM.CauldStatDL1[2],
        save.CauldronInfo[floor(t)][floor(i)], 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`, `ArcaneType`, `CauldronStats`  
**Reads:** `CauldronInfo`, `CustomLists`, `DNSM`  

### CauldronCosts

**Inputs:** `t`, `i`, `s` (read, then reused as a counter)

```
if save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 1:
    return round(
        CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
        * pow(
            CustomLists.AlchemyDescription[floor(t)][floor(i)][4],
            save.CauldronInfo[10][floor(i)]
        )
    )
elif "Liquid" == str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)]).substring(0, round(len(str(CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)])) - 1)):
    return CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
      + floor(save.CauldronInfo[floor(t)][floor(i)] / 20)
elif "Bits" == CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(5 + s)]:
    return CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
        * pow(2, save.CauldronInfo[floor(t)][floor(i)])
        * max(0.1, pow(0.75, save.OptionsListAccount[62]))
        * max(0.9, 1 - 0.1 * AchieveStatus(108 = S-M-R-T))
else:
    if i > 14:
        s = CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
            * pow(
                1.37 - 0.28
                * save.CauldronInfo[floor(t)][floor(i)]
                / (60 + save.CauldronInfo[floor(t)][floor(i)]),
                save.CauldronInfo[floor(t)][floor(i)]
            )
    else:
        s = CustomLists.AlchemyDescription[floor(t)][floor(i)][floor(11 + s)]
            * pow(
                1.35 - 0.3
                * save.CauldronInfo[floor(t)][floor(i)]
                / (50 + save.CauldronInfo[floor(t)][floor(i)]),
                save.CauldronInfo[floor(t)][floor(i)]
            )
    cache.DNSM.CauldStatDN1 = s
    if t == 0:
        s = cache.DNSM.CauldStatDN1
            * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostOr / 100)
    elif t == 1:
        s = cache.DNSM.CauldStatDN1
            * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostGr / 100)
    elif t == 2:
        s = cache.DNSM.CauldStatDN1
            * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostPu / 100)
    else:
        s = cache.DNSM.CauldStatDN1
            * max(0.05, 1 - cache.DNSM.AlchBubbles.BubbleCostYe / 100)
    cache.DNSM.CauldStatDN1 = s
    cache.DNSM.CauldStatDN1 *= max(0.1, 1
      - CauldronStats("CauldronLvsBrewBonus", t, 2, 0)
      / 100)
        * max(
            0.05, 1
            - (
                cache.DNSM.AlchVials.AlchBubbleCost
                + cache.DNSM.AlchBubbles.BubbleCost
            ) / 100
        )
        * max(0.1, pow(0.75, save.OptionsListAccount[62]))
        * max(0.9, 1 - 0.1 * AchieveStatus(108 = S-M-R-T))
    if cache.DNSM.CauldStatDN1 > 1000000000:
        cache.DNSM.CauldStatDN1 = 1000000000
    if cache.DNSM.CauldStatDN1 < 1:
        cache.DNSM.CauldStatDN1 = 1
    return round(cache.DNSM.CauldStatDN1)
```

**Uses:** `AchieveStatus`, `CauldronStats`, `substring`  
**Reads:** `CauldronInfo`, `CustomLists`, `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CauldronLvsBrewBonus

**Inputs:** `t`, `i`

```
if t < 4:
    if i == 0:
        return round(5 * save.CauldronInfo[8][floor(t)][0][1])
    elif i == 1:
        return round(10 * (1 + 0.05 * save.CauldronInfo[8][floor(t)][1][1])) / 10
    elif i == 2:
        return round(
            10
            * ArbitraryCode5Inputs(
                "decay", 90, 100,
                save.CauldronInfo[8][floor(t)][2][1], 0, 0
            )
        ) / 10
    else:
        return round(2 * save.CauldronInfo[8][floor(t)][3][1])
elif i == 2:
    return round(save.CauldronInfo[8][floor(t)][floor(i)][1])
else:
    return round(2 * save.CauldronInfo[8][floor(t)][floor(i)][1])
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CauldronInfo`  

### CauldronLvsBrewREQ

**Inputs:** `t`, `i`

```
cache.DNSM.CauldStatDN4 = save.CauldronInfo[8][floor(t)][floor(i)][1] + 1
cache.DNSM.CauldStatDN5 = max((100 - cauldronp2wbonuses("CauldronBonus", 0, t, "2"))
  / 100, 0.05)
return if t < 4
    then floor(
        1
        + pow(1.5 * cache.DNSM.CauldStatDN4, 1.6)
        * pow(1.073, cache.DNSM.CauldStatDN4) * 2
        * cache.DNSM.CauldStatDN5
    )
    else floor(1.6 + pow(1.25 * cache.DNSM.CauldStatDN4, 1.8))
```

**Uses:** `cauldronp2wbonuses`  
**Reads:** `CauldronInfo`, `DNSM`  

### isBubbleSuperr

**Inputs:** `t`, `i`

```
if save.Number2Letter[floor(t)]
  + (round(i) + ",") in str(save.OptionsListAccount[384]) then 1 else 0
```

**Reads:** `Number2Letter`, `OptionsListAccount`  

### LiquidCap

**Inputs:** `t`

```
cache.DNSM.CauldStatDN1 = CauldronStats("CauldronLvsBrewBonus", t + 4, 2, 0)
if save.GemItemsPurchased[106] > t:
    cache.DNSM.CauldStatDN1bb = 0.5
      + SaltLick(5 = +{% Liquid rate and Capacity for all liqu…)
      / 100
else:
    cache.DNSM.CauldStatDN1bb = 0
if save.OptionsListAccount[123] > t:
    if cache.DNSM.CauldStatDN1bb == 0:
        cache.DNSM.CauldStatDN1bb = 1
    else:
        cache.DNSM.CauldStatDN1bb = SaltLick(5 = +{% Liquid rate and Capacity for all liqu…)
          / 100 + 2
cache.DNSM.CauldStatDNh20 = cache.DNSM.AlchBubbles.LqdCap
    * max(pow(save.PixelHelperActor[5].ActorEvents_232._GenINFO[87] / 25, 0.3), 0)
if t == 0:
    return (
        1
        + cache.DNSM.CauldStatDN1bb
        + (
            MealBonus("Liquid12") + 5
            * RiftStuff("RiftSkillBonus,4", 1)
        ) / 100
    )
        * MainframeBonus(6)
        * (
            10
            + cache.DNSM.CauldStatDN1
            + cache.DNSM.AlchVials.Liquid1Cap
            + cauldronp2wbonuses("CauldronBonus", 1, 0, "1")
            + cache.DNSM.CauldStatDNh20
            + StampBonus("LiquidCap")
            + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
        )
elif t == 1:
    return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 2
        then (
            1
            + cache.DNSM.CauldStatDN1bb
            + (
                MealBonus("Liquid12") + 5
                * RiftStuff("RiftSkillBonus,4", 1)
            ) / 100
        )
        * MainframeBonus(6)
        * (
            10
            + cache.DNSM.CauldStatDN1
            + cache.DNSM.AlchVials.Liquid2Cap
            + cauldronp2wbonuses("CauldronBonus", 1, 1, "1")
            + cache.DNSM.CauldStatDNh20
            + StampBonus("LiquidCap")
            + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
        ) else 0
elif t == 2:
    return if save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 3
        then (
            1
            + cache.DNSM.CauldStatDN1bb
            + (
                MealBonus("Liquid34") + 5
                * RiftStuff("RiftSkillBonus,4", 1)
            ) / 100
        )
        * MainframeBonus(6)
        * (
            10
            + cache.DNSM.CauldStatDN1
            + cauldronp2wbonuses("CauldronBonus", 1, 2, "1")
            + cache.DNSM.CauldStatDNh20
            + StampBonus("LiquidCap")
            + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
            + cache.DNSM.AlchVials.Liquid3Cap
        ) else 0
elif save.PixelHelperActor[5].ActorEvents_232._GenINFO[56] >= 4:
    return (
        1
        + cache.DNSM.CauldStatDN1bb
        + (
            MealBonus("Liquid34") + 5
            * RiftStuff("RiftSkillBonus,4", 1)
        ) / 100
    )
        * MainframeBonus(6)
        * (
            10
            + cache.DNSM.CauldStatDN1
            + cauldronp2wbonuses("CauldronBonus", 1, 3, "1")
            + cache.DNSM.CauldStatDNh20
            + StampBonus("LiquidCap")
            + ceil(ArcadeBonus(7 = +{ Cap for all Liquids))
        )
else:
    return 0
```

**Uses:** `ArcadeBonus`, `CauldronStats`, `MainframeBonus`, `MealBonus`, `RiftStuff`, `SaltLick`, `StampBonus`, `cauldronp2wbonuses`  
**Reads:** `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### LiquidHRrate

**Inputs:** `t`

```
if t == 0:
    cache.DNSM.CauldStatDN1 = CauldronStats("CauldronLvsBrewBonus", 4, 3, 0)
      + cauldronp2wbonuses("CauldronBonus", 1, 0, "0")
elif t == 1:
    if save.PixelHelperActor[5].ActorEvents_232._GenINFO[86] > 19:
        cache.DNSM.CauldStatDN1 = CauldronStats("CauldronLvsBrewBonus", 5, 3, 0)
          + cauldronp2wbonuses("CauldronBonus", 1, 1, "0")
    else:
        cache.DNSM.CauldStatDN1 = 0
elif t == 2:
    if save.PixelHelperActor[5].ActorEvents_232._GenINFO[86] > 34:
        cache.DNSM.CauldStatDN1 = CauldronStats("CauldronLvsBrewBonus", 6, 3, 0)
          + cauldronp2wbonuses("CauldronBonus", 1, 2, "0")
    else:
        cache.DNSM.CauldStatDN1 = 0
elif save.PixelHelperActor[5].ActorEvents_232._GenINFO[86] > 119:
    cache.DNSM.CauldStatDN1 = CauldronStats("CauldronLvsBrewBonus", 7, 3, 0)
      + cauldronp2wbonuses("CauldronBonus", 1, 3, "0")
else:
    cache.DNSM.CauldStatDN1 = 0
s = cache.DNSM.CauldStatDN1 + cache.DNSM.AlchVials.LiquidRegen
cache.DNSM.CauldStatDN1 = s
cache.DNSM.CauldStatDN2 = 0
for s in range(4):
    if save.CauldronJobs[0][floor(t + 4)][s] != -1:
        cache.DNSM.CauldStatDN2 += CauldronStats(
            "ResearchSpeed",
            save.CauldronJobs[0][floor(t + 4)][s], 0, 0
        )
return if save.GemItemsPurchased[106] > t
    then if save.OptionsListAccount[123] > t then 1.9500000000000002
    * (1 + cache.DNSM.CauldStatDN1 / 100)
    * (
        1
        + (
            cache.DNSM.CauldStatDN2
            + StampBonus("LiquidSpd")
            + SaltLick(5 = +{% Liquid rate and Capacity for all liqu…)
            + Labb("SigilBonus", "Blank", 20, 0)
            + Summoning("VaultUpgBonus", 38, 0)
        ) / 100
    )
    * (1 - 7.5 * (MainframeBonus(6) - 1) / 100)
    * (1 + Summoning("VotingBonusz", 12, 0) / 100) else 1.5
    * (1 + cache.DNSM.CauldStatDN1 / 100)
    * (
        1
        + (
            cache.DNSM.CauldStatDN2
            + StampBonus("LiquidSpd")
            + SaltLick(5 = +{% Liquid rate and Capacity for all liqu…)
            + Labb("SigilBonus", "Blank", 20, 0)
            + Summoning("VaultUpgBonus", 38, 0)
        ) / 100
    )
    * (1 - 7.5 * (MainframeBonus(6) - 1) / 100)
    * (1 + Summoning("VotingBonusz", 12, 0) / 100)
    else (1 + cache.DNSM.CauldStatDN1 / 100)
    * (
        1
        + (
            cache.DNSM.CauldStatDN2
            + StampBonus("LiquidSpd")
            + SaltLick(5 = +{% Liquid rate and Capacity for all liqu…)
            + Labb("SigilBonus", "Blank", 20, 0)
            + Summoning("VaultUpgBonus", 38, 0)
        ) / 100
    )
    * (1 - 7.5 * (MainframeBonus(6) - 1) / 100)
    * (1 + Summoning("VotingBonusz", 12, 0) / 100)
```

**Uses:** `CauldronStats`, `Labb`, `MainframeBonus`, `SaltLick`, `StampBonus`, `Summoning`, `cauldronp2wbonuses`  
**Reads:** `CauldronJobs`, `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### MaxCauldronQTY

**Inputs:** `t`

```
cache.DNSM.CauldStatDN1 = CauldronStats("NumBubblesUnlocked", t, 0, 0)
if cache.DNSM.CauldStatDN1 == 0:
    return 0.01
elif cache.DNSM.CauldStatDN1 == 1:
    return 0.15
elif cache.DNSM.CauldStatDN1 == 2:
    return 0.75
elif cache.DNSM.CauldStatDN1 == 3:
    return 5
elif cache.DNSM.CauldStatDN1 == 4:
    return 20
else:
    return 1 + pow(3 * (cache.DNSM.CauldStatDN1 - 3), 2.2)
        * pow(1.3, cache.DNSM.CauldStatDN1 - 3)
```

**Uses:** `CauldronStats`  
**Reads:** `DNSM`  

### NumBubblesUnlocked

**Inputs:** `t`

```
cache.DNSM.CauldStatDN3 = 0
for index in range(len(save.CauldronInfo[floor(t)])):
    if save.CauldronInfo[floor(t)][index] == 0:
        break
    cache.DNSM.CauldStatDN3 = index + 1
return cache.DNSM.CauldStatDN3
```

**Reads:** `CauldronInfo`, `DNSM`  

### PctChanceNewBubble

**Inputs:** `t`

```
cache.DNSM.CauldStatDN1 = CauldronStats("NumBubblesUnlocked", t, 0, 0)
cache.DNSM.CauldStatDN2 = 139
    * pow(0.73, cache.DNSM.CauldStatDN1 + 1)
    / max(0.1 * cache.DNSM.CauldStatDN1 + 1, 1)
cache.DNSM.CauldStatDN2 *= CauldronStats("CauldronLvsBrewBonus", t, 1, 0)
    * max(cauldronp2wbonuses("CauldronBonus", 0, t, "1"), 1)
    * (1 + Talent(2, 492 = BUBBLE BREAKTHROUGH) / 100)
if "1" == str(save.OptionsListAccount[32]).charAt(floor(t)):
    cache.DNSM.CauldStatDN2 = 1.5 * cache.DNSM.CauldStatDN2
return cache.DNSM.CauldStatDN2
```

**Uses:** `CauldronStats`, `Talent`, `cauldronp2wbonuses`, `charAt`  
**Reads:** `DNSM`, `OptionsListAccount`  

### ResearchSpeed

**Inputs:** `t`

```
e = save.PlayerDATABASE
if str(save.GetPlayersUsernames[floor(t)]) in save.PlayerDATABASE:
    if "gimmeBrewSPDnonLiquid" != save.DummyText3
        and (save.CauldronJobs[1][floor(t)] > 3 or save.CauldronJobs[1][floor(t)] == -1 and (save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 1 or save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 3)):
        if save.CauldronJobs[1][floor(t)] > 99.9
            or save.CauldronJobs[1][floor(t)] == -1
            and save.PixelHelperActor[5].ActorEvents_232._GenINFO[17] == 3:
            return round(10 * Labb("SigilBonusSpeed", "Blank", 0, 0)) / 10
        else:
            e = save.PlayerDATABASE
            return pow(2 * (e[str(save.GetPlayersUsernames[floor(t)])].Lv0[5]
              + 2), 0.65)
    e = cache.DNSM
    s = cauldronp2wbonuses("CauldronBonus", 3, 0, "0")
    temp = s
        * save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[5]
    e.CauldStatDN7 = temp
    if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
        e = cache.DNSM
        e.CauldStatDN7 = cache.DNSM.CauldStatDN7
            * (
                1
                + RunCodeOfTypeXforThingY(
                    "Stat2num",
                    str(TotalStats("WIS"))
                ) / 0.6
            )
        e = cache.DNSM
        e.CauldStatDN7 = cache.DNSM.CauldStatDN7
            * (
                1
                + (
                    Talent(1, 491 = BUSY BREWIN')
                    + SkillStats("TownProdSpeedPCT")
                ) / 100
            )
    else:
        e = cache.DNSM
        s = cache.DNSM.CauldStatDN7
        temp = 1 + save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[491]
          / 100
        s *= temp
            * (
                1
                + RunCodeOfTypeXforThingY(
                    "Stat2num",
                    str(save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].PersonalValuesMap.StatList[2])
                ) / 0.6
            )
        e.CauldStatDN7 = s
    e = save.PlayerDATABASE
    return round(pow(e[str(save.GetPlayersUsernames[floor(t)])].Lv0[5], 0.8))
        * (
            1
            + (
                StampBonus("AlchSpd")
                + GuildBonuses(5 = Make or Break)
                + cache.DNSM.AlchBubbles.BrewSpd
                + cache.DNSM.BoxRewards.BrewSpeed
            ) / 100
        )
        * (1 + cache.DNSM.CauldStatDN7 / 100)
        * (1 + Companions(46 = Mafioso) / 100)
return 0
```

**Uses:** `Companions`, `GuildBonuses`, `Labb`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Talent`, `TotalStats`, `cauldronp2wbonuses`  
**Reads:** `CauldronJobs`, `DNSM`, `DummyText3`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`, `UserInfo`  

**Follows on to:** [TownProdSpeedPCT](SkillStats.md#townprodspeedpct)

**Engine residue:** `engine-behavior`

### SpecificSpdBonuses

**Inputs:** `t`

```
if t == 0:
    cache.DNSM.CauldStatDN1 = (1 + cache.DNSM.AlchVials.OrangeBrew / 100)
        * (1 + cauldronp2wbonuses("CauldronBonus", 0, 0, "0") / 100)
elif t == 1:
    cache.DNSM.CauldStatDN1 = (1 + cache.DNSM.AlchVials.GreenBrew / 100)
        * (1 + cauldronp2wbonuses("CauldronBonus", 0, 1, "0") / 100)
elif t == 2:
    cache.DNSM.CauldStatDN1 = (1 + cache.DNSM.AlchVials.PurpleBrew / 100)
        * (1 + cauldronp2wbonuses("CauldronBonus", 0, 2, "0") / 100)
elif t == 3:
    cache.DNSM.CauldStatDN1 = (1 + cache.DNSM.AlchVials.YellowBrew / 100)
        * (1 + cauldronp2wbonuses("CauldronBonus", 0, 3, "0") / 100)
else:
    cache.DNSM.CauldStatDN1 = 1
if "1" == str(save.OptionsListAccount[32]).charAt(floor(t)):
    cache.DNSM.CauldStatDN1 = 1.5 * cache.DNSM.CauldStatDN1
return (1 + CauldronStats("CauldronLvsBrewBonus", t, 0, 0) / 100)
    * cache.DNSM.CauldStatDN1
```

**Uses:** `CauldronStats`, `cauldronp2wbonuses`, `charAt`  
**Reads:** `DNSM`, `OptionsListAccount`  

### VialBonus

**Inputs:** `t`, `i`

```
cache.DNSM.CauldStatDL1 = CustomLists.AlchemyDescription[floor(t)][floor(i)]
if save.Rift[0] > 34:
    cache.DNSM.CauldStatDNzz = 2 * save.PixelHelperActor[8].ActorEvents_481._GenINFO[108]
else:
    cache.DNSM.CauldStatDNzz = 0
cache.DNSM.CauldStatDNzz += Summoning("VaultUpgBonus", 42, 0)
return if MainframeBonus(10) == 2 then 2
    * (1 + cache.DNSM.CauldStatDNzz / 100)
    * (1 + Summoning2("MeritocBonusz", 20, 0) / 100)
    * ArbitraryCode5Inputs(
        str(cache.DNSM.CauldStatDL1[3]),
        cache.DNSM.CauldStatDL1[1],
        cache.DNSM.CauldStatDL1[2],
        save.CauldronInfo[floor(t)][floor(i)], 0, 0
    )
    else (1 + cache.DNSM.CauldStatDNzz / 100)
    * (1 + Summoning2("MeritocBonusz", 20, 0) / 100)
    * ArbitraryCode5Inputs(
        str(cache.DNSM.CauldStatDL1[3]),
        cache.DNSM.CauldStatDL1[1],
        cache.DNSM.CauldStatDL1[2],
        save.CauldronInfo[floor(t)][floor(i)], 0, 0
    )
```

**Uses:** `ArbitraryCode5Inputs`, `MainframeBonus`, `Summoning`, `Summoning2`  
**Reads:** `CauldronInfo`, `CustomLists`, `DNSM`, `PixelHelperActor`, `Rift`  

**Engine residue:** `engine-behavior`

### VialCosts

**Inputs:** `t`, `i`

```
if i == 0
    then CustomLists.AlchemyVialQTYreq[floor(save.CauldronInfo[4][floor(t)])] else 3
    * (save.CauldronInfo[4][floor(t)] - 1 + 1)
```

**Reads:** `CauldronInfo`, `CustomLists`  
