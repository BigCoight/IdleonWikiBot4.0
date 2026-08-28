# Summoning

68 rules, rewritten from the game bundle.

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
- [VaultUpgTotal](#vaultupgtotal)
- [VaultUpgUNLOCKED](#vaultupgunlocked)
- [WinBonus](#winbonus)

---

### AllMasterclassCostRedux

```
Summoning("AllMasterclassCostReduxPrefix", 0, 0)
    * (1 / (1 + Thingies("OrbletMarketBonus", 7, 0) / 100))
```

**Uses:** `Summoning`, `Thingies`  

### AllMasterclassCostReduxPrefix

```
if save.OptionsListAccount[480] < Thingies("LegendPTS_bonus", 23, 0) then if save.BundlesReceived.bon_p == 1 then 0.05 else 0.2
    else if save.BundlesReceived.bon_p == 1 then 0.25 else 1
```

**Uses:** `Thingies`  
**Reads:** `BundlesReceived`, `OptionsListAccount`  

### AllMasterclassDropz

```
(1 + RandomEvent("KillroyBonuses", 4, 0) / 100)
    * (1 + Spelunk("ShopUpgBonus", 49, 0) / 100)
    * (1 + cache.DNSM.AlchVials["7masta"] / 100)
    * (1 + Minehead("Button_Bonuses", 4, 0) / 100)
    * (1 + Companions(38 = Balloonfish))
    * (1 + EtcBonus("101" = % MASTERCLASS DROPS) / 100)
    * (1 + EtcBonus("106" = % BONUS MC DROPS) / 100)
    * (1 + min(RunCodeOfTypeXforThingY("CardLv", "fm_rat"), 25) / 100)
```

**Uses:** `Companions`, `EtcBonus`, `Minehead`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `Spelunk`  
**Reads:** `DNSM`  

### ArcadeGballsExtraPCT

```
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

```
if i == 99 then if t == Summoning("EndlessModifierID", 0, 0) and n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 9 then 1 else 0
    else CustomLists.SummonEnemies[11 = EndlessModifierID][round(n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[174]
      - 40 * floor(n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[174] / 40))]
```

**Uses:** `Summoning`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### EndlessUnlocked

```
if Summoning("SummUpgBonus", 70, 0) == 1 then 1 else 0
```

**Uses:** `Summoning`  

### EventShopOwned

**Inputs:** `t`

```
if str(save.Number2Letter[floor(t)]) in str(save.OptionsListAccount[311]) then 1 else 0
```

**Reads:** `Number2Letter`, `OptionsListAccount`  

### First3MC_CostRedux

```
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

```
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
        * getLOG(save.OptionsListAccount[332]) / 100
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

```
1 + (25 + Summoning("GrimoireUpgBonus", 20, 0)
  + Talent(2, 202 = FAMINE O' FISH)
  * getLOG(SkillStats("FishingEfficiency")))
  / 100
```

**Uses:** `SkillStats`, `Summoning`, `Talent`, `getLOG`  

### Grimoire_CRITPCT

```
10 + (Summoning("GrimoireUpgBonus", 10, 0)
  + Talent(1, 202 = FAMINE O' FISH)
  * getLOG(SkillStats("FishingEfficiency")))
```

**Uses:** `SkillStats`, `Summoning`, `Talent`, `getLOG`  

### Grimoire_DEF

```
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
        * getLOG(save.OptionsListAccount[331]) / 100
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

```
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
            save.OptionsListAccount[334] * Summoning("GrimoireUpgBonus", 13, 0)
            + save.OptionsListAccount[335] * Summoning("GrimoireUpgBonus", 21, 0)
            + save.OptionsListAccount[336] * Summoning("GrimoireUpgBonus", 31, 0)
        ) / 100
    )
    * (
        1
        + Summoning("GrimoireUpgBonus", 18, 0)
        * getLOG(save.OptionsListAccount[330]) / 100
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

```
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

```
0.2
```

### GrimoireBoneQTYbase

**Inputs:** `t`

```
if Summoning("GrimoireBoneType", t, 0) >= 3 then pow(max(1, t - 3699), 0.9)
    else if Summoning("GrimoireBoneType", t, 0) >= 2 then pow(max(1, t - 739), 0.9)
    else if Summoning("GrimoireBoneType", t, 0) >= 1 then pow(max(1, t
      - 189), 0.9) else pow(max(1, t), 0.9)
```

**Uses:** `Summoning`  

### GrimoireBonesDropDEC

```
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
              * getLOG(save.OptionsListAccount[333])
            + ArcadeBonus(40 = +{% Deathbringer Bones)
            + MainframeBonus(121)
            + GamingStatType("PaletteBonus", 22, 0)
            + FarmingStuffs("ExoticBonusQTY", 53, 0)
        ) / 100
    )
    * (
        1
        + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[125]
        * Talent(1, 198 = GRAVEYARD SHIFT) / 100
    )
```

**Uses:** `ArcadeBonus`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `Holes`, `MainframeBonus`, `Ninja`, `Summoning`, `Summoning2`, `Talent`, `Thingies`, `__cast`, `getBehavior`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### GrimoireBoneType

**Inputs:** `t`

```
if floor(t) == 6000 or floor(t) == 12500 or floor(t) == 22000 or floor(t) == 350000 then 0 else if floor(t) == 400000 then 1 else if t >= 3700 then min(floor(t
  / 27) % 4, 3) else if t >= 740 then min(floor(t
  / 27) % 3, 2) else if t >= 190 then min(floor(t
  / 27) % 2, 1) else 0
```

### GrimoireUpgBonus

**Inputs:** `t`

```
if t == 9 or t == 11 or t == 26 or t == 36 or t == 39 or t == 17 or t == 32 or t == 45 then save.Grimoire[round(t)]
    * CustomLists.GrimoireUpg[floor(t)][5]
    else save.Grimoire[round(t)]
    * CustomLists.GrimoireUpg[floor(t)][5]
    * (1 + Summoning("GrimoireUpgBonus", 36, 0) / 100)
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `Grimoire`  

### GrimoireUpgCost

**Inputs:** `t`

```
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

```
if cache.DNSM.GrimoireTotLV is not set:
    cache.DNSM.GrimoireTotLV = 0
    for r in range(len(CustomLists.GrimoireUpg)): # walks save.Grimoire[0..len(CustomLists.GrimoireUpg)
      - 1]
        cache.DNSM.GrimoireTotLV += save.Grimoire[r]
return cache.DNSM.GrimoireTotLV
```

**Reads:** `CustomLists`, `DNSM`, `Grimoire`  

### GrimoireUpgUNLOCKED

```
cache.DNSM.GrimoireDN = 0
for r in range(len(CustomLists.GrimoireUpg)):
    if Summoning("GrimoireUpgTotal", 0, 0) >= CustomLists.GrimoireUpg[r][6]:
        cache.DNSM.GrimoireDN += 1
return cache.DNSM.GrimoireDN
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`  

### GrimoireWraith

```
if GetBuffBonuses(195, 1) >= 1 and save.BuffsActive[n.__cast(save.PixelHelperActor[2].behaviors.getBehavior("ActorEvents_167"), Ab)._BuffIDsOn.indexOf(195)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `BuffsActive`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### HighestLvPlayer

```
cache.DNSM.HiLvPl_qyxw = save.Lv0[0]
for r in range(len(save.GetPlayersUsernames)):
    _ = max(
        _,
        save.PlayerDATABASE[str(save.GetPlayersUsernames[r])].Lv0[0]
    )
    cache.DNSM.HiLvPl_qyxw = _
return cache.DNSM.HiLvPl_qyxw
```

**Reads:** `DNSM`, `GetPlayersUsernames`, `Lv0`, `PlayerDATABASE`  

### isTomeUnlocked

**Inputs:** `t`

```
if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[83] >= Summoning("TomeLvReq", CustomLists.NinjaInfo[32 = isTomeUnlocked].indexOf(str(t)), 0) then 1 else 0
```

**Uses:** `Summoning`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### ManaRegen

```
0.8
    * (
        1
        + (
            Summoning("SummUpgBonus", 5, 0)
            + (
                Summoning("SummUpgBonus", 29, 0)
                + Summoning("SummUpgBonus", 42, 0)
            )
            + 15 * n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[118]
            + n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[162]
            + n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[163]
        ) / 100
    )
```

**Uses:** `Summoning`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### ManaStart

```
Summoning("SummUpgBonus", 16, 0)
```

**Uses:** `Summoning`  

### MaxMana

```
20 * pow(1.5, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[118])
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### OwlCost

**Inputs:** `t`

```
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
    * CustomLists.Owlz[floor(t)][1]
    * pow(
        CustomLists.Owlz[floor(t)][2],
        save.OptionsListAccount[floor(254 + t)]
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `OptionsListAccount`  

### RegionLockMulticharProg

**Inputs:** `t`

```
cache.DNSM.RLMultzDN = 0
for r in range(len(save.GetPlayersUsernames)):
    if (save.UserInfo[0] == save.GetPlayersUsernames[r]):
        if (save.KillsLeft2Advance[floor(t)][0] <= 0):
            cache.DNSM.RLMultzDN += 1
    elif save.PlayerDATABASE[str(save.GetPlayersUsernames[r])].KillsLeft2Advance[floor(t)][0] <= 0:
        cache.DNSM.RLMultzDN += 1
return cache.DNSM.RLMultzDN
```

**Reads:** `DNSM`, `GetPlayersUsernames`, `KillsLeft2Advance`, `PlayerDATABASE`, `UserInfo`  

### RerollCost

```
floor(
    5
    * max(
        0,
        n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[130]
        - (Summoning("SummUpgBonus", 24, 0) - 1)
    )
    * pow(
        1.2,
        n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[130]
        - (Summoning("SummUpgBonus", 24, 0) - 1)
    )
)
```

**Uses:** `Summoning`, `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### RibbonBonus

**Inputs:** `t`

```
1 + (
    floor(5 * t + floor(t / 2) * (4 + 6.5 * floor(t / 5)))
    + floor(t / 4) * (GetSetBonus("EMPEROR_SET", "Bonus", 0, 0) / 4)
    + floor(t / 10) * Dreamstuff("CloudBonus", 73)
) / 100
```

**Uses:** `Dreamstuff`, `GetSetBonus`  

### RibbonShelfUnlocked

```
if Summoning("GrimoireUpgBonus", 4, 0) >= 1 or save.BundlesReceived.bun_v == 1 or save.OptionsListAccount[337] == 1 then 1 else 0
```

**Uses:** `Summoning`  
**Reads:** `BundlesReceived`, `OptionsListAccount`  

### RooBonuses

**Inputs:** `t`

```
if t != -1:
    e = cache.DNSM.RooBonus is not set
else:
    e = true
if e:
    _ = []
    i = _
    cache.DNSM.RooBonus = _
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
    cache.DNSM.RooBonus[0] = 3
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil(save.OptionsListAccount[271] / 7))
    cache.DNSM.RooBonus[1] = 3
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 1) / 7))
    cache.DNSM.RooBonus[2] = 5
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 2) / 7))
    cache.DNSM.RooBonus[3] = 2
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 3) / 7))
    cache.DNSM.RooBonus[4] = 2
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 4) / 7))
    cache.DNSM.RooBonus[5] = 0.5
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 5) / 7))
    cache.DNSM.RooBonus[6] = 3
        * (1 + Thingies("LegendPTS_bonus", 26, 0) / 100)
        * (1 + Companions(51 = Santas Little Helper))
        * (1 + cache.DNSM.RooBonusAll / 100)
        * max(0, ceil((save.OptionsListAccount[271] - 6) / 7))
return if t == -1 then 0 else cache.DNSM.RooBonus[floor(t)]
```

**Uses:** `Companions`, `Summoning`, `Thingies`, `push`  
**Reads:** `DNSM`, `OptionsListAccount`  

### RooCatchFishQTY

```
(1 + min(5, save.OptionsListAccount[275]))
    * max(
        1, 1 + 0.5
        * (save.OptionsListAccount[275] - 5)
        * Summoning("RooMegafeather", 5, 0)
    )
    * Summoning("RooRESETbon", 0, 0)
    * (1 + Summoning("VaultUpgBonus", 45, 0) / 100)
    * (1 + Holes("GambitBonuses", 8, 0) / 100)
    * (1 + Holes2("Fountain_BonTOT", 1, 18) / 100)
    * (1 + Summoning2("MeritocBonusz", 12, 0) / 100)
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

**Uses:** `Holes`, `Holes2`, `Summoning`, `Summoning2`  
**Reads:** `OptionsListAccount`  

### RooCatchRate

```
1
```

### RooCatchRate_S

```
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

```
1
```

### RooCatchREQ

```
30 / (1 + 5 * save.OptionsListAccount[269] / 100)
```

**Reads:** `OptionsListAccount`  

### RooCatchREQ_S

```
7200 / (1 + 4 * save.OptionsListAccount[276] / 100)
```

**Reads:** `OptionsListAccount`  

### RooCatchREQ_T

```
1
    / (1 + 0.05 * save.OptionsListAccount[301]) * 1800
    * (1 / max(1, Summoning("RooRESETbon", 4, 0)))
    * (1 / (1 + 2 * Summoning("RooMegafeather", 4, 0)))
    * (1 / (1 + 2 * Summoning("RooMegafeather", 7, 0)))
```

**Uses:** `Summoning`  
**Reads:** `OptionsListAccount`  

### RooCost

**Inputs:** `t`

```
cache.DNSM.RooDN1 = 1
if t == 0:
    cache.DNSM.RooDN1 = 1 + save.OptionsListAccount[268]
cache.DNSM.RooDN1 *= (1 / (1 + 10 * save.OptionsListAccount[272] / 100))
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
    * CustomLists.Owlz[floor(t + 9)][1]
    * pow(
        CustomLists.Owlz[floor(t + 9)][2],
        save.OptionsListAccount[floor(268 + t)]
    )
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`  

### RooCost_T

**Inputs:** `t`

```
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

```
if save.OptionsListAccount[279] > t then if t == 11 then save.OptionsListAccount[279]
  - 11 else 1 else 0
```

**Reads:** `OptionsListAccount`  

### RooNextUpgReq

```
CustomLists.Owlz[floor(9 + n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[12])][3]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### RooRESETbon

**Inputs:** `t`

```
if t == 0:
    _ = 1 + 0.4 * save.OptionsListAccount[291]
elif t == 1:
    _ = 1 + 0.3 * save.OptionsListAccount[292]
elif t == 2:
    _ = 1 + 0.15 * save.OptionsListAccount[293]
elif t == 3:
    _ = 1 + 0.04 * save.OptionsListAccount[294]
else:
    _ = 1 + 0.2 * save.OptionsListAccount[295]
i.RooDN3 = _
cache.DNSM.RooDN4 = 1
if t != 3 and save.OptionsListAccount[floor(291 + t)] > 0:
    cache.DNSM.RooDN4 = 1 + 0.04 * save.OptionsListAccount[294]
return cache.DNSM.RooDN3
    * cache.DNSM.RooDN4
```

**Reads:** `DNSM`, `OptionsListAccount`  

### RooShinyLuck

```
Summoning("RooRESETbon", 1, 0)
```

**Uses:** `Summoning`  

### RooShinyMulti

**Inputs:** `t`

```
if t < 0 then (i = cache.DNSM
"RooTotalShiny" in i and t != -99 or (cache.DNSM.RooDN2 = 1
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 0, 0)
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 1, 0)
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 2, 0)
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 3, 0)
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 4, 0)
cache.DNSM.RooDN2 *= Summoning("RooShinyMulti", 5, 0)
cache.DNSM.RooTotalShiny = cache.DNSM.RooDN2)
cache.DNSM.RooTotalShiny) else (cache.DNSM.RooDN1 = 1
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
1 + cache.DNSM.RooDN1 * log(max(1, save.OptionsListAccount[round(281 + t)])) / 100)
```

**Uses:** `Summoning`  
**Reads:** `DNSM`, `OptionsListAccount`  

### RooTarOwned

```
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

### SummUpgBonus

**Inputs:** `t`

```
cache.DNSM.SumUpgMoltoz = 1
if t in save.Holes[28]:
    cache.DNSM.SumUpgMoltoz = 2 + (
        max(0, getbonus2(1, 597, -1) / 100 - 1)
        + Summoning("SummUpgBonus", 78, 0) / 100
    )
if Thingies("SumStoneTrialz", CustomLists.SummonUPG[floor(t)][2], 0) > 0 and CustomLists.SummonUPG[floor(t)][10] == 1:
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

```
if t == 0 then n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[143][9]
    else n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[143][floor(t)]
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TomeBonus

**Inputs:** `t`

```
if null == n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo then 0 else if t == 0 then 10
    * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
      / 100), 0.7)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 17, 0)
            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
        ) / 100
    )
    else if t == 1 then if save.OptionsListAccount[196] == 1 then 4
    * pow(floor(max(0, n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
      - 4000) / 100), 0.7)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 17, 0)
            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
        ) / 100
    ) else 0
    else if t == 2 then if save.OptionsListAccount[197] == 1 then 2
    * pow(floor(max(0, n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
      - 8000) / 100), 0.7)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 17, 0)
            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
        ) / 100
    ) else 0
    else if t == 3 then cache.DNSM.AlchBubbles.W8
    else if t == 4 then cache.DNSM.AlchBubbles.A9
    else if t == 5 then cache.DNSM.AlchBubbles.M9
    else if t == 6 then if Summoning("EventShopOwned", 0, 0) == 1 then 4
    * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
      / 1000), 0.4)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 17, 0)
            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
        ) / 100
    ) else 0
    else if t == 7 and Summoning("EventShopOwned", 27, 0) == 1 then 3
    * pow(floor(n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
      / 1000), 0.3)
    * (
        1
        + (
            Summoning("GrimoireUpgBonus", 17, 0)
            + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
        ) / 100
    ) else 0
```

**Uses:** `GetSetBonus`, `Summoning`, `__cast`, `getBehavior`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### TomeLvReq

**Inputs:** `t`

```
40 * t + (5 * max(0, t - 35) + (10
  * max(0, t - 60) + (10 * max(0, t - 80) + 15 * max(0, t - 100))))
  + 350
```

### TomePCT

**Inputs:** `t`

```
if cache.DNSM.TomeQTY is set then if Summoning(
    "isTomeUnlocked", t, 0
) == 0 then 0
    else if CustomLists.Tome[floor(t)][2] == 0 then if cache.DNSM.TomeQTY[floor(t)] < 0 then 0
    else pow(
        1.7
        * cache.DNSM.TomeQTY[floor(t)]
        / (
            cache.DNSM.TomeQTY[floor(t)]
            + CustomLists.Tome[floor(t)][1]
        ), 0.7
    )
    else if CustomLists.Tome[floor(t)][2] == 1 then 2.4
    * getLOG(cache.DNSM.TomeQTY[floor(t)])
    / (
        2
        * getLOG(cache.DNSM.TomeQTY[floor(t)])
        + CustomLists.Tome[floor(t)][1]
    )
    else if CustomLists.Tome[floor(t)][2] == 2 then min(1, cache.DNSM.TomeQTY[floor(t)]
      / CustomLists.Tome[floor(t)][1])
    else if CustomLists.Tome[floor(t)][2] == 3 then if cache.DNSM.TomeQTY[floor(t)] > 5
    * CustomLists.Tome[floor(t)][1] then 0
    else pow(
        1.2
        * (
            6
            * CustomLists.Tome[floor(t)][1]
            - cache.DNSM.TomeQTY[floor(t)]
        )
        / (
            7
            * CustomLists.Tome[floor(t)][1]
            - cache.DNSM.TomeQTY[floor(t)]
        ), 5
    )
    else if CustomLists.Tome[floor(t)][2] == 4 then pow(2
      * min(CustomLists.Tome[floor(t)][1], cache.DNSM.TomeQTY[floor(t)])
      / (min(CustomLists.Tome[floor(t)][1], cache.DNSM.TomeQTY[floor(t)])
      + CustomLists.Tome[floor(t)][1]), 0.7) else 0 else 0
```

**Uses:** `Summoning`, `getLOG`  
**Reads:** `CustomLists`, `DNSM`  

### TomePTS

**Inputs:** `t`

```
ceil(
    Summoning("TomePCT", t, 0)
    * CustomLists.Tome[floor(t)][3]
)
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`  

### UnitCost

**Inputs:** `t`, `i`

```
if n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 9 then if i == 1 then ceil(floor(save.OptionsListAccount[319]
  / 8) + min(CustomLists.SummonUnits[floor(t)][6]
  * randomFloatBetween(0.5, 1), CustomLists.SummonUnits[floor(t)][6]
  - 1))
    else ceil(
        floor(save.OptionsListAccount[319] / 8)
        + CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1)
    )
    else if n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 10 or n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[146] == 11 then if i == 1 then ceil((1
      + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 120)
      / 2) * (ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 15)
      + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189] / 60)
      + CustomLists.SummonUnits[floor(t)][6]
      * randomFloatBetween(0.5, 1)))
    else if i == 3 then ceil(
        (1 + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
          / 120) / 2)
        * (
            3
            + ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
              / 15)
            + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
              / 60) + 35 * randomFloatBetween(0.5, 2)
        )
    )
    else ceil(
        (1 + floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
          / 120) / 2)
        * (
            ceil(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
              / 15)
            + 5 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[189]
              / 60)
            + CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 2)
        )
    )
    else if i == 1 then ceil(min(CustomLists.SummonUnits[floor(t)][6]
      * randomFloatBetween(0.5, 1), CustomLists.SummonUnits[floor(t)][6]
      - 1))
    else ceil(CustomLists.SummonUnits[floor(t)][6] * randomFloatBetween(0.5, 1))
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### UnitDMG

**Inputs:** `t`

```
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
        * n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[185]
          / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 47, 0)
        * max(
            0,
            n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[124]
            - n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[123]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 60, 0)
        * max(0, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[170])
          / 100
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
        * n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[185]
          / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 47, 0)
        * max(
            0,
            n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[124]
            - n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[123]
        ) / 100
    )
    * (
        1
        + Summoning("SummUpgBonus", 60, 0)
        * max(0, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[170])
          / 100
    )
```

**Uses:** `Summoning`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### UnitDODGE

**Inputs:** `t`

```
if t == 4 then min(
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

```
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
            * max(0, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[170])
              / 100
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
            * max(0, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[170])
              / 100
        )
    )
```

**Uses:** `Summoning`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### UnitSpd

**Inputs:** `t`

```
CustomLists.SummonUnits[floor(t)][1]
    * (1 + -0.4 * Summoning("EndlessModifierID", 0, 99))
    * (1 + 0.7 * Summoning("EndlessModifierID", 1, 99))
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`  

### UpgCost

**Inputs:** `t`

```
1
    / (
        1
        + getbonus2(1, 595, -1)
        * max(0, floor(cache.DNSM.CalcTalentMAP[595] / 100)) / 100
    )
    * (1 / (1 + Summoning("SummUpgBonus", 49, 0) / 100))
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
    * (
        1
        / (
            1
            + Summoning("SummUpgBonus", 75, 0)
            * max(0, n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[170])
              / 100
        )
    )
    * CustomLists.SummonUPG[floor(t)][4]
    * pow(
        CustomLists.SummonUPG[floor(t)][5],
        save.Summon[0][floor(t)]
    )
```

**Uses:** `ArcaneType`, `Summoning`, `SushiStuff`, `__cast`, `getBehavior`, `getbonus2`  
**Reads:** `CustomLists`, `DNSM`, `OptionsListAccount`, `PixelHelperActor`, `Summon`  

**Engine residue:** `engine-behavior`, `engine-cast`

### VaultKillzTotal

**Inputs:** `t`

```
if cache.DNSM.VaultKillzTOT is not set:
    _ = []
    cache.DNSM = _
    cache.DNSM.VaultKillzTOT = _
    for r in range(4):
        cache.DNSM.VaultKillzDN3 = if r == 0 then 14 else if r == 1 then 24 else if r == 2 then 13 else 8
        cache.DNSM.VaultKillzDN4 = 0
        _ = CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0]
          - save.KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
        cache.DNSM.VaultKillzDN4 = _
        r = len(s = keys(save.PlayerDATABASE))
        u = 0
        for (u < r):
            _ = s[u++]
            if save.UserInfo[0] != _:
                cache.DNSM.VaultKillzDN4 += (
                    CustomLists.MapDetails[floor(cache.DNSM.VaultKillzDN3)][0][0]
                    - save.PlayerDATABASE[str(_)].KillsLeft2Advance[floor(cache.DNSM.VaultKillzDN3)][0]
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
        for _ in range(len(save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)])):
            if save.Tasks[3][floor(cache.DNSM.VaultKillzDN3)][_] == 1:
                cache.DNSM.VaultKillzDN4 += 1
    cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    cache.DNSM.VaultKillzDN4 = 0
    for r in range(4):
        cache.DNSM.VaultKillzDN3 = r
        for _ in range(len(save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)])):
            cache.DNSM.VaultKillzDN4 = round(
                cache.DNSM.VaultKillzDN4
                + min(
                    100,
                    save.CauldronInfo[floor(cache.DNSM.VaultKillzDN3)][_]
                )
            )
    cache.DNSM.VaultKillzTOT.push(cache.DNSM.VaultKillzDN4)
    _ = CustomLists.MapDetails[101 = VaultKillzTotal][0][0]
      - save.KillsLeft2Advance[101][0]
    cache.DNSM.VaultKillzDN4 = _
    r = len(s = keys(save.PlayerDATABASE))
    u = 0
    for (u < r):
        _ = s[u++]
        if save.UserInfo[0] != _:
            cache.DNSM.VaultKillzDN4 += (
                CustomLists.MapDetails[101 = VaultKillzTotal][0][0]
                - save.PlayerDATABASE[str(_)].KillsLeft2Advance[101][0]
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

```
if "Tutorial" not in getCurrentSceneName() then if t == 32 or t == 1 or t == 6 or t == 7 or t == 8 or t == 9 or t == 13 or t == 999 or t == 999 or t == 33 or t == 36 or t == 40 or t == 42 or t == 43 or t == 44 or t == 49 or t == 51 or t == 52 or t == 53 or t == 57 or t == 61 or t == 89 or t == 64 or t == 70 or t == 73 or t == 74 or t == 76 or t == 79 or t == 85 or t == 86 or t == 88 then save.UpgVault[round(t)]
    * CustomLists.UpgradeVault[floor(t)][5]
    else if t == 0 then (
        save.UpgVault[round(t)] * CustomLists.UpgradeVault[floor(t)][5]
        + max(0, save.UpgVault[round(t)] - 25)
        + max(0, save.UpgVault[round(t)] - 50)
        + max(0, save.UpgVault[round(t)] - 100)
    )
    * (1 + Summoning("VaultUpgBonus", 32, 0) / 100)
    else if t == 60 then (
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
    else if t < 32 then save.UpgVault[round(t)]
    * CustomLists.UpgradeVault[floor(t)][5]
    * (1 + Summoning("VaultUpgBonus", 32, 0) / 100)
    else if t < 61 then save.UpgVault[round(t)]
    * CustomLists.UpgradeVault[floor(t)][5]
    * (1 + Summoning("VaultUpgBonus", 61, 0) / 100)
    else if t < 89 then save.UpgVault[round(t)]
    * CustomLists.UpgradeVault[floor(t)][5]
    * (1 + Summoning("VaultUpgBonus", 89, 0) / 100) else 0 else 0
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `UpgVault`  

### VaultUpgCost

**Inputs:** `t`

```
if t < 33 then max(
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
        save.UpgVault[round(t)]
        + (
            CustomLists.UpgradeVault[floor(t)][1]
            + save.UpgVault[round(t)]
        )
        * pow(
            CustomLists.UpgradeVault[floor(t)][2],
            save.UpgVault[round(t)]
        )
    )
    else max(0.01, 1 / (1 + save.OptionsListAccount[437] / 100))
    * max(0.1, 1 - Companions(99 = Cryosnake) / 100)
    * max(0.1, 1 - max(SushiStuff("RoG_BonusQTY", 38, 0), SushiStuff("RoG_BonusQTY", 47, 0))
      / 100) * pow(1.1, max(0, t - 61))
    * (
        save.UpgVault[round(t)]
        + (
            CustomLists.UpgradeVault[floor(t)][1]
            + save.UpgVault[round(t)]
        )
        * pow(
            CustomLists.UpgradeVault[floor(t)][2],
            save.UpgVault[round(t)]
        )
    )
```

**Uses:** `Companions`, `Summoning`, `SushiStuff`  
**Reads:** `CustomLists`, `OptionsListAccount`, `UpgVault`  

### VaultUpgMaxLV

**Inputs:** `t`

```
if str(t) in CustomLists.Research[26 = VaultUpgMaxLV] then if CustomLists.Research[29 = VaultUpgMaxLV][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))] == 1 then round(CustomLists.UpgradeVault[floor(t)][4]
  + (max(0, min(10, 10 * save.BundlesReceived.bon_u))
  + (1 + (ResearchStuff("Grid_Bonus", 169, 1) + Summoning("EventShopOwned", 40, 0)))
  * save.Research[12][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))]))
    else round(
        CustomLists.UpgradeVault[floor(t)][4]
        + max(0, min(10, 10 * save.BundlesReceived.bon_u))
        + save.Research[12][CustomLists.Research[26 = VaultUpgMaxLV].indexOf(str(t))]
    )
    else if CustomLists.UpgradeVault[floor(t)][4] >= 2 then round(CustomLists.UpgradeVault[floor(t)][4]
      + max(0, min(10, 10 * save.BundlesReceived.bon_u)))
    else CustomLists.UpgradeVault[floor(t)][4]
```

**Uses:** `ResearchStuff`, `Summoning`, `indexOf`  
**Reads:** `BundlesReceived`, `CustomLists`, `Research`  

**Engine residue:** `index-search`

### VaultUpgTotal

```
if cache.DNSM.VaultTotLV is not set:
    cache.DNSM.VaultTotLV = 0
    for r in range(len(CustomLists.UpgradeVault)): # walks save.UpgVault[0..len(CustomLists.UpgradeVault)
      - 1]
        cache.DNSM.VaultTotLV += save.UpgVault[r]
return cache.DNSM.VaultTotLV
```

**Reads:** `CustomLists`, `DNSM`, `UpgVault`  

### VaultUpgUNLOCKED

```
cache.DNSM.VaultDN = 0
for r in range(len(CustomLists.UpgradeVault)):
    if Summoning("VaultUpgTotal", 0, 0) >= CustomLists.UpgradeVault[r][6]:
        cache.DNSM.VaultDN += 1
return cache.DNSM.VaultDN
```

**Uses:** `Summoning`  
**Reads:** `CustomLists`, `DNSM`  

### WinBonus

**Inputs:** `t`

```
if ("Tutorial" in getCurrentSceneName()):
    return 0
if t != -1:
    e = cache.DNSM.SummWinBonus is not set
else:
    e = true
if e:
    _ = []
    i = _
    cache.DNSM.SummWinBonus = _
    e = 0
    for (e < 32):
        e++
        cache.DNSM.SummWinBonus.push(0)
    for r in range(len(save.Summon[1])):
        if not str(save.Summon[1][r]).startswith("rift"):
            cache.DNSM.SWinBonDN = CustomLists.SummonEnemies[0 = WinBonus].indexOf(save.Summon[1][r])
            cache.DNSM.SWinBonDN2 = round(
                CustomLists.SummonEnemies[5 = WinBonus][floor(cache.DNSM.SWinBonDN)] - 1
            )
            cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[7 = WinBonus][floor(cache.DNSM.SWinBonDN)]
    for r in range(floor(save.OptionsListAccount[319])):
        cache.DNSM.SWinBonDN2 = round(CustomLists.SummonEnemies[9 = WinBonus][r
          - 40 * floor(r / 40)] - 1)
        cache.DNSM.SummWinBonus[floor(cache.DNSM.SWinBonDN2)] += CustomLists.SummonEnemies[10 = WinBonus][r
          - 40 * floor(r / 40)]
return if t == -1 then 0 else if t == 20 or t == 22 or t == 24 or t == 31 then cache.DNSM.SummWinBonus[floor(t)] else if t == 19 then 3.5
    * cache.DNSM.SummWinBonus[floor(t)]
    * (1 + Ninja("PristineBon", 8, 0) / 100)
    * (1 + 10 * save.GemItemsPurchased[11] / 100)
    * (
        1
        + (
            Sailing("ArtifactBonus", 32, 0)
            + min(10, save.Tasks[2][5][4])
            + AchieveStatus(379 = Spectre Stars)
            + AchieveStatus(373 = Regalis My Beloved)
            + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
        ) / 100
    )
    else if t >= 20 and t <= 33 then cache.DNSM.SummWinBonus[floor(t)]
    * (1 + Ninja("PristineBon", 8, 0) / 100)
    * (1 + 10 * save.GemItemsPurchased[11] / 100)
    * (
        1
        + (
            Sailing("ArtifactBonus", 32, 0)
            + min(10, save.Tasks[2][5][4])
            + AchieveStatus(379 = Spectre Stars)
            + AchieveStatus(373 = Regalis My Beloved)
            + Summoning("WinBonus", 31, 0)
            + Thingies("EmperorBon", 8, 0)
            + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
        ) / 100
    ) else 3.5
    * cache.DNSM.SummWinBonus[floor(t)]
    * (1 + Ninja("PristineBon", 8, 0) / 100)
    * (1 + 10 * save.GemItemsPurchased[11] / 100)
    * (
        1
        + (
            Sailing("ArtifactBonus", 32, 0)
            + min(10, save.Tasks[2][5][4])
            + AchieveStatus(379 = Spectre Stars)
            + AchieveStatus(373 = Regalis My Beloved)
            + Summoning("WinBonus", 31, 0)
            + Thingies("EmperorBon", 8, 0)
            + GetSetBonus("GODSHARD_SET", "Bonus", 0, 0)
        ) / 100
    )
```

**Uses:** `AchieveStatus`, `GetSetBonus`, `Ninja`, `Sailing`, `Summoning`, `Thingies`, `indexOf`, `push`  
**Reads:** `CustomLists`, `DNSM`, `GemItemsPurchased`, `OptionsListAccount`, `Summon`, `Tasks`  

**Engine residue:** `index-search`, `post-increment`, `uncounted-loop`
