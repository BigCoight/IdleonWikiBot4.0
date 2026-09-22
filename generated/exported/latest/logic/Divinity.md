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

**Inputs:** `t`

```python
if "Tutorial" in getCurrentSceneName():
    return 0
elif t == 2:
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
    return save.Divinity[floor(28 + t)]
        * CustomLists.GodsInfo[floor(t)][14]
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
    return save.Divinity[floor(28 + t)]
        * CustomLists.GodsInfo[floor(t)][14]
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

**Inputs:** `t`, `i`

```python
PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])]
if "Tutorial" in getCurrentSceneName():
    return 0
if Companions(0 = King Doot) == 1
    or Holes("PocketDivOwned", i, 0) == 1
    or Divinity("W7divChosen", 0, 0) == round(i)
    or ResearchStuff("Grid_Bonus", 173, 0) >= 1
    and i == 2
    or save.GemItemsPurchased[9] == 1
    and i == 0:
    return 1
if i == 6:
    return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[87] == 1 then 1 else 0
if i == 8:
    return if save.PixelHelperActor[23].ActorEvents_577._GenINFO[210] == 1 then 1 else 0
if save.Divinity[floor(t + 12)] == -1:
    return 0
if CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i:
    return 1
if PlayerDATABASE_entry.SkillLevels[505] > 0:
    temp = CustomLists.GodsInfo
    s = PlayerDATABASE_entry.SkillLevels[505]
    s = temp[floor(s - 10 * floor(PlayerDATABASE_entry.SkillLevels[505] / 10))][13] == i
else:
    s = false
if s:
    s = save.Divinity[25]
    temp = PlayerDATABASE_entry.SkillLevels[505]
    return if s > temp - 10 * floor(PlayerDATABASE_entry.SkillLevels[505]
      / 10) then 1 else 0
else:
    return 0
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`  
**Reads:** `CustomLists`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`  

**Engine residue:** `engine-behavior`

### Bonus_Minor

**Inputs:** `t` (read, then reused as a counter), `i`

```python
GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(t)])
if "Tutorial" in getCurrentSceneName():
    return 0
s = []
e = cache.DNSM
cache.DNSM.BminorDivQdl = s
for s in range(10):
    cache.DNSM.BminorDivQdl.push(CustomLists.GodsInfo[s][13])
if t == -1:
    cache.DNSM.BminorDivQ = 0
    for index in range(12): # walks save.Divinity[12..23 = The god each character is linked to]
        if Companions(0 = King Doot) != 1
            and Holes("PocketDivOwned", i, 0) != 1
            and save.OptionsListAccount[425] != round(i + 1)
            or i != 3
            and i != 5:
            if save.Divinity[index + 12] != -1
                and CustomLists.GodsInfo[floor(save.Divinity[index + 12])][13] == i:
                cache.DNSM.BminorDivQ += Divinity(
                    "DivMinorBonus", index,
                    save.Divinity[index + 12]
                )
        elif index < len(save.GetPlayersUsernames):
            e = cache.DNSM
            e.BminorDivQ = cache.DNSM.BminorDivQ + Divinity(
                "DivMinorBonus", index,
                cache.DNSM.BminorDivQdl.indexOf(i)
            )
    return cache.DNSM.BminorDivQ
if Companions(0 = King Doot) == 1
    or Holes("PocketDivOwned", i, 0) == 1
    or ResearchStuff("Grid_Bonus", 173, 0) >= 1
    and i == 2
    or save.GemItemsPurchased[9] == 1
    and i == 0:
    return Divinity(
        "DivMinorBonus", t,
        cache.DNSM.BminorDivQdl.indexOf(i)
    )
elif save.Divinity[floor(t + 12)] == -1:
    return 0
elif CustomLists.GodsInfo[floor(save.Divinity[floor(t + 12)])][13] == i:
    return Divinity(
        "DivMinorBonus", t,
        save.Divinity[floor(t + 12)]
    )
else:
    e = save.PlayerDATABASE
    r = GetPlayersUsernames_entry
    if e[r].SkillLevels[505] > 0:
        e = save.PlayerDATABASE
        s = e[GetPlayersUsernames_entry].SkillLevels[505]
        e = save.PlayerDATABASE
        s = CustomLists.GodsInfo[floor(s
          - 10 * floor(e[GetPlayersUsernames_entry].SkillLevels[505] / 10))][13] == i
    else:
        s = false
    if s
        and (s = save.Divinity[25], e = save.PlayerDATABASE, r = GetPlayersUsernames_entry, temp = e[r].SkillLevels[505], e = save.PlayerDATABASE, r = GetPlayersUsernames_entry, s > CustomLists.GodsInfo - 10 * floor(e[r].SkillLevels[505] / 10)):
        e = save.PlayerDATABASE
        s = e[GetPlayersUsernames_entry].SkillLevels[505]
        e = save.PlayerDATABASE
        return Divinity("DivMinorBonus", t, s
          - 10 * floor(e[GetPlayersUsernames_entry].SkillLevels[505] / 10))
    else:
        return 0
```

**Uses:** `Companions`, `Divinity`, `Holes`, `ResearchStuff`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `Divinity`, `GemItemsPurchased`, `GetPlayersUsernames`, `OptionsListAccount`, `PlayerDATABASE`  

**Engine residue:** `index-search`

### DivMinorBonus

**Inputs:** `t`, `i`

```python
if "Tutorial" in getCurrentSceneName() then 0
    else if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t
    then max(1, cache.DNSM.AlchBubbles.Y2ACTIVE)
    * (
        (1 + Thingies("CoralKidUpgBonus", 3, 0) / 100)
        * save.Lv0[14]
        / (60 + save.Lv0[14])
    )
    * CustomLists.GodsInfo[floor(CustomLists.GodsInfo[floor(i)][13])][3]
    else (
        temp = 1
        + Thingies("CoralKidUpgBonus", 3, 0) / 100,
        e = save.PlayerDATABASE,
        r = str(save.GetPlayersUsernames[floor(t)]), temp *= e[r].Lv0[14],
        e = save.PlayerDATABASE,
        r = str(save.GetPlayersUsernames[floor(t)]),
        max(1, cache.DNSM.AlchBubbles.Y2ACTIVE) * (temp / (60 + e[r].Lv0[14]))
        * CustomLists.GodsInfo[floor(CustomLists.GodsInfo[floor(i)][13])][3]
    )
```

**Uses:** `Thingies`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### DivMulti

**Inputs:** `t`

```python
if t == 0 then 1 + Divinity("BlesssBonus", 0, 0)
    / 100 else if t == 1 then 1 + Divinity("BlesssBonus", 1, 0)
    / 100 else if t == 2 then 1 + Sailing("ArtifactBonus", 11, 0)
    / 100 else if t == 3 then 1 + Divinity("BlesssBonus", 3, 0)
    / 100 else if t == 4 then 1 + Divinity("BlesssBonus", 5, 0)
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

**Inputs:** `t`

```python
if t < len(save.GetPlayersUsernames):
    if "Divinity" == save.AFKtarget
        and save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t
        or save.Divinity[floor(t)] == 5:
        s = true
    else:
        s = "Divinity" == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
    if s
        or "Laboratory" == save.AFKtarget
        and Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 5) == 1:
        return 1
    else:
        return if "Laboratory" != save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
            and save.Holes[11][29] != 1
            and save.Holes[11][30] != 1
            or save.Holes[11][29] != 4
            and save.Holes[11][30] != 4
            and Companions(0 = King Doot) != 1
            and save.Divinity[round(t + 12)] != 4 then 0 else 1
return 0
```

**Uses:** `Companions`, `Divinity`, `indexOf`  
**Reads:** `AFKtarget`, `Divinity`, `GetPlayersUsernames`, `Holes`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### DivPerHr_EXP

**Inputs:** `t`

```python
Divinity_entry = save.Divinity[floor(t)]
return (
    cache.DNSM.DivPerHr = 0,
    if Divinity_entry == 0 then cache.DNSM.DivPerHr = 1 else if Divinity_entry == 1 then cache.DNSM.DivPerHr = 2 else if Divinity_entry == 2
    or Divinity_entry == 3
    then cache.DNSM.DivPerHr = 1 else if Divinity_entry == 4
    then cache.DNSM.DivPerHr = 7 else if Divinity_entry == 5
    then cache.DNSM.DivPerHr = 3 else if Divinity_entry == 6
    then cache.DNSM.DivPerHr = 8 else Divinity_entry == 7
    and cache.DNSM.DivPerHr = 10,
    cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + Thingies("LegendPTS_bonus", 15, 0) / 100)
    * SkillStats("AllSkillxpMULTI")
    * (1 + Thingies("CoralKidUpgBonus", 0, 0) / 100)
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
)
```

**Uses:** `ArbitraryCode`, `ArcadeBonus`, `Companions`, `Divinity`, `EtcBonus`, `GetSetBonus`, `GuildBonuses`, `Labb`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Summoning`, `Talent`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Divinity`, `GemItemsPurchased`, `Tasks`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### DivPTSPerHr

**Inputs:** `t`, `i`

```python
Divinity_entry = save.Divinity[floor(t)]
return (
    cache.DNSM.DivPerHr = 0,
    if Divinity_entry == 0
    then cache.DNSM.DivPerHr = 1 else if Divinity_entry == 1
    then cache.DNSM.DivPerHr = 2 else if Divinity_entry == 2
    then cache.DNSM.DivPerHr = 4 else if Divinity_entry == 3
    then cache.DNSM.DivPerHr = 0 else if Divinity_entry == 4
    then cache.DNSM.DivPerHr = 2 else if Divinity_entry == 5
    then cache.DNSM.DivPerHr = 0 else if Divinity_entry == 6
    then cache.DNSM.DivPerHr = 8 else Divinity_entry == 7
    and cache.DNSM.DivPerHr = 15,
    if i == 999 then cache.DNSM.DivPerHr
    * (1 + save.GemItemsPurchased[130] / 4)
    * (1 + 0.25 * CompLV2(0))
    * (1 + SushiStuff("RoG_BonusQTY", 46, 0) / 100)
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
    * (1 + getbonus2(1, 505, -1) / 100)
    * Divinity("DivPerHr", t, 0)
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
)
```

**Uses:** `AchieveStatus`, `CompLV2`, `Divinity`, `GetBribeBonus`, `Holes`, `RiftStuff`, `Summoning`, `SushiStuff`, `Thingies`, `getbonus2`  
**Reads:** `DNSM`, `Divinity`, `GemItemsPurchased`, `Spelunk`  

### OfferingCost

**Inputs:** `t`

```python
(
    e = cache.DNSM,
    s = (
        20
        * pow(save.Divinity[25] + 1.3, 2.3)
        * pow(2.2, save.Divinity[25]) + 60
    )
    * Divinity("OfferingOdds", t, 0), e.DivOffzCost = s,
    save.Divinity[25] > 2
    and (
        e = cache.DNSM,
        s = cache.DNSM.DivOffzCost
        * pow(min(1.8, max(1, 1 + FirebaseStorage.getServerVarLoad("DivCostAfter3")
          / 100)), save.Divinity[25] - 2), e.DivOffzCost = s
    ),
    if cache.DNSM.DivOffzCost < 1 then 1
    else if cache.DNSM.DivOffzCost < 1000000
    then ceil(cache.DNSM.DivOffzCost)
    else cache.DNSM.DivOffzCost
)
```

**Uses:** `Divinity`  
**Reads:** `DNSM`, `Divinity`  

### OfferingOdds

**Inputs:** `t`

```python
Divinity_entry = save.Divinity[floor(t + 26)]
return if Divinity_entry == 0 then 0.01 else if Divinity_entry == 1 then 0.05 else if Divinity_entry == 2 then 0.1 else if Divinity_entry == 3 then 0.25 else if Divinity_entry == 4 then 0.5 else 1
```

**Reads:** `Divinity`  

### StyleLvReq

**Inputs:** `t`

```python
round(5 * t + 5 * floor(t / 4) + 10 * floor(t / 5) + max(0, 15 * (t - 5)))
```

### W7divChosen

```python
if save.OptionsListAccount[425] <= 0 then -1
    else CustomLists.GodsInfo[floor(max(0, save.OptionsListAccount[425] - 1))][13]
```

**Reads:** `CustomLists`, `OptionsListAccount`  
