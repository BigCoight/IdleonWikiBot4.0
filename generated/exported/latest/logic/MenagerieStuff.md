# MenagerieStuff

51 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BlackStarsOwned](#blackstarsowned)
- [BoostQTY](#boostqty)
- [BubbaCheapener](#bubbacheapener)
- [CanClaim](#canclaim)
- [CK_BaseValue](#ck_basevalue)
- [CK_KillMulti](#ck_killmulti)
- [CK_NonDivHourTime](#ck_nondivhourtime)
- [CK_TimeMulti](#ck_timemulti)
- [CK_TotalValue](#ck_totalvalue)
- [ClickerCheapenerAoE](#clickercheapeneraoe)
- [ConstBuildBONUSES](#constbuildbonuses)
- [ConstBuildREQ](#constbuildreq)
- [Cost](#cost)
- [CostExponent](#costexponent)
- [JellyOpDoublersLEFT](#jellyopdoublersleft)
- [JellyOpDoublersOwned](#jellyopdoublersowned)
- [LilTownJellyUnlocked](#liltownjellyunlocked)
- [LumiGainRate](#lumigainrate)
- [MineheadDoublersLEFT](#mineheaddoublersleft)
- [MineheadDoublersOwned](#mineheaddoublersowned)
- [MissionProg](#missionprog)
- [NightmarinerBon](#nightmarinerbon)
- [NightmarinerTotLV](#nightmarinertotlv)
- [ObolAutoTrashRate](#obolautotrashrate)
- [ObolMISCmulti](#obolmiscmulti)
- [OmegaArcBallChance](#omegaarcballchance)
- [OmniJadeDailyLVs](#omnijadedailylvs)
- [OmniJadeLeft](#omnijadeleft)
- [OrbX](#orbx)
- [OrbY](#orby)
- [OrganicLabelOwned](#organiclabelowned)
- [OrionCheapener](#orioncheapener)
- [PinkJellyBonus](#pinkjellybonus)
- [PinkJellyCosts](#pinkjellycosts)
- [PoppyCheapener](#poppycheapener)
- [RedJellyReadingMulti](#redjellyreadingmulti)
- [ScurgeEXP_Req](#scurgeexp_req)
- [ScurgeEXPgain](#scurgeexpgain)
- [ScurgePTS_Left](#scurgepts_left)
- [ScurgeStartingEXP](#scurgestartingexp)
- [ScurgeUnlocked](#scurgeunlocked)
- [ScurgeUpg_LvREQ](#scurgeupg_lvreq)
- [ShellEXPreq](#shellexpreq)
- [SideJellyUnlocked](#sidejellyunlocked)
- [SilverJellyCosts](#silverjellycosts)
- [SumCostReduxMena](#sumcostreduxmena)
- [SushiDoublersLEFT](#sushidoublersleft)
- [SushiDoublersOwned](#sushidoublersowned)
- [TotalOrbs](#totalorbs)
- [UnlockOwned](#unlockowned)
- [UpgUnlocked](#upgunlocked)

---

### BlackStarsOwned

```python
round(
    MenagerieStuff("BoostQTY", 2, 0)
    + 4 * Thingies("Have_ban_m", 0, 0)
    + Summoning("EventShopOwned", 60, 0)
)
```

**Uses:** `MenagerieStuff`, `Summoning`, `Thingies`  

### BoostQTY

**Inputs:** `t`

```python
CustomLists.Research[58 = MenagerieBoostPerLevel][floor(t)]
    * save.Menagerie[3][floor(t)]
```

**Reads:** `CustomLists`, `Menagerie`  

### BubbaCheapener

**Inputs:** `t`

```python
if t < MenagerieStuff("ClickerCheapenerAoE", 0, 0) then 1
    / (1 + MenagerieStuff("BoostQTY", 20, 0) / 100) else 1
```

**Uses:** `MenagerieStuff`  

### CanClaim

**Inputs:** `t`, `i`

```python
if t == 0:
    return if MenagerieStuff("MissionProg", i, 0) >= MenagerieStuff("Cost", t, i) then 1 else 0
elif t == 1:
    return if save.Menagerie[0][0] >= MenagerieStuff("Cost", t, i)
        and save.Menagerie[2][floor(i)] == 0 then 1 else 0
elif t == 2 and save.Menagerie[0][0] >= MenagerieStuff("Cost", t, i):
    return 1
else:
    return 0
```

**Uses:** `MenagerieStuff`  
**Reads:** `Menagerie`  

### CK_BaseValue

```python
(
    getLOG(save.Divinity[24])
    + max(0, 5 * (getLOG(save.Divinity[24]) - 12))
)
    * (1 + Thingies("CoralKidUpgBonus", 7, 0) / 100)
```

**Uses:** `Thingies`, `getLOG`  
**Reads:** `Divinity`  

### CK_KillMulti

```python
1 + (
    5
    * max(0, Log2(save.OptionsListAccount[623]) - 16)
    + max(0, 25 * floor(getLOG(save.OptionsListAccount[623]) - 5))
) / 100
```

**Uses:** `Log2`, `getLOG`  
**Reads:** `OptionsListAccount`  

### CK_NonDivHourTime

```python
max(0, min(1, Thingies("CoralKidUpgBonus", 9, 0) / 100))
```

**Uses:** `Thingies`  

### CK_TimeMulti

```python
0.1 + (
    5
    * min(120, save.OptionsListAccount[624]) + 5
    * pow(max(0, save.OptionsListAccount[624] - 120), 0.5)
) / 100
```

**Reads:** `OptionsListAccount`  

### CK_TotalValue

```python
min(
    1000000000,
    MenagerieStuff("CK_BaseValue", 0, 0)
    * MenagerieStuff("CK_KillMulti", 0, 0)
    * MenagerieStuff("CK_TimeMulti", 0, 0)
)
```

**Uses:** `MenagerieStuff`  

### ClickerCheapenerAoE

```python
1
```

### ConstBuildBONUSES

**Inputs:** `t`

```python
["25", "15", "10", "3"][floor(t)] * save.Menagerie[0][round(11 + t)]
```

**Reads:** `Menagerie`  

### ConstBuildREQ

```python
pow(10, 5)
    * pow(
        max(3.2, 8 - 0.15 * (save.Menagerie[0][11]
          + (save.Menagerie[0][12] + (save.Menagerie[0][13] + save.Menagerie[0][14])))), save.Menagerie[0][11]
        + save.Menagerie[0][12]
        + save.Menagerie[0][13]
        + save.Menagerie[0][14]
    )
```

**Reads:** `Menagerie`  

### Cost

**Inputs:** `t`, `i`

```python
if t == 0:
    return floor(
        CustomLists.Research[54 = MenagerieMissionBases][floor(i)]
        + CustomLists.Research[53 = MenagerieMissionSteps][floor(i)]
        * save.Menagerie[1][floor(i)]
    )
elif t == 1:
    return (10 + pow(i, 2)) * pow(max(1.6, 2.5 + i / 4 * -0.15), i)
elif t == 2:
    return 3
        * save.Menagerie[3][floor(i)]
          + pow(save.Menagerie[3][floor(i)], 1.5)
          + (5 + pow(i, 1.5)) * pow(max(1.45, 2.25 + i / 4 * -0.15), i)
        * pow(
            MenagerieStuff("CostExponent", 0, i),
            save.Menagerie[3][floor(i)]
        )
else:
    return 999
```

**Uses:** `MenagerieStuff`  
**Reads:** `CustomLists`, `Menagerie`  

### CostExponent

**Inputs:** `i`

```python
if str(i) in ["8", "10", "12"]:
    return 35
elif str(i) in ["17", "5", "2"]:
    return 22.8
elif i == 6:
    return 3.5
elif str(i) in ["0", "1", "7"]:
    return 2.1
else:
    return 1.3
```

### JellyOpDoublersLEFT

```python
round(
    MenagerieStuff("JellyOpDoublersOwned", 0, 0)
    - len(save.Spelunk[53])
)
```

**Uses:** `MenagerieStuff`  
**Reads:** `Spelunk`  

### JellyOpDoublersOwned

```python
round(
    MenagerieStuff("BoostQTY", 12, 0)
    + 3 * Thingies("Have_ban_l", 0, 0)
    + Companions(149 = Ancientfish)
)
```

**Uses:** `Companions`, `MenagerieStuff`, `Thingies`  

### LilTownJellyUnlocked

```python
if save.Menagerie[0][2] < 1:
    ResearchStuff("Grid_Bonus", 165, 1)
return 1
```

**Uses:** `ResearchStuff`  
**Reads:** `Menagerie`  

### LumiGainRate

```python
if save.Menagerie[0][2] > 0 then 10
    * (1 + Thingies("CoralKidUpgBonus", 10, 0) / 100)
    * (1 + min(0.25, GamingStatType("SuperBitType", 69, 0)))
    * (1 + ArcadeBonus(73 = }x hourly Lumi Gain) / 100)
    * (1 + 10 * Ninja("EmporiumBonus", 47, 0) / 100)
    * (
        1
        + MenagerieStuff("BoostQTY", 1, 0)
        * save.Menagerie[0][2] / 100
    )
    * (1 + ResearchStuff("Grid_Bonus", 165, 0) / 100)
    * (1 + OreMunch("UpgBonus", 3, 4) / 100)
    * (1 + Thingies("Have_ban_k", 0, 0))
    * (1 + 2 * Thingies("Have_ban_l", 0, 0))
    * (1 + 2 * Thingies("Have_ban_m", 0, 0))
    * (
        1
        + (
            MenagerieStuff("PinkJellyBonus", 0, 0)
            + 25 * Thingies("ClamWorkBonus", 8, 0)
            + 10 * Breeding("PetArenaCrucBonus", "0", 4 = +10% HOURLY LUMI GAINS, 0)
            + 25 * Breeding("PetArenaCrucBonus", "0", 14 = +25% HOURLY LUMI GAINS, 0)
            + MenagerieStuff("ConstBuildBONUSES", 3, 0)
            + AtomCollider("AtomBonuses", 16, 0)
            + Thingies("ZenithMarketBonus", 11, 0)
            + Thingies("DancingCoralBonus", 6, 0)
            + cache.DNSM.AlchVials["7lumiadd"]
            + ResearchStuff("Grid_Bonus", 164, 0)
            + min(5 * RunCodeOfTypeXforThingY("CardLv", "w7b10"), 50)
            + 50 * Summoning("EventShopOwned", 62, 0)
            + Companions(116 = Maccie)
        ) / 100
    ) else 0
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `Breeding`, `Companions`, `GamingStatType`, `MenagerieStuff`, `Ninja`, `OreMunch`, `ResearchStuff`, `RunCodeOfTypeXforThingY`, `Summoning`, `Thingies`  
**Reads:** `DNSM`, `Menagerie`  

### MineheadDoublersLEFT

```python
round(
    MenagerieStuff("MineheadDoublersOwned", 0, 0)
    - len(save.Spelunk[51])
)
```

**Uses:** `MenagerieStuff`  
**Reads:** `Spelunk`  

### MineheadDoublersOwned

```python
round(
    MenagerieStuff("BoostQTY", 8, 0)
    + 3 * Thingies("Have_ban_l", 0, 0)
    + Companions(149 = Ancientfish)
)
```

**Uses:** `Companions`, `MenagerieStuff`, `Thingies`  

### MissionProg

**Inputs:** `t`

```python
if t == 0
    then Thingies("AccountLV", 0, 0) else if t == 1
    then save.OptionsListAccount[232] else if t == 2
    then Stuff2("AllDepthTOT", 0, 0) else if t == 3
    then round(len(save.FarmCrop)) else if t == 4
    then save.OptionsListAccount[319] else if t == 5
    then Thingies("TotalMSAwaves", 0, 0) else if t == 6
    then round(save.Divinity[25] - 10) else if t == 7
    then save.Meals[0][0] else if t == 8
    then save.OptionsListAccount[464] else if t == 9
    then save.Research[7][4] else if t == 10
    then SushiStuff("UniqueSushi", 0, 0) else if t == 11
    then save.Research[7][9] else if t == 12
    then Stuff2("TotalOpalsEarned", 0, 0) else if t == 13
    then Minehead("GlimboTotalTrades", 0, 0) else if t == 14
    then save.OptionsListAccount[594] else if t == 15
    then FarmingStuffs("TotalStickers", 0, 0) else if t == 16
    then save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] else if t == 17
    then len(save.Research[11]) else if t == 18
    then Stuff2("TotalArtifactsFound", 0, 0) else if t == 19
    then len(save.Cards[1]) else if t == 20
    then if "Copper" in save.Printer
    then ceil(getLOG(save.Printer[round(save.Printer.indexOf("Copper")
      + 1)])) else 0 else if t == 21
    then round(len(save.GreenStacks)) else if t == 22
    then save.OptionsListAccount[369 = Emperor kills] else if t == 23
    then round(
        save.Holes[11][1]
        + save.Holes[11][3]
        + save.Holes[11][5]
        + save.Holes[11][7]
    ) else if t == 24
    then floor(getLOG(save.Gaming[0])) else if t == 25
    then round(save.OptionsListAccount[262] - 9) else if t == 26
    then round(save.OptionsListAccount[279] - 11) else if t == 27
    then round(save.Bubba[1][8] - 11) else if t == 28
    then round(Stuff2("TotalPaletteLV", 0, 0)) else if t == 29
    then round(Stuff2("SumStoneBossTOT", 0, 0)) else if t == 30
    then WorkbenchStuff("OverkillQTY", 7, 0) else if t == 31
    then round(Stuff2("SigilLvTOT", 0, 0)) else if t == 32
    then Stuff2("PrimeKillroyTOT", 0, 0) else if t == 33
    then save.OptionsListAccount[670] else 0
```

**Uses:** `FarmingStuffs`, `Minehead`, `Stuff2`, `SushiStuff`, `Thingies`, `WorkbenchStuff`, `getLOG`, `indexOf`  
**Reads:** `Bubba`, `Cards`, `Divinity`, `FarmCrop`, `Gaming`, `GreenStacks`, `Holes`, `Meals`, `OptionsListAccount`, `PixelHelperActor`, `Printer`, `Research`  

**Engine residue:** `engine-behavior`, `index-search`

### NightmarinerBon

**Inputs:** `t`

```python
if MenagerieStuff("UnlockOwned", 13, 0) == 1 then if t == 0
    then max(
        1, 1
        + MenagerieStuff("NightmarinerTotLV", 0, 0)
        / (MenagerieStuff("NightmarinerTotLV", 0, 0) + 10000) * 1999
    )
    else max(
        1, 1
        + MenagerieStuff("NightmarinerTotLV", 0, 0)
        / (MenagerieStuff("NightmarinerTotLV", 0, 0) + 10000) * 499
    ) else 1
```

**Uses:** `MenagerieStuff`  

### NightmarinerTotLV

```python
if cache.DNSM.NghMrTOT is not set:
    cache.DNSM.NghMrTOT = 0
    for index in range(20): # walks save.Boats[0..19]
        cache.DNSM.NghMrTOT += max(
            0,
            save.Boats[index][3]
            + save.Boats[index][5] - 600
        )
return cache.DNSM.NghMrTOT
```

**Reads:** `Boats`, `DNSM`  

### ObolAutoTrashRate

```python
(10 + save.Menagerie[0][10]) / 100
```

**Reads:** `Menagerie`  

### ObolMISCmulti

```python
1 + save.Menagerie[0][9] / 100
```

**Reads:** `Menagerie`  

### OmegaArcBallChance

```python
1
    / (
        5000
        * (1 + 6 * min(8, save.OptionsListAccount[626]))
        * pow(3.5, save.OptionsListAccount[626])
    )
```

**Reads:** `OptionsListAccount`  

### OmniJadeDailyLVs

```python
max(1, min(5, round(1 + ceil(Companions(173 = Pipsqueak) / 2))))
```

**Uses:** `Companions`  

### OmniJadeLeft

```python
i = round(
    Ninja("NLbonuses", 31, 0)
    + Companions(173 = Pipsqueak)
)
cache.DNSM.MenageDN = i
for i in range(17):
    cache.DNSM.MenageDN -= min(1, save.Menagerie[6][i])
return round(cache.DNSM.MenageDN)
```

**Uses:** `Companions`, `Ninja`  
**Reads:** `DNSM`, `Menagerie`  

### OrbX

**Inputs:** `t`

```python
MenagerieStuff_value = t / MenagerieStuff("TotalOrbs", 0, 0)
if MenagerieStuff_value < 0.12330456226880394:
    return 645 + MenagerieStuff_value * 2433
elif MenagerieStuff_value < 0.3082614056720099:
    return 945
elif MenagerieStuff_value < 0.6917385943279901:
    return 1695 + MenagerieStuff_value * -2433
elif MenagerieStuff_value < 0.8766954377311961:
    return 12
else:
    return MenagerieStuff_value * 2463 - 2121
```

**Uses:** `MenagerieStuff`  

### OrbY

**Inputs:** `t`

```python
MenagerieStuff_value = t / MenagerieStuff("TotalOrbs", 0, 0)
if MenagerieStuff_value < 0.12330456226880394:
    return 12
elif MenagerieStuff_value < 0.3082614056720099:
    return MenagerieStuff_value * 2433 - 288
elif MenagerieStuff_value < 0.6917385943279901:
    return 461
elif MenagerieStuff_value < 0.8766954377311961:
    return 2144 + MenagerieStuff_value * -2433
else:
    return 12
```

**Uses:** `MenagerieStuff`  

### OrganicLabelOwned

```python
round(
    MenagerieStuff("BoostQTY", 6, 0) + 5
    * Summoning("EventShopOwned", 61, 0)
)
```

**Uses:** `MenagerieStuff`, `Summoning`  

### OrionCheapener

**Inputs:** `t`

```python
if t < MenagerieStuff("ClickerCheapenerAoE", 0, 0) then 1
    / (1 + MenagerieStuff("BoostQTY", 16, 0) / 100) else 1
```

**Uses:** `MenagerieStuff`  

### PinkJellyBonus

```python
save.Menagerie[0][4]
```

**Reads:** `Menagerie`  

### PinkJellyCosts

**Inputs:** `t`

```python
if t == 0 then pow(10, 35)
    * pow(350 + 150 * save.Menagerie[0][3], save.Menagerie[0][3]) else pow(10, 30)
    * pow(6, save.Menagerie[0][4])
```

**Reads:** `Menagerie`  

### PoppyCheapener

**Inputs:** `t`

```python
if t < MenagerieStuff("ClickerCheapenerAoE", 0, 0) then 1
    / (1 + MenagerieStuff("BoostQTY", 18, 0) / 100) else 1
```

**Uses:** `MenagerieStuff`  

### RedJellyReadingMulti

```python
floor(max(1, pow(save.Menagerie[0][6], 0.74)))
```

**Reads:** `Menagerie`  

### ScurgeEXP_Req

```python
(50 + 15 * save.Menagerie[0][8])
    * pow(1.08, save.Menagerie[0][8])
```

**Reads:** `Menagerie`  

### ScurgeEXPgain

```python
(1 + Thingies("ClamBonuses", 0, 1))
    * (1 + Thingies("ClamBonuses", 4, 1) / 100)
    * (1 + Thingies("ClamBonuses", 2, 1) / 100)
    * (
        1
        + Thingies("ClamBonuses", 7, 1)
        * max(0, len(save.OtherPlayers) - 1) / 100
    )
```

**Uses:** `Thingies`  
**Reads:** `OtherPlayers`  

### ScurgePTS_Left

```python
i = round(save.Menagerie[0][8])
cache.DNSM.MenageDN = i
for i in range(9):
    cache.DNSM.MenageDN -= Thingies("Clam_Cost", i, 1)
        * save.Menagerie[5][i]
return cache.DNSM.MenageDN
```

**Uses:** `Thingies`  
**Reads:** `DNSM`, `Menagerie`  

### ScurgeStartingEXP

```python
max(
    0,
    min(
        0.8,
        save.Menagerie[5][6]
        / (save.Menagerie[5][6] + 25) * 0.75
    )
)
```

**Reads:** `Menagerie`  

### ScurgeUnlocked

```python
if MenagerieStuff("UnlockOwned", 4, 0) == 1 then 1 else 0
```

**Uses:** `MenagerieStuff`  

### ScurgeUpg_LvREQ

**Inputs:** `t`

```python
"0 5 10 25 50 100 250 500 1000 9999".split(" ")[floor(t)]
```

**Uses:** `split`  

### ShellEXPreq

```python
round(min(15, 1 + (min(1, floor(save.Menagerie[0][2] / 3))
  + (min(1, floor(save.Menagerie[0][2])) + (min(8, floor(max(0, save.Menagerie[0][2] - 5) / 5)) + (min(1, floor(save.Menagerie[0][2] / 8)) + min(2, floor(save.Menagerie[0][2] / 22))))))))
```

**Reads:** `Menagerie`  

### SideJellyUnlocked

**Inputs:** `t`

```python
if t == 0
    and MenagerieStuff("UnlockOwned", 3, 0) == 1 or t == 1
    and MenagerieStuff("UnlockOwned", 5, 0) == 1 or t == 2
    and MenagerieStuff("UnlockOwned", 7, 0) == 1 or t == 3
    and MenagerieStuff("UnlockOwned", 10, 0) == 1 or t == 4
    and MenagerieStuff("UnlockOwned", 12, 0) == 1 or t == 5
    and MenagerieStuff("UnlockOwned", 23, 0) == 1 then 1 else 0
```

**Uses:** `MenagerieStuff`  

### SilverJellyCosts

**Inputs:** `t`

```python
if t == 0 then 2
    * (
        100
        + 25 * save.Menagerie[0][9]
        + pow(save.Menagerie[0][9], 3)
    )
    * pow(1.065, save.Menagerie[0][9])
    else (
        25
        + 10 * save.Menagerie[0][10]
        + pow(save.Menagerie[0][10], 2)
    )
    * pow(1.056, save.Menagerie[0][10])
```

**Reads:** `Menagerie`  

### SumCostReduxMena

**Inputs:** `t`

```python
1
    / max(
        1,
        pow(
            min(50, 1 + MenagerieStuff("BoostQTY", 7, 0) / 100),
            floor(save.Summon[0][floor(t)] / 50)
        )
    )
```

**Uses:** `MenagerieStuff`  
**Reads:** `Summon`  

### SushiDoublersLEFT

```python
round(
    MenagerieStuff("SushiDoublersOwned", 0, 0)
    - len(save.Spelunk[52])
)
```

**Uses:** `MenagerieStuff`  
**Reads:** `Spelunk`  

### SushiDoublersOwned

```python
round(
    MenagerieStuff("BoostQTY", 10, 0)
    + 3 * Thingies("Have_ban_l", 0, 0)
    + Companions(149 = Ancientfish)
)
```

**Uses:** `Companions`, `MenagerieStuff`, `Thingies`  

### TotalOrbs

```python
250
```

### UnlockOwned

**Inputs:** `t`

```python
if save.Menagerie[2][floor(t)] >= 1 then 1 else 0
```

**Reads:** `Menagerie`  

### UpgUnlocked

**Inputs:** `t`

```python
if t == 0:
    return round(min(len(CustomLists.Research[52 = MenagerieMissionTexts]), 1
      + (MenagerieStuff("BoostQTY", 0, 0)
      + (ResearchStuff("Grid_Bonus", 164, 1) + (Ninja("EmporiumBonus", 47, 0) + 3 * Thingies("Have_ban_k", 0, 0))))))
elif t == 1:
    return round(
        min(7, save.Menagerie[0][2])
        + floor(max(0, save.Menagerie[0][2] - 7) / 2)
    )
elif t == 2:
    return round(
        min(6, save.Menagerie[0][2])
        + floor(max(0, save.Menagerie[0][2] - 6) / 2)
    )
else:
    return 0
```

**Uses:** `MenagerieStuff`, `Ninja`, `ResearchStuff`, `Thingies`  
**Reads:** `CustomLists`, `Menagerie`  
