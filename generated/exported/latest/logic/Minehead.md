# Minehead

36 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [BaseDMG](#basedmg)
- [BlocksTotal](#blockstotal)
- [BluecrownMulti](#bluecrownmulti)
- [BluecrownOdds](#bluecrownodds)
- [BonusDMGperTilePCT](#bonusdmgpertilepct)
- [BonusQTY](#bonusqty)
- [Button_Bonuses](#button_bonuses)
- [Button_BonusMULTI](#button_bonusmulti)
- [Button_BonusPerTime](#button_bonuspertime)
- [Button_REQ](#button_req)
- [Button_Task](#button_task)
- [Button_uHave](#button_uhave)
- [CanWeBuyUpg](#canwebuyupg)
- [CurrencyGain](#currencygain)
- [CurrentOutgoingDMG](#currentoutgoingdmg)
- [DailyTries](#dailytries)
- [FlagsTotal](#flagstotal)
- [Glimbo_CanAfford](#glimbo_canafford)
- [Glimbo_Cost](#glimbo_cost)
- [GlimboDRmulti](#glimbodrmulti)
- [GlimboTotalTrades](#glimbototaltrades)
- [GoldTilesTotal](#goldtilestotal)
- [InstaRevealsTotal](#instarevealstotal)
- [JackpotOdds](#jackpotodds)
- [JackpotTiles](#jackpottiles)
- [MaxHP_Opp](#maxhp_opp)
- [MaxHP_You](#maxhp_you)
- [MineheadID](#mineheadid)
- [Mines_Opp](#mines_opp)
- [Tiles_RowCol](#tiles_rowcol)
- [Tiles_XY](#tiles_xy)
- [TotalTiles](#totaltiles)
- [UpgCost](#upgcost)
- [UpgLvREQ](#upglvreq)
- [UpgradeQTY](#upgradeqty)
- [WepPowDmgPCT](#weppowdmgpct)

---

### BaseDMG

```python
(
    1
    + Minehead("UpgradeQTY", 0, 0)
    + Minehead("UpgradeQTY", 7, 0)
    + Minehead("UpgradeQTY", 25, 0)
    + Thingies("DancingCoralBonus", 5, 0)
)
    * (
        1
        + (
            Minehead("UpgradeQTY", 4, 0)
            + Minehead("UpgradeQTY", 21, 0)
            + Minehead("UpgradeQTY", 27, 0)
        ) / 100
    )
    * (1 + ResearchStuff("Grid_Bonus", 167, 0) / 100)
    * (1 + 50 * save.Sailing[3][38] / 100)
    * (1 + Thingies("LegendPTS_bonus", 40, 0) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 9, 0) / 100)
```

**Uses:** `JellyOperation`, `Minehead`, `ResearchStuff`, `Thingies`  
**Reads:** `Sailing`  

### BlocksTotal

```python
Minehead("UpgradeQTY", 10, 0)
```

**Uses:** `Minehead`  

### BluecrownMulti

```python
1.5 + Minehead("UpgradeQTY", 14, 0) / 100
```

**Uses:** `Minehead`  

### BluecrownOdds

```python
if Minehead("UpgradeQTY", 14, 0) == 0 then 0
    else min(0.1, 0.06666666666666667 * (1 + Minehead("UpgradeQTY", 15, 0) / 100))
```

**Uses:** `Minehead`  

### BonusDMGperTilePCT

```python
Minehead("UpgradeQTY", 9, 0) + ResearchStuff("Grid_Bonus", 146, 0)
```

**Uses:** `Minehead`, `ResearchStuff`  

### BonusQTY

**Inputs:** `t`, `i`

```python
if save.Research[7][4] > t or i == 99
    then CustomLists.Research[20 = BonusQTY][floor(t)] else 0
```

**Reads:** `CustomLists`, `Research`  

### Button_Bonuses

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
if cache.DNSM.Button_Bonsuz is not set or i == -1:
    s = []
    cache.DNSM.Button_Bonsuz = s
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    cache.DNSM.Button_Bonsuz.push(0)
    for s in range(floor(save.OptionsListAccount[594])):
        cache.DNSM.Button_Bonsuz[round(floor(s
          / 5) - 9 * floor(floor(s / 5)
          / 9))] += Minehead("Button_BonusPerTime", floor(s
          / 5) - 9 * floor(floor(s / 5)
          / 9), 0)
            * Minehead("Button_BonusMULTI", 0, 0)
return cache.DNSM.Button_Bonsuz[floor(t)]
```

**Uses:** `Minehead`, `push`  
**Reads:** `DNSM`, `OptionsListAccount`  

### Button_BonusMULTI

```python
(1 + Companions(147 = Mantaray) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 125, 0) / 100)
```

**Uses:** `Companions`, `ResearchStuff`  

### Button_BonusPerTime

**Inputs:** `t`

```python
"2 3 2 2 4 5 4 25 5".split(" ")[floor(t)]
```

**Uses:** `split`  

### Button_REQ

```python
ButtonTasks_entry2 = CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3]
ButtonTasks_entry = CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1]
return if "linear" == CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][2]
    then ceil(ButtonTasks_entry + save.OptionsListAccount[594] * ButtonTasks_entry2)
    else if "step" == CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][2]
    then ceil(ButtonTasks_entry + save.OptionsListAccount[594]
      / ButtonTasks_entry2) else ButtonTasks_entry
    * pow(ButtonTasks_entry2, save.OptionsListAccount[594])
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### Button_Task

```python
round(
    CustomLists.Research[39 = Button_Task][round(save.OptionsListAccount[594]
      - 100 * floor(save.OptionsListAccount[594] / 100))]
    - len(CustomLists.ButtonTasks)
    * floor(
        CustomLists.Research[39 = Button_Task][round(save.OptionsListAccount[594]
          - 100 * floor(save.OptionsListAccount[594] / 100))]
        / len(CustomLists.ButtonTasks)
    )
)
```

**Reads:** `CustomLists`, `OptionsListAccount`  

### Button_uHave

**Inputs:** `t`

```python
if t == 0:
    return TotalStats("STR")
elif t == 1:
    return TotalStats("AGI")
elif t == 2:
    return TotalStats("WIS")
elif t == 3:
    return TotalStats("LUK")
elif t == 4:
    return save.OptionsListAccount[330 = Grimoire femur bones]
elif t == 5:
    return save.OptionsListAccount[358 = Compass moondust]
elif t == 6:
    return save.OptionsListAccount[390]
elif t == 7:
    return save.OptionsListAccount[391]
elif t == 8:
    return save.StatueLevels[29 = DRAGON][0]
elif t == 9:
    return save.StatueLevels[2 = MINING][0]
elif t == 10:
    return save.StatueLevels[6 = LUMBERBOB][0]
elif t == 11:
    return save.StatueLevels[8 = OCEANMAN][0]
elif t == 12:
    return save.StatueLevels[9 = OL RELIABLE][0]
elif t == 13:
    return save.StatueLevels[15 = BOX][0]
elif t == 14:
    return save.StatueLevels[16 = TWOSOUL][0]
elif t == 15:
    return ExpMulti(0)
elif t == 16:
    return TotalStats("Drop_Rarity")
elif t == 17:
    return save.StampLevel[2][2]
elif t == 18:
    return save.CauldronInfo[0][0]
elif t == 19:
    return save.CauldronInfo[1][0]
elif t == 20:
    return save.CauldronInfo[2][0]
elif t == 21:
    return save.PixelHelperActor[8].ActorEvents_481._GenINFO[12][0]
elif t == 22:
    return if "Copper" in save.Printer
        then save.Printer[round(save.Printer.indexOf("Copper") + 1)] else 0
elif t == 23:
    return save.OptionsListAccount[253]
elif t == 24:
    return save.TotemInfo[0][0] + (save.TotemInfo[0][1]
      + (save.TotemInfo[0][2] + (save.TotemInfo[0][3]
      + (save.TotemInfo[0][4] + (save.TotemInfo[0][5] + (save.TotemInfo[0][6] + save.TotemInfo[0][7]))))))
elif t == 25:
    return save.PetsStored[0][2]
elif t == 26:
    return PetStuff("TotalTrekkingHR", "0", 5, 0)
elif t == 27:
    return save.Ribbon[92]
elif t == 28:
    return save.Meals[0][56]
elif t == 29:
    return save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
elif t == 30:
    return save.Lv0[12]
elif t == 31:
    return save.Lv0[17]
elif t == 32:
    return save.Lv0[19]
elif t == 33:
    return save.Lv0[1]
elif t == 34:
    return save.Lv0[3]
elif t == 35:
    return save.Lv0[14]
elif t == 36:
    return save.Divinity[24]
elif t == 37:
    return save.Sailing[1][0]
elif t == 38:
    return Sailing("BoatArtiMulti", 0, 0)
elif t == 39:
    return save.Gaming[0]
elif t == 40:
    return save.GamingSprout[28][1]
elif t == 41:
    return GamingStatType("PaletteLuck", 0, 0)
elif t == 42:
    return len(save.Cards[1])
elif t == 43:
    return save.Summon[2][0]
elif t == 44:
    return save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9]
elif t == 45:
    return FarmingStuffs("BeanTradeQTY", 0, 0)
elif t == 46:
    return save.Ninja[102][1]
elif t == 47:
    return max(0, 100 * (cache.DNSM.GfoodBonusMULTI - 1))
elif t == 48:
    return round(len(save.FarmCrop))
elif t == 49:
    return DamageDealed("Max")
elif t == 50:
    return Spelunk("POW_base", 0, 0)
        * Spelunk("POW_multi", 0, 0)
elif t == 51:
    return save.Spelunk[1][4]
elif t == 52:
    return save.Money
elif t == 53:
    return save.OptionsListAccount[369 = Emperor kills] + 1
elif t == 54:
    return save.Sushi[4][3]
elif t == 55:
    return save.OptionsListAccount[267]
elif t == 56:
    return save.Bubba[0][0]
elif t == 57 or t == 58 or t == 59:
    return 1
else:
    return 0
```

**Uses:** `DamageDealed`, `ExpMulti`, `FarmingStuffs`, `GamingStatType`, `PetStuff`, `Sailing`, `Spelunk`, `TotalStats`, `indexOf`  
**Reads:** `Bubba`, `Cards`, `CauldronInfo`, `DNSM`, `Divinity`, `FarmCrop`, `Gaming`, `GamingSprout`, `Lv0`, `Meals`, `Money`, `Ninja`, `OptionsListAccount`, `PetsStored`, `PixelHelperActor`, `Printer`, `Ribbon`, `Sailing`, `Spelunk`, `StampLevel`, `StatueLevels`, `Summon`, `Sushi`, `TotemInfo`  

**Follows on to:** [AGI](TotalStats.md#agi), [Drop_Rarity](TotalStats.md#drop_rarity), [LUK](TotalStats.md#luk), [Max](DamageDealed.md#max), [STR](TotalStats.md#str), [WIS](TotalStats.md#wis)

**Engine residue:** `engine-behavior`, `index-search`

### CanWeBuyUpg

**Inputs:** `t`

```python
if save.Research[7][5] >= Minehead("UpgCost", t, 0)
    and (
        save.Research[8][floor(t)] < CustomLists.MineheadUPG[floor(t)][1]
        or CustomLists.MineheadUPG[floor(t)][1] > 998
    ) then 1 else 0
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`, `Research`  

### CurrencyGain

```python
ResearchStuff("Grid_Bonus", 129, 0)
    * (1 + 100 * Summoning("EventShopOwned", 44, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 148, 0) / 100)
    * max(1, RoyalG("OutpostROGbon", 3, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 12, 0) / 100)
    * (1 + OreMunch("UpgBonus", 2, 4) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 8, 0) / 100)
    * (1 + Thingies("Have_ban_j", 0, 0))
    * (1 + 10 * save.Tasks[2][6][4] / 100)
    * max(
        1,
        min(2, Companions(143 = Boomy Mine))
        + CompLV2(143)
    )
    * min(3, 1 + Minehead("BonusQTY", 6, 0) / 100)
    * (
        1
        + (
            Minehead("UpgradeQTY", 5, 0)
            + Minehead("UpgradeQTY", 22, 0)
            + Minehead("UpgradeQTY", 28, 0) * getLOG(save.Research[7][6])
            + Thingies("DancingCoralBonus", 5, 0)
        ) / 100
    )
    * (1 + Minehead("Button_Bonuses", 1, 0) / 100)
    * (1 + ArcadeBonus(62 = }x Minehead Currency) / 100)
    * (1 + AtomCollider("AtomBonuses", 13, 0) / 100)
    * (1 + Thingies("LegendPTS_bonus", 40, 0) / 100)
    * (
        1
        + (
            ResearchStuff("Grid_Bonus", 147, 0)
            + ResearchStuff("Grid_Bonus", 166, 0)
            + cache.DNSM.MealBonusesS.MineCurr
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `CompLV2`, `Companions`, `JellyOperation`, `Minehead`, `OreMunch`, `ResearchStuff`, `RoyalG`, `Summoning`, `SushiStuff`, `Thingies`, `getLOG`  
**Reads:** `DNSM`, `Research`, `Tasks`  

### CurrentOutgoingDMG

```python
cache.DNSM.Mine_DMG_DN1 = 0
cache.DNSM.Mine_DMG_DN2 = 1
cache.DNSM.Mine_DMG_DN3 = 0
for index in range(72):
    if save.PixelHelperActor[27].ActorEvents_741._GenINFO[33][index] == 1:
        if save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 1
            and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 10:
            e = cache.DNSM
            e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
              + save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index]
        elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 10
            and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 19:
            cache.DNSM.Mine_DMG_DN1 += (save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index]
              + 1)
        elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] == 19:
            cache.DNSM.Mine_DMG_DN1 += -1
        elif save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] >= 20
            and save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index] < 29:
            cache.DNSM.Mine_DMG_DN2 *= "1.2 1.4 1.6 2.0 3 4 5 6 7 8 1 1 1 1".split(" ")[round(save.PixelHelperActor[27].ActorEvents_741._GenINFO[32][index]
              - 20)]
        cache.DNSM.Mine_DMG_DN3 += 1
e = cache.DNSM
e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
    * Minehead("BaseDMG", 0, 0)
e = cache.DNSM
e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
    * cache.DNSM.Mine_DMG_DN2
e = cache.DNSM
e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
    * (1 + save.PixelHelperActor[27].ActorEvents_741._GenINFO[39] / 100)
e = cache.DNSM
e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
    * (
        1
        + cache.DNSM.Mine_DMG_DN3
        * Minehead("BonusDMGperTilePCT", 0, 0) / 100
    )
e = cache.DNSM
e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
    * pow(
        Minehead("BluecrownMulti", 0, 0),
        save.PixelHelperActor[27].ActorEvents_741._GenINFO[50]
    )
if save.PixelHelperActor[27].ActorEvents_741._GenINFO[30] <= 1:
    e = cache.DNSM
    e.Mine_DMG_DN1 = cache.DNSM.Mine_DMG_DN1
        * (1 + Minehead("UpgradeQTY", 11, 0) / 100)
return cache.DNSM.Mine_DMG_DN1
```

**Uses:** `Minehead`, `split`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### DailyTries

```python
round(3 + ResearchStuff("Grid_Bonus", 147, 1))
```

**Uses:** `ResearchStuff`  

### FlagsTotal

```python
round(Minehead("UpgradeQTY", 20, 0))
```

**Uses:** `Minehead`  

### Glimbo_CanAfford

**Inputs:** `t`

```python
if save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[str(CustomLists.Research[27 = Glimbo_CanAfford][floor(t)])] >= Minehead("Glimbo_Cost", t, 0) then 1 else 0
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Glimbo_Cost

**Inputs:** `t`

```python
Summoning_value = max(0.1, 1 - 25 * Summoning("EventShopOwned", 38, 0) / 100)
Research_entry = save.Research[12][floor(t)]
return if (1 + Research_entry + 1.5 * Research_entry)
    * pow(CustomLists.Research[28 = Glimbo_Cost][floor(t)], Research_entry)
    * Summoning_value < 1000000000
    then floor(max(1, (1 + Research_entry + 1.5 * Research_entry)
      * pow(CustomLists.Research[28 = Glimbo_Cost][floor(t)], Research_entry)
      * Summoning_value * max(0.2, 1 - Companions(57 = Dreadnaught Captain) / 100))) else (1
      + Research_entry + 1.5 * Research_entry)
    * pow(CustomLists.Research[28 = Glimbo_Cost][floor(t)], Research_entry)
      * Summoning_value
    * max(0.01, 1 - Companions(57 = Dreadnaught Captain) / 100)
```

**Uses:** `Companions`, `Summoning`  
**Reads:** `CustomLists`, `Research`  

### GlimboDRmulti

```python
if ResearchStuff("Grid_Bonus", 168, 0) >= 1
    then 1 + ResearchStuff("Grid_Bonus", 168, 2) / 100 else 1
```

**Uses:** `ResearchStuff`  

### GlimboTotalTrades

**Inputs:** `t`

```python
if cache.DNSM.GlimboTOT is not set or t == -1:
    cache.DNSM.GlimboTOT = 0
    for index in range(len(save.Research[12])):
        cache.DNSM.GlimboTOT = round(
            cache.DNSM.GlimboTOT
            + save.Research[12][index]
        )
return round(cache.DNSM.GlimboTOT)
```

**Reads:** `DNSM`, `Research`  

### GoldTilesTotal

```python
round(
    Minehead("UpgradeQTY", 8, 0)
    + JellyOperation("RoG_BonusQTY", 45, 0)
)
```

**Uses:** `JellyOperation`, `Minehead`  

### InstaRevealsTotal

```python
round(Minehead("UpgradeQTY", 16, 0))
```

**Uses:** `Minehead`  

### JackpotOdds

```python
if Minehead("UpgradeQTY", 23, 0) == 0 then 0 else 0.01
    * (1 + Minehead("UpgradeQTY", 23, 0) / 100)
```

**Uses:** `Minehead`  

### JackpotTiles

```python
round(3 + Minehead("UpgradeQTY", 24, 0))
```

**Uses:** `Minehead`  

### MaxHP_Opp

**Inputs:** `t`

```python
(5 + (2 * t + pow(t, 2))) * pow(1.8, t)
  * pow(1.85, floor(max(0, t - 4) / 3))
  * pow(4, floor(max(0, t - 5) / 7))
  * pow(max(1, FirebaseStorage.getServerVarLoad("A_MineHP")), max(0, t - 9))
```

### MaxHP_You

```python
round(3 + Minehead("UpgradeQTY", 6, 0))
```

**Uses:** `Minehead`  

### MineheadID

**Inputs:** `t`

```python
CustomLists.Research[10 = MineheadID][floor(t)]
```

**Reads:** `CustomLists`  

### Mines_Opp

**Inputs:** `t`

```python
round(min(40, max(1, 1 - (min(1, GamingStatType("SuperBitType", 66, 0)) + (min(1, Dreamstuff("CloudBonus", 41)) + (Ninja("EmporiumBonus", 45, 0) + min(3, ceil(save.Spelunk[18][40] / 2)))))
  + (floor(t / 3) + (floor(t / 7) + (floor(t / 13) + min(1, floor(t / 15)) + floor(t / 17)))))))
```

**Uses:** `Dreamstuff`, `GamingStatType`, `Ninja`  
**Reads:** `Spelunk`  

### Tiles_RowCol

**Inputs:** `t`

```python
str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[floor(t)]
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Research`  

### Tiles_XY

**Inputs:** `t`, `i`

```python
if i == 0
    then round(
        483 - 29
        * Minehead("Tiles_RowCol", i, 0) + 58
        * (
            t
            - floor(t / Minehead("Tiles_RowCol", 0, 0))
            * Minehead("Tiles_RowCol", 0, 0)
        )
    )
    else round(
        271 - 30
        * Minehead("Tiles_RowCol", i, 0) + 60
        * floor(t / Minehead("Tiles_RowCol", 0, 0))
    )
```

**Uses:** `Minehead`  

### TotalTiles

```python
str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[0]
    * str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[1]
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Research`  

### UpgCost

**Inputs:** `t`

```python
(5 + t + pow(max(0, t - 2), 1.3)) * pow(2, max(0, t - 4))
    * pow(max(1, FirebaseStorage.getServerVarLoad("A_MineCost")), max(0, t - 9))
    * (1 / (1 + Minehead("UpgradeQTY", 26, 0) / 100))
    * max(
        0.1, 1
        - max(
            SushiStuff("RoG_BonusQTY", 1, 0),
            SushiStuff("RoG_BonusQTY", 16, 0)
        ) / 100
    )
    * pow(
        CustomLists.MineheadUPG[floor(t)][2],
        save.Research[8][floor(t)]
    )
```

**Uses:** `Minehead`, `SushiStuff`  
**Reads:** `CustomLists`, `Research`  

### UpgLvREQ

**Inputs:** `t`

```python
1 + (3 * t + (floor(t / 3) + floor(t / 11)))
```

### UpgradeQTY

**Inputs:** `t`

```python
if round(t) in save.Spelunk[51] then 2
    * CustomLists.MineheadUPG[floor(t)][3]
    * save.Research[8][floor(t)]
    else CustomLists.MineheadUPG[floor(t)][3]
    * save.Research[8][floor(t)]
```

**Reads:** `CustomLists`, `Research`, `Spelunk`  

### WepPowDmgPCT

```python
Minehead("BonusQTY", 4, 0)
    * (
        save.ItemDefinitionsGET[str(save.EquipmentOrder[0][1])].Weapon_Power
        + save.EquipmentMap[0][1].Weapon_Power
    )
```

**Uses:** `Minehead`  
**Reads:** `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`  
