# Labb

14 rules, rewritten from the game bundle.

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
- [SigilBonusSpeed](#sigilbonusspeed)
- [TotalGreenSigils](#totalgreensigils)
- [TotalPurpleSigils](#totalpurplesigils)
- [VIPlibbooksowned](#viplibbooksowned)
- [VIPmembership](#vipmembership)

---

### BonusLineWidth

**Inputs:** `i`

```
if i in n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[114] then if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[114].indexOf(i) < 2
    * save.GemItemsPurchased[123] then 30 else 0 else if i < 2
    * save.GemItemsPurchased[123] and Divinity("Bonus_MAJOR", i, 2) == 1 then 30 else 0
```

**Uses:** `Divinity`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `GemItemsPurchased`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### BubonicGreen

**Inputs:** `i`

```
if save.Lab[0][floor(2 * i)] <= save.Lab[0][floor(2
  * n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[121])] then n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[120] else 0
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `Lab`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### BubonicPurple

**Inputs:** `i`

```
if save.Lab[0][floor(2 * i)] >= save.Lab[0][floor(2
  * n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[121])] then n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[119] else 0
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `Lab`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ChipRepoCHIP

**Inputs:** `i`, `s`

```
if "QTYowned" == CustomLists.ChipDesc[floor(i)] then e = n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED
e[str(CustomLists.ChipDesc[floor(i)][round(3 + 2 * s)])]
    else if "Cost" == CustomLists.ChipDesc[floor(i)] then CustomLists.ChipDesc[floor(i)][round(4
      + 2 * s)] else 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ChipRepoJEWEL

**Inputs:** `i`, `s`

```
if "QTYowned" == CustomLists.JewelDesc[floor(i)] then e = n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED
e[str(CustomLists.JewelDesc[floor(i)][round(5 + 2 * s)])]
    else if "Cost" == CustomLists.JewelDesc[floor(i)] then CustomLists.JewelDesc[floor(i)][round(6
      + 2 * s)] else 1
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Dist

**Inputs:** `t` (read, then reused as a counter), `i`

```
if ("Gem" == t):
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
if ("Bonus" == t):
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
    t = 50 + 2 * save.Lv0[12]
else:
    t = str(save.GetPlayersUsernames[floor(i)])
    t = 50 + 2 * save.PlayerDATABASE[t].Lv0[12]
e.LabzzDist = t
if save.Lab[14][5] == 1 and DistanceEqn(Labb("Player", "X", i, 0), Labb("Player", "Y", i, 0), CustomLists.JewelDesc[5 = Dist][0], CustomLists.JewelDesc[5 = Dist][1]) < 150:
    cache.DNSM.LabzzDist = 1.25 * cache.DNSM.LabzzDist
if save.UserInfo[0] == save.GetPlayersUsernames[floor(i)]:
    return floor(
        (
            cache.DNSM.LabzzDist
            + MealBonus("PxLine")
            + min(2 * RunCodeOfTypeXforThingY("CardLv", "Crystal3"), 50)
        )
        * (
            1
            + (
                Labb("BubonicPurple", "0", i, 0)
                + MealBonus("LinePct")
                + chipBonuses("linewidth")
                + 20 * Breeding("PetArenaBonus", "0", 13, 0)
                + Labb("BonusLineWidth", "0", i, 0)
                + Breeding("ShinyBonusS", "Nah", 19, -1)
            ) / 100
        )
    )
if (6 in save.Lab[floor(1 + i)]):
    cache.DNSM.LabzzDist2 = 0
    for e in range(7):
        if save.Lab[floor(1 + i)][e] == 6:
            cache.DNSM.LabzzDist2 += 1
    return floor(
        (
            cache.DNSM.LabzzDist
            + MealBonus("PxLine")
            + min(2 * RunCodeOfTypeXforThingY("CardLv", "Crystal3"), 50)
        )
        * (
            1
            + (
                Labb("BubonicPurple", "0", i, 0)
                + MealBonus("LinePct")
                + cache.DNSM.LabzzDist2 * CustomLists.ChipDesc[6 = Dist][11]
                + 20 * Breeding("PetArenaBonus", "0", 13, 0)
                + Labb("BonusLineWidth", "0", i, 0)
                + Breeding("ShinyBonusS", "Nah", 19, -1)
            ) / 100
        )
    )
return floor(
    (
        cache.DNSM.LabzzDist
        + MealBonus("PxLine")
        + min(2 * RunCodeOfTypeXforThingY("CardLv", "Crystal3"), 50)
    )
    * (
        1
        + (
            Labb("BubonicPurple", "0", i, 0)
            + MealBonus("LinePct")
            + 20 * Breeding("PetArenaBonus", "0", 13, 0)
            + Labb("BonusLineWidth", "0", i, 0)
            + Breeding("ShinyBonusS", "Nah", 19, -1)
        ) / 100
    )
)
```

**Uses:** `Breeding`, `DistanceEqn`, `Labb`, `MainframeBonus`, `MealBonus`, `RunCodeOfTypeXforThingY`, `Summoning`, `chipBonuses`  
**Reads:** `CustomLists`, `DNSM`, `Dream`, `GetPlayersUsernames`, `Lab`, `Lv0`, `PlayerDATABASE`, `Tasks`, `UserInfo`  

### filler

```
80
```

### GeneSpiralQTY

**Inputs:** `i`

```
ceil(pow(i, 0.6) * (1 + StampBonus("DNAsplice") / 100))
```

**Uses:** `StampBonus`  

### Player

**Inputs:** `t`, `i`

```
if "X" == t then save.Lab[0][floor(2 * i)]
    else if "Y" == t then save.Lab[0][floor(1 + 2 * i)] else 35
```

**Reads:** `Lab`  

### SigilBonusSpeed

```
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
    * (1 + ArcadeBonus(43 = +{% Sigil Speed) / 100)
    * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
    * (1 + Summoning("VotingBonusz", 17, 0) / 100)
    * (1 + GamingStatType("PaletteBonus", 20, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 31, 0) / 100)
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `GamingStatType`, `Labb`, `StampBonus`, `Summoning`, `SushiStuff`, `Thingies`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### TotalGreenSigils

```
if cache.DNSM.SigTotPup2 is not set:
    cache.DNSM.SigTotPup2 = 0
    for e in range(24):
        if save.CauldronP2W[4][1 + 2 * e] >= 4:
            cache.DNSM.SigTotPup2 = round(cache.DNSM.SigTotPup2 + 1)
return round(cache.DNSM.SigTotPup2)
```

**Reads:** `CauldronP2W`, `DNSM`  

### TotalPurpleSigils

```
if cache.DNSM.SigTotPup is not set:
    cache.DNSM.SigTotPup = 0
    for e in range(24):
        if save.CauldronP2W[4][1 + 2 * e] >= 3:
            cache.DNSM.SigTotPup = round(cache.DNSM.SigTotPup + 1)
return round(cache.DNSM.SigTotPup)
```

**Reads:** `CauldronP2W`, `DNSM`  

### VIPlibbooksowned

```
cache.DNSM.LabzzDist2 = 0
for e in range(floor(min(7, len(CustomLists.RANDOlist[57 = VIPlibbooksowned])))):
    if Labb("VIPmembership", "0", 0, 0) >= CustomLists.RANDOlist[57 = VIPlibbooksowned][e]:
        cache.DNSM.LabzzDist2 = e + 1
return cache.DNSM.LabzzDist2
```

**Uses:** `Labb`  
**Reads:** `CustomLists`, `DNSM`  

### VIPmembership

```
MealBonus("VIP") + (25 * Breeding("PetArenaBonus", "0", 1, 0)
  + (60 * Breeding("PetArenaBonus", "0", 10, 0) + Labb("SigilBonus", "Blank", 15, 0)))
```

**Uses:** `Breeding`, `Labb`, `MealBonus`  
