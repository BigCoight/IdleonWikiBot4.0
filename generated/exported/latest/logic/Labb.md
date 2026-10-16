# Labb

15 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BonusLineWidth](#bonuslinewidth)
- [BubonicGreen](#bubonicgreen)
- [BubonicPurple](#bubonicpurple)
- [ChipRepoCHIP](#chiprepochip)
- [ChipRepoJEWEL](#chiprepojewel)
- [Dist](#dist)
- [filler](#filler)
- [GeneSpiralQTY](#genespiralqty)
- [Player](#player)
- [SigilBonus](#sigilbonus)
- [SigilBonusSpeed](#sigilbonusspeed)
- [TotalGreenSigils](#totalgreensigils)
- [TotalPurpleSigils](#totalpurplesigils)
- [VIPlibbooksowned](#viplibbooksowned)
- [VIPmembership](#vipmembership)

---

### BonusLineWidth

**Inputs:** `i`

```python
if i in save.PixelHelperActor[22].ActorEvents_548._GenINFO[114]:
    return if save.PixelHelperActor[22].ActorEvents_548._GenINFO[114].indexOf(i) < 2
        * save.GemItemsPurchased[123] then 30 else 0
elif i < 2 * save.GemItemsPurchased[123] and Divinity("Bonus_MAJOR", i, 2) == 1:
    return 30
else:
    return 0
```

**Uses:** `Divinity`, `indexOf`  
**Reads:** `GemItemsPurchased`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### BubonicGreen

**Inputs:** `i`

```python
if save.Lab[0][floor(2 * i)] <= save.Lab[0][floor(2
  * save.PixelHelperActor[22].ActorEvents_548._GenINFO[121])]
    then save.PixelHelperActor[22].ActorEvents_548._GenINFO[120] else 0
```

**Reads:** `Lab`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### BubonicPurple

**Inputs:** `i`

```python
if save.Lab[0][floor(2 * i)] >= save.Lab[0][floor(2
  * save.PixelHelperActor[22].ActorEvents_548._GenINFO[121])]
    then save.PixelHelperActor[22].ActorEvents_548._GenINFO[119] else 0
```

**Reads:** `Lab`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ChipRepoCHIP

**Inputs:** `t` (read, then reused as a counter), `i`, `s`

```python
if "QTYowned" == t:
    return save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[str(CustomLists.ChipDesc[floor(i)][round(3
      + 2 * s)])]
elif "Cost" == t:
    return CustomLists.ChipDesc[floor(i)][round(4 + 2 * s)]
else:
    return 1
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ChipRepoJEWEL

**Inputs:** `t` (read, then reused as a counter), `i`, `s`

```python
if "QTYowned" == t:
    return save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[str(CustomLists.JewelDesc[floor(i)][round(5
      + 2 * s)])]
elif "Cost" == t:
    return CustomLists.JewelDesc[floor(i)][round(6 + 2 * s)]
else:
    return 1
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Dist

**Inputs:** `t` (read, then reused as a counter), `i`

```python
MealBonus_value = MealBonus("PxLine")
  + min(2 * RunCodeOfTypeXforThingY("CardLv", "Crystal3"), 50)
Breeding_value = 20 * Breeding("PetArenaBonus", "0", 13, 0)
if "Gem" == t:
    return if i == 9 or i == 19 then 80 else if i == 21 or i == 22 or i == 23 then 100
        else floor(
            80 * (
                1
                + (
                    MainframeBonus(109)
                    + MainframeBonus(13)
                ) / 100
            )
            + CustomLists.TaskShopDesc[3 = Dist][4][11] * save.Tasks[2][3][4]
            + save.Dream[8]
            + Summoning("WinBonus", 4, 0)
        )
if "Bonus" == t:
    return if i == 13 or i == 8 then 80
        else floor(
            80 * (
                1
                + (
                    MainframeBonus(109)
                    + MainframeBonus(13)
                ) / 100
            )
            + CustomLists.TaskShopDesc[3 = Dist][4][11] * save.Tasks[2][3][4]
            + save.Dream[8]
            + Summoning("WinBonus", 4, 0)
        )
if save.UserInfo[0] == save.GetPlayersUsernames[floor(i)]:
    e = cache.DNSM
    t = 50 + 2 * save.Lv0[12]
else:
    e = cache.DNSM
    s = save.PlayerDATABASE
    t = str(save.GetPlayersUsernames[floor(i)])
    t = 50 + 2 * s[t].Lv0[12]
e.LabzzDist = t
if save.Lab[14][5] == 1
    and DistanceEqn(Labb("Player", "X", i, 0), Labb("Player", "Y", i, 0), CustomLists.JewelDesc[5 = Dist][0], CustomLists.JewelDesc[5 = Dist][1]) < 150:
    e = cache.DNSM
    e.LabzzDist = 1.25 * cache.DNSM.LabzzDist
if save.UserInfo[0] == save.GetPlayersUsernames[floor(i)]:
    return floor(
        (cache.DNSM.LabzzDist + MealBonus_value)
        * (
            1
            + (
                Labb("BubonicPurple", "0", i, 0)
                + MealBonus("LinePct")
                + chipBonuses("linewidth") + Breeding_value
                + Labb("BonusLineWidth", "0", i, 0)
                + Breeding("ShinyBonusS", "Nah", 19, -1)
            ) / 100
        )
    )
if 6 in save.Lab[floor(1 + i)]:
    cache.DNSM.LabzzDist2 = 0
    for e in range(7):
        if save.Lab[floor(1 + i)][e] == 6:
            e = cache.DNSM
            e.LabzzDist2 = cache.DNSM.LabzzDist2 + 1
    return floor(
        (cache.DNSM.LabzzDist + MealBonus_value)
        * (
            1
            + (
                Labb("BubonicPurple", "0", i, 0)
                + MealBonus("LinePct")
                + cache.DNSM.LabzzDist2 * CustomLists.ChipDesc[6 = Dist][11]
                  + Breeding_value
                + Labb("BonusLineWidth", "0", i, 0)
                + Breeding("ShinyBonusS", "Nah", 19, -1)
            ) / 100
        )
    )
return floor(
    (cache.DNSM.LabzzDist + MealBonus_value)
    * (
        1
        + (
            Labb("BubonicPurple", "0", i, 0)
            + MealBonus("LinePct") + Breeding_value
            + Labb("BonusLineWidth", "0", i, 0)
            + Breeding("ShinyBonusS", "Nah", 19, -1)
        ) / 100
    )
)
```

**Uses:** `Breeding`, `DistanceEqn`, `Labb`, `MainframeBonus`, `MealBonus`, `RunCodeOfTypeXforThingY`, `Summoning`, `chipBonuses`  
**Reads:** `CustomLists`, `DNSM`, `Dream`, `GetPlayersUsernames`, `Lab`, `Lv0`, `PlayerDATABASE`, `Tasks`, `UserInfo`  

### filler

```python
80
```

### GeneSpiralQTY

**Inputs:** `i`

```python
ceil(pow(i, 0.6) * (1 + StampBonus("DNAsplice") / 100))
```

**Uses:** `StampBonus`  

### Player

**Inputs:** `t`, `i`

```python
if "X" == t
    then save.Lab[0][floor(2 * i)] else if "Y" == t
    then save.Lab[0][floor(1 + 2 * i)] else 35
```

**Reads:** `Lab`  

### SigilBonus

**Inputs:** `i`

```python
Summoning2_value = 1 + Summoning2("MeritocBonusz", 21, 0) / 100
Sailing_value = 1 + Sailing("ArtifactBonus", 16, 0)
CauldronP2W_entry = save.CauldronP2W[4][floor(1 + 2 * i)]
return if "Tutorial" not in getCurrentSceneName() then if CauldronP2W_entry < -0.1 then 0 else if CauldronP2W_entry < 0.5
    then CustomLists.SigilDesc[floor(i)][3] * Sailing_value
    * Summoning2_value else if CauldronP2W_entry < 1.5 then CustomLists.SigilDesc[floor(i)][4]
      * Sailing_value
    * Summoning2_value else if CauldronP2W_entry < 2.5 then CustomLists.SigilDesc[floor(i)][8]
      * Sailing_value
    * Summoning2_value else if CauldronP2W_entry < 3.5 then CustomLists.SigilDesc[floor(i)][10]
      * Sailing_value
    * Summoning2_value else CustomLists.SigilDesc[floor(i)][12]
      * Sailing_value * Summoning2_value else 0
```

**Uses:** `Sailing`, `Summoning2`  
**Reads:** `CauldronP2W`, `CustomLists`  

### SigilBonusSpeed

```python
(
    1
    + (
        AchieveStatus(112 = Vial Junkee)
        + Labb("SigilBonus", "Blank", 12, 0)
        + 20 * save.GemItemsPurchased[110]
        + cache.DNSM.AlchVials.SigSpd
        + StampBonus("SigilCharge")
    ) / 100
)
    * (1 + Summoning("WinBonus", 7, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 41, 0) / 100)
    * (1 + ArcadeBonus(43 = }x Sigil EXP gains) / 100)
    * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
    * (1 + Summoning("VotingBonusz", 17, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 20, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 31, 0) / 100)
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `GamingStatType`, `Labb`, `StampBonus`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### TotalGreenSigils

```python
e = cache.DNSM
if cache.DNSM.SigTotPup2 is not set:
    cache.DNSM.SigTotPup2 = 0
    for index in range(24):
        if save.CauldronP2W[4][1 + 2 * index] >= 4:
            cache.DNSM.SigTotPup2 = round(cache.DNSM.SigTotPup2 + 1)
return round(cache.DNSM.SigTotPup2)
```

**Reads:** `CauldronP2W`, `DNSM`  

### TotalPurpleSigils

```python
e = cache.DNSM
if cache.DNSM.SigTotPup is not set:
    cache.DNSM.SigTotPup = 0
    for index in range(24):
        if save.CauldronP2W[4][1 + 2 * index] >= 3:
            cache.DNSM.SigTotPup = round(cache.DNSM.SigTotPup + 1)
return round(cache.DNSM.SigTotPup)
```

**Reads:** `CauldronP2W`, `DNSM`  

### VIPlibbooksowned

```python
cache.DNSM.LabzzDist2 = 0
for index in range(floor(min(7, len(CustomLists.RANDOlist[57 = VIPlibbooksowned])))):
    if Labb("VIPmembership", "0", 0, 0) >= CustomLists.RANDOlist[57 = VIPlibbooksowned][index]:
        cache.DNSM.LabzzDist2 = index + 1
return cache.DNSM.LabzzDist2
```

**Uses:** `Labb`  
**Reads:** `CustomLists`, `DNSM`  

### VIPmembership

```python
MealBonus("VIP") + (25 * Breeding("PetArenaBonus", "0", 1, 0)
  + (60 * Breeding("PetArenaBonus", "0", 10, 0) + Labb("SigilBonus", "Blank", 15, 0)))
```

**Uses:** `Breeding`, `Labb`, `MealBonus`  
