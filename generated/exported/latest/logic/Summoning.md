# Summoning

71 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AllMasterclassCostRedux](#allmasterclasscostredux)
- [AllMasterclassCostReduxPrefix](#allmasterclasscostreduxprefix)
- [AllMasterclassDropz](#allmasterclassdropz)
- [ArcadeGballsExtraPCT](#arcadegballsextrapct)
- [EndlessModifierID](#endlessmodifierid)
- [EndlessUnlocked](#endlessunlocked)
- [EventShopOwned](#eventshopowned)
- [First3MC_CostRedux](#first3mc_costredux)
- [Grimoire_ACC](#grimoire_acc)
- [Grimoire_CRITDMG](#grimoire_critdmg)
- [Grimoire_CRITPCT](#grimoire_critpct)
- [Grimoire_DEF](#grimoire_def)
- [Grimoire_DMG](#grimoire_dmg)
- [Grimoire_HP](#grimoire_hp)
- [Grimoire_MASTERY](#grimoire_mastery)
- [GrimoireBoneQTYbase](#grimoireboneqtybase)
- [GrimoireBonesDropDEC](#grimoirebonesdropdec)
- [GrimoireBoneType](#grimoirebonetype)
- [GrimoireUpgBonus](#grimoireupgbonus)
- [GrimoireUpgCost](#grimoireupgcost)
- [GrimoireUpgTotal](#grimoireupgtotal)
- [GrimoireUpgUNLOCKED](#grimoireupgunlocked)
- [GrimoireWraith](#grimoirewraith)
- [HighestLvPlayer](#highestlvplayer)
- [isTomeUnlocked](#istomeunlocked)
- [ManaRegen](#manaregen)
- [ManaStart](#manastart)
- [MaxMana](#maxmana)
- [OwlCost](#owlcost)
- [RegionLockMulticharProg](#regionlockmulticharprog)
- [RerollCost](#rerollcost)
- [RibbonBonus](#ribbonbonus)
- [RibbonShelfUnlocked](#ribbonshelfunlocked)
- [RooBonuses](#roobonuses)
- [RooCatchFishQTY](#roocatchfishqty)
- [RooCatchRate](#roocatchrate)
- [RooCatchRate_S](#roocatchrate_s)
- [RooCatchRate_T](#roocatchrate_t)
- [RooCatchREQ](#roocatchreq)
- [RooCatchREQ_S](#roocatchreq_s)
- [RooCatchREQ_T](#roocatchreq_t)
- [RooCost](#roocost)
- [RooCost_T](#roocost_t)
- [RooMegafeather](#roomegafeather)
- [RooNextUpgReq](#roonextupgreq)
- [RooRESETbon](#rooresetbon)
- [RooShinyLuck](#rooshinyluck)
- [RooShinyMulti](#rooshinymulti)
- [RooTarOwned](#rootarowned)
- [SpikePlacementDMG](#spikeplacementdmg)
- [SummEXPgain](#summexpgain)
- [SummUpgBonus](#summupgbonus)
- [SummVictories](#summvictories)
- [TomeBonus](#tomebonus)
- [TomeLvReq](#tomelvreq)
- [TomePCT](#tomepct)
- [TomePTS](#tomepts)
- [UnitCost](#unitcost)
- [UnitDMG](#unitdmg)
- [UnitDODGE](#unitdodge)
- [UnitHP](#unithp)
- [UnitSpd](#unitspd)
- [UpgCost](#upgcost)
- [VaultKillzTotal](#vaultkillztotal)
- [VaultUpgBonus](#vaultupgbonus)
- [VaultUpgCost](#vaultupgcost)
- [VaultUpgMaxLV](#vaultupgmaxlv)
- [VaultUpgMaxLV_most](#vaultupgmaxlv_most)
- [VaultUpgTotal](#vaultupgtotal)
- [VaultUpgUNLOCKED](#vaultupgunlocked)
- [WinBonus](#winbonus)

---

### AllMasterclassCostRedux

```python
Summoning("AllMasterclassCostReduxPrefix", 0, 0)
    * (1 / (1 + Thingies("OrbletMarketBonus", 7, 0) / 100))
```

**Uses:** `Summoning`, `Thingies`  

### AllMasterclassCostReduxPrefix

```python
if save.OptionsListAccount[480] < Thingies("LegendPTS_bonus", 23, 0):
    return if save.BundlesReceived.bon_p == 1 then 0.05 else 0.2
elif save.BundlesReceived.bon_p == 1:
    return 0.25
else:
    return 1
```

**Uses:** `Thingies`  
**Reads:** `BundlesReceived`, `OptionsListAccount`  

### AllMasterclassDropz

```python
max(1, RandomEvent("KillroyBonuses", 4, 0))
    * (1 + Spelunk("ShopUpgBonus", 49, 0) / 100)
    * (1 + cache.DNSM.AlchVials["7masta"] / 100)
    * (1 + OreMunch("UpgBonus", 1, 4) / 100)
    * (1 + Minehead("Button_Bonuses", 4, 0) / 100)
    * (1 + Companions(38 = Balloonfish))
    * (1 + EtcBonus("101" = % MASTERCLASS DROPS) / 100)
    * (1 + EtcBonus("106" = % BONUS MC DROPS) / 100)
    * (1 + min(RunCodeOfTypeXforThingY("CardLv", "fm_rat"), 25) / 100)
```

**Uses:** `Companions`, `EtcBonus`, `Minehead`, `OreMunch`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `Spelunk`  
**Reads:** `DNSM`  

### ArcadeGballsExtraPCT

```python
GamingStatType("PaletteBonus", 15, 0)
  + (ArcadeBonus(39 = +{% Gold Ball Gain)
  + (ArcaneType("ArcaneUpgBonus", 16, 0)
  + (FarmingStuffs("ExoticBonusQTY", 57, 0)
  + (50 * min(1, save.OptionsListAccount[427] * Companions(0 = King Doot)) + Companions(36 = Hedgehog)))))
```

**Uses:** `ArcadeBonus`, `ArcaneType`, `Companions`, `FarmingStuffs`, `GamingStatType`  
**Reads:** `OptionsListAccount`  

### EndlessModifierID

**Inputs:** `t`, `i`

```python
if i == 99
    then if t == Summoning("EndlessModifierID", 0, 0)
    and save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9 then 1 else 0
    else CustomLists.SummonEnemies[11 = EndlessModifierID][round(save.PixelHelperActor[24].ActorEvents_623._GenINFO[174]
      - 40 * floor(save.PixelHelperActor[24].ActorEvents_623._GenINFO[174] / 40))]
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### EndlessUnlocked

```python
if Summoning("SummUpgBonus", 70, 0) == 1 then 1 else 0
```

**Uses:** `Summoning`  

### EventShopOwned

**Inputs:** `t`

```python
if str(save.Number2Letter[floor(t)]) in str(save.OptionsListAccount[311]) then 1 else 0
```

**Reads:** `Number2Letter`, `OptionsListAccount`  

### First3MC_CostRedux

```python
1
    / (1 + save.OptionsListAccount[499] / 100)
    * (
        1
        / (
            1
            + save.RoyalG[3][2]
            * RoyalG("ArmoryUpgBonus", 79, 0) / 100
        )
    )
```

**Uses:** `RoyalG`  
**Reads:** `OptionsListAccount`, `RoyalG`  

### Grimoire_ACC

```python
(
    2
    + Summoning("GrimoireUpgBonus", 1, 0)
    + Summoning("GrimoireUpgBonus", 12, 0)
    + Summoning("GrimoireUpgBonus", 25, 0)
    + Summoning("GrimoireUpgBonus", 37, 0)
    + Summoning("GrimoireUpgBonus", 47, 0)
)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 7, 0)
            + Summoning("GrimoireUpgBonus", 38, 0)
        ) / 100
    )
    * (
        1
        + Summoning("GrimoireUpgBonus", 41, 0)
        * getLOG(save.OptionsListAccount[332 = Grimoire cranium bones]) / 100
    )
    * (
        1
        + Talent(1, 200 = MARAUDER STYLE)
        * (Summoning("GrimoireUpgTotal", 0, 0) / 100) / 100
    )
```

**Uses:** `Summoning`, `Talent`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Grimoire_CRITDMG

```python
1 + (
    25
    + Summoning("GrimoireUpgBonus", 20, 0)
    + Talent(2, 202 = FAMINE O' FISH) * getLOG(SkillStats("FishingEfficiency"))
) / 100
```

**Uses:** `SkillStats`, `Summoning`, `Talent`, `getLOG`  

**Follows on to:** [FishingEfficiency](SkillStats.md#fishingefficiency)

### Grimoire_CRITPCT

```python
10 + (
    Summoning("GrimoireUpgBonus", 10, 0)
    + Talent(1, 202 = FAMINE O' FISH)
    * getLOG(SkillStats("FishingEfficiency"))
)
```

**Uses:** `SkillStats`, `Summoning`, `Talent`, `getLOG`  

**Follows on to:** [FishingEfficiency](SkillStats.md#fishingefficiency)

### Grimoire_DEF

```python
(
    Summoning("GrimoireUpgBonus", 2, 0)
    + Summoning("GrimoireUpgBonus", 15, 0)
    + Summoning("GrimoireUpgBonus", 30, 0)
    + Summoning("GrimoireUpgBonus", 40, 0)
    + Summoning("GrimoireUpgBonus", 49, 0)
)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 7, 0)
            + Summoning("GrimoireUpgBonus", 38, 0)
        ) / 100
    )
    * (
        1
        + Summoning("GrimoireUpgBonus", 27, 0)
        * getLOG(save.OptionsListAccount[331 = Grimoire ribcage bones]) / 100
    )
    * (
        1
        + Talent(1, 201 = BULWARK STYLE)
        * (Summoning("GrimoireUpgTotal", 0, 0) / 100) / 100
    )
```

**Uses:** `Summoning`, `Talent`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Grimoire_DMG

```python
(
    5
    + Summoning("GrimoireUpgBonus", 0, 0)
    + Summoning("GrimoireUpgBonus", 6, 0)
    + Summoning("GrimoireUpgBonus", 16, 0)
    + Summoning("GrimoireUpgBonus", 33, 0)
    + Summoning("GrimoireUpgBonus", 46, 0)
)
    * (1 + Talent(1, 195 = WRAITH FORM) / 100)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 8, 0)
            + Summoning("GrimoireUpgBonus", 28, 0)
            + Summoning("GrimoireUpgBonus", 43, 0)
            + Summoning("GrimoireUpgBonus", 50, 0)
        ) / 100
    )
    * (
        1
        + (
            save.OptionsListAccount[334 = Grimoire KO target count]
              * Summoning("GrimoireUpgBonus", 13, 0)
            + save.OptionsListAccount[335 = Grimoire elimination target count]
              * Summoning("GrimoireUpgBonus", 21, 0)
            + save.OptionsListAccount[336 = Grimoire annihilation target count]
              * Summoning("GrimoireUpgBonus", 31, 0)
        ) / 100
    )
    * (
        1
        + Summoning("GrimoireUpgBonus", 18, 0)
        * getLOG(save.OptionsListAccount[330 = Grimoire femur bones]) / 100
    )
    * (
        1
        + Talent(1, 200 = MARAUDER STYLE)
        * (Summoning("GrimoireUpgTotal", 0, 0) / 100) / 100
    )
```

**Uses:** `Summoning`, `Talent`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Grimoire_HP

```python
(
    10
    + Summoning("GrimoireUpgBonus", 3, 0)
    + Summoning("GrimoireUpgBonus", 19, 0)
    + Summoning("GrimoireUpgBonus", 34, 0)
    + Summoning("GrimoireUpgBonus", 42, 0)
)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 7, 0)
            + Summoning("GrimoireUpgBonus", 38, 0)
        ) / 100
    )
    * (
        1
        + Talent(1, 201 = BULWARK STYLE)
        * (Summoning("GrimoireUpgTotal", 0, 0) / 100) / 100
    )
```

**Uses:** `Summoning`, `Talent`  

### Grimoire_MASTERY

```python
0.2
```

### GrimoireBoneQTYbase

**Inputs:** `t`

```python
if Summoning("GrimoireBoneType", t, 0) >= 3:
    return pow(max(1, t - 3699), 0.9)
elif Summoning("GrimoireBoneType", t, 0) >= 2:
    return pow(max(1, t - 739), 0.9)
elif Summoning("GrimoireBoneType", t, 0) >= 1:
    return pow(max(1, t - 189), 0.9)
else:
    return pow(max(1, t), 0.9)
```

**Uses:** `Summoning`  

### GrimoireBonesDropDEC

```python
(1 + Ninja("PristineBon", 18, 0) / 100)
    * (1 + Thingies("LoreEpiBon", 0, 0) / 100)
    * Summoning("AllMasterclassDropz", 0, 0)
    * (1 + Talent(1, 196 = GRIMOIRE) / 100)
    * (1 + Summoning2("MeritocBonusz", 25, 0) / 100)
    * min(2, 1 + Holes("GambitBonuses", 12, 0))
    * min(1.5, 1 + EtcBonus("76" = % EXTRA BONES) / 100)
    * (
        1
        + (
            Thingies("EmperorBon", 1, 0)
            + cache.DNSM.AlchBubbles.W13
        ) / 100
    )
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 23, 0)
            + Summoning("GrimoireUpgBonus", 48, 0)
              * getLOG(save.OptionsListAccount[333 = Grimoire bovinae bones])
            + ArcadeBonus(40 = +{% Deathbringer Bones)
            + MainframeBonus(121)
            + GamingStatType("PaletteBonus", 22, 0)
            + FarmingStuffs("ExoticBonusQTY", 53, 0)
        ) / 100
    )
    * (
        1
        + save.PixelHelperActor[8].ActorEvents_481._GenINFO[125]
        * Talent(1, 198 = GRAVEYARD SHIFT) / 100
    )
```

**Uses:** `ArcadeBonus`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `Holes`, `MainframeBonus`, `Ninja`, `Summoning`, `Summoning2`, `Talent`, `Thingies`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### GrimoireBoneType

**Inputs:** `t`

```python
if floor(t) in (6000, 12500, 22000, 350000):
    return 0
elif floor(t) == 400000:
    return 1
elif t >= 3700:
    return min(floor(t / 27) % 4, 3)
elif t >= 740:
    return min(floor(t / 27) % 3, 2)
elif t >= 190:
    return min(floor(t / 27) % 2, 1)
else:
    return 0
```

### GrimoireUpgBonus

**Inputs:** `t`

```python
if t in (9, 11, 26, 36, 39, 17, 32, 45) then save.Grimoire[round(t)]
    * CustomLists.GrimoireUpg[floor(t)][5]
    else save.Grimoire[round(t)]
    * CustomLists.GrimoireUpg[floor(t)][5]
    * (1 + Summoning("GrimoireUpgBonus", 36, 0) / 100)
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `Grimoire`  

### GrimoireUpgCost

**Inputs:** `t`

```python
3 * pow(1.05, t)
    * Summoning("First3MC_CostRedux", 0, 0)
    * Summoning("AllMasterclassCostRedux", 0, 0)
    * (
        save.Grimoire[round(t)]
        + (
            CustomLists.GrimoireUpg[floor(t)][1]
            + save.Grimoire[round(t)]
        )
        * pow(
            CustomLists.GrimoireUpg[floor(t)][2] + 0.01,
            save.Grimoire[round(t)]
        )
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `Grimoire`  

### GrimoireUpgTotal

```python
if cache.DNSM.GrimoireTotLV is not set:
    cache.DNSM.GrimoireTotLV = 0
    for index in range(len(CustomLists.GrimoireUpg)): # walks save.Grimoire[0..len(CustomLists.GrimoireUpg) - 1]
        cache.DNSM.GrimoireTotLV += save.Grimoire[index]
return cache.DNSM.GrimoireTotLV
```

**Reads:** `CustomLists`, `DNSM`, `Grimoire`  

### GrimoireUpgUNLOCKED

```python
cache.DNSM.GrimoireDN = 0
for index in range(len(CustomLists.GrimoireUpg)):
    if Summoning("GrimoireUpgTotal", 0, 0) >= CustomLists.GrimoireUpg[index][6]:
        cache.DNSM.GrimoireDN += 1
return cache.DNSM.GrimoireDN
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`  

### GrimoireWraith

```python
if GetBuffBonuses(195, 1) >= 1
    and save.BuffsActive[save.PixelHelperActor[2].ActorEvents_167._BuffIDsOn.indexOf(195)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `indexOf`  
**Reads:** `BuffsActive`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### HighestLvPlayer

```python
temp = save.Lv0[0]
cache.DNSM.HiLvPl_qyxw = temp
for index in range(len(save.GetPlayersUsernames)):
    temp = cache.DNSM.HiLvPl_qyxw
    temp = max(
        temp,
        save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].Lv0[0]
    )
    cache.DNSM.HiLvPl_qyxw = temp
return cache.DNSM.HiLvPl_qyxw
```

**Reads:** `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`  

### isTomeUnlocked

**Inputs:** `t`

```python
if save.PixelHelperActor[4].ActorEvents_229._GenInfo[83] >= Summoning("TomeLvReq", CustomLists.NinjaInfo[32 = isTomeUnlocked].indexOf(str(t)), 0) then 1 else 0
```

**Uses:** `Summoning`, `indexOf`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### ManaRegen

```python
0.8
    * (
        1
        + (
            Summoning("SummUpgBonus", 5, 0)
            + (
                Summoning("SummUpgBonus", 29, 0)
                + Summoning("SummUpgBonus", 42, 0)
            )
            + 15 * save.PixelHelperActor[24].ActorEvents_623._GenINFO[118]
            + save.PixelHelperActor[24].ActorEvents_623._GenINFO[162]
            + save.PixelHelperActor[24].ActorEvents_623._GenINFO[163]
        ) / 100
    )
```

**Uses:** `Summoning`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### ManaStart

```python
Summoning("SummUpgBonus", 16, 0)
```

**Uses:** `Summoning`  

### MaxMana

```python
20 * pow(1.5, save.PixelHelperActor[24].ActorEvents_623._GenINFO[118])
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### OwlCost

**Inputs:** `t`

```python
if t == 0 then 1
    / (1 + 10 * save.OptionsListAccount[257] / 100)
    * (1 / (1 + 20 * save.OptionsListAccount[261] / 100))
    * (
        1
        / (
            1
            + Summoning("OwlMegafeather", 2, 0)
            * save.OptionsListAccount[254] / 100
        )
    )
    * MenagerieStuff("OrionCheapener", t, 0)
    * CustomLists.Owlz[floor(t)][1]
    * save.OptionsListAccount[floor(254 + t)]
    * pow(
        max(
            1.05,
            CustomLists.Owlz[floor(t)][2] - 0.025
            * Summoning("OwlMegafeather", 8, 0)
        ),
        save.OptionsListAccount[floor(254 + t)]
    ) else 1
    / (1 + 10 * save.OptionsListAccount[257] / 100)
    * (1 / (1 + 20 * save.OptionsListAccount[261] / 100))
    * (
        1
        / (
            1
            + Summoning("OwlMegafeather", 2, 0)
            * save.OptionsListAccount[254] / 100
        )
    )
    * MenagerieStuff("OrionCheapener", t, 0)
    * CustomLists.Owlz[floor(t)][1]
    * pow(
        CustomLists.Owlz[floor(t)][2],
        save.OptionsListAccount[floor(254 + t)]
    )
```

**Uses:** `MenagerieStuff`, `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### RegionLockMulticharProg

**Inputs:** `t`

```python
cache.DNSM.RLMultzDN = 0
for index in range(len(save.GetPlayersUsernames)):
    if save.UserInfo[0] == save.GetPlayersUsernames[index]:
        if save.KillsLeft2Advance[floor(t)][0] <= 0:
            cache.DNSM.RLMultzDN += 1
    elif save.PlayerDATABASE[str(save.GetPlayersUsernames[index])].KillsLeft2Advance[floor(t)][0] <= 0:
        cache.DNSM.RLMultzDN += 1
return cache.DNSM.RLMultzDN
```

**Reads:** `DNSM`, `GetPlayersUsernames`, `KillsLeft2Advance`, `PlayerDATABASE`, `UserInfo`  

### RerollCost

```python
floor(
    5
    * max(
        0,
        save.PixelHelperActor[24].ActorEvents_623._GenINFO[130]
        - (Summoning("SummUpgBonus", 24, 0) - 1)
    )
    * pow(
        1.2,
        save.PixelHelperActor[24].ActorEvents_623._GenINFO[130]
        - (Summoning("SummUpgBonus", 24, 0) - 1)
    )
)
```

**Uses:** `Summoning`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RibbonBonus

**Inputs:** `t`

```python
1 + (
    floor(5 * t + floor(t / 2) * (4 + 6.5 * floor(t / 5)))
    + floor(t / 4) * (GetSetBonus("EMPEROR_SET", "Bonus", 0, 0) / 4)
    + floor(t / 10) * Dreamstuff("CloudBonus", 73)
    + floor(t / 20) * JellyOperation("RoG_BonusQTY", 60, 0)
) / 100
```

**Uses:** `Dreamstuff`, `GetSetBonus`, `JellyOperation`  

### RibbonShelfUnlocked

```python
if Summoning("GrimoireUpgBonus", 4, 0) >= 1
    or save.BundlesReceived.bun_v == 1
    or save.OptionsListAccount[337] == 1 then 1 else 0
```

**Uses:** `Summoning`  
**Reads:** `BundlesReceived`, `OptionsListAccount`  

### RooBonuses

**Inputs:** `t`

```python
if t != -1:
    e = cache.DNSM.RooBonus is not set
else:
    e = true
if e:
    Thingies_value = 1 + Thingies("LegendPTS_bonus", 26, 0) / 100
    cache.DNSM.RooBonus = []
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonus.push(0)
    cache.DNSM.RooBonusAll = 50
        * Summoning("RooMegafeather", 1, 0)
          + (50 * Summoning("RooMegafeather", 3, 0)
          + (50 * Summoning("RooMegafeather", 6, 0)
          + (50 * Summoning("RooMegafeather", 8, 0)
          + (50 * min(1, Summoning("RooMegafeather", 11, 0)) + 25 * max(0, Summoning("RooMegafeather", 11, 0) - 1)))))
    cache.DNSM.RooBonus[0] = 3 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil(save.OptionsListAccount[271] / 7))
    cache.DNSM.RooBonus[1] = 3 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 1) / 7))
    cache.DNSM.RooBonus[2] = 5 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 2) / 7))
    cache.DNSM.RooBonus[3] = 2 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 3) / 7))
    cache.DNSM.RooBonus[4] = 2 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 4) / 7))
    cache.DNSM.RooBonus[5] = 0.5 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 5) / 7))
    cache.DNSM.RooBonus[6] = 3 * Thingies_value
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 6) / 7))
return if t == -1 then 0 else cache.DNSM.RooBonus[floor(t)]
```

**Uses:** `Companions`, `Summoning`, `Thingies`, `push`  
**Reads:** `DNSM`, `OptionsListAccount`  

### RooCatchFishQTY

```python
(1 + min(5, save.OptionsListAccount[275]))
    * max(
        1, 1 + 0.5
        * (save.OptionsListAccount[275] - 5)
        * Summoning("RooMegafeather", 5, 0)
    )
    * Summoning("RooRESETbon", 0, 0)
    * (1 + Summoning("VaultUpgBonus", 45, 0) / 100)
    * (1 + 3 * Breeding("PetArenaCrucBonus", "0", 7 = 4X POPPY FISH GAINS, 0))
    * (1 + Holes("GambitBonuses", 8, 0) / 100)
    * (1 + OreMunch("UpgBonus", 4, 2) / 100)
    * (1 + JellyOperation("RoG_BonusQTY", 20, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 1, 18) / 100)
    * (1 + Summoning2("MeritocBonusz", 12, 0) / 100)
    * (1 + 4 * Summoning("EventShopOwned", 52, 0))
    * (
        10 * save.OptionsListAccount[268]
        + (
            100
            * save.OptionsListAccount[297] + 1000
            * save.OptionsListAccount[304]
        )
        + 50 * save.OptionsListAccount[273]
        + 200 * save.OptionsListAccount[278]
    )
    * Summoning("RooShinyMulti", -1, 0)
    * (1 + 8 * save.OptionsListAccount[299] / 100)
```

**Uses:** `Breeding`, `Holes`, `Holes2`, `JellyOperation`, `OreMunch`, `Summoning`, `Summoning2`  
**Reads:** `OptionsListAccount`  

### RooCatchRate

```python
1
```

### RooCatchRate_S

```python
Summoning("RooRESETbon", 1, 0)
    * save.OptionsListAccount[270]
    * (
        1
        + Summoning("RooMegafeather", 9, 0)
        * save.OptionsListAccount[268] / 100
    )
    * max(
        1, 1 + 0.5
        * (save.OptionsListAccount[275] - 5)
        * Summoning("RooMegafeather", 5, 0)
    )
```

**Uses:** `Summoning`  
**Reads:** `OptionsListAccount`  

### RooCatchRate_T

```python
1
```

### RooCatchREQ

```python
30 / (1 + 5 * save.OptionsListAccount[269] / 100)
```

**Reads:** `OptionsListAccount`  

### RooCatchREQ_S

```python
7200 / (1 + 4 * save.OptionsListAccount[276] / 100)
```

**Reads:** `OptionsListAccount`  

### RooCatchREQ_T

```python
1
    / (1 + 0.05 * save.OptionsListAccount[301]) * 1800
    * (
        1
        / max(
            1,
            Summoning("RooRESETbon", 4, 0)
            * (1 + JellyOperation("RoG_BonusQTY", 39, 0) / 100)
        )
    )
    * (1 / (1 + 2 * Summoning("RooMegafeather", 4, 0)))
    * (1 / (1 + 2 * Summoning("RooMegafeather", 7, 0)))
```

**Uses:** `JellyOperation`, `Summoning`  
**Reads:** `OptionsListAccount`  

### RooCost

**Inputs:** `t`

```python
cache.DNSM.RooDN1 = 1
if t == 0:
    cache.DNSM.RooDN1 = 1 + save.OptionsListAccount[268]
cache.DNSM.RooDN1 *= (1 / (1 + 10 * save.OptionsListAccount[272] / 100))
    * (1 / (1 + 3 * Summoning("EventShopOwned", 52, 0)))
    * (1 / (1 + 15 * save.OptionsListAccount[300] / 100))
    * (
        1
        / (
            1 + 5
            * Summoning("RooMegafeather", 10, 0)
            * save.OptionsListAccount[304] / 100
        )
    )
return cache.DNSM.RooDN1
    * (1 / max(1, Summoning("RooRESETbon", 2, 0)))
    * MenagerieStuff("PoppyCheapener", t, 0)
    * CustomLists.Owlz[floor(t + 9)][1]
    * pow(
        CustomLists.Owlz[floor(t + 9)][2],
        save.OptionsListAccount[floor(268 + t)]
    )
```

**Uses:** `MenagerieStuff`, `Summoning`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### RooCost_T

**Inputs:** `t`

```python
cache.DNSM.RooDN1 = 1
cache.DNSM.RooDN1 *= (
    1
    / (
        1 + 5
        * Summoning("RooMegafeather", 10, 0)
        * save.OptionsListAccount[304] / 100
    )
)
return save.OptionsListAccount[floor(297 + t)] + cache.DNSM.RooDN1
    * CustomLists.Owlz[floor(t + 21)][1]
    * pow(
        CustomLists.Owlz[floor(t + 21)][2],
        save.OptionsListAccount[floor(297 + t)]
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### RooMegafeather

**Inputs:** `t`

```python
if save.OptionsListAccount[279] > t then if t == 11
    then save.OptionsListAccount[279] - 11 else 1 else 0
```

**Reads:** `OptionsListAccount`  

### RooNextUpgReq

```python
CustomLists.Owlz[floor(9 + save.PixelHelperActor[25].ActorEvents_670._GenINFO[12])][3]
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### RooRESETbon

**Inputs:** `t`

```python
if t == 0:
    temp = 1 + 0.4 * save.OptionsListAccount[291]
elif t == 1:
    temp = 1 + 0.3 * save.OptionsListAccount[292]
elif t == 2:
    temp = 1 + 0.15 * save.OptionsListAccount[293]
elif t == 3:
    temp = 1 + 0.04 * save.OptionsListAccount[294]
else:
    temp = 1 + 0.2 * save.OptionsListAccount[295]
cache.DNSM.RooDN3 = temp
cache.DNSM.RooDN4 = 1
if t != 3 and save.OptionsListAccount[floor(291 + t)] > 0:
    cache.DNSM.RooDN4 = 1 + 0.04 * save.OptionsListAccount[294]
return cache.DNSM.RooDN3
    * cache.DNSM.RooDN4
```

**Reads:** `DNSM`, `OptionsListAccount`  

### RooShinyLuck

```python
Summoning("RooRESETbon", 1, 0)
```

**Uses:** `Summoning`  

### RooShinyMulti

**Inputs:** `t`

```python
if t < 0:
    if not (cache.DNSM.RooTotalShiny is set and t != -99):
        cache.DNSM.RooDN2 = 1
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 0, 0)
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 1, 0)
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 2, 0)
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 3, 0)
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 4, 0)
        cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 5, 0)
        cache.DNSM.RooTotalShiny = cache.DNSM.RooDN2
    return cache.DNSM.RooTotalShiny
else:
    cache.DNSM.RooDN1 = 1
    if t == 0:
        cache.DNSM.RooDN1 = 30
    elif t == 1:
        cache.DNSM.RooDN1 = 50
    elif t == 2:
        cache.DNSM.RooDN1 = 100
    elif t == 3:
        cache.DNSM.RooDN1 = 150
    elif t == 4:
        cache.DNSM.RooDN1 = 250
    elif t == 5:
        cache.DNSM.RooDN1 = 500
    return 1 + cache.DNSM.RooDN1
        * log(max(1, save.OptionsListAccount[round(281 + t)])) / 100
```

**Uses:** `Summoning`  
**Reads:** `DNSM`, `OptionsListAccount`  

### RooTarOwned

```python
min(
    8,
    round(
        3 * Summoning("RooMegafeather", 0, 0)
        + 3 * Summoning("RooMegafeather", 4, 0)
        + 2 * Summoning("RooMegafeather", 7, 0)
    )
)
```

**Uses:** `Summoning`  

### SpikePlacementDMG

```python
(
    Summoning("SummUpgBonus", 15, 0)
    + Summoning("UnitDMG", -1, 0)
    * (Summoning("SummUpgBonus", 68, 0) / 100)
)
    * (1 + Summoning("SummUpgBonus", 77, 0) / 100)
```

**Uses:** `Summoning`  

### SummEXPgain

```python
max(1, getbonus2(1, 596, -1))
    * SkillStats("AllSkillxpMULTI")
    * (
        1
        + (
            cache.DNSM.AlchVials["6SummEXP"]
            + 3 * RunCodeOfTypeXforThingY("CardLv", "w6b1")
            + MealBonus("zSummonExp")
            + MainframeBonus(16)
            + Summoning("VaultUpgBonus", 84, 0)
        ) / 100
    )
    * (1 + ArcadeBonus(53 = }x Summon XP multi) / 100)
    * (1 + Companions(121 = Lampar))
    * (
        1
        + (
            Breeding("ShinyBonusS", "Nah", 25, -1)
            + 25 * RiftStuff("RiftSkillBonus,17", 0)
            + StampBonus("SummonExp")
            + cache.DNSM.StarSigns[77]
            + GuildBonuses(14 = Skilley Skillet)
            + Summoning("VotingBonusz", 28, 0)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `Breeding`, `Companions`, `GuildBonuses`, `MainframeBonus`, `MealBonus`, `RiftStuff`, `RunCodeOfTypeXforThingY`, `SkillStats`, `StampBonus`, `Summoning`, `getbonus2`  
**Reads:** `DNSM`  

**Follows on to:** [AllSkillxpMULTI](SkillStats.md#allskillxpmulti)

### SummUpgBonus

**Inputs:** `t`

```python
cache.DNSM.SumUpgMoltoz = 1
if t in save.Holes[28]:
    cache.DNSM.SumUpgMoltoz = 2 + (
        max(0, getbonus2(1, 597, -1) / 100 - 1)
        + Summoning("SummUpgBonus", 78, 0) / 100
    )
if Thingies("SumStoneTrialz", CustomLists.SummonUPG[floor(t)][2], 0) > 0
    and CustomLists.SummonUPG[floor(t)][10] == 1:
    cache.DNSM.SumUpgMoltoz *= (
        1
        + Thingies(
            "SumStoneTrialz",
            CustomLists.SummonUPG[floor(t)][2], 0
        )
    )
return cache.DNSM.SumUpgMoltoz
    * save.Summon[0][floor(t)]
    * CustomLists.SummonUPG[floor(t)][6]
```

**Uses:** `Summoning`, `Thingies`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `Holes`, `Summon`  

### SummVictories

**Inputs:** `t`

```python
if t == 0
    then save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][9]
    else save.PixelHelperActor[24].ActorEvents_623._GenINFO[143][floor(t)]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TomeBonus

**Inputs:** `t`

```python
Summoning_value = 1 + (
    Summoning("GrimoireUpgBonus", 17, 0)
    + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
) / 100
if null == save.PixelHelperActor[4].ActorEvents_229._GenInfo:
    return 0
elif t == 0:
    return 10 * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
      / 100), 0.7) * Summoning_value
elif t == 1:
    return if save.OptionsListAccount[196] == 1 then 4
        * pow(floor(max(0, save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] - 4000)
          / 100), 0.7) * Summoning_value else 0
elif t == 2:
    return if save.OptionsListAccount[197] == 1 then 2
        * pow(floor(max(0, save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] - 8000)
          / 100), 0.7) * Summoning_value else 0
elif t == 3:
    return cache.DNSM.AlchBubbles.W8
elif t == 4:
    return cache.DNSM.AlchBubbles.A9
elif t == 5:
    return cache.DNSM.AlchBubbles.M9
elif t == 6:
    return if Summoning("EventShopOwned", 0, 0) == 1 then 4
        * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84] / 1000), 0.4)
          * Summoning_value else 0
elif t == 7 and Summoning("EventShopOwned", 27, 0) == 1:
    return 3 * pow(floor(save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
      / 1000), 0.3) * Summoning_value
else:
    return 0
```

**Uses:** `GetSetBonus`, `Summoning`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### TomeLvReq

**Inputs:** `t`

```python
40 * t + (5 * max(0, t - 35) + (10
  * max(0, t - 60) + (10 * max(0, t - 80) + 15 * max(0, t - 100))))
  + 350
```

### TomePCT

**Inputs:** `t`

```python
TomeQTY_entry = cache.DNSM.TomeQTY[floor(t)]
Tome_entry2 = CustomLists.Tome[floor(t)][1]
Tome_entry = CustomLists.Tome[floor(t)][2]
if cache.DNSM.TomeQTY is set:
    if Summoning("isTomeUnlocked", t, 0) == 0:
        return 0
    elif Tome_entry == 0:
        return if TomeQTY_entry < 0 then 0 else pow(1.7
          * TomeQTY_entry / (TomeQTY_entry + Tome_entry2), 0.7)
    elif Tome_entry == 1:
        return 2.4 * getLOG(TomeQTY_entry) / (2 * getLOG(TomeQTY_entry) + Tome_entry2)
    elif Tome_entry == 2:
        return min(1, TomeQTY_entry / Tome_entry2)
    elif Tome_entry == 3:
        return if TomeQTY_entry > 5
          * Tome_entry2 then 0 else pow(1.2
          * (6 * Tome_entry2 - TomeQTY_entry)
          / (7 * Tome_entry2 - TomeQTY_entry), 5)
    elif Tome_entry == 4:
        return pow(2 * min(Tome_entry2, TomeQTY_entry)
          / (min(Tome_entry2, TomeQTY_entry) + Tome_entry2), 0.7)
    else:
        return 0
else:
    return 0
```

**Uses:** `Summoning`, `getLOG`  
**Reads:** `CustomLists`, `DNSM`  

### TomePTS

**Inputs:** `t`

```python
ceil(
    Summoning("TomePCT", t, 0)
    * CustomLists.Tome[floor(t)][3]
)
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`  

### UnitCost

**Inputs:** `t`, `i`

```python
SummonUnits_entry = CustomLists.SummonUnits[floor(t)][6]
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 9:
    return if i == 1
        then ceil(floor(save.OptionsListAccount[319] / 8)
          + min(SummonUnits_entry * randomFloatBetween(0.5, 1), SummonUnits_entry - 1))
        else ceil(floor(save.OptionsListAccount[319] / 8)
          + SummonUnits_entry * randomFloatBetween(0.5, 1))
elif save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 10
    or save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] == 11:
    PixelHelperActor_value = 1 + floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
      / 120) / 2
    PixelHelperActor_value2 = 5 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
      / 60)
    PixelHelperActor_value3 = ceil(save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
      / 15)
    return if i == 1 then ceil(PixelHelperActor_value
      * (PixelHelperActor_value3 + PixelHelperActor_value2
      + SummonUnits_entry * randomFloatBetween(0.5, 1))) else if i == 3 then ceil(PixelHelperActor_value
      * (3 + (PixelHelperActor_value3
      + PixelHelperActor_value2 + 35
      * randomFloatBetween(0.5, 2)))) else ceil(PixelHelperActor_value
      * (PixelHelperActor_value3 + PixelHelperActor_value2
      + SummonUnits_entry * randomFloatBetween(0.5, 2)))
elif i == 1:
    return ceil(min(SummonUnits_entry
      * randomFloatBetween(0.5, 1), SummonUnits_entry
      - 1))
else:
    return ceil(SummonUnits_entry * randomFloatBetween(0.5, 1))
```

**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnitDMG

**Inputs:** `t`

```python
if t == -1 then 1
    * (
        1
        + Summoning("SummUpgBonus", 3, 0)
        + Summoning("SummUpgBonus", 12, 0)
        + Summoning("SummUpgBonus", 21, 0)
        + Summoning("SummUpgBonus", 31, 0)
    )
    * (
        1
        + (
            Summoning("SummUpgBonus", 43, 0)
            + Summoning("SummUpgBonus", 74, 0)
        ) / 100
    )
    * (
        1
        + (
            Summoning("SummUpgBonus", 51, 0)
            + Summoning("SummUpgBonus", 56, 0)
            + Summoning("SummUpgBonus", 64, 0) * save.OptionsListAccount[319]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 76, 0)
        * save.PixelHelperActor[24].ActorEvents_623._GenINFO[185] / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 47, 0)
        * max(
            0,
            save.PixelHelperActor[24].ActorEvents_623._GenINFO[124]
            - save.PixelHelperActor[24].ActorEvents_623._GenINFO[123]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 60, 0)
        * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
    )
    else CustomLists.SummonUnits[floor(t)][8]
    * (
        1
        + Summoning("SummUpgBonus", 3, 0)
        + Summoning("SummUpgBonus", 12, 0)
        + Summoning("SummUpgBonus", 21, 0)
        + Summoning("SummUpgBonus", 31, 0)
    )
    * (
        1
        + (
            Summoning("SummUpgBonus", 43, 0)
            + Summoning("SummUpgBonus", 74, 0)
        ) / 100
    )
    * (
        1
        + (
            Summoning("SummUpgBonus", 51, 0)
            + Summoning("SummUpgBonus", 56, 0)
            + Summoning("SummUpgBonus", 64, 0) * save.OptionsListAccount[319]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 76, 0)
        * save.PixelHelperActor[24].ActorEvents_623._GenINFO[185] / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 47, 0)
        * max(
            0,
            save.PixelHelperActor[24].ActorEvents_623._GenINFO[124]
            - save.PixelHelperActor[24].ActorEvents_623._GenINFO[123]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 60, 0)
        * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnitDODGE

**Inputs:** `t`

```python
if t == 4
    then min(
        0.8,
        (
            Summoning("SummUpgBonus", 9, 0)
            + Summoning("SummUpgBonus", 7, 0)
            + Summoning("SummUpgBonus", 55, 0)
        ) / 100
    )
    else min(
        0.8,
        (
            Summoning("SummUpgBonus", 7, 0)
            + Summoning("SummUpgBonus", 55, 0)
        ) / 100
    )
```

**Uses:** `Summoning`  

### UnitHP

**Inputs:** `t`

```python
if t == -1 then 1
    * (
        2
        + (
            1
            + Summoning("SummUpgBonus", 1, 0)
            + Summoning("SummUpgBonus", 10, 0)
            + Summoning("SummUpgBonus", 35, 0)
            + Summoning("SummUpgBonus", 37, 0)
        )
        * (
            1
            + (
                Summoning("SummUpgBonus", 20, 0)
                + Summoning("SummUpgBonus", 81, 0)
            ) / 100
        )
        * (
            1
            + (
                Summoning("SummUpgBonus", 50, 0)
                + Summoning("SummUpgBonus", 59, 0)
                + Summoning("SummUpgBonus", 63, 0) * save.OptionsListAccount[319]
            ) / 100
        )
        * (
            1
            + Summoning("SummUpgBonus", 61, 0)
            * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
        )
    )
    else CustomLists.SummonUnits[floor(t)][7]
    * (
        2
        + (
            1
            + Summoning("SummUpgBonus", 1, 0)
            + Summoning("SummUpgBonus", 10, 0)
            + Summoning("SummUpgBonus", 35, 0)
            + Summoning("SummUpgBonus", 37, 0)
        )
        * (
            1
            + (
                Summoning("SummUpgBonus", 20, 0)
                + Summoning("SummUpgBonus", 81, 0)
            ) / 100
        )
        * (
            1
            + (
                Summoning("SummUpgBonus", 50, 0)
                + Summoning("SummUpgBonus", 59, 0)
                + Summoning("SummUpgBonus", 63, 0) * save.OptionsListAccount[319]
            ) / 100
        )
        * (
            1
            + Summoning("SummUpgBonus", 61, 0)
            * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
        )
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### UnitSpd

**Inputs:** `t`

```python
CustomLists.SummonUnits[floor(t)][1]
    * (1 + -0.4 * Summoning("EndlessModifierID", 0, 99))
    * (1 + 0.7 * Summoning("EndlessModifierID", 1, 99))
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`  

### UpgCost

**Inputs:** `t`

```python
1
    / (
        1
        + getbonus2(1, 595, -1)
        * max(0, floor(cache.DNSM.CalcTalentMAP[595] / 100)) / 100
    )
    * (1 / (1 + Summoning("SummUpgBonus", 49, 0) / 100))
    * (1 / (1 + JellyOperation("RoG_BonusQTY", 27, 0) / 100))
    * max(
        0.1, 1
        - max(
            SushiStuff("RoG_BonusQTY", 9, 0),
            SushiStuff("RoG_BonusQTY", 34, 0)
        ) / 100
    )
    * (
        1
        / (
            1
            + ArcaneType("ArcaneUpgBonus", 54, 0)
            * save.OptionsListAccount[319] / 100
        )
    )
    * (1 / (1 + Summoning("SummUpgBonus", 57, 0) / 100))
    * (1 / (1 + Summoning("SummUpgBonus", 72, 0) / 100))
    * MenagerieStuff("SumCostReduxMena", t, 0)
    * (
        1
        / (
            1
            + Summoning("SummUpgBonus", 75, 0)
            * max(0, save.PixelHelperActor[24].ActorEvents_623._GenINFO[170]) / 100
        )
    )
    * CustomLists.SummonUPG[floor(t)][4]
    * pow(
        CustomLists.SummonUPG[floor(t)][5],
        save.Summon[0][floor(t)]
    )
```

**Uses:** `ArcaneType`, `JellyOperation`, `MenagerieStuff`, `Summoning`, `SushiStuff`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`, `PixelHelperActor`, `Summon`  

**Engine residue:** `engine-behavior`

### VaultKillzTotal

**Inputs:** `t`

```python
i = cache.DNSM
if cache.DNSM.VaultKillzTOT is not set:
    temp = []
    i = cache.DNSM
    cache.DNSM.VaultKillzTOT = temp
    for r in range(4):
        cache.DNSM.VaultKillzDN3 = if r == 0 then 14 else if r == 1 then 24 else if r == 2 then 13 else 8
        cache.DNSM.VaultKillzDN4 = 0
        i = cache.DNSM
        temp = CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0]
          - save.KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
        i.VaultKillzDN4 = temp
        s = keys(save.PlayerDATABASE)
        r = len(s)
        u = 0
        while u < r:
            temp = s[u++]
            if save.UserInfo[0] != temp:
                o = cache.DNSM
                o.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + (
                    CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0]
                    - save.PlayerDATABASE[str(temp)].KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
                )
        cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    for r in range(4):
        if cache.DNSM.VaultKillzTOT[r] < 10:
            cache.DNSM.VaultKillzTOT.push(0)
        else:
            cache.DNSM.VaultKillzTOT.push(floor(getLOG(cache.DNSM.VaultKillzTOT[r])))
    cache.DNSM.VaultKillzDN4 = 0
    for r in range(4):
        cache.DNSM.VaultKillzDN3 = r
        for index in range(len(save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)])):
            if save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)][index] == 1:
                i = cache.DNSM
                i.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + 1
    cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    cache.DNSM.VaultKillzDN4 = 0
    for r in range(4):
        cache.DNSM.VaultKillzDN3 = r
        for index2 in range(len(save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)])):
            i = cache.DNSM
            i.VaultKillzDN4 = round(
                cache.DNSM.VaultKillzDN4
                + min(
                    100,
                    save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)][index2]
                )
            )
    cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    i = cache.DNSM
    temp = CustomLists.MapDetails[101 = VaultKillzTotal][0][0]
      - save.KillsLeft2Advance[101][0]
    i.VaultKillzDN4 = temp
    i = save.PlayerDATABASE
    s = keys(i)
    r = len(s)
    u = 0
    while u < r:
        temp = s[u++]
        if save.UserInfo[0] != temp:
            i = cache.DNSM
            i.VaultKillzDN4 = cache.DNSM.VaultKillzDN4 + (
                CustomLists.MapDetails[101 = VaultKillzTotal][0][0]
                - save.PlayerDATABASE[str(temp)].KillsLeft2Advance[101][0]
            )
    cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    cache.DNSM.VaultKillzTOT.push(floor(getLOG(cache.DNSM.VaultKillzDN4)))
return cache.DNSM.VaultKillzTOT[floor(t)]
```

**Uses:** `getLOG`, `push`  
**Reads:** `CauldronInfo`, `CustomLists`, `DNSM`, `KillsLeft2Advance`, `PlayerDATABASE`, `Tasks`, `UserInfo`  

**Engine residue:** `post-increment`, `uncounted-loop`

### VaultUpgBonus

**Inputs:** `t`

```python
UpgVault_entry = save.UpgVault[round(t)]
UpgradeVault_entry = CustomLists.UpgradeVault[floor(t)][5]
if "Tutorial" not in getCurrentSceneName():
    if t in (32, 1, 6, 7, 8, 9, 13, 999, 999, 33, 36, 40, 42, 43, 44, 49, 51, 52, 53, 57, 61, 89, 64, 70, 73, 74, 76, 79, 85, 86, 88):
        return UpgVault_entry * UpgradeVault_entry
    elif t == 0:
        return (UpgVault_entry * UpgradeVault_entry
          + (max(0, UpgVault_entry - 25)
          + (max(0, UpgVault_entry - 50) + max(0, UpgVault_entry - 100))))
          * (1 + Summoning("VaultUpgBonus", 32, 0)
          / 100)
    elif t == 60:
        return (
            save.UpgVault[60] * CustomLists.UpgradeVault[60 = VaultUpgBonus][5]
            + max(0, save.UpgVault[60] - 25)
            + max(0, save.UpgVault[60] - 50)
            + 2 * max(0, save.UpgVault[60] - 100)
            + 3 * max(0, save.UpgVault[60] - 200)
            + 5 * max(0, save.UpgVault[60] - 300)
            + 7 * max(0, save.UpgVault[60] - 400)
            + 10 * max(0, save.UpgVault[60] - 450)
        )
            * (1 + floor(save.UpgVault[60] / 25) / 5)
            * (1 + Summoning("VaultUpgBonus", 61, 0) / 100)
    elif t < 32:
        return UpgVault_entry * UpgradeVault_entry
          * (1 + Summoning("VaultUpgBonus", 32, 0) / 100)
    elif t < 61:
        return UpgVault_entry * UpgradeVault_entry
          * (1 + Summoning("VaultUpgBonus", 61, 0) / 100)
    elif t < 89:
        return UpgVault_entry * UpgradeVault_entry
          * (1 + Summoning("VaultUpgBonus", 89, 0) / 100)
    else:
        return 0
else:
    return 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `UpgVault`  

### VaultUpgCost

**Inputs:** `t`

```python
UpgVault_entry = save.UpgVault[round(t)]
return if t < 33
    then max(
        0.001, 1
        / (1 + Summoning("VaultUpgBonus", 13, 0) / 100)
        * (1 / (1 + save.OptionsListAccount[437] / 100))
    )
    * max(0.1, 1 - Companions(99 = Cryosnake) / 100)
    * max(
        0.1, 1
        - max(
            SushiStuff("RoG_BonusQTY", 38, 0),
            SushiStuff("RoG_BonusQTY", 47, 0)
        ) / 100
    )
    * (
        UpgVault_entry
        + (CustomLists.UpgradeVault[floor(t)][1] + UpgVault_entry)
        * pow(CustomLists.UpgradeVault[floor(t)][2], UpgVault_entry)
    )
    else max(0.01, 1 / (1 + save.OptionsListAccount[437] / 100))
    * max(0.1, 1 - Companions(99 = Cryosnake) / 100)
    * max(0.1, 1 - max(SushiStuff("RoG_BonusQTY", 38, 0), SushiStuff("RoG_BonusQTY", 47, 0))
      / 100) * pow(1.1, max(0, t - 61))
    * (
        UpgVault_entry
        + (CustomLists.UpgradeVault[floor(t)][1] + UpgVault_entry)
        * pow(CustomLists.UpgradeVault[floor(t)][2], UpgVault_entry)
    )
```

**Uses:** `Companions`, `Summoning`, `SushiStuff`  
**Reads:** `CustomLists`, `OptionsListAccount`, `UpgVault`  

### VaultUpgMaxLV

**Inputs:** `t`

```python
bon_u_value = Summoning("VaultUpgMaxLV_most", t, 0)
  + max(0, min(10, 10 * save.BundlesReceived.bon_u))
UpgradeVault_entry = CustomLists.UpgradeVault[floor(t)][4]
if str(t) in CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade]:
    return if CustomLists.Research[29 = MineheadGlimboTradeVaultRaiseBoosted][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))] == 1
        then round(
            UpgradeVault_entry + bon_u_value
            + (1 + (ResearchStuff("Grid_Bonus", 169, 1) + Summoning("EventShopOwned", 40, 0)))
              * save.Research[12][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))]
        )
        else round(
            UpgradeVault_entry + bon_u_value
            + save.Research[12][CustomLists.Research[26 = MineheadGlimboTradeVaultUpgrade].indexOf(str(t))]
        )
elif UpgradeVault_entry >= 2:
    return round(UpgradeVault_entry + bon_u_value)
else:
    return round(UpgradeVault_entry + Summoning("VaultUpgMaxLV_most", t, 0))
```

**Uses:** `ResearchStuff`, `Summoning`, `indexOf`  
**Reads:** `BundlesReceived`, `CustomLists`, `Research`  

**Engine residue:** `index-search`

### VaultUpgMaxLV_most

**Inputs:** `t`

```python
if str(t) in CustomLists.Research[63 = VaultUpgMaxLV_most] then 25
    * Summoning("EventShopOwned", 65, 0) else 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`  

### VaultUpgTotal

```python
if cache.DNSM.VaultTotLV is not set:
    cache.DNSM.VaultTotLV = 0
    for index in range(len(CustomLists.UpgradeVault)): # walks save.UpgVault[0..len(CustomLists.UpgradeVault) - 1]
        cache.DNSM.VaultTotLV += save.UpgVault[index]
return cache.DNSM.VaultTotLV
```

**Reads:** `CustomLists`, `DNSM`, `UpgVault`  

### VaultUpgUNLOCKED

```python
cache.DNSM.VaultDN = 0
for index in range(len(CustomLists.UpgradeVault)):
    if Summoning("VaultUpgTotal", 0, 0) >= CustomLists.UpgradeVault[index][6]:
        cache.DNSM.VaultDN += 1
return cache.DNSM.VaultDN
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`  

### WinBonus

**Inputs:** `t`

```python
GetSetBonus_value = GetSetBonus("GODSHARD_SET", "Bonus", 0, 0) + 50
    * Thingies("Have_ban_i", 0, 0)
Ninja_value = 1 + Ninja("PristineBon", 8, 0) / 100
if "Tutorial" in getCurrentSceneName():
    return 0
if t != -1:
    e = cache.DNSM.SummWinBonus is not set
else:
    e = true
if e:
    cache.DNSM.SummWinBonus = []
    e = 0
    while e < 32:
        e += 1
        cache.DNSM.SummWinBonus.push(0)
    for r in range(len(save.Summon[1])):
        if not str(save.Summon[1][r]).startswith("rift"):
            cache.DNSM.SWinBonDN = CustomLists.SummonEnemies[0 = SummoningStoneEnemyId].indexOf(save.Summon[1][r])
            cache.DNSM.SWinBonDN2 = round(
                CustomLists.SummonEnemies[5 = SummoningBattleWinBonus][floor(cache.DNSM.SWinBonDN)]
                  - 1
            )
            cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[7 = SummoningBattleWinBonusValue][floor(cache.DNSM.SWinBonDN)]
    for r in range(floor(save.OptionsListAccount[319])):
        cache.DNSM.SWinBonDN2 = round(CustomLists.SummonEnemies[9 = SummoningEndlessRoundBonus][r
          - 40 * floor(r / 40)] - 1)
        cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[10 = SummoningEndlessRoundAmount][r
          - 40 * floor(r / 40)]
if t == -1:
    return 0
elif t in (20, 22, 24, 31):
    return cache.DNSM.SummWinBonus[floor(t)]
elif t == 19:
    return 3.5
        * cache.DNSM.SummWinBonus[floor(t)] * Ninja_value
        * (1 + 10 * save.GemItemsPurchased[11] / 100)
        * (
            1
            + (
                Sailing("ArtifactBonus", 32, 0)
                + min(10, save.Tasks[2][5][4])
                + AchieveStatus(379 = Spectre Stars)
                + AchieveStatus(373 = Regalis My Beloved) + GetSetBonus_value
            ) / 100
        )
elif t >= 20 and t <= 33:
    return cache.DNSM.SummWinBonus[floor(t)] * Ninja_value
        * (1 + 10 * save.GemItemsPurchased[11] / 100)
        * (
            1
            + (
                Sailing("ArtifactBonus", 32, 0)
                + min(10, save.Tasks[2][5][4])
                + AchieveStatus(379 = Spectre Stars)
                + AchieveStatus(373 = Regalis My Beloved)
                + Summoning("WinBonus", 31, 0)
                + Thingies("EmperorBon", 8, 0) + GetSetBonus_value
            ) / 100
        )
else:
    return 3.5
        * cache.DNSM.SummWinBonus[floor(t)] * Ninja_value
        * (1 + 10 * save.GemItemsPurchased[11] / 100)
        * (
            1
            + (
                Sailing("ArtifactBonus", 32, 0)
                + min(10, save.Tasks[2][5][4])
                + AchieveStatus(379 = Spectre Stars)
                + AchieveStatus(373 = Regalis My Beloved)
                + Summoning("WinBonus", 31, 0)
                + Thingies("EmperorBon", 8, 0) + GetSetBonus_value
            ) / 100
        )
```

**Uses:** `AchieveStatus`, `GetSetBonus`, `Ninja`, `Sailing`, `Summoning`, `Thingies`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `Summon`, `Tasks`  

**Engine residue:** `index-search`, `uncounted-loop`
