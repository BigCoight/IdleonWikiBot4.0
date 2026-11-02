# WorkbenchStuff

40 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AdditionExtraDMG](#additionextradmg)
- [AdditionExtraEXPnDR](#additionextraexpndr)
- [AdditionExtraPrinting](#additionextraprinting)
- [BookReqTime](#bookreqtime)
- [CogBuildClaims](#cogbuildclaims)
- [CogBuildReq](#cogbuildreq)
- [CogBuildSpdBonus](#cogbuildspdbonus)
- [CogRewardPsuffix](#cogrewardpsuffix)
- [CogSlots](#cogslots)
- [ConstMasteryBonus](#constmasterybonus)
- [ConstructHUDhideText](#constructhudhidetext)
- [DeathNoteRank](#deathnoterank)
- [ExtraBuildSPDmulti](#extrabuildspdmulti)
- [ExtraConEXPmulti](#extraconexpmulti)
- [ExtraFlaggyRatemulti](#extraflaggyratemulti)
- [ExtraMaxLvAtom](#extramaxlvatom)
- [ExtraPrinting](#extraprinting)
- [FlagReq](#flagreq)
- [FlagSpeed](#flagspeed)
- [maxBookLv](#maxbooklv)
- [minBookLv](#minbooklv)
- [MultiKill_base](#multikill_base)
- [MultiKill_perTier](#multikill_pertier)
- [MultiKillTOTAL](#multikilltotal)
- [OverkillQTY](#overkillqty)
- [PlayerBuildSpd](#playerbuildspd)
- [PlayerConExp](#playerconexp)
- [PrayerMaxLv](#prayermaxlv)
- [PrinterBigSlots](#printerbigslots)
- [PrinterSampleSlots](#printersampleslots)
- [SampleSizeBONUS](#samplesizebonus)
- [ShrineExpBonus](#shrineexpbonus)
- [ShrineHrREQ](#shrinehrreq)
- [TotalFlags](#totalflags)
- [TotalGildedBoostio](#totalgildedboostio)
- [TotalGildedSlots](#totalgildedslots)
- [TowerBuildReq](#towerbuildreq)
- [TowerBuildSlots](#towerbuildslots)
- [TowerMatCost](#towermatcost)
- [TowerSaltCost](#towersaltcost)

---

### AdditionExtraDMG

```python
(
    1
    + getbonus2(1, 508, -1)
    * getLOG(save.OptionsListAccount[152]) / 100
)
    * (
        1
        + getbonus2(1, 208, -1)
        * getLOG(save.OptionsListAccount[329]) / 100
    )
```

**Uses:** `getLOG`, `getbonus2`  
**Reads:** `OptionsListAccount`  

### AdditionExtraEXPnDR

```python
1 + getbonus2(1, 328, -1)
    * getLOG(save.OptionsListAccount[139]) / 100
```

**Uses:** `getLOG`, `getbonus2`  
**Reads:** `OptionsListAccount`  

### AdditionExtraPrinting

```python
(
    1
    + save.OptionsListAccount[125]
    * (2 + Sailing("ArtifactBonus", 4, 1)) / 100
)
    * (
        1
        + getbonus2(1, 178, -1)
        * getLOG(save.OptionsListAccount[138]) / 100
    )
    * (
        1
        + (
            RiftStuff("RiftSkillETC", 3)
            + Ninja("PristineBon", 15, 0)
        ) / 100
    )
    * (1 + Summoning("VotingBonusz", 11, 0) / 100)
    * (
        1 + 2
        * save.OptionsListAccount[323]
        * Summoning("EventShopOwned", 4, 0) / 100
    )
    * (
        1
        + save.OptionsListAccount[354]
        * Companions(17 = Biggole Mole) / 100
    )
    * (
        1
        + save.OptionsListAccount[364]
        * Windwalker("CompassBonus", 43, 0) / 100
    )
    * (
        1
        + save.OptionsListAccount[479]
        * Thingies("LegendPTS_bonus", 17, 0) / 100
    )
```

**Uses:** `Companions`, `Ninja`, `RiftStuff`, `Sailing`, `Summoning`, `Thingies`, `Windwalker`, `getLOG`, `getbonus2`  
**Reads:** `OptionsListAccount`  

### BookReqTime

```python
round(
    3600
    / (
        (1 + MealBonus("Lib") / 100)
        * (1 + AtomCollider("AtomBonuses", 7, 0) / 100)
        * (
            1
            + (
                5 * save.TowerInfo[1]
                + cache.DNSM.AlchBubbles.booksSpeed
                + cache.DNSM.AlchVials.TalBookSpd
                + StampBonus("BookSpd")
                + min(30, max(0, 30 * AchieveStatus(145 = Checkout Takeout)))
                + GamingStatType("SuperBitType", 12, 0) * save.Lv0[15]
            ) / 100
        )
    ) * 4
    * (1 + 10 * pow(save.OptionsListAccount[55], 1.4) / 100)
)
```

**Uses:** `AchieveStatus`, `AtomCollider`, `GamingStatType`, `MealBonus`, `StampBonus`  
**Reads:** `DNSM`, `Lv0`, `OptionsListAccount`, `TowerInfo`  

### CogBuildClaims

**Inputs:** `t`

```python
cache.DNSM.ConstructDN1 = 0
for index in range(100):
    if save.TowerInfo[floor(62 + t)] < WorkbenchStuff("CogBuildReq", t, index):
        break
    cache.DNSM.ConstructDN1 = index + 1
return cache.DNSM.ConstructDN1
```

**Uses:** `WorkbenchStuff`  
**Reads:** `DNSM`, `TowerInfo`  

### CogBuildReq

**Inputs:** `t`, `i`

```python
if i < 0 then 0 else CustomLists.RANDOlist[12 = CogBuildReq][floor(t)] * pow(2 + t, i)
```

**Reads:** `CustomLists`  

### CogBuildSpdBonus

```python
if save.OptionsListAccount[406] == 5
    and save.TowerInfo[62] < 120 then 900
    else 1 + (
        cache.DNSM.AlchBubbles.CogMakeSpd
        + cache.DNSM.AlchVials.CogSpd
        + min(8 * RunCodeOfTypeXforThingY("CardLv", "Boss3A"), 50)
    ) / 100
```

**Uses:** `RunCodeOfTypeXforThingY`  
**Reads:** `DNSM`, `OptionsListAccount`, `TowerInfo`  

### CogRewardPsuffix

**Inputs:** `t`

```python
if t > 2 then 4 else if t > 1.75 then 3 else if t > 1.5 then 2 else if t > 1.25 then 1 else 0
```

### CogSlots

```python
round(min(120, 23 + GetBribeBonus("16" = Taxidermied Cog Pouches)
  + (cache.DNSM.AlchVials.CogInv + 4 * save.GemItemsPurchased[116])))
```

**Uses:** `GetBribeBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### ConstMasteryBonus

**Inputs:** `t`

```python
if save.Rift[0] < 40 or len(save.PixelHelperActor[8].ActorEvents_481._GenINFO) < 113:
    return 0
elif t == 0:
    return max(0, floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] / 10))
elif t == 1:
    return max(
        0, 2
        * floor(
            (
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[111]
                - save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][2]
            ) / 10
        )
    )
elif t == 2:
    return max(
        0, 5
        * floor(
            (
                save.PixelHelperActor[8].ActorEvents_481._GenINFO[111]
                - save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][4]
            ) / 10
        )
    )
elif t == 3
    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][1]:
    return 35
elif t == 4
    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][3]
    or t == 5
    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][5]:
    return 100
elif t == 6
    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][6]:
    return 30
else:
    return 0
```

**Reads:** `PixelHelperActor`, `Rift`  

**Engine residue:** `engine-behavior`

### ConstructHUDhideText

**Inputs:** `t`, `i`

```python
if t - 9 * floor(t / 9) < 5 then if i >= t
  - 9 * floor(t / 18) + 1 and i <= t
  - 9 * floor(t / 18) + 4 or i >= t
  - 9 * floor(t / 18) + 10 and i <= t
  - 9 * floor(t / 18) + 13 then 1 else 0 else if i >= t
  - 9 * floor(t / 18) - 4 and i <= t
  - 9 * floor(t / 18) - 1 or i >= t
  - 9 * floor(t / 18) + 5 and i <= t
  - 9 * floor(t / 18) + 8 then 1 else 0
```

### DeathNoteRank

**Inputs:** `t`, `i`

```python
if i == 7842:
    if t < 100:
        return 0
    elif t < 250:
        return 1
    elif t < 1000:
        return 2
    elif t < 5000:
        return 3
    elif t < 25000:
        return 4
    elif t < 100000:
        return 5
    elif t < 1000000:
        return 7
    else:
        return 10
elif t < 25000:
    return 0
elif t < 100000:
    return 1
elif t < 250000:
    return 2
elif t < 500000:
    return 3
elif t < 1000000:
    return 4
elif t < 5000000:
    return 5
elif t < 100000000:
    return 7
elif t > 1000000000 and RiftStuff("riftBonus", 3) == 1:
    return 20
else:
    return 10
```

**Uses:** `RiftStuff`  

### ExtraBuildSPDmulti

```python
(1 + ResearchStuff("SmallCogBonusTOTAL", 1, 0) / 100)
    * (1 + Companions(157 = Mechanical Mouse) / 100)
    * (1 + MenagerieStuff("ConstBuildBONUSES", 0, 0) / 100)
    * max(1, RoyalG("OutpostROGbon", 0, 0))
```

**Uses:** `Companions`, `MenagerieStuff`, `ResearchStuff`, `RoyalG`  

### ExtraConEXPmulti

```python
(1 + ResearchStuff("SmallCogBonusTOTAL", 2, 0) / 100)
    * (1 + MenagerieStuff("ConstBuildBONUSES", 1, 0) / 100)
```

**Uses:** `MenagerieStuff`, `ResearchStuff`  

### ExtraFlaggyRatemulti

```python
(1 + ResearchStuff("SmallCogBonusTOTAL", 0, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 89, 0) / 100)
    * (1 + MenagerieStuff("ConstBuildBONUSES", 2, 0) / 100)
    * (1 + 10 * RunCodeOfTypeXforThingY("CardLv", "w7b3") / 100)
```

**Uses:** `MenagerieStuff`, `ResearchStuff`, `RunCodeOfTypeXforThingY`  

### ExtraMaxLvAtom

**Inputs:** `t`, `i`

```python
if t == 50:
    return round(
        2 * save.Atoms[5]
        + WorkbenchStuff("ConstMasteryBonus", 6, 0)
        + 100 * Holes("GambitBonuses", 9, 0)
    )
elif t == 101:
    return WorkbenchStuff("ConstMasteryBonus", 4, 0)
elif t == 100:
    return if i >= 18 and save.Spelunk[4][6 = Dancing Coral bonuses purchased] > i - 18
        then round(
            WorkbenchStuff("ConstMasteryBonus", 5, 0) + 100
            + SushiStuff("RoG_BonusQTY", 58, 0)
            + MenagerieStuff("BoostQTY", 5, 0)
        )
        else round(
            WorkbenchStuff("ConstMasteryBonus", 5, 0)
            + SushiStuff("RoG_BonusQTY", 58, 0)
            + MenagerieStuff("BoostQTY", 5, 0)
        )
elif t == 15:
    return WorkbenchStuff("ConstMasteryBonus", 3, 0)
else:
    return 0
```

**Uses:** `Holes`, `MenagerieStuff`, `SushiStuff`, `WorkbenchStuff`  
**Reads:** `Atoms`, `Spelunk`  

### ExtraPrinting

**Inputs:** `t`

```python
if MainframeBonus(1) == 2:
    s = "Laboratory" == save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].AFKtarget
        or Divinity("Bonus_MAJOR", t, 2) == 1
else:
    s = false
if s:
    return if Divinity("Bonus_MAJOR", t, 3) == 1 then 6
        * WorkbenchStuff("AdditionExtraPrinting", 0, 0) else 2
        * WorkbenchStuff("AdditionExtraPrinting", 0, 0)
elif Divinity("Bonus_MAJOR", t, 3) == 1:
    return 3 * WorkbenchStuff("AdditionExtraPrinting", 0, 0)
else:
    return WorkbenchStuff("AdditionExtraPrinting", 0, 0)
```

**Uses:** `Divinity`, `MainframeBonus`, `WorkbenchStuff`  
**Reads:** `GetPlayersUsernames`, `PlayerDATABASE`  

### FlagReq

**Inputs:** `t`

```python
if t < 96 then 25 * CustomLists.FlagReqs[floor(t)] else 5000000
  * (1 + min(9, 9 * round(t - 96)) + max(0, 10 * round(t - 97)))
  * pow(4, round(t - 96))
```

**Reads:** `CustomLists`  

### FlagSpeed

```python
if null != save.PixelHelperActor[8].ActorEvents_481._GenINFO[12]
    then save.PixelHelperActor[8].ActorEvents_481._GenINFO[12][2] else 0
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### maxBookLv

```python
round(
    125
    + Sailing("ArtifactBonus", 21, 0)
    + Summoning("WinBonus", 19, 0)
    + 10 * min(save.Atoms[7], 1)
    + min(5, max(0, 5 * AchieveStatus(145 = Checkout Takeout)))
    + SaltLick(4 = +{ Max level for talent books from the li…)
    + CustomLists.TaskShopDesc[2][2][11] * save.Tasks[2][2][2]
)
```

**Uses:** `AchieveStatus`, `Sailing`, `SaltLick`, `Summoning`  
**Reads:** `Atoms`, `CustomLists`, `Tasks`  

### minBookLv

```python
round(
    101
    + 5 * save.GemItemsPurchased[113]
    + GetBribeBonus("18" = Library Double Agent)
    + save.Atoms[7]
)
```

**Uses:** `GetBribeBonus`  
**Reads:** `Atoms`, `GemItemsPurchased`  

### MultiKill_base

```python
cache.DNSM.MKtzioDN2 = cache.DNSM.StarSigns.MultiKill
  + SaltLick(8 = +{% Multikill Rate for all worlds. All of…)
  + (StampBonus("Overkill") + 2 * save.TowerInfo[2])
  + (EtcBonus("29" = % MULTIKILL)
  + (min(5, AchieveStatus(148 = Too Cute To Live))
  + (6 * AchieveStatus(122 = Wazzzzam!)
  + (2 * AchieveStatus(123 = Just Passing By) + ArbitraryCode("StatueOnyxOwned") * Talent(1, 654 = MONOLITHIALISM)))))
if save.CurrentMap >= 300:
    if cache.DNSM.MKtzioDN2 >= 250:
        cache.DNSM.MKtzioDN2 = 98.14 + (cache.DNSM.MKtzioDN2 - 250) / 50
    elif cache.DNSM.MKtzioDN2 >= 200:
        cache.DNSM.MKtzioDN2 = 95.6 + (cache.DNSM.MKtzioDN2 - 200) / 20
    elif cache.DNSM.MKtzioDN2 >= 150:
        cache.DNSM.MKtzioDN2 = 90.6 + (cache.DNSM.MKtzioDN2 - 150) / 10
    elif cache.DNSM.MKtzioDN2 >= 100:
        cache.DNSM.MKtzioDN2 = 80.6 + (cache.DNSM.MKtzioDN2 - 100) / 5
    elif cache.DNSM.MKtzioDN2 >= 50:
        cache.DNSM.MKtzioDN2 = 47.3 + (cache.DNSM.MKtzioDN2 - 50) / 1.5
    elif cache.DNSM.MKtzioDN2 >= 20:
        cache.DNSM.MKtzioDN2 = 20 + (cache.DNSM.MKtzioDN2 - 20) / 1.1
if save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
    cache.DNSM.MKtzioDN2 = Holes2("Cglunko_MKbase", 0, 0)
return cache.DNSM.MKtzioDN2
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `EtcBonus`, `Holes2`, `SaltLick`, `StampBonus`, `Talent`, `indexOf`  
**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `Holes`, `TowerInfo`, `UserInfo`  

**Follows on to:** [StatueOnyxOwned](ArbitraryCode.md#statueonyxowned)

**Engine residue:** `index-search`

### MultiKill_perTier

**Inputs:** `i`

```python
cache.DNSM.MKtzioDN = WorkbenchStuff("OverkillQTY", floor(save.CurrentMap
  / 50), 0) + (WorkbenchStuff("OverkillQTY", 7, 0)
  + (cache.DNSM.AlchVials.Overkill
  + (GetBuffBonuses(46, 2) + getbonus2(1, 58, -1)
  * floor(save.OptionsListAccount[158] / 5))
  + (ArcadeBonus(8 = +{% Multikill per Tier)
  + (Sailing("ArtifactBonus", 26, 0) + GetBuffBonuses(469, 2))
  + (chipBonuses("mkill") + (EtcBonus("71" = % MULTIKILL PER TIER) + Holes("MeasurementBonusTOTAL", 9, 0) + (CardBonus(80 = +{% Multikill per tier) + cache.DNSM.StarSigns[78]) + (prayersReal(16, 0) + Breeding("ShinyBonusS", "Nah", 4, -1))))
  + (cache.DNSM.BoxRewards["13b"] + (cache.DNSM.AlchBubbles.MKtierACTIVE + CardSetBonuses(0 = {% EXP if below Lv 50, "11"))))))
if save.CurrentMap >= 300 and i != 8675309:
    if cache.DNSM.MKtzioDN >= 250:
        cache.DNSM.MKtzioDN = 98.14 + (cache.DNSM.MKtzioDN - 250) / 50
    elif cache.DNSM.MKtzioDN >= 200:
        cache.DNSM.MKtzioDN = 95.6 + (cache.DNSM.MKtzioDN - 200) / 20
    elif cache.DNSM.MKtzioDN >= 150:
        cache.DNSM.MKtzioDN = 90.6 + (cache.DNSM.MKtzioDN - 150) / 10
    elif cache.DNSM.MKtzioDN >= 100:
        cache.DNSM.MKtzioDN = 80.6 + (cache.DNSM.MKtzioDN - 100) / 5
    elif cache.DNSM.MKtzioDN >= 50:
        cache.DNSM.MKtzioDN = 47.3 + (cache.DNSM.MKtzioDN - 50) / 1.5
    elif cache.DNSM.MKtzioDN >= 20:
        cache.DNSM.MKtzioDN = 20 + (cache.DNSM.MKtzioDN - 20) / 1.1
if save.CurrentMap == 216
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
    cache.DNSM.MKtzioDN = Holes2("Cglunko_MKtier", 0, 0)
return cache.DNSM.MKtzioDN
```

**Uses:** `ArcadeBonus`, `Breeding`, `CardBonus`, `CardSetBonuses`, `EtcBonus`, `GetBuffBonuses`, `Holes`, `Holes2`, `Sailing`, `WorkbenchStuff`, `chipBonuses`, `getbonus2`, `indexOf`, `prayersReal`  
**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `Holes`, `OptionsListAccount`, `UserInfo`  

**Engine residue:** `index-search`

### MultiKillTOTAL

```python
floor(
    WorkbenchStuff("MultiKill_base", 0, 0)
    + RunCodeOfTypeXforThingY("OverkillStuffs", "2")
    * WorkbenchStuff("MultiKill_perTier", 0, 0)
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `WorkbenchStuff`  

### OverkillQTY

**Inputs:** `t` (read, then reused as a counter)

```python
cache.DNSM.OKqtyZZdn1 = 0
e = cache.DNSM
if cache.DNSM.OKqtyZZ is set and t != -1:
    return cache.DNSM.OKqtyZZ[floor(t)]
s = []
cache.DNSM.OKqtyZZ = s
e = 0
while e < 8:
    i = e
    e += 1
    if i == 7:
        save.DummyNumber5 = 0
        for s in range(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
            save.DummyNumber4 = save.Ninja[105][s]
            s = Engine.engine
            save.DummyNumber5 += WorkbenchStuff(
                "DeathNoteRank",
                save.DummyNumber4, 7842
            )
    else:
        cache.DNSM.OKqtyZZdn1 = i
        save.DummyNumber5 = 0
        for r in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)])):
            temp = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)][r])
            save.DummyNumber3 = temp
            save.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                save.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                s = save.PlayerDATABASE
                r = keys(s)
                temp = len(r)
                o = 0
                while o < temp:
                    s = r[o++]
                    if save.UserInfo[0] != s:
                        save.DummyNumber4 += (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(s)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            s = Engine.engine
            save.DummyNumber5 += WorkbenchStuff(
                "DeathNoteRank",
                save.DummyNumber4, 0
            )
    cache.DNSM.OKqtyZZ.push(save.DummyNumber5)
return 0
```

**Uses:** `WorkbenchStuff`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber3`, `DummyNumber4`, `DummyNumber5`, `KillsLeft2Advance`, `Ninja`, `PlayerDATABASE`, `UserInfo`  

**Engine residue:** `index-search`, `post-increment`, `uncounted-loop`

### PlayerBuildSpd

**Inputs:** `t`

```python
PlayerDATABASE_entry = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])]
if t >= 0:
    if null != save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED:
        s = 3 * pow(PlayerDATABASE_entry.Lv0[8] / 2 + 0.7, 1.6)
        r = 1 + PlayerDATABASE_entry.Lv0[8] * cache.DNSM.AlchBubbles.Construction / 100
        temp = StampBonus("BuildProd")
        o = 1 + (
            temp + 0.25 * PlayerDATABASE_entry.PostOfficeInfo[17][0]
            + GuildBonuses(5 = Make or Break)
            + EtcBonus("30" = % BUILD SPD)
            + min(5, 5 * AchieveStatus(153 = Cog in the System))
            + WorkbenchStuff("ConstMasteryBonus", 2, 0)
            + cache.DNSM.AlchVials.Contspd
            + ArcadeBonus(44 = +{% Construction Build)
            + Summoning("VotingBonusz", 18, 0)
            + Summoning("VaultUpgBonus", 48, 0) * Summoning("VaultKillzTotal", 11, 0)
            + Bubbastuff("BubbaRoG_Bonuses", 1, 0)
        ) / 100
        temp = (1 + Summoning("WinBonus", 13, 0) / 100)
            * (1 + GamingStatType("PaletteBonus", 25, 0) / 100)
            * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
        return s * r * o * temp
            * (
                1
                + ArbitraryCode5Inputs(
                    str(CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][2]),
                    CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][0],
                    CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][1], PlayerDATABASE_entry.SkillLevels[131], 0, 0
                )
                * (
                    AtomCollider("AtomBonuses", 1, 0)
                    + getLOG(save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Refinery1)
                ) / 100
            )
    s = 3 * pow(PlayerDATABASE_entry.Lv0[8] / 2 + 0.7, 1.6)
    r = 1 + PlayerDATABASE_entry.Lv0[8] * cache.DNSM.AlchBubbles.Construction / 100
    temp = StampBonus("BuildProd")
    return s * r
        * (
            1
            + (
                temp + 0.25 * PlayerDATABASE_entry.PostOfficeInfo[17][0]
                + GuildBonuses(5 = Make or Break)
                + EtcBonus("30" = % BUILD SPD)
                + min(5, 5 * AchieveStatus(153 = Cog in the System))
                + WorkbenchStuff("ConstMasteryBonus", 2, 0)
                + cache.DNSM.AlchVials.Contspd
                + ArcadeBonus(44 = +{% Construction Build)
            ) / 100
        )
return 1
```

**Uses:** `AchieveStatus`, `ArbitraryCode5Inputs`, `ArcadeBonus`, `AtomCollider`, `Bubbastuff`, `EtcBonus`, `GamingStatType`, `GuildBonuses`, `StampBonus`, `Summoning`, `WorkbenchStuff`, `getLOG`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`  

**Engine residue:** `engine-behavior`

### PlayerConExp

**Inputs:** `t`

```python
if t >= 0
    then if save.UserInfo[0] == save.GetPlayersUsernames[floor(t)]
    then (
        pow(WorkbenchStuff("PlayerBuildSpd", t, 0), 0.7) / 2 + 2
        + 6 * save.Lv0[8]
    )
    * (
        1
        + (
            cache.DNSM.AlchBubbles.conEXPACTIVE
            + Talent(1, 132 = SHARPER SAWS)
            + Talent(1, 104 = TEMPESTUOUS EMOTIONS)
            + cache.DNSM.AlchVials.ConsExp
            + ArbitraryCode("StatueBonusGiven18")
            + StampBonus("ConstructionExp")
            + Summoning("VotingBonusz", 18, 0)
            + cache.DNSM.StarSigns.ConstExp
            + max(0, 0.5 * (save.PostOfficeInfo[3][17][0] - 100))
        ) / 100
    )
    * WorkbenchStuff("ExtraConEXPmulti", 0, 0)
    else (
        cache.DNSM.ConstructDN2 = 0,
        (
            "_11" in save.CauldronBubbles[floor(t)]
            or Companions(4 = Sheepie) == 1
        )
        and (
            e = save.PlayerDATABASE,
            i = str(save.GetPlayersUsernames[floor(t)]),
            if e[i].CharacterClass < 18 then (e = cache.DNSM, s = CauldronStats("BubbleBonus", 0, 11, 0)
              * max(1, cache.DNSM.AlchBubbles.Opassz)
              + cache.DNSM.AlchVials.ConsExp) else (e = cache.DNSM, s = CauldronStats("BubbleBonus", 0, 11, 0)
              + cache.DNSM.AlchVials.ConsExp), e.ConstructDN2 = s
        ),
        e = cache.DNSM,
        s = cache.DNSM.ConstructDN2,
        r = str(CustomLists.TalentDescriptions[132 = WorkbenchStuff][1][2]),
        temp = CustomLists.TalentDescriptions[132 = WorkbenchStuff][1][0],
        o = CustomLists.TalentDescriptions[132 = WorkbenchStuff][1][1],
        u = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]),
        s += ArbitraryCode5Inputs(r, temp, o, u[i].SkillLevels[132], 0, 0), e.ConstructDN2 = s,
        e = cache.DNSM,
        s = cache.DNSM.ConstructDN2,
        u = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), r = u[i].StatueLevels[18][0]
        * CustomLists.StatueInfo[18 = WorkbenchStuff][3],
        temp = StampBonus("ConstructionExp")
        + Summoning("VotingBonusz", 18, 0),
        u = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), o = (1
          + (s + (r + (temp + max(0, 0.5 * (u[i].PostOfficeInfo[17][0] - 100)))))
          / 100)
        * WorkbenchStuff("ExtraConEXPmulti", 0, 0), e.ConstructDN2 = o,
        e = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), "45" in e[i].PersonalValuesMap.StarSign
        and (
            e = cache.DNSM,
            s = cache.DNSM.ConstructDN2 + 25, e.ConstructDN2 = s
        ),
        s = pow(WorkbenchStuff("PlayerBuildSpd", t, 0), 0.7) / 2,
        e = save.PlayerDATABASE,
        i = str(save.GetPlayersUsernames[floor(t)]), (s + (2 + 6 * e[i].Lv0[8]))
        * cache.DNSM.ConstructDN2
    ) else 1
```

**Uses:** `ArbitraryCode`, `ArbitraryCode5Inputs`, `CauldronStats`, `Companions`, `StampBonus`, `Summoning`, `Talent`, `WorkbenchStuff`  
**Reads:** `CauldronBubbles`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`, `PostOfficeInfo`, `UserInfo`  

### PrayerMaxLv

**Inputs:** `t`

```python
CustomLists.PrayerInfo[floor(t)][9]
```

**Reads:** `CustomLists`  

### PrinterBigSlots

```python
round(1 + save.GemItemsPurchased[111])
```

**Reads:** `GemItemsPurchased`  

### PrinterSampleSlots

```python
round(4 + save.GemItemsPurchased[112])
```

**Reads:** `GemItemsPurchased`  

### SampleSizeBONUS

```python
min(
    0.9,
    (
        Talent(1, 635 = PRINTER SAMPLING)
        + (
            SaltLick(0 = Samples taken for the 3D printer are +{%…)
            + EtcBonus("60" = % SAMPLE SIZE)
        )
        + cache.DNSM.AlchBubbles.SampleSize
        + Talent(1, 133 = SUPER SAMPLES)
        + min(1, AchieveStatus(158 = Saharan Skull))
        + cache.DNSM.AlchVials.SampleSize
        + prayersReal(9, 0)
        + StampBonus("SampleRate")
        + min(5, 0.5 * save.Tasks[2][2][4])
        + min(5, cache.DNSM.FamBonusQTYs[6])
        + ArcadeBonus(5 = +{% Sample Size)
        + cache.DNSM.BoxRewards["13a"]
    ) / 100
)
```

**Uses:** `AchieveStatus`, `ArcadeBonus`, `EtcBonus`, `SaltLick`, `StampBonus`, `Talent`, `prayersReal`  
**Reads:** `DNSM`, `Tasks`  

### ShrineExpBonus

**Inputs:** `t`

```python
(1 + 50 * GamingStatType("SuperBitType", 8, 0) / 100)
    * (
        1
        + (
            Sailing("ArtifactBonus", 0, 1) + 15
            * RiftStuff("RiftSkillBonus,7", 1)
        ) / 100
    )
    * (1 + Summoning("VotingBonusz", 19, 0) / 100)
    * (1 + 10 * save.TowerInfo[floor(t + 18)] / 100)
    * (
        1
        + (
            Shrine(2 = Crystal Shrine)
            + cache.DNSM.BoxRewards["17b"]
            + GoldFoodBonuses("ShrineEffect")
            + Talent(1, 639 = SHRINE ARCHITECT)
            + cache.DNSM.AlchVials.ShrineSpd
        ) / 100
    )
```

**Uses:** `GamingStatType`, `GoldFoodBonuses`, `RiftStuff`, `Sailing`, `Shrine`, `Summoning`, `Talent`  
**Reads:** `DNSM`, `TowerInfo`  

### ShrineHrREQ

**Inputs:** `t`

```python
if t < 20 then floor(20 * (t - 1) + 6 * t * pow(1.63, t - 1)) else 20
  * (t - 1) + 6 * t * pow(1.63, t - 1)
```

### TotalFlags

```python
4
```

### TotalGildedBoostio

```python
(3 + AtomCollider("AtomBonuses", 6, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 33, 0) / 100)
```

**Uses:** `AtomCollider`, `Thingies`  

### TotalGildedSlots

```python
round(min(8, min(1, Minehead("BonusQTY", 18, 0))
  + (ceil(MainframeBonus(103) / 5)
  + (min(save.Atoms[6], 1) + min(1, Thingies("LegendPTS_bonus", 33, 0)) + (Holes("GambitBonuses", 9, 0) + Summoning("EventShopOwned", 14, 0))))))
```

**Uses:** `Holes`, `MainframeBonus`, `Minehead`, `Summoning`, `Thingies`  
**Reads:** `Atoms`  

### TowerBuildReq

**Inputs:** `t`

```python
if t == 0 then 2
    * pow(save.TowerInfo[floor(t)] + 1, 2)
    * pow(1.3, save.TowerInfo[floor(t)] + 1)
    else CustomLists.RANDOlist[13 = WorkbenchStuff][floor(t)]
    * pow(
        CustomLists.TowerInfo[floor(t)][9],
        save.TowerInfo[floor(t)]
    )
```

**Reads:** `CustomLists`, `TowerInfo`  

### TowerBuildSlots

```python
round(
    2
    + save.GemItemsPurchased[117]
    + ceil(save.Tasks[2][2][0] / 2)
)
```

**Reads:** `GemItemsPurchased`, `Tasks`  

### TowerMatCost

**Inputs:** `t`

```python
floor(min(10000000, max(0.2, 1
  - (min(0.1, 0.1 * floor((save.TowerInfo[5] + 999) / 1000)) + max(0, save.TowerInfo[5] - 1) * CustomLists.TowerInfo[5 = WorkbenchStuff][2] / 100))
  * CustomLists.TowerInfo[floor(t)][7]
  * pow(CustomLists.TowerInfo[floor(t)][9]
  + 0.03 - (CustomLists.TowerInfo[floor(t)][9] + 0.03 - 1.05)
  * save.TowerInfo[floor(t)] / (CustomLists.TowerInfo[floor(t)][8] / 2 + save.TowerInfo[floor(t)]), save.TowerInfo[floor(t)])))
```

**Reads:** `CustomLists`, `TowerInfo`  

### TowerSaltCost

**Inputs:** `t`

```python
floor(
    max(
        0.2, 1
        - (
            min(0.1, 0.1 * floor((save.TowerInfo[5] + 999) / 1000))
            + max(0, save.TowerInfo[5] - 1)
            * CustomLists.TowerInfo[5 = WorkbenchStuff][2] / 100
        )
    )
    * CustomLists.TowerInfo[floor(t)][6]
    * (save.TowerInfo[floor(t)] + 1)
)
```

**Reads:** `CustomLists`, `TowerInfo`  
