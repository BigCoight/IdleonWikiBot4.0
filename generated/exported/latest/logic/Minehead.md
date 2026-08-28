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

```
(
    1
    + Minehead("UpgradeQTY", 0, 0)
    + Minehead("UpgradeQTY", 7, 0)
    + Minehead("UpgradeQTY", 25, 0)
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
```

**Uses:** `Minehead`, `ResearchStuff`  
**Reads:** `Sailing`  

### BlocksTotal

```
Minehead("UpgradeQTY", 10, 0)
```

**Uses:** `Minehead`  

### BluecrownMulti

```
1.5 + Minehead("UpgradeQTY", 14, 0) / 100
```

**Uses:** `Minehead`  

### BluecrownOdds

```
if Minehead("UpgradeQTY", 14, 0) == 0 then 0
    else min(0.1, 0.06666666666666667 * (1 + Minehead("UpgradeQTY", 15, 0) / 100))
```

**Uses:** `Minehead`  

### BonusDMGperTilePCT

```
Minehead("UpgradeQTY", 9, 0) + ResearchStuff("Grid_Bonus", 146, 0)
```

**Uses:** `Minehead`, `ResearchStuff`  

### BonusQTY

**Inputs:** `t`, `i`

```
if save.Research[7][4] > t or i == 99 then CustomLists.Research[20 = BonusQTY][floor(t)] else 0
```

**Reads:** `CustomLists`, `Research`  

### Button_Bonuses

**Inputs:** `t`, `i` (read, then reused as a counter)

```
if cache.DNSM.Button_Bonsuz is not set or i == -1:
    s = []
    cache.DNSM = s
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

```
(1 + Companions(147 = Mantaray) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 125, 0) / 100)
```

**Uses:** `Companions`, `ResearchStuff`  

### Button_BonusPerTime

**Inputs:** `t`

```
"2 3 2 2 4 5 4 25 5".split(" ")[floor(t)]
```

**Uses:** `split`  

### Button_REQ

```
if "linear" == CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][2] then ceil(CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1]
  + save.OptionsListAccount[594]
  * CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3])
    else if "step" == CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][2] then ceil(CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1]
      + save.OptionsListAccount[594]
      / CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3])
    else CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][1]
    * pow(
        CustomLists.ButtonTasks[floor(Minehead("Button_Task", 0, 0))][3],
        save.OptionsListAccount[594]
    )
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### Button_Task

```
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

```
if t == 0 then TotalStats("STR")
    else if t == 1 then TotalStats("AGI")
    else if t == 2 then TotalStats("WIS")
    else if t == 3 then TotalStats("LUK")
    else if t == 4 then save.OptionsListAccount[330]
    else if t == 5 then save.OptionsListAccount[358]
    else if t == 6 then save.OptionsListAccount[390]
    else if t == 7 then save.OptionsListAccount[391]
    else if t == 8 then save.StatueLevels[29][0]
    else if t == 9 then save.StatueLevels[2][0]
    else if t == 10 then save.StatueLevels[6][0]
    else if t == 11 then save.StatueLevels[8][0]
    else if t == 12 then save.StatueLevels[9][0]
    else if t == 13 then save.StatueLevels[15][0]
    else if t == 14 then save.StatueLevels[16][0]
    else if t == 15 then ExpMulti(0)
    else if t == 16 then TotalStats("Drop_Rarity")
    else if t == 17 then save.StampLevel[2][2]
    else if t == 18 then save.CauldronInfo[0][0]
    else if t == 19 then save.CauldronInfo[1][0]
    else if t == 20 then save.CauldronInfo[2][0]
    else if t == 21 then n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[12][0]
    else if t == 22 then if "Copper" in save.Printer then save.Printer[round(save.Printer.indexOf("Copper")
      + 1)] else 0
    else if t == 23 then save.OptionsListAccount[253]
    else if t == 24 then save.TotemInfo[0][0]
      + (save.TotemInfo[0][1] + (save.TotemInfo[0][2]
      + (save.TotemInfo[0][3] + (save.TotemInfo[0][4] + (save.TotemInfo[0][5] + (save.TotemInfo[0][6] + save.TotemInfo[0][7]))))))
    else if t == 25 then save.PetsStored[0][2]
    else if t == 26 then PetStuff("TotalTrekkingHR", "0", 5, 0)
    else if t == 27 then save.Ribbon[92]
    else if t == 28 then save.Meals[0][56]
    else if t == 29 then n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
    else if t == 30 then save.Lv0[12]
    else if t == 31 then save.Lv0[17]
    else if t == 32 then save.Lv0[19]
    else if t == 33 then save.Lv0[1]
    else if t == 34 then save.Lv0[3]
    else if t == 35 then save.Lv0[14]
    else if t == 36 then save.Divinity[24]
    else if t == 37 then save.Sailing[1][0]
    else if t == 38 then Sailing("BoatArtiMulti", 0, 0)
    else if t == 39 then save.Gaming[0]
    else if t == 40 then save.GamingSprout[28][1]
    else if t == 41 then GamingStatType("PaletteLuck", 0, 0)
    else if t == 42 then len(save.Cards[1])
    else if t == 43 then save.Summon[2][0]
    else if t == 44 then n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[143][9]
    else if t == 45 then FarmingStuffs("BeanTradeQTY", 0, 0)
    else if t == 46 then save.Ninja[102][1]
    else if t == 47 then max(0, 100 * (cache.DNSM.GfoodBonusMULTI - 1))
    else if t == 48 then round(len(save.FarmCrop))
    else if t == 49 then DamageDealed("Max")
    else if t == 50 then Spelunk("POW_base", 0, 0)
    * Spelunk("POW_multi", 0, 0)
    else if t == 51 then save.Spelunk[1][4]
    else if t == 52 then save.Money
    else if t == 53 then save.OptionsListAccount[369] + 1
    else if t == 54 then save.Sushi[4][3]
    else if t == 55 then save.OptionsListAccount[267]
    else if t == 56 then save.Bubba[0][0] else if t == 57 or t == 58 or t == 59 then 1 else 0
```

**Uses:** `DamageDealed`, `ExpMulti`, `FarmingStuffs`, `GamingStatType`, `PetStuff`, `Sailing`, `Spelunk`, `TotalStats`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `Bubba`, `Cards`, `CauldronInfo`, `DNSM`, `Divinity`, `FarmCrop`, `Gaming`, `GamingSprout`, `Lv0`, `Meals`, `Money`, `Ninja`, `OptionsListAccount`, `PetsStored`, `PixelHelperActor`, `Printer`, `Ribbon`, `Sailing`, `Spelunk`, `StampLevel`, `StatueLevels`, `Summon`, `Sushi`, `TotemInfo`  

**Follows on to:** [Max](DamageDealed.md#max)

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### CanWeBuyUpg

**Inputs:** `t`

```
if save.Research[7][5] >= Minehead("UpgCost", t, 0) and (save.Research[8][floor(t)] < CustomLists.MineheadUPG[floor(t)][1] or CustomLists.MineheadUPG[floor(t)][1] > 998) then 1 else 0
```

**Uses:** `Minehead`  
**Reads:** `CustomLists`, `Research`  

### CurrencyGain

```
ResearchStuff("Grid_Bonus", 129, 0)
    * (1 + 100 * Summoning("EventShopOwned", 44, 0) / 100)
    * (1 + ResearchStuff("Grid_Bonus", 148, 0) / 100)
    * max(1, RoyalG("OutpostROGbon", 3, 0))
    * (1 + SushiStuff("RoG_BonusQTY", 12, 0) / 100)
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
            + ArcadeBonus(62 = +{% Minehead Currency)
        ) / 100
    )
    * (1 + Minehead("Button_Bonuses", 1, 0) / 100)
    * (1 + AtomCollider("AtomBonuses", 13, 0) / 100)
    * (
        1
        + (
            ResearchStuff("Grid_Bonus", 147, 0)
            + ResearchStuff("Grid_Bonus", 166, 0)
            + cache.DNSM.MealBonusesS.MineCurr
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `AtomCollider`, `CompLV2`, `Companions`, `Minehead`, `ResearchStuff`, `RoyalG`, `Summoning`, `SushiStuff`, `getLOG`  
**Reads:** `DNSM`, `Research`  

### CurrentOutgoingDMG

```
cache.DNSM.Mine_DMG_DN1 = 0
cache.DNSM.Mine_DMG_DN2 = 1
cache.DNSM.Mine_DMG_DN3 = 0
for s in range(72):
    if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[33][s] == 1:
        if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 1 and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 10:
            cache.DNSM.Mine_DMG_DN1 += n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s]
        elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 10 and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 19:
            cache.DNSM.Mine_DMG_DN1 += (n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s]
              + 1)
        elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] == 19:
            cache.DNSM.Mine_DMG_DN1 += -1
        elif n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] >= 20 and n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s] < 29:
            cache.DNSM.Mine_DMG_DN2 *= "1.2 1.4 1.6 2.0 3 4 5 6 7 8 1 1 1 1".split(" ")[round(n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[32][s]
              - 20)]
        cache.DNSM.Mine_DMG_DN3 += 1
cache.DNSM.Mine_DMG_DN1 *= Minehead("BaseDMG", 0, 0)
cache.DNSM.Mine_DMG_DN1 *= cache.DNSM.Mine_DMG_DN2
cache.DNSM.Mine_DMG_DN1 *= (1 + n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[39]
  / 100)
cache.DNSM.Mine_DMG_DN1 *= (
    1
    + cache.DNSM.Mine_DMG_DN3
    * Minehead("BonusDMGperTilePCT", 0, 0) / 100
)
cache.DNSM.Mine_DMG_DN1 *= pow(
    Minehead("BluecrownMulti", 0, 0),
    n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[50]
)
if n.__cast(save.PixelHelperActor[27].behaviors.getBehavior("ActorEvents_741"), we)._GenINFO[30] <= 1:
    cache.DNSM.Mine_DMG_DN1 *= (1 + Minehead("UpgradeQTY", 11, 0) / 100)
return cache.DNSM.Mine_DMG_DN1
```

**Uses:** `Minehead`, `__cast`, `getBehavior`, `split`  
**Reads:** `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### DailyTries

```
round(3 + ResearchStuff("Grid_Bonus", 147, 1))
```

**Uses:** `ResearchStuff`  

### FlagsTotal

```
round(Minehead("UpgradeQTY", 20, 0))
```

**Uses:** `Minehead`  

### Glimbo_CanAfford

**Inputs:** `t`

```
if n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED[str(CustomLists.Research[27 = Glimbo_CanAfford][floor(t)])] >= Minehead("Glimbo_Cost", t, 0) then 1 else 0
```

**Uses:** `Minehead`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### Glimbo_Cost

**Inputs:** `t`

```
if (
    1
    + save.Research[12][floor(t)]
    + 1.5 * save.Research[12][floor(t)]
)
    * pow(
        CustomLists.Research[28 = Glimbo_Cost][floor(t)],
        save.Research[12][floor(t)]
    )
    * max(0.1, 1 - 25 * Summoning("EventShopOwned", 38, 0)
      / 100) < 1000000000 then floor(max(1, (1
      + save.Research[12][floor(t)]
      + 1.5 * save.Research[12][floor(t)])
      * pow(CustomLists.Research[28 = Glimbo_Cost][floor(t)], save.Research[12][floor(t)])
      * max(0.1, 1 - 25 * Summoning("EventShopOwned", 38, 0)
      / 100) * max(0.2, 1 - Companions(57 = Dreadnaught Captain)
      / 100)))
    else (
        1
        + save.Research[12][floor(t)]
        + 1.5 * save.Research[12][floor(t)]
    )
    * pow(
        CustomLists.Research[28 = Glimbo_Cost][floor(t)],
        save.Research[12][floor(t)]
    )
    * max(0.1, 1 - 25 * Summoning("EventShopOwned", 38, 0) / 100)
    * max(0.01, 1 - Companions(57 = Dreadnaught Captain) / 100)
```

**Uses:** `Companions`, `Summoning`  
**Reads:** `CustomLists`, `Research`  

### GlimboDRmulti

```
if ResearchStuff("Grid_Bonus", 168, 0) >= 1 then 1
  + ResearchStuff("Grid_Bonus", 168, 2)
  / 100 else 1
```

**Uses:** `ResearchStuff`  

### GlimboTotalTrades

**Inputs:** `t`

```
if cache.DNSM.GlimboTOT is not set or t == -1:
    cache.DNSM.GlimboTOT = 0
    for s in range(len(save.Research[12])):
        cache.DNSM.GlimboTOT = round(
            cache.DNSM.GlimboTOT
            + save.Research[12][s]
        )
return round(cache.DNSM.GlimboTOT)
```

**Reads:** `DNSM`, `Research`  

### GoldTilesTotal

```
Minehead("UpgradeQTY", 8, 0)
```

**Uses:** `Minehead`  

### InstaRevealsTotal

```
round(Minehead("UpgradeQTY", 16, 0))
```

**Uses:** `Minehead`  

### JackpotOdds

```
if Minehead("UpgradeQTY", 23, 0) == 0 then 0 else 0.01
    * (1 + Minehead("UpgradeQTY", 23, 0) / 100)
```

**Uses:** `Minehead`  

### JackpotTiles

```
round(3 + Minehead("UpgradeQTY", 24, 0))
```

**Uses:** `Minehead`  

### MaxHP_Opp

**Inputs:** `t`

```
(5 + (2 * t + pow(t, 2))) * pow(1.8, t)
  * pow(1.85, floor(max(0, t - 4) / 3))
  * pow(4, floor(max(0, t - 5) / 7))
  * pow(max(1, FirebaseStorage.getServerVarLoad("A_MineHP")), max(0, t - 9))
```

### MaxHP_You

```
round(3 + Minehead("UpgradeQTY", 6, 0))
```

**Uses:** `Minehead`  

### MineheadID

**Inputs:** `t`

```
CustomLists.Research[10 = MineheadID][floor(t)]
```

**Reads:** `CustomLists`  

### Mines_Opp

**Inputs:** `t`

```
round(min(40, max(1, 1 - (min(1, GamingStatType("SuperBitType", 66, 0)) + (min(1, Dreamstuff("CloudBonus", 41)) + Ninja("EmporiumBonus", 45, 0)))
  + (floor(t / 3) + (floor(t / 7) + (floor(t / 13) + min(1, floor(t / 15)) + floor(t / 17)))))))
```

**Uses:** `Dreamstuff`, `GamingStatType`, `Ninja`  

### Tiles_RowCol

**Inputs:** `t`

```
str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[floor(t)]
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Research`  

### Tiles_XY

**Inputs:** `t`, `i`

```
if i == 0 then round(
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

```
str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[0]
    * str(CustomLists.Research[9 = TotalTiles][floor(save.Research[8][2])]).split(",")[1]
```

**Uses:** `split`  
**Reads:** `CustomLists`, `Research`  

### UpgCost

**Inputs:** `t`

```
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

```
1 + (3 * t + (floor(t / 3) + floor(t / 11)))
```

### UpgradeQTY

**Inputs:** `t`

```
CustomLists.MineheadUPG[floor(t)][3]
    * save.Research[8][floor(t)]
```

**Reads:** `CustomLists`, `Research`  

### WepPowDmgPCT

```
Minehead("BonusQTY", 4, 0)
    * (
        save.ItemDefinitionsGET[str(save.EquipmentOrder[0][1])].Weapon_Power
        + save.EquipmentMap[0][1].Weapon_Power
    )
```

**Uses:** `Minehead`  
**Reads:** `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`  
