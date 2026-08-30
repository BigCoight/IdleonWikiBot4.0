# Ninja

28 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ActionDisp](#actiondisp)
- [ActionREQ](#actionreq)
- [ActionSpd](#actionspd)
- [AvailableEmporiumPurchases](#availableemporiumpurchases)
- [coin](#coin)
- [DetectionDEC](#detectiondec)
- [door](#door)
- [DoorMaxHP](#doormaxhp)
- [EmporiumBonus](#emporiumbonus)
- [EmporiumCost](#emporiumcost)
- [EmporiumOptions](#emporiumoptions)
- [FloorsUnlocked](#floorsunlocked)
- [GemstoneBonus](#gemstonebonus)
- [GenerateItem](#generateitem)
- [gloveSPD](#glovespd)
- [InvSpace](#invspace)
- [ItemFindOdds](#itemfindodds)
- [ItemStat](#itemstat)
- [JadeUpgCost](#jadeupgcost)
- [KOtime](#kotime)
- [LVcolour](#lvcolour)
- [NinjaBonus](#ninjabonus)
- [NLbonuses](#nlbonuses)
- [PlayerUntied](#playeruntied)
- [PristineBon](#pristinebon)
- [Stealth](#stealth)
- [untie](#untie)
- [xp](#xp)

---

### ActionDisp

**Inputs:** `t`, `i`

```
if i == -1:
    s = cache.DNSM
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    s = cache.DNSM
    r = save.Ninja[floor(t)][0]
s.NjaDN1 = r
if save.Ninja[floor(t)][1] < 0:
    return 5
elif cache.DNSM.NjaDN1 == 0:
    return 0
elif save.Ninja[floor(t)][3] < CustomLists.NinjaInfo[8 = ActionDisp][floor(t)]:
    return 2
else:
    s = CustomMaps.NjEQ
    if s[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 1:
        return if max(
            0,
            Ninja(
                "DoorMaxHP",
                cache.DNSM.NjaDN1, 0
            )
            - save.Ninja[100][floor(cache.DNSM.NjaDN1)]
        ) > 0 then 3 else 1
    else:
        s = CustomMaps.NjEQ
        return if s[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 2
            and save.PixelHelperActor[24].ActorEvents_623._GenINFO[89][floor(cache.DNSM.NjaDN1)] > 0 then 4 else 1
```

**Uses:** `Ninja`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `Ninja`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ActionREQ

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
return 3600
```

**Reads:** `DNSM`, `Ninja`  

### ActionSpd

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
return 1 + (
    Ninja("NLbonuses", 4, 0)
    + Ninja("NinjaBonus", t, 2)
    + Ninja("gloveSPD", t, 0)
    + Ninja("NinjaBonus", 24, -1)
) / 100
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `Ninja`  

### AvailableEmporiumPurchases

```
47
```

### coin

**Inputs:** `t`

```
if CustomLists.NinjaInfo[10 = coin][floor(cache.DNSM.NjaDN1)] == -1:
    s = cache.DNSM
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    s = cache.DNSM
    r = save.Ninja[floor(t)][0]
s.NjaDN1 = r
if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t:
    s = cache.DNSM
    s.NjaDN3 = save.Lv0[17]
else:
    s = cache.DNSM
    temp = save.PlayerDATABASE
    s.NjaDN3 = temp[str(save.GetPlayersUsernames[floor(t)])].Lv0[17]
temp = max(1, pow(2, save.GemItemsPurchased[10]))
    * (
        1
        + (
            Ninja("NinjaBonus", t, 14)
            + Ninja("NinjaBonus", t, 19)
        ) / 100
    )
    * (1 + Holes("MonumentROGbonuses", 2, 2) / 100)
    * (1 + Ninja("PristineBon", 13, 0) / 100)
    * (1 + Ninja("NLbonuses", 28, 0) / 100)
    * (1 + Ninja("NinjaBonus", 9, -1) / 100)
    * max(1, RandomEvent("KillroyBonuses", 2, 0))
    * (
        1
        + (
            cache.DNSM.AlchVials["6Jade"]
            + MealBonus("zJade")
            + 4 * RunCodeOfTypeXforThingY("CardLv", "w6b4")
        ) / 100
    )
e = 1 + (
    Ninja("NinjaBonus", t, 6)
    + Ninja("NinjaBonus", t, 7)
    + Ninja("NinjaBonus", t, 15)
) / 100
u = 1 + (
    Sailing("SlabboBonus", 4, 0)
    + StampBonus("JadeCoin")
) / 100
b = (
    1
    + (
        GamingStatType("MSA_Bonus", 7, 0)
        + Labb("SigilBonus", "Blank", 23, 0)
        + ArcadeBonus(35 = +{% Jade gain)
        + Summoning("VaultUpgBonus", 81, 0)
    ) / 100
)
    * (1 + cache.DNSM.StarSigns[75] / 100)
    * (
        1
        + CustomLists.TaskShopDesc[5 = coin][3][11]
        * save.Tasks[2][5][3] / 100
    )
N = (1 + 10 * RiftStuff("RiftSkillBonus,16", 1) / 100)
    * (1 + Windwalker("CompassBonus", 41, 0) / 100)
    * (1 + 99 * Companions(163 = Smoke Devil))
R = 1 + (
    3 * AchieveStatus(366 = Ceramic Sneaking)
    + 5 * AchieveStatus(369 = Lucky Stealy)
    + 7 * AchieveStatus(367 = Top Floor Sneaking)
) / 100
y = (1 + Ninja("GemstoneBonus", 1, 0) / 100)
    * (1 + Summoning2("MeritocBonusz", 6, 0) / 100)
    * (1 + FarmingStuffs("ExoticBonusQTY", 58, 0) / 100)
s = save.PlayerDATABASE
return CustomLists.NinjaInfo[10 = coin][floor(cache.DNSM.NjaDN1)]
    * 1 + Ninja("NLbonuses", 8, 0)
    * cache.DNSM.NjaDN3 / 100 * temp * e * u
    * 1 + FarmingStuffs("CropSCbonus", 2, 0) / 100
    * 1 + Summoning("WinBonus", 1, 0) / 100 * b * N * R * y
    * (
        1
        + Ninja("NinjaBonus", 23, -1)
        * floor(s[str(save.GetPlayersUsernames[floor(t)])].Lv0[17] / 10) / 100
    )
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Companions`, `FarmingStuffs`, `GamingStatType`, `Holes`, `Labb`, `MealBonus`, `Ninja`, `RandomEvent`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `Sailing`, `StampBonus`, `Summoning`, `Summoning2`, `Windwalker`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `GemItemsPurchased`, `GetPlayersUsernames`, `Lv0`, `Ninja`, `PlayerDATABASE`, `Tasks`, `UserInfo`  

**Engine residue:** `index-search`

### DetectionDEC

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
cache.DNSM.NjaDN2 = CustomLists.NinjaInfo[9 = DetectionDEC][floor(cache.DNSM.NjaDN1)]
return max(
    0,
    min(
        1, 1 - 1.1
        * Ninja("Stealth", t, i)
        / (
            Ninja("Stealth", t, i)
            + cache.DNSM.NjaDN2
        )
    )
)
```

**Uses:** `Ninja`  
**Reads:** `CustomLists`, `DNSM`, `Ninja`  

### door

**Inputs:** `t`

```
if Ninja("ItemStat", round(13 + 4 * t), 0) == -1:
    s = cache.DNSM
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    s = cache.DNSM
    r = save.Ninja[floor(t)][0]
s.NjaDN1 = r
s = save.PlayerDATABASE
return Ninja("ItemStat", round(13 + 4 * t), 0)
    * 1 + Ninja("NLbonuses", 5, 0) / 100
    * (
        1
        + Ninja("NinjaBonus", 22, -1)
        * floor(s[str(save.GetPlayersUsernames[floor(t)])].Lv0[17] / 10) / 100
    )
    * (1 + Ninja("NinjaBonus", 18, -1) / 100)
    * (1 + cache.DNSM.AlchBubbles.Y8 / 100)
    * (1 + Ninja("GemstoneBonus", 2, 0) / 100)
    * (1 + Ninja("NLbonuses", 27, 0) / 100)
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `Ninja`, `PlayerDATABASE`  

### DoorMaxHP

**Inputs:** `t`

```
if save.OptionsListAccount[231] < save.OptionsListAccount[232] then 0
    else CustomLists.NinjaInfo[3 = DoorMaxHP][floor(t)]
```

**Reads:** `CustomLists`, `OptionsListAccount`  

### EmporiumBonus

**Inputs:** `t`

```
if str(save.Number2Letter[floor(t)]) in str(save.Ninja[102][9]) then 1 else 0
```

**Reads:** `Ninja`, `Number2Letter`  

### EmporiumCost

**Inputs:** `t`

```
(300 + 500 * t + pow(t, 3)) * pow(2.52, t)
  * pow(3.07, max(0, t - 28)) * pow(160, max(0, t - 38))
```

### EmporiumOptions

```
min(
    round(len(CustomLists.JadeUpg) - 1),
    save.PixelHelperActor[24].ActorEvents_623._GenINFO[110]
)
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### FloorsUnlocked

```
min(12, save.PixelHelperActor[24].ActorEvents_623._GenINFO[87])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### GemstoneBonus

**Inputs:** `t`

```
if save.OptionsListAccount[round(233 + t)] > 0.5 then if t == 5
    then CustomMaps.NjEQ["NjGem" + t][3] + CustomMaps.NjEQ["NjGem" + t][5]
    * (
        save.OptionsListAccount[round(233 + t)]
        / (1000 + save.OptionsListAccount[round(233 + t)])
    )
    else (
        CustomMaps.NjEQ["NjGem" + t][3]
        + CustomMaps.NjEQ["NjGem" + t][5]
        * (
            save.OptionsListAccount[round(233 + t)]
            / (1000 + save.OptionsListAccount[round(233 + t)])
        )
    )
    * (1 + Ninja("GemstoneBonus", 5, 0) / 100)
    * max(1, getbonus2(1, 432, -1)) else 0
```

**Uses:** `Ninja`, `getbonus2`  
**Reads:** `CustomMaps`, `OptionsListAccount`  

### GenerateItem

**Inputs:** `t` (read, then reused as a counter)

```
o = 0
u = floor(Ninja("InvSpace", 0, 0))
while o < u:
    e = o++
    if "Blank" == save.Ninja[60 + e][0]:
        i = 0
        o = round(
            len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2
        )
        while i < o:
            if (temp = i++ == round(len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2 - 1) or randomFloat() < CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])][round(1 + 2 * temp)])
                and (s = cache.DNSM, r = CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])], s.NjaDT = r[round(2 * temp)], Ninja("PlayerUntied", 1, 0) != 0):
                if "NjItem" not in str(cache.DNSM.NjaDT):
                    break
                if not (randomFloat() < 0.8 and cache.DNSM.NjaDT in save.Ninja[106]):
                    break
        save.Ninja[60 + e][0] = cache.DNSM.NjaDT
        temp = cache.DNSM
        s = randomFloat()
        temp.NjaDN2 = s
        cache.DNSM.NjaDN22 = -1
        u = CustomMaps.NjEQ
        if u[str(cache.DNSM.NjaDT)][0] == 0:
            save.Ninja[60 + e][1] = 0
        elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] == 2:
            save.Ninja[60 + e][1] = round(min(ceil(pow(cache.DNSM.NjaDN2, 2)
              * Ninja("NLbonuses", 11, 0)), Ninja("NLbonuses", 11, 0)))
            if randomFloat() < 0.001 * max(0, 1.5 - save.OptionsListAccount[402] / 80) * (1 + Windwalker("CompassBonus", 54, 0) / 100):
                s = cache.DNSM
                s.NjaDN22 = randomInt(0, 22)
                save.Ninja[60 + e][0] = "NjTrP" + cache.DNSM.NjaDN22
            if Ninja("NLbonuses", 17, 0) > 0
                and randomFloat() < 0.1 * max(0, 2.5 - save.OptionsListAccount[402] / 30):
                if randomFloat() < 0.1 * (1 + Ninja("NLbonuses", 20, 0) / 150):
                    if randomFloat() < 0.1 * (1 + Ninja("NLbonuses", 20, 0) / 200):
                        save.Ninja[60 + e][0] = "NjSym2"
                    else:
                        save.Ninja[60 + e][0] = "NjSym1"
                else:
                    save.Ninja[60 + e][0] = "NjSym0"
                save.Ninja[60 + e][1] = 0
                cache.DNSM.NjaDN22 = 1
            if "NjTr2" == cache.DNSM.NjaDT and round(save.Ninja[60 + e][1]) == 50:
                Reg_ach_add_status(370, 10)
            save.OptionsListAccount[402] += 1
        else:
            t = CustomMaps.NjEQ
            if t[str(cache.DNSM.NjaDT)][0] == 4:
                save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 3)
                  * Ninja("NLbonuses", 6, 0)), Ninja("NLbonuses", 6, 0))
            else:
                t = CustomMaps.NjEQ
                if t[str(cache.DNSM.NjaDT)][1] == 1:
                    save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2)
                      * Ninja("NLbonuses", 12, 0)), Ninja("NLbonuses", 12, 0))
                    if save.Ninja[102][10] <= 1:
                        save.Ninja[102][10] = 1
                else:
                    t = CustomMaps.NjEQ
                    if t[str(cache.DNSM.NjaDT)][1] == 2:
                        save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2)
                          * Ninja("NLbonuses", 7, 0)), Ninja("NLbonuses", 7, 0))
                        save.Ninja[102][10] = 2
                    else:
                        t = CustomMaps.NjEQ
                        if t[str(cache.DNSM.NjaDT)][1] == 3:
                            save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2)
                              * Ninja("NLbonuses", 6, 0)), Ninja("NLbonuses", 6, 0))
                        else:
                            save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2)
                              * Ninja("NLbonuses", 10, 0)), Ninja("NLbonuses", 10, 0))
        if cache.DNSM.NjaDT not in save.Ninja[106]:
            save.Ninja[106].push(cache.DNSM.NjaDT)
        if save.Ninja[102][5] == 1
            and (if cache.DNSM.NjaDN22 == -1 and cache.DNSM.NjaDN2 < 0.8 + save.Lv0[17] / (300 + save.Lv0[17]) * 0.18 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), if t[s][0] != 0 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), if t[s][0] != 4 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), i = t[s][0] != 5) else i = false) else i = false) else i = false, i and save.Ninja[60 + e][0] = "Blank", save.Ninja[60 + e][1] = 0, save.OptionsListAccount[535] == 1):
            cache.DNSM.NjaDNsuperTrash = 0
            t = CustomMaps.NjEQ
            s = str(cache.DNSM.NjaDT)
            if t[s][0] == 0:
                cache.DNSM.NjaDNsuperTrash = 1
            else:
                t = CustomMaps.NjEQ
                s = str(cache.DNSM.NjaDT)
                if t[s][0] != 1:
                    t = CustomMaps.NjEQ
                    o = t[str(cache.DNSM.NjaDT)][0] == 2
                else:
                    o = true
                if o:
                    cache.DNSM.NjaDRI_real = e
                    for index in range(88):
                        if save.Ninja[12 + index][0] == cache.DNSM.NjaDT
                            and save.Ninja[12 + index][1] >= save.Ninja[floor(60 + cache.DNSM.NjaDRI_real)][1]
                            and 12 + index != 60 + cache.DNSM.NjaDRI_real:
                            cache.DNSM.NjaDNsuperTrash = 1
                            break
            if cache.DNSM.NjaDNsuperTrash == 1:
                save.Ninja[60 + e][0] = "Blank"
                save.Ninja[60 + e][1] = 0
        if Ninja("PlayerUntied", 10, 0) == 1:
            t = CustomMaps.NjEQ
            temp = "Kunai" in str(t[str(cache.DNSM.NjaDT)][2])
        else:
            temp = false
        if temp:
            save.Ninja[60 + e][0] = "Blank"
            save.Ninja[60 + e][1] = 0
        break
return 1
```

**Uses:** `Ninja`, `Reg_ach_add_status`, `Windwalker`, `push`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `Lv0`, `Ninja`, `OptionsListAccount`  

**Engine residue:** `post-increment`, `uncounted-loop`

### gloveSPD

**Inputs:** `t`

```
if CustomMaps.NjEQ[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 0:
    i = CustomMaps.NjEQ[str(save.Ninja[floor(13 + 4 * t)][0])][0] == 1
else:
    i = false
return if i then Ninja("ItemStat", round(13 + 4 * t), 0) else 0
```

**Uses:** `Ninja`  
**Reads:** `CustomMaps`, `Ninja`  

### InvSpace

```
39
```

### ItemFindOdds

**Inputs:** `t`, `i`

```
if save.Ninja[102][10] == 0 then 1
    else if save.Ninja[102][10] == 1 then randomFloatBetween(0.3, 0.5) else 3
      * i / (i + 50)
    * (
        1
        + (
            Ninja("NLbonuses", 14, 0)
            + Ninja("NinjaBonus", t, 5)
        ) / 100
    )
    * (1 + max(0, min(100, 100 * (cache.DNSM.AlchBubbles.Y9ACTIVE - 1))) / 100)
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `Ninja`  

### ItemStat

**Inputs:** `t`

```
NjEQ_entry = CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][3]
NjEQ_entry2 = CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][5]
if CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][0] == 1:
    if CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][1] == 0:
        return 10 * NjEQ_entry
            * (
                (save.Ninja[floor(t)][1] + 10)
                / (save.Ninja[floor(t)][1] + 40)
            )
    elif save.Ninja[floor(t)][1] < 111:
        return NjEQ_entry
            * pow(1.23, save.Ninja[floor(t)][1])
            * pow(0.92, max(0, save.Ninja[floor(t)][1] - 80))
            * pow(0.94, max(0, save.Ninja[floor(t)][1] - 110))
    else:
        return NjEQ_entry * pow(1.23, 110)
          * pow(0.92, 30) * pow(1.063704, max(0, save.Ninja[floor(t)][1] - 110))
elif CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][0] == 2:
    i = NjEQ_entry
    o = i + NjEQ_entry2
        * (
            save.Ninja[floor(t)][1]
            / (save.Ninja[floor(t)][1] + 50)
        )
    i = min(o, NjEQ_entry2)
    o = NjEQ_entry2
        * (
            save.Ninja[floor(t)][1]
            / (save.Ninja[floor(t)][1] + 900)
        )
    return i + min(o, NjEQ_entry2)
else:
    return 0
```

**Reads:** `CustomMaps`, `Ninja`  

### JadeUpgCost

**Inputs:** `t`

```
cache.DNSM.NjaDN3 = 1
    / pow(
        1
        + Ninja("NLbonuses", 0, 0) / 100,
        floor(save.Ninja[103][floor(t)] / 100)
    )
if t > 16:
    return pow(10, floor(2 * (t - 15)))
        * (
            1
            / (1 + Ninja("NinjaBonus", 11, -1) / 100)
            / (
                (1 + Ninja("NLbonuses", 1, 0) / 100)
                * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
                * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
            )
        )
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 8:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * (1 / (1 + cache.DNSM.AlchBubbles.Y10 / 100))
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 0:
    return pow(10, 45)
        * (
            1
            / (1 + Ninja("NinjaBonus", 11, -1) / 100)
            / (
                (1 + Ninja("NLbonuses", 1, 0) / 100)
                * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
                * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
            )
        )
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 13:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            1
            + (CustomLists.NinjaUpg[floor(t)][8] - 1)
            / (1 + Ninja("NLbonuses", 18, 0) / 1500),
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 1:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            1
            + (CustomLists.NinjaUpg[floor(t)][8] - 1)
            / (1 + Ninja("NLbonuses", 26, 0) / 1500),
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 3:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * (1 / (1 + Ninja("NLbonuses", 24, 0) / 100))
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
elif t == 4:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * (1 / (1 + Ninja("NLbonuses", 25, 0) / 100))
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
else:
    return 1
        / (1 + Ninja("NinjaBonus", 11, -1) / 100)
        / (
            (1 + Ninja("NLbonuses", 1, 0) / 100)
            * (1 + Ninja("GemstoneBonus", 6, 0) / 100)
            * (1 + TalentCalc(430 = PRICE RECESSION) / 100)
        )
        * CustomLists.NinjaUpg[floor(t)][7]
        * pow(
            CustomLists.NinjaUpg[floor(t)][8],
            save.Ninja[103][floor(t)]
        )
        * cache.DNSM.NjaDN3
```

**Uses:** `Ninja`, `TalentCalc`  
**Reads:** `CustomLists`, `DNSM`, `Ninja`  

### KOtime

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
return 7200
    / (
        1
        + (
            Ninja("NLbonuses", 15, 0)
            + Ninja("NinjaBonus", t, 1)
        ) / 100
    )
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `Ninja`  

### LVcolour

**Inputs:** `t`

```
if t < 5:
    return 0
elif t < 10:
    return 1
elif t < 25:
    return 2
elif t < 50:
    return 3
elif t < 100:
    return 4
else:
    return 5
```

### NinjaBonus

**Inputs:** `i` (read, then reused as a counter)

```
if cache.DNSM == -1:
    for index in range(12):
        s = cache.DNSM
        if cache.DNSM["NJbonusMap" + index] is set:
            r = "NJbonusMap" + index
            if cache.DNSM[r] is set:
                deletet[r]
    s = cache.DNSM
    if cache.DNSM.NJbonusPerms is set:
        if cache.DNSM.NJbonusPerms is set:
            deletet.NJbonusPerms
    return 0
if i == -1:
    s = cache.DNSM
    if cache.DNSM.NJbonusPerms is not set:
        s = cache.DNSM
        s.NJbonusPerms = new StringMap()
        for index2 in range(40): # walks save.Ninja[60..99]
            s = CustomMaps.NjEQ
            if "Gold_" in str(s[str(save.Ninja[round(60 + index2)][0])][2]):
                i = Ninja("ItemStat", round(60 + index2), 0)
                temp = cache.DNSM.NJbonusPerms
                u = CustomMaps.NjEQ
                if i > temp[str(u[str(save.Ninja[round(60 + index2)][0])][1])]:
                    temp = cache.DNSM.NJbonusPerms
                    s = CustomMaps.NjEQ
                    s = str(s[str(save.Ninja[round(60 + index2)][0])][1])
                    temp[s] = Ninja("ItemStat", round(60 + index2), 0)
                        * (1 + Ninja("GemstoneBonus", 3, 0) / 100)
                        * (1 + Thingies("LegendPTS_bonus", 6, 0) / 100)
                        * (
                            1
                            + Thingies(
                                "SneakSymbolBon",
                                Thingies("ItemIDtoSymbolLVID", round(60 + index2), 0), 0
                            ) / 100
                        )
    return cache.DNSM.NJbonusPerms[str(cache.DNSM)]
s = cache.DNSM
if cache.DNSM["NJbonusMap" + cache.DNSM] is not set:
    s = cache.DNSM
    r = new StringMap()
    s["NJbonusMap" + cache.DNSM] = r
    for index3 in range(2):
        if "Blank" != save.Ninja[round(14 + (index3 + 4 * cache.DNSM))][0]:
            s = cache.DNSM[
                "NJbonusMap"
                + cache.DNSM
            ]
            temp = CustomMaps.NjEQ
            g = str(temp[str(save.Ninja[round(14 + (index3 + 4 * cache.DNSM))][0])][1])
            u = cache.DNSM[
                "NJbonusMap"
                + cache.DNSM
            ]
            temp = CustomMaps.NjEQ
            r = save.Ninja
            s[g] = u[str(temp[str(r[round(14 + (index3 + 4 * cache.DNSM))][0])][1])]
              + Ninja("ItemStat", round(14 + index3 + 4 * cache.DNSM), 0)
                * (1 + Ninja("NinjaBonus", 12, -1) / 100)
                * (
                    1
                    + Thingies(
                        "SneakSymbolBon",
                        Thingies(
                            "ItemIDtoSymbolLVID",
                            round(14 + index3 + 4 * cache.DNSM), 0
                        ), 0
                    ) / 100
                )
s = cache.DNSM[
    "NJbonusMap"
    + cache.DNSM
]
if cache.DNSM["NJbonusMap" + cache.DNSM][str(i)] is set:
    if i in (2, 13, 14, 19):
        cache.DNSM.Njsolo = 1
        for index4 in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames)
          - 1]
            if cache.DNSM.NjaDN1 == save.Ninja[index4][0] and index4 != cache.DNSM:
                cache.DNSM.Njsolo = 0
        return if cache.DNSM.Njsolo == 1
            then cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
            * round(2 + floor(i / 13))
            else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
    return if i == 6
        then if Ninja(
            "DetectionDEC",
            cache.DNSM, -1
        ) == 0 then 2
        * cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
        else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
        else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
return 0
```

**Uses:** `Ninja`, `Thingies`  
**Reads:** `CustomMaps`, `DNSM`, `GetPlayersUsernames`, `Ninja`  

### NLbonuses

**Inputs:** `t`

```
if t == 99:
    return 1
elif t == 11:
    return round(
        save.Ninja[103][floor(t)] * CustomLists.NinjaUpg[floor(t)][5]
        + save.Ninja[103][3] * save.OptionsListAccount[231]
        + Ninja("NinjaBonus", 21, -1)
        + ceil(Ninja("GemstoneBonus", 7, 0))
        + floor(
            GamingStatType("PaletteBonus", 30, 0)
            + Summoning("VaultUpgBonus", 88, 0)
            + 100 * Dreamstuff("CloudBonus", 53)
        )
    )
elif t in (6, 7, 10, 12):
    return save.Ninja[103][floor(t)]
        * CustomLists.NinjaUpg[floor(t)][5] + save.Ninja[103][3]
        * save.OptionsListAccount[231]
else:
    return save.Ninja[103][floor(t)]
        * CustomLists.NinjaUpg[floor(t)][5]
```

**Uses:** `Dreamstuff`, `GamingStatType`, `Ninja`, `Summoning`  
**Reads:** `CustomLists`, `Ninja`, `OptionsListAccount`  

### PlayerUntied

**Inputs:** `t`

```
if save.Ninja[floor(t)][3] >= CustomLists.NinjaInfo[8 = ActionDisp][floor(t)] then 1 else 0
```

**Reads:** `CustomLists`, `Ninja`  

### PristineBon

**Inputs:** `t`

```
if save.Ninja[107][floor(t)] == 1
    then CustomMaps.NjEQ["NjTrP" + t][3] else 0
```

**Reads:** `CustomMaps`, `Ninja`  

### Stealth

**Inputs:** `t`, `i`

```
if i == -1:
    s = cache.DNSM
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    s = cache.DNSM
    r = save.Ninja[floor(t)][0]
s.NjaDN1 = r
if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == t:
    s = cache.DNSM
    s.NjaDN3 = save.Lv0[17]
else:
    s = cache.DNSM
    temp = save.PlayerDATABASE
    s.NjaDN3 = temp[str(save.GetPlayersUsernames[floor(t)])].Lv0[17]
cache.DNSM.NjaDN4 = 1
for index in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames)
  - 1]
    if cache.DNSM.NjaDN1 == save.Ninja[index][0] and index != t:
        s = cache.DNSM
        s.NjaDN4 = cache.DNSM.NjaDN4 + Ninja(
            "NinjaBonus", index, 8
        ) / 100
        temp = cache.DNSM
        temp.NjaDN4 = cache.DNSM.NjaDN4 + Ninja(
            "NinjaBonus", index, 16
        ) / 100
s = cache.DNSM
s.NjaDN4 = cache.DNSM.NjaDN4
    * (
        1
        + FarmingStuffs("LankRankUpgBonus", 4, 0)
        * save.Lv0[16] / 100
    )
    * (1 + Ninja("NinjaBonus", t, 7) / 100)
    * (1 + Windwalker("CompassBonus", 45, 0) / 100)
    * (1 + Holes("GambitBonuses", 11, 0) / 100)
    * (1 + Ninja("NinjaBonus", t, 4) / 100)
    * (1 + Ninja("NinjaBonus", t, 17) / 100)
    * (1 + Ninja("NinjaBonus", 20, -1) / 100)
    * (
        1
        + (
            cache.DNSM.AlchBubbles.A10AllCharz
            + cache.DNSM.StarSigns[73]
        ) / 100
    )
    * (1 + ArbitraryCode("StatueBonusGiven26") / 100)
    * (1 + 4 * RunCodeOfTypeXforThingY("CardLv", "Crystal5") / 100)
    * (1 + 5 * AchieveStatus(368 = Untying Extraordinaire) / 100)
    * (1 + Ninja("GemstoneBonus", 0, 0) / 100)
    * (1 + Summoning("VotingBonusz", 25, 0) / 100)
    * (1 + Holes("LampBonuses", 2, 1) / 100)
    * max(1, Holes("B_UPG", 54, 0))
return (
    10
    + Ninja("NLbonuses", 13, 0)
    * cache.DNSM.NjaDN3
)
    * cache.DNSM.NjaDN4
    * (
        1
        + Thingies(
            "FuneralStealthz",
            cache.DNSM.NjaDN1, 0
        ) / 100
    )
    * (
        1 + 2
        * RandomEvent("FractalIslandBonus", 6, 999)
        * cache.DNSM.NjaDN3 / 100
    )
    * (1 + Thingies("EmperorBon", 0, 0) / 100)
    * (1 + SushiStuff("RoG_BonusQTY", 32, 0) / 100)
    * (1 + Ninja("NLbonuses", 23, 0) / 100)
    * (1 + 39 * Companions(163 = Smoke Devil))
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `Companions`, `FarmingStuffs`, `Holes`, `Ninja`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `Summoning`, `SushiStuff`, `Thingies`, `Windwalker`, `indexOf`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `Lv0`, `Ninja`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`

### untie

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
return Ninja("ItemStat", round(13 + 4 * t), 0)
    * (1 + Ninja("NLbonuses", 5, 0) / 100)
    * (1 + cache.DNSM.AlchVials["6Untie"] / 100)
```

**Uses:** `Ninja`  
**Reads:** `DNSM`, `Ninja`  

### xp

**Inputs:** `t`, `i`

```
if i == -1:
    r = round(
        3
        * save.Ninja[102][0]
        + (2 - min(2, floor(getMouseY() / 150)))
    )
else:
    r = save.Ninja[floor(t)][0]
cache.DNSM.NjaDN1 = r
return CustomLists.NinjaInfo[11 = xp][floor(cache.DNSM.NjaDN1)]
    * SkillStats("AllSkillxpMULTI")
    * (1 + Ninja("NLbonuses", 2, 0) / 100)
    * (1 + Ninja("NLbonuses", 19, 0) / 100)
    * (1 + ArcadeBonus(52 = +{% Sneaking XP multi) / 100)
    * (1 + Ninja("NinjaBonus", 10, -1) / 100)
    * (1 + Windwalker("CompassBonus", 49, 0) / 100)
    * (1 + Ninja("GemstoneBonus", 4, 0) / 100)
    * (
        1
        + (
            cache.DNSM.AlchVials["6SneakEXP"]
            + (
                MealBonus("zSneakExp")
                + 25 * RiftStuff("RiftSkillBonus,16", 0)
                + Ninja("PristineBon", 7, 0)
            )
            + 3 * RunCodeOfTypeXforThingY("CardLv", "w6a4")
            + MainframeBonus(16)
            + StampBonus("SneakExp")
            + cache.DNSM.StarSigns[74]
            + GuildBonuses(14 = Skilley Skillet)
            + getbonus2(1, 431, -1)
            + 10 * AchieveStatus(370 = Yellow Belt)
            + Summoning("VotingBonusz", 25, 0)
            + Summoning("VaultUpgBonus", 82, 0)
        ) / 100
    )
    * (
        1
        + (
            Ninja("NinjaBonus", t, 13)
            + Ninja("NinjaBonus", t, 19)
            + Ninja("NinjaBonus", t, 3)
            + Ninja("NinjaBonus", t, 7)
        ) / 100
    )
    * max(0, 1 - 100 * Ninja("NinjaBonus", t, 5))
    * (1 + Summoning("WinBonus", 6, 0) / 100)
    * (1 + 1.5 * Companions(163 = Smoke Devil))
    * max(1, getbonus2(2, 431, -1))
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `Companions`, `GuildBonuses`, `MainframeBonus`, `MealBonus`, `Ninja`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Summoning`, `Windwalker`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `Ninja`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)
