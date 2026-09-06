# WorshipStuff

16 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [EfficiencyBonusQTY](#efficiencybonusqty)
- [ExpRewards](#exprewards)
- [isTowerUnlocked?](#istowerunlocked)
- [NewTowerCost](#newtowercost)
- [NextWaveCountdown](#nextwavecountdown)
- [PrayerCost](#prayercost)
- [SkullCurrency](#skullcurrency)
- [SkullPts](#skullpts)
- [SkullTypeHP](#skulltypehp)
- [SoulRewards](#soulrewards)
- [TotemHPtotal](#totemhptotal)
- [TowerCritDmg](#towercritdmg)
- [TrialType](#trialtype)
- [waveAdjustment](#waveadjustment)
- [waveAdjustmentTIER](#waveadjustmenttier)
- [WaveMultiplier](#wavemultiplier)

---

### EfficiencyBonusQTY

```python
if skillstats2("WorshipEfficiency") >= CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][7]
    then floor(
        100
        * pow(
            skillstats2("WorshipEfficiency")
            / (
                10
                * CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][7]
            ), 0.25
        )
    ) else 0
```

**Uses:** `WorshipStuff`, `skillstats2`  
**Reads:** `CurrentMap`, `CustomLists`  

**Follows on to:** [WorshipEfficiency](skillstats2.md#worshipefficiency)

### ExpRewards

```python
floor(
    15
    * pow(
        WorshipStuff(
            "TrialType",
            save.CurrentMap
        ) + 1, 2
    )
    * skillstats2("WorshipEXPmulti")
    * pow(WorshipStuff("WaveMultiplier", 0), 0.9)
)
```

**Uses:** `WorshipStuff`, `skillstats2`  
**Reads:** `CurrentMap`  

**Follows on to:** [WorshipEXPmulti](skillstats2.md#worshipexpmulti)

### isTowerUnlocked?

**Inputs:** `t`

```python
if save.TowerInfo[floor(9 + t)] >= 1 then 1 else 0
```

**Reads:** `TowerInfo`  

### NewTowerCost

**Inputs:** `t`

```python
floor(
    TowerStats("BaseTowerCost", t, 1)
    * ceil((len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56]) + 1) / 3) + 2
    * pow(
        1.3 + 0.03
        * len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56]),
        len(save.PixelHelperActor[7].ActorEvents_340._GenINFO[56])
    )
)
```

**Uses:** `TowerStats`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### NextWaveCountdown

**Inputs:** `t`

```python
if t % 10 == 0 and t != 0 then 9999 else if floor(t
  / 10) > 19 then 25 + 5 * floor((t - 10)
  / 10) else if t > 9 then 25 else if t > 4 then 20 else if t > 0.5 then 15 else 6
```

### PrayerCost

**Inputs:** `t`

```python
if save.PrayersUnlocked[floor(t)] < 6
    then round(
        CustomLists.PrayerInfo[floor(t)][6]
        * (1 + (4 + t / 25) * save.PrayersUnlocked[floor(t)])
    ) else if t == 9
    then round(min(2000000000, CustomLists.PrayerInfo[floor(t)][6]
      * (1 + (2 + t / 20) * save.PrayersUnlocked[floor(t)])
      * pow(1.3, save.PrayersUnlocked[floor(t)] - 5)))
    else round(min(2000000000, CustomLists.PrayerInfo[floor(t)][6]
      * (1 + (1 + t / 20) * save.PrayersUnlocked[floor(t)])
      * pow(1.12, save.PrayersUnlocked[floor(t)] - 5)))
```

**Reads:** `CustomLists`, `PrayersUnlocked`  

### SkullCurrency

**Inputs:** `t`

```python
if t >= 6
    then floor(
        (250 * pow(round(t - 6), 1.5)
          + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8]))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    ) else if t == 5
    then floor(
        (150 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8]))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    ) else if t == 4
    then floor(
        (70 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8]))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    ) else if t == 3
    then floor(
        (25 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] / 2))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    ) else if t == 2
    then round(
        (10 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] / 3))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    ) else if t == 1
    then round(
        (5 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] / 4))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    )
    else round(
        (2 + floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] / 5))
        * (1 + SaltLick(6 = +{% Points Earned during Worship Tower De…) / 100)
    )
```

**Uses:** `SaltLick`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### SkullPts

**Inputs:** `t`

```python
if t == 4 then 8 else if t == 3 then 5 else if t == 2 then 3 else if t == 1 then 2 else 1
```

### SkullTypeHP

**Inputs:** `t`

```python
if t > 500 then 4 else if t > 100 then 3 else if t > 20 then 2 else if t > 4 then 1 else 0
```

### SoulRewards

```python
floor(
    5
    * (1 + WorshipStuff("EfficiencyBonusQTY", 0) / 100)
    * WorshipStuff("WaveMultiplier", 0)
    * (
        1
        + (
            TotalFoodBonuses("WorshipSoulBoosts")
            + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0)
            + Bubbastuff("BubbaRoG_Bonuses", 3, 0)
        ) / 100
    )
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(24 = +{% Worship Souls) / 100)
    * (1 + Summoning("VaultUpgBonus", 50, 0) / 100)
)
```

**Uses:** `ArcadeBonus`, `Bubbastuff`, `GetSetBonus`, `Summoning`, `TalentCalc`, `TotalFoodBonuses`, `WorshipStuff`  

### TotemHPtotal

```python
5
    * GamingStatType("SuperBitType", 6, 0) + 10
    * GamingStatType("SuperBitType", 15, 0) + 5
```

**Uses:** `GamingStatType`  

### TowerCritDmg

```python
1.5
```

### TrialType

**Inputs:** `t`

```python
if save.CurrentMap == 100
    and save.PixelHelperActor[8].ActorEvents_481._GenINFO[57] != -1
    then save.PixelHelperActor[8].ActorEvents_481._GenINFO[57]
    else (if str(t) in CustomMaps.WorshipMapType then CustomMaps.WorshipMapType[str(t)] else 0)
```

**Reads:** `CurrentMap`, `CustomMaps`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### waveAdjustment

**Inputs:** `t`

```python
round(
    t
    - floor(
        max(
            t
            - (
                len(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))])
                - save.PixelHelperActor[7].ActorEvents_340._GenINFO[62]
            ), 0
        )
        / save.PixelHelperActor[7].ActorEvents_340._GenINFO[62]
    )
    * save.PixelHelperActor[7].ActorEvents_340._GenINFO[62]
)
```

**Uses:** `WorshipStuff`  
**Reads:** `CurrentMap`, `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### waveAdjustmentTIER

**Inputs:** `t`

```python
floor(
    max(
        t
        - (
            len(CustomLists.WorshipInfo[floor(WorshipStuff("TrialType", save.CurrentMap))])
            - save.PixelHelperActor[7].ActorEvents_340._GenINFO[62]
        ), 0
    )
    / save.PixelHelperActor[7].ActorEvents_340._GenINFO[62]
)
```

**Uses:** `WorshipStuff`  
**Reads:** `CurrentMap`, `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### WaveMultiplier

```python
if save.TotemInfo[0][floor(WorshipStuff("TrialType", save.CurrentMap))] == 0 then 0
    else pow(
        (
            5
            + save.TotemInfo[0][floor(WorshipStuff("TrialType", save.CurrentMap))]
        ) / 10, 2.6
    )
```

**Uses:** `WorshipStuff`  
**Reads:** `CurrentMap`, `TotemInfo`  
