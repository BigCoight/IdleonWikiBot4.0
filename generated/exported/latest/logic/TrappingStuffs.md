# TrappingStuffs

16 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BaseQTY](#baseqty)
- [CollectAllPCT](#collectallpct)
- [CollectAllPCTexp](#collectallpctexp)
- [CurrentMapADJ](#currentmapadj)
- [EfficiencyBonusQTY](#efficiencybonusqty)
- [MapNumToListNum](#mapnumtolistnum)
- [NumOfTrapsPlaceable](#numoftrapsplaceable)
- [RareBonusOnOpen](#rarebonusonopen)
- [RareBonusOnOpenMULTI](#rarebonusonopenmulti)
- [TotalEXP](#totalexp)
- [TotalQTY](#totalqty)
- [TotalRareChance](#totalrarechance)
- [TrapEXPBonus](#trapexpbonus)
- [TrapMGbonus](#trapmgbonus)
- [TrapQtyBonus](#trapqtybonus)
- [TrapRareBonus](#traprarebonus)

---

### BaseQTY

```python
cache.DNSM.TrappoLotHdn = 0
for index in range(10):
    cache.DNSM.TrappoLotHdn += max(0, save.QuestComplete["Lord_of_the_Hunt"
      + round(index + 2)])
return floor(
    10
    + (
        save.TowerInfo[6]
        + cache.DNSM.TrappoLotHdn
    )
    + cache.DNSM.AlchVials.CritterBASED
    + cache.DNSM.StarSigns.pctCritter
    + (
        TrappingStuffs("TrapMGbonus", 4)
        + TrappingStuffs("TrapMGbonus", 7)
    )
    + (
        cache.DNSM.BoxRewards["16c"]
        + Bubbastuff("BubbaRoG_Bonuses", 2, 0)
    ) / 10
    + Breeding("ShinyBonusS", "Nah", 23, -1)
    + min(20, FarmingStuffs("CropSCbonus", 6, 0))
    + Windwalker("CompassBonus", 42, 0)
)
```

**Uses:** `Breeding`, `Bubbastuff`, `FarmingStuffs`, `TrappingStuffs`, `Windwalker`  
**Reads:** `DNSM`, `QuestComplete`, `TowerInfo`  

### CollectAllPCT

```python
cache.DNSM.TrappingDNcm = 0
if Talent(1, 310 = EAGLE EYE) > 0:
    return max(
        50, Talent(1, 310 = EAGLE EYE)
        + cache.DNSM.AlchVials.TrapOvision
        + Windwalker("CompassBonus", 42, 0)
        + AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363]
        + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0)
        + GamingStatType("PaletteBonus", 12, 0)
    )
for index in range(len(save.GetPlayersUsernames)):
    cache.DNSM.TrappingDNcm = max(
        50,
        max(
            cache.DNSM.TrappingDNcm, getbonus2(
                1, 310, index
            )
            + cache.DNSM.AlchVials.TrapOvision
            + Windwalker("CompassBonus", 42, 0)
            + AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363]
            + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0)
            + GamingStatType("PaletteBonus", 12, 0)
        )
    )
return cache.DNSM.TrappingDNcm
```

**Uses:** `AtomCollider`, `GamingStatType`, `GetSetBonus`, `Talent`, `Windwalker`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`, `OptionsListAccount`  

### CollectAllPCTexp

```python
cache.DNSM.TrappingDNcm = 0
if min(Talent(2, 310 = EAGLE EYE), 99) > 0:
    return max(40, min(Talent(2, 310 = EAGLE EYE), 99))
for index in range(len(save.GetPlayersUsernames)):
    cache.DNSM.TrappingDNcm = max(
        40,
        max(
            cache.DNSM.TrappingDNcm,
            min(getbonus2(2, 310, index), 99)
        )
    )
return cache.DNSM.TrappingDNcm
```

**Uses:** `Talent`, `getbonus2`  
**Reads:** `DNSM`, `GetPlayersUsernames`  

### CurrentMapADJ

```python
if save.PixelHelperActor[7].ActorEvents_340._GenINFO[78] == -1
    then save.CurrentMap
    else CustomLists.TrappingInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[78])][0]
```

**Reads:** `CurrentMap`, `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### EfficiencyBonusQTY

**Inputs:** `t`

```python
if skillstats2("TrappingEfficiency") >= CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", t))][4]
    then floor(
        100
        * pow(
            skillstats2("TrappingEfficiency")
            / (
                10
                * CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", t))][4]
            ), 0.25
        )
    ) else 0
```

**Uses:** `TrappingStuffs`, `skillstats2`  
**Reads:** `CustomLists`  

**Follows on to:** [TrappingEfficiency](skillstats2.md#trappingefficiency)

### MapNumToListNum

**Inputs:** `t`

```python
cache.DNSM.TrappingDNcm = 0
for index in range(len(CustomLists.TrappingInfo)):
    if t == CustomLists.TrappingInfo[index][0]:
        cache.DNSM.TrappingDNcm = index
        break
return floor(cache.DNSM.TrappingDNcm)
```

**Reads:** `CustomLists`, `DNSM`  

### NumOfTrapsPlaceable

**Inputs:** `t` (read, then reused as a counter)

```python
if t == -33
    then if save.CauldronInfo[1][11] > 0.5
    then min(1, ceil(save.CauldronInfo[1][11] / 1000)) else 0
    else if save.CauldronInfo[1][11] > 0.5
    then (
        t = save.ItemDefinitionsGET,
        e = str(save.EquipmentOrder[1][4]), 1 + t[e].ID
    )
    else (
        t = save.ItemDefinitionsGET,
        e = str(save.EquipmentOrder[1][4]), t[e].ID
    )
```

**Reads:** `CauldronInfo`, `EquipmentOrder`, `ItemDefinitionsGET`  

### RareBonusOnOpen

```python
TotalFoodBonuses("TrappingSpeedBoosts")
  + (CardBonus(53 = +{% Shiny Critter Chance)
  + (TrappingStuffs("TrapMGbonus", 2)
  + TrappingStuffs("TrapMGbonus", 5)
  + ArcadeBonus(13 = +{% Shiny Chance)))
```

**Uses:** `ArcadeBonus`, `CardBonus`, `TotalFoodBonuses`, `TrappingStuffs`  

### RareBonusOnOpenMULTI

```python
(1 + Summoning2("MeritocBonusz", 4, 0) / 100)
    * (1 + MenagerieStuff("BoostQTY", 13, 0) / 100)
```

**Uses:** `MenagerieStuff`, `Summoning2`  

### TotalEXP

```python
(TrappingStuffs("BaseQTY", 1) + 0.01)
    * (TrappingStuffs("TrapEXPBonus", 0) + 0.01)
    * CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", TrappingStuffs("CurrentMapADJ", save.CurrentMap)))][5]
    * skillstats2("TrappingEXPmulti")
```

**Uses:** `TrappingStuffs`, `skillstats2`  
**Reads:** `CurrentMap`, `CustomLists`  

**Follows on to:** [TrappingEXPmulti](skillstats2.md#trappingexpmulti)

### TotalQTY

```python
if (1 + MealBonus("Critter") / 100)
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(23 = }x Trapping Critters) / 100)
    * (1 + Summoning("VaultUpgBonus", 50, 0) / 100)
    * TrappingStuffs("BaseQTY", 1)
    * (
        1
        + TrappingStuffs(
            "EfficiencyBonusQTY",
            TrappingStuffs(
                "CurrentMapADJ",
                save.CurrentMap
            )
        ) / 100
    )
    * TrappingStuffs("TrapQtyBonus", 0) > 1000000
    then (1 + MealBonus("Critter") / 100)
    * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
    * (1 + ArcadeBonus(23 = }x Trapping Critters) / 100)
    * (1 + Summoning("VaultUpgBonus", 50, 0) / 100)
    * TrappingStuffs("BaseQTY", 1)
    * (
        1
        + TrappingStuffs(
            "EfficiencyBonusQTY",
            TrappingStuffs(
                "CurrentMapADJ",
                save.CurrentMap
            )
        ) / 100
    )
    * TrappingStuffs("TrapQtyBonus", 0)
    else floor(
        (1 + MealBonus("Critter") / 100)
        * (1 + TalentCalc(57 = SPECIES EPOCH) / 100)
        * (1 + ArcadeBonus(23 = }x Trapping Critters) / 100)
        * (1 + Summoning("VaultUpgBonus", 50, 0) / 100)
        * TrappingStuffs("BaseQTY", 1)
        * (
            1
            + TrappingStuffs(
                "EfficiencyBonusQTY",
                TrappingStuffs(
                    "CurrentMapADJ",
                    save.CurrentMap
                )
            ) / 100
        )
        * TrappingStuffs("TrapQtyBonus", 0)
    )
```

**Uses:** `ArcadeBonus`, `MealBonus`, `Summoning`, `TalentCalc`, `TrappingStuffs`  
**Reads:** `CurrentMap`  

### TotalRareChance

```python
max(
    0.001,
    CustomLists.TrappingInfo[floor(TrappingStuffs("MapNumToListNum", TrappingStuffs("CurrentMapADJ", save.CurrentMap)))][6]
    * max(TrappingStuffs("TrapRareBonus", 0), 1)
    * (
        1
        + (
            StampBonus("ShinyChance") + 2
            * save.Tasks[1][2][5]
        ) / 100
    )
    * max(cache.DNSM.AlchBubbles.CritShiny, 1)
    * (
        1
        + (
            cache.DNSM.AlchVials.Shiny1
            + cache.DNSM.AlchVials.Shiny2
        ) / 100
    )
    * pow(
        max(1, Talent(1, 313 = REFLECTIVE EYESIGHT)), 1
        + floor(save.Lv0[7] / 10)
    )
)
```

**Uses:** `StampBonus`, `Talent`, `TrappingStuffs`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `Lv0`, `Tasks`  

### TrapEXPBonus

```python
if save.PixelHelperActor[7].ActorEvents_340._GenINFO[25] != -1
    and CustomLists.TrapBoxInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[33])][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[25])][3] == 0
    then floor(CustomLists.TrapBoxInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[33])][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[25])][2]) else 1
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TrapMGbonus

**Inputs:** `t`

```python
if save.OptionsListAccount[99] >= 25
    * (t + 1) then CustomLists.RANDOlist[59 = TrappingStuffs][floor(t)] else 0
```

**Reads:** `CustomLists`, `OptionsListAccount`  

### TrapQtyBonus

```python
if save.PixelHelperActor[7].ActorEvents_340._GenINFO[25] != -1
    then floor(CustomLists.TrapBoxInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[33])][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[25])][1]) else 1
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TrapRareBonus

```python
if save.PixelHelperActor[7].ActorEvents_340._GenINFO[25] != -1
    and CustomLists.TrapBoxInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[33])][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[25])][3] == 1
    then floor(CustomLists.TrapBoxInfo[floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[33])][floor(save.PixelHelperActor[7].ActorEvents_340._GenINFO[25])][2]) else 1
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
