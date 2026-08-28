# WorkbenchStuff

20 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CogBuildClaims](#cogbuildclaims)
- [CogBuildReq](#cogbuildreq)
- [CogBuildSpdBonus](#cogbuildspdbonus)
- [CogSlots](#cogslots)
- [ConstMasteryBonus](#constmasterybonus)
- [DeathNoteRank](#deathnoterank)
- [ExtraBuildSPDmulti](#extrabuildspdmulti)
- [ExtraFlaggyRatemulti](#extraflaggyratemulti)
- [ExtraMaxLvAtom](#extramaxlvatom)
- [FlagReq](#flagreq)
- [FlagSpeed](#flagspeed)
- [MultiKill_base](#multikill_base)
- [MultiKill_perTier](#multikill_pertier)
- [MultiKillTOTAL](#multikilltotal)
- [OverkillQTY](#overkillqty)
- [PlayerBuildSpd](#playerbuildspd)
- [PrayerMaxLv](#prayermaxlv)
- [TotalFlags](#totalflags)
- [TotalGildedBoostio](#totalgildedboostio)
- [TotalGildedSlots](#totalgildedslots)

---

### CogBuildClaims

**Inputs:** `t`

```
e = 0
cache.DNSM.ConstructDN1 = 0
for (e < 100 and (i = e++
save.TowerInfo[floor(62 + t)] >= WorkbenchStuff("CogBuildReq", t, i))):
    cache.DNSM.ConstructDN1 = i + 1
return cache.DNSM.ConstructDN1
```

**Uses:** `WorkbenchStuff`  
**Reads:** `DNSM`, `TowerInfo`  

**Engine residue:** `post-increment`, `uncounted-loop`

### CogBuildReq

**Inputs:** `t`, `i`

```
if i < 0 then 0 else CustomLists.RANDOlist[12 = CogBuildReq][floor(t)] * pow(2 + t, i)
```

**Reads:** `CustomLists`  

### CogBuildSpdBonus

```
if save.OptionsListAccount[406] == 5 and save.TowerInfo[62] < 120 then 900
    else 1 + (
        cache.DNSM.AlchBubbles.CogMakeSpd
        + cache.DNSM.AlchVials.CogSpd
        + min(8 * RunCodeOfTypeXforThingY("CardLv", "Boss3A"), 50)
    ) / 100
```

**Uses:** `RunCodeOfTypeXforThingY`  
**Reads:** `DNSM`, `OptionsListAccount`, `TowerInfo`  

### CogSlots

```
round(min(120, 23 + GetBribeBonus("16" = Taxidermied Cog Pouches)
  + (cache.DNSM.AlchVials.CogInv + 4 * save.GemItemsPurchased[116])))
```

**Uses:** `GetBribeBonus`  
**Reads:** `DNSM`, `GemItemsPurchased`  

### ConstMasteryBonus

**Inputs:** `t`

```
if save.Rift[0] < 40 or len(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO) < 113 then 0
    else if t == 0 then max(0, floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111]
      / 10))
    else if t == 1 then max(
        0, 2
        * floor(
            (
                n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111]
                - n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][2]
            ) / 10
        )
    )
    else if t == 2 then max(
        0, 5
        * floor(
            (
                n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111]
                - n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][4]
            ) / 10
        )
    )
    else if t == 3 and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][1] then 35
    else if t == 4 and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][3] or t == 5 and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][5] then 100
    else if t == 6 and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][6] then 30 else 0
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`, `Rift`  

**Engine residue:** `engine-behavior`, `engine-cast`

### DeathNoteRank

**Inputs:** `t`, `i`

```
if i == 7842 then if t < 100 then 0 else if t < 250 then 1 else if t < 1000 then 2 else if t < 5000 then 3 else if t < 25000 then 4 else if t < 100000 then 5 else if t < 1000000 then 7 else 10 else if t < 25000 then 0 else if t < 100000 then 1 else if t < 250000 then 2 else if t < 500000 then 3 else if t < 1000000 then 4 else if t < 5000000 then 5 else if t < 100000000 then 7 else if t > 1000000000 and RiftStuff("riftBonus", 3) == 1 then 20 else 10
```

**Uses:** `RiftStuff`  

### ExtraBuildSPDmulti

```
(1 + ResearchStuff("SmallCogBonusTOTAL", 1, 0) / 100)
    * (1 + Companions(157 = Mechanical Mouse) / 100)
    * max(1, RoyalG("OutpostROGbon", 0, 0))
```

**Uses:** `Companions`, `ResearchStuff`, `RoyalG`  

### ExtraFlaggyRatemulti

```
(1 + ResearchStuff("SmallCogBonusTOTAL", 0, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 89, 0) / 100)
    * (1 + 10 * RunCodeOfTypeXforThingY("CardLv", "w7b3") / 100)
```

**Uses:** `ResearchStuff`, `RunCodeOfTypeXforThingY`  

### ExtraMaxLvAtom

**Inputs:** `t`, `i`

```
if t == 50 then round(
    2 * save.Atoms[5]
    + WorkbenchStuff("ConstMasteryBonus", 6, 0)
    + 100 * Holes("GambitBonuses", 9, 0)
)
    else if t == 101 then WorkbenchStuff("ConstMasteryBonus", 4, 0)
    else if t == 100 then if i >= 18 and save.Spelunk[4][6] > i
      - 18 then round(WorkbenchStuff("ConstMasteryBonus", 5, 0)
      + 100 + SushiStuff("RoG_BonusQTY", 58, 0))
    else round(
        WorkbenchStuff("ConstMasteryBonus", 5, 0)
        + SushiStuff("RoG_BonusQTY", 58, 0)
    )
    else if t == 15 then WorkbenchStuff("ConstMasteryBonus", 3, 0) else 0
```

**Uses:** `Holes`, `SushiStuff`, `WorkbenchStuff`  
**Reads:** `Atoms`, `Spelunk`  

### FlagReq

**Inputs:** `t`

```
if t < 96 then 25 * CustomLists.FlagReqs[floor(t)] else 5000000
  * (1 + min(9, 9 * round(t - 96)) + max(0, 10 * round(t - 97)))
  * pow(4, round(t - 96))
```

**Reads:** `CustomLists`  

### FlagSpeed

```
if null != n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[12] then n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[12][2] else 0
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### MultiKill_base

```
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
if save.CurrentMap == 216 and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
    cache.DNSM.MKtzioDN2 = Holes2("Cglunko_MKbase", 0, 0)
return cache.DNSM.MKtzioDN2
```

**Uses:** `AchieveStatus`, `ArbitraryCode`, `EtcBonus`, `Holes2`, `SaltLick`, `StampBonus`, `Talent`, `indexOf`  
**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `Holes`, `TowerInfo`, `UserInfo`  

**Follows on to:** [StatueOnyxOwned](ArbitraryCode.md#statueonyxowned)

**Engine residue:** `index-search`

### MultiKill_perTier

**Inputs:** `i`

```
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
if save.CurrentMap == 216 and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
    cache.DNSM.MKtzioDN = Holes2("Cglunko_MKtier", 0, 0)
return cache.DNSM.MKtzioDN
```

**Uses:** `ArcadeBonus`, `Breeding`, `CardBonus`, `CardSetBonuses`, `EtcBonus`, `GetBuffBonuses`, `Holes`, `Holes2`, `Sailing`, `WorkbenchStuff`, `chipBonuses`, `getbonus2`, `indexOf`, `prayersReal`  
**Reads:** `CurrentMap`, `DNSM`, `GetPlayersUsernames`, `Holes`, `OptionsListAccount`, `UserInfo`  

**Engine residue:** `index-search`

### MultiKillTOTAL

```
floor(
    WorkbenchStuff("MultiKill_base", 0, 0)
    + RunCodeOfTypeXforThingY("OverkillStuffs", "2")
    * WorkbenchStuff("MultiKill_perTier", 0, 0)
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `WorkbenchStuff`  

### OverkillQTY

**Inputs:** `t` (read, then reused as a counter)

```
cache.DNSM.OKqtyZZdn1 = 0
if cache.DNSM.OKqtyZZ is set and t != -1:
    return cache.DNSM.OKqtyZZ[floor(t)]
s = []
cache.DNSM = s
cache.DNSM.OKqtyZZ = s
e = 0
for (e < 8):
    if (i = e++ == 7):
        Engine.engine.gameAttributes.DummyNumber5 = 0
        for s in range(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
            Engine.engine.gameAttributes.DummyNumber4 = save.Ninja[105][s]
            s = Engine.engine
            s.gameAttributes.DummyNumber5 = save.DummyNumber5 + WorkbenchStuff(
                "DeathNoteRank",
                save.DummyNumber4, 7842
            )
    else:
        cache.DNSM.OKqtyZZdn1 = i
        Engine.engine.gameAttributes.DummyNumber5 = 0
        for r in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)])):
            s = Engine.engine
            s.gameAttributes.DummyNumber3 = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)][r])
            Engine.engine.gameAttributes.DummyNumber4 = 0
            if save.DummyNumber3 >= 0:
                s = Engine.engine
                s.gameAttributes.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                  - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                _ = len(r = keys(save.PlayerDATABASE))
                o = 0
                for (o < _):
                    s = r[o++]
                    if save.UserInfo[0] != s:
                        Engine.engine.gameAttributes.DummyNumber4 = save.DummyNumber4
                          + (
                            CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                            - save.PlayerDATABASE[str(s)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                        )
            s = Engine.engine
            s.gameAttributes.DummyNumber5 = save.DummyNumber5 + WorkbenchStuff(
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

```
if (t >= 0):
    if (null != n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED):
        s = 3
            * pow(
                save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[8]
                  / 2 + 0.7, 1.6
            )
        r = 1 + save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[8]
            * cache.DNSM.AlchBubbles.Construction / 100
        _ = StampBonus("BuildProd")
        o = 1 + (
            _
            + 0.25 * save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].PostOfficeInfo[17][0]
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
        _ = (1 + Summoning("WinBonus", 13, 0) / 100)
            * (1 + GamingStatType("PaletteBonus", 25, 0) / 100)
            * (1 + cache.DNSM.AlchVials["6turtle"] / 100)
        return s * r * o * _
            * (
                1
                + ArbitraryCode5Inputs(
                    str(CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][2]),
                    CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][0],
                    CustomLists.TalentDescriptions[131 = PlayerBuildSpd][1][1],
                    save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].SkillLevels[131], 0, 0
                )
                * (
                    AtomCollider("AtomBonuses", 1, 0)
                    + getLOG(n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED.Refinery1)
                ) / 100
            )
    s = 3
        * pow(
            save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[8]
              / 2 + 0.7, 1.6
        )
    r = 1 + save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].Lv0[8]
        * cache.DNSM.AlchBubbles.Construction / 100
    _ = StampBonus("BuildProd")
    return s * r
        * (
            1
            + (
                _
                + 0.25 * save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].PostOfficeInfo[17][0]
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

**Uses:** `AchieveStatus`, `ArbitraryCode5Inputs`, `ArcadeBonus`, `AtomCollider`, `Bubbastuff`, `EtcBonus`, `GamingStatType`, `GuildBonuses`, `StampBonus`, `Summoning`, `WorkbenchStuff`, `__cast`, `getBehavior`, `getLOG`  
**Reads:** `CustomLists`, `DNSM`, `GetPlayersUsernames`, `PixelHelperActor`, `PlayerDATABASE`  

**Engine residue:** `engine-behavior`, `engine-cast`

### PrayerMaxLv

**Inputs:** `t`

```
CustomLists.PrayerInfo[floor(t)][9]
```

**Reads:** `CustomLists`  

### TotalFlags

```
4
```

### TotalGildedBoostio

```
(3 + AtomCollider("AtomBonuses", 6, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 33, 0) / 100)
```

**Uses:** `AtomCollider`, `Thingies`  

### TotalGildedSlots

```
round(min(8, min(1, Minehead("BonusQTY", 18, 0))
  + (ceil(MainframeBonus(103) / 5)
  + (min(save.Atoms[6], 1) + min(1, Thingies("LegendPTS_bonus", 33, 0)) + (Holes("GambitBonuses", 9, 0) + Summoning("EventShopOwned", 14, 0))))))
```

**Uses:** `Holes`, `MainframeBonus`, `Minehead`, `Summoning`, `Thingies`  
**Reads:** `Atoms`  
