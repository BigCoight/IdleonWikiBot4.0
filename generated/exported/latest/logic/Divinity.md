# Divinity

14 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BlessingMaxLV](#blessingmaxlv)
- [BlesssBonus](#blesssbonus)
- [Bonus_MAJOR](#bonus_major)
- [Bonus_Minor](#bonus_minor)
- [DivMinorBonus](#divminorbonus)
- [DivMulti](#divmulti)
- [DivMultiTOTAL](#divmultitotal)
- [DivPerHr](#divperhr)
- [DivPerHr_EXP](#divperhr_exp)
- [DivPTSPerHr](#divptsperhr)
- [OfferingCost](#offeringcost)
- [OfferingOdds](#offeringodds)
- [StyleLvReq](#stylelvreq)
- [W7divChosen](#w7divchosen)

---

### BlessingMaxLV

```python
round(
    100
    + Thingies("CoralKidUpgBonus", 1, 0)
    + Minehead("BonusQTY", 9, 0)
    + Summoning("VaultUpgBonus", 76, 0)
    + JellyOperation("RoG_BonusQTY", 49, 0)
    + JellyOperation("RoG_BonusQTY", 63, 0)
)
```

**Uses:** `JellyOperation`, `Minehead`, `Summoning`, `Thingies`  

### BlesssBonus

**Inputs:** `i`

```python
if "Tutorial" in getCurrentSceneName():
    return 0
elif i == 2:
    cache.DNSM.BlessyBunDN = max(
        1, SkillStats("AllEfficiencies")
        + pow(
            (
                cache.DNSM.AlchBubbles.MinEff
                + cache.DNSM.AlchBubbles.ChopEff
            ) / 100, 2
        )
        + pow(
            (
                TotalStats("STR")
                + TotalStats("AGI")
                + TotalStats("WIS")
            ) / 3, 0.5
        ) / 7
    )
    return save.Divinity[floor(28 + i)]
        * CustomLists.GodsInfo[floor(i)][14]
        * min(
            1.8,
            max(
                0.1, 4
                * pow(
                    (cache.DNSM.BlessyBunDN + 10000)
                    / max(10 * cache.DNSM.BlessyBunDN + 10, 1) * 0.01, 2
                )
            )
        )
else:
    return save.Divinity[floor(28 + i)]
        * CustomLists.GodsInfo[floor(i)][14]
        * (
            1 + 0.05
            * Ninja("EmporiumBonus", 33, 0)
            * max(0, save.Divinity[25] - 10)
        )
```

**Uses:** `Ninja`, `SkillStats`, `TotalStats`  
**Reads:** `CustomLists`, `DNSM`, `Divinity`  

**Follows on to:** [AGI](TotalStats.md#agi), [AllEfficiencies](SkillStats.md#allefficiencies), [STR](TotalStats.md#str), [WIS](TotalStats.md#wis)

### Bonus_MAJOR

**Inputs:** `i`, `s`

```python
PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(i)])]
if "Tutorial" in getCurrentSceneName():
    return 0
if Companions(0 = King Doot) == 1
    or Holes("PocketDivOwned", s, 0) == 1
    or Divinity("W7divChosen", 0, 0) == round(s)
    or ResearchStuff("Grid_Bonus", 173, 0) >= 1
    and s == 2
    or save.GemItemsPurchased[9] == 1
    and s == 0:
    return 1
if s == 6:
    return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[87] == 1 then 1 else 0
if s == 8:
    return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[210] == 1 then 1 else 0
if save.Divinity[floor(i + 12)] == -1:
    return 0
if CustomLists.GodsInfo[floor(save.Divinity[floor(i + 12)])][13] == s:
    return 1
if PlayerDATABASE_entry.SkillLevels[505] > 0:
    o = CustomLists.GodsInfo
    r = PlayerDATABASE_entry.SkillLevels[505]
    r = o[floor(r - 10 * floor(PlayerDATABASE_entry.SkillLevels[505] / 10))][13] == s
else:
    r = false
if r:
    r = save.Divinity[25]
    o = PlayerDATABASE_entry.SkillLevels[505]
    return if r > o - 10 * floor(PlayerDATABASE_entry.SkillLevels[505]
      / 10) then 1 else 0
else:
    return 0
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`  
**Reads:** `CustomLists`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`  

**Engine residue:** `engine-behavior`

### Bonus_Minor

**Inputs:** `i` (read, then reused as a counter), `s`

```python
GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(i)])
if "Tutorial" in getCurrentSceneName():
    return 0
r = []
e = cache.DNSM
cache.DNSM.BminorDivQdl = r
for r in range(10):
    cache.DNSM.BminorDivQdl.push(CustomLists.GodsInfo[r][13])
if i == -1:
    cache.DNSM.BminorDivQ = 0
    for index in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
        if Companions(0 = King Doot) != 1
            and Holes("PocketDivOwned", s, 0) != 1
            and save.OptionsListAccount[425] != round(s + 1)
            or s != 3
            and s != 5:
            if save.Divinity[index + 12] != -1
                and CustomLists.GodsInfo[floor(save.Divinity[index + 12])][13] == s:
                cache.DNSM.BminorDivQ += Divinity(
                    "DivMinorBonus", index,
                    save.Divinity[index + 12]
                )
        elif index < len(save.GetPlayersUsernames):
            e = cache.DNSM
            e.BminorDivQ = cache.DNSM.BminorDivQ + Divinity(
                "DivMinorBonus", index,
                cache.DNSM.BminorDivQdl.indexOf(s)
            )
    return cache.DNSM.BminorDivQ
if Companions(0 = King Doot) == 1
    or Holes("PocketDivOwned", s, 0) == 1
    or ResearchStuff("Grid_Bonus", 173, 0) >= 1
    and s == 2
    or save.GemItemsPurchased[9] == 1
    and s == 0:
    return Divinity(
        "DivMinorBonus", i,
        cache.DNSM.BminorDivQdl.indexOf(s)
    )
elif save.Divinity[floor(i + 12)] == -1:
    return 0
elif CustomLists.GodsInfo[floor(save.Divinity[floor(i + 12)])][13] == s:
    return Divinity(
        "DivMinorBonus", i,
        save.Divinity[floor(i + 12)]
    )
else:
    e = save.PlayerDATABASE
    temp = GetPlayersUsernames_entry
    if e[temp].SkillLevels[505] > 0:
        e = save.PlayerDATABASE
        r = e[GetPlayersUsernames_entry].SkillLevels[505]
        e = save.PlayerDATABASE
        r = CustomLists.GodsInfo[floor(r
          - 10 * floor(e[GetPlayersUsernames_entry].SkillLevels[505] / 10))][13] == s
    else:
        r = false
    if r
        and (r = save.Divinity[25], e = save.PlayerDATABASE, temp = GetPlayersUsernames_entry, o = e[temp].SkillLevels[505], e = save.PlayerDATABASE, temp = GetPlayersUsernames_entry, r > CustomLists.GodsInfo - 10 * floor(e[temp].SkillLevels[505] / 10)):
        e = save.PlayerDATABASE
        r = e[GetPlayersUsernames_entry].SkillLevels[505]
        e = save.PlayerDATABASE
        return Divinity("DivMinorBonus", i, r
          - 10 * floor(e[GetPlayersUsernames_entry].SkillLevels[505] / 10))
    else:
        return 0
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Engine residue:** `index-search`

### DivMinorBonus

**Inputs:** `i`, `s`

```python
if "Tutorial" in getCurrentSceneName() then 0
    else if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == i
    then max(1, cache.DNSM.AlchBubbles.Y2ACTIVE)
    * (
        (1 + Thingies("CoralKidUpgBonus", 3, 0) / 100)
        * save.Lv0[14]
        / (60 + save.Lv0[14])
    )
    * CustomLists.GodsInfo[floor(CustomLists.GodsInfo[floor(s)][13])][3]
    else (
        o = 1
        + Thingies("CoralKidUpgBonus", 3, 0) / 100,
        e = save.PlayerDATABASE,
        temp = str(save.GetPlayersUsernames[floor(i)]), o *= e[temp].Lv0[14],
        e = save.PlayerDATABASE,
        temp = str(save.GetPlayersUsernames[floor(i)]),
        max(1, cache.DNSM.AlchBubbles.Y2ACTIVE) * (o / (60 + e[temp].Lv0[14]))
        * CustomLists.GodsInfo[floor(CustomLists.GodsInfo[floor(s)][13])][3]
    )
```

**Uses:** `Thingies`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### DivMulti

**Inputs:** `i`

```python
if i == 0 then 1 + Divinity("BlesssBonus", 0, 0)
    / 100 else if i == 1 then 1 + Divinity("BlesssBonus", 1, 0)
    / 100 else if i == 2 then 1 + Sailing("ArtifactBonus", 11, 0)
    / 100 else if i == 3 then 1 + Divinity("BlesssBonus", 3, 0)
    / 100 else if i == 4 then 1 + Divinity("BlesssBonus", 5, 0)
    / 100 else 1 + Sailing("ArtifactBonus", 18, 0) / 100
```

**Uses:** `Divinity`, `Sailing`  

### DivMultiTOTAL

```python
max(
    1,
    Divinity("DivMulti", 0, 0)
    * Divinity("DivMulti", 1, 0)
    * Divinity("DivMulti", 2, 0)
    * Divinity("DivMulti", 3, 0)
    * Divinity("DivMulti", 4, 0)
    * Divinity("DivMulti", 5, 0)
)
```

**Uses:** `Divinity`  

### DivPerHr

**Inputs:** `i`

```python
if i < len(save.GetPlayersUsernames):
    if "Divinity" == save.AFKtarget
        and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == i
        or save.Divinity[floor(i)] == 5:
        r = true
    else:
        r = "Divinity" == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(i)])].AFKtarget
    if r
        or "Laboratory" == save.AFKtarget
        and Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1:
        return 1
    else:
        return if "Laboratory" != save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(i)])].AFKtarget
            and save.Holes[11][29] != 1
            and save.Holes[11][30] != 1
            or save.Holes[11][29] != 4
            and save.Holes[11][30] != 4
            and Companions(0 = King Doot) != 1
            and save.Divinity[round(i + 12)] != 4 then 0 else 1
return 0
```

**Uses:** `Companions`, `Divinity`, `indexOf`  
**Reads:** `AFKtarget`, `Divinity`, `GetPlayersUsernames`, `Holes`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### DivPerHr_EXP

**Inputs:** `i`

```python
Divinity_entry = save.Divinity[floor(i)]
cache.DNSM.DivPerHr = 0
if Divinity_entry == 0:
    cache.DNSM.DivPerHr = 1
elif Divinity_entry == 1:
    cache.DNSM.DivPerHr = 2
elif Divinity_entry == 2 or Divinity_entry == 3:
    cache.DNSM.DivPerHr = 1
elif Divinity_entry == 4:
    cache.DNSM.DivPerHr = 7
elif Divinity_entry == 5:
    cache.DNSM.DivPerHr = 3
elif Divinity_entry == 6:
    cache.DNSM.DivPerHr = 8
elif Divinity_entry == 7:
    cache.DNSM.DivPerHr = 10
return cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + Thingies("LegendPTS_bonus", 15, 0) / 100)
    * SkillStats("AllSkillxpMULTI")
    * (1 + Thingies("CoralKidUpgBonus", 0, 0) / 100)
    * (1 + Thingies("CoralKidUpgBonus", 8, 0) / 100)
    * max(1, 1 + Divinity("Bonus_MAJOR", 0, 6))
    * (1 + getbonus2(1, 506, -1) / 100)
    * (1 + Companions(16 = Crystal Capybara))
    * (
        1
        + (
            10 * max(0, save.Divinity[25] - 10)
            + cache.DNSM.BoxRewards["22c"]
            + Labb("SigilBonus", "Blank", 22, 0)
            + 6 * RunCodeOfTypeXforThingY("CardLv", "w5a5")
            + StampBonus("DivineExp")
            + cache.DNSM.AlchBubbles.M3ACTIVE
            + ArbitraryCode("StatueBonusGiven23")
            + MealBonus("DivExp")
            + cache.DNSM.AlchVials.DivXP
            + Talent(1, 464 = INNER PEACE)
            + 10 * save.Tasks[2][4][4]
            + 25 * RiftStuff("RiftSkillBonus,13", 0)
            + cache.DNSM.StarSigns[62]
            + GuildBonuses(14 = Skilley Skillet)
            + ArcadeBonus(37 = +{% Divinity EXP)
            + EtcBonus("74" = % DIVINITY EXP)
            + Summoning("VotingBonusz", 23, 0)
            + GetSetBonus("MAGMA_SET", "Bonus", 0, 0)
            + Summoning("VaultUpgBonus", 72, 0)
        ) / 100
    )
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Companions`, `Divinity`, `EtcBonus`, `GetSetBonus`, `GuildBonuses`, `Labb`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Divinity`, `GemItemsPurchased`, `Tasks`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### DivPTSPerHr

**Inputs:** `i`, `s`

```python
Divinity_entry = save.Divinity[floor(i)]
cache.DNSM.DivPerHr = 0
if Divinity_entry == 0:
    cache.DNSM.DivPerHr = 1
elif Divinity_entry == 1:
    cache.DNSM.DivPerHr = 2
elif Divinity_entry == 2:
    cache.DNSM.DivPerHr = 4
elif Divinity_entry == 3:
    cache.DNSM.DivPerHr = 0
elif Divinity_entry == 4:
    cache.DNSM.DivPerHr = 2
elif Divinity_entry == 5:
    cache.DNSM.DivPerHr = 0
elif Divinity_entry == 6:
    cache.DNSM.DivPerHr = 8
elif Divinity_entry == 7:
    cache.DNSM.DivPerHr = 15
return if s == 999 then cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + 0.25 * CompLV2(0))
    * (1 + SushiStuff("RoG_BonusQTY", 46, 0) / 100)
    * (1 + Thingies("CoralKidUpgBonus", 6, 0) / 100)
    * Divinity("DivMultiTOTAL", 0, 0)
    * (1 + getbonus2(1, 505, -1) / 100)
    * max(1, 1 + Divinity("Bonus_MAJOR", 0, 6))
    * (1 + Summoning("VotingBonusz", 23, 0) / 100)
    * (1 + Holes("LampBonuses", 1, 2) / 100)
    * (
        1
        + (
            save.Spelunk[13][0]
            + save.Spelunk[13][1]
            + save.Spelunk[13][2]
            + save.Spelunk[13][3]
            + save.Spelunk[13][4]
            + save.Spelunk[13][5]
        )
        * Thingies("CoralKidUpgBonus", 4, 0) / 100
    )
    * (
        1
        + (
            cache.DNSM.BoxRewards["22c"]
            + 10 * AchieveStatus(298 = Voraci Vantasia)
            + 10 * AchieveStatus(304 = Legendary Wormhole)
            + 15 * RiftStuff("RiftSkillBonus,13", 1)
            + GetBribeBonus("38" = Divine PTS Miscounting)
            + Summoning("VaultUpgBonus", 71, 0)
        ) / 100
    )
    else cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + 0.25 * CompLV2(0))
    * (1 + SushiStuff("RoG_BonusQTY", 46, 0) / 100)
    * (1 + Thingies("CoralKidUpgBonus", 6, 0) / 100)
    * (1 + getbonus2(1, 505, -1) / 100)
    * Divinity("DivPerHr", i, 0)
    * Divinity("DivMultiTOTAL", 0, 0)
    * max(1, 1 + Divinity("Bonus_MAJOR", 0, 6))
    * (1 + Summoning("VotingBonusz", 23, 0) / 100)
    * (1 + Holes("LampBonuses", 1, 2) / 100)
    * (
        1
        + (
            save.Spelunk[13][0]
            + save.Spelunk[13][1]
            + save.Spelunk[13][2]
            + save.Spelunk[13][3]
            + save.Spelunk[13][4]
            + save.Spelunk[13][5]
        )
        * Thingies("CoralKidUpgBonus", 4, 0) / 100
    )
    * (
        1
        + (
            cache.DNSM.BoxRewards["22c"]
            + 10 * AchieveStatus(298 = Voraci Vantasia)
            + 10 * AchieveStatus(304 = Legendary Wormhole)
            + 15 * RiftStuff("RiftSkillBonus,13", 1)
            + GetBribeBonus("38" = Divine PTS Miscounting)
            + Summoning("VaultUpgBonus", 71, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `CompLV2`, `Divinity`, `GetBribeBonus`, `Holes`, `RiftStuff`, `Summoning`, `SushiStuff`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Divinity`, `GemItemsPurchased`, `Spelunk`  

### OfferingCost

**Inputs:** `i`

```python
cache.DNSM.DivOffzCost = (
    20
    * pow(save.Divinity[25] + 1.3, 2.3)
    * pow(2.2, save.Divinity[25]) + 60
)
    * Divinity("OfferingOdds", i, 0)
if save.Divinity[25] > 2:
    cache.DNSM.DivOffzCost *= pow(
        min(1.8, max(1, 1 + FirebaseStorage.getServerVarLoad("DivCostAfter3") / 100)),
        save.Divinity[25] - 2
    )
return if cache.DNSM.DivOffzCost < 1 then 1
    else if cache.DNSM.DivOffzCost < 1000000
    then ceil(cache.DNSM.DivOffzCost)
    else cache.DNSM.DivOffzCost
```

**Uses:** `Divinity`  
**Reads:** `DNSM`, `Divinity`  

### OfferingOdds

**Inputs:** `i`

```python
Divinity_entry = save.Divinity[floor(i + 26)]
return if Divinity_entry == 0 then 0.01 else if Divinity_entry == 1 then 0.05 else if Divinity_entry == 2 then 0.1 else if Divinity_entry == 3 then 0.25 else if Divinity_entry == 4 then 0.5 else 1
```

**Reads:** `Divinity`  

### StyleLvReq

**Inputs:** `i`

```python
round(5 * i + 5 * floor(i / 4) + 10 * floor(i / 5) + max(0, 15 * (i - 5)))
```

### W7divChosen

```python
if save.OptionsListAccount[425] <= 0 then -1
    else CustomLists.GodsInfo[floor(max(0, save.OptionsListAccount[425] - 1))][13]
```

**Reads:** `CustomLists`, `OptionsListAccount`  
