# Windwalker

42 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Compass_ACC](#compass_acc)
- [Compass_AttackSpdPCT](#compass_attackspdpct)
- [Compass_CRITDMG](#compass_critdmg)
- [Compass_CRITPCT](#compass_critpct)
- [Compass_DEF](#compass_def)
- [Compass_DMG](#compass_dmg)
- [Compass_HP](#compass_hp)
- [Compass_InvulnSec](#compass_invulnsec)
- [Compass_MASTERY](#compass_mastery)
- [Compass_MoveSpeed](#compass_movespeed)
- [Compass_Range](#compass_range)
- [CompassBonus](#compassbonus)
- [CompassDustQTYbase](#compassdustqtybase)
- [CompassDustType](#compassdusttype)
- [CompassTempest](#compasstempest)
- [CompassUpgCost](#compassupgcost)
- [CompassUpgTotal](#compassupgtotal)
- [CompassUpgXY](#compassupgxy)
- [CurrentEffect](#currenteffect)
- [EffectAmount](#effectamount)
- [ExtraDust](#extradust)
- [InitializeTitanHP](#initializetitanhp)
- [MobWeakness](#mobweakness)
- [PortalCostQTY](#portalcostqty)
- [PortalCostType](#portalcosttype)
- [StampDoubler](#stampdoubler)
- [StampDoublersLeft](#stampdoublersleft)
- [StoneChancePCT](#stonechancepct)
- [TempestAllDropBonus](#tempestalldropbonus)
- [TempestMedallionDropChance](#tempestmedalliondropchance)
- [TempestMultishotPCT](#tempestmultishotpct)
- [TempestNovadustChance](#tempestnovadustchance)
- [TempestRingDrop](#tempestringdrop)
- [TempestRingDropChance](#tempestringdropchance)
- [TempestStoneDropChance](#tempeststonedropchance)
- [TempestWeaponXtraPowerChance](#tempestweaponxtrapowerchance)
- [TempestWepDrop](#tempestwepdrop)
- [TempestWepDropChance](#tempestwepdropchance)
- [TitanWeakness](#titanweakness)
- [TotalTitanKills](#totaltitankills)
- [TotalTitansKilled](#totaltitanskilled)
- [TotBreedzWWz](#totbreedzwwz)

---

### Compass_ACC

```
(
    3
    + Windwalker("CompassBonus", 17, 0)
    + Windwalker("CompassBonus", 19, 0)
    + Windwalker("CompassBonus", 25, 0)
    + Windwalker("CompassBonus", 61, 0)
)
    * (
        1
        + Talent(1, 425 = WINDBORNE)
        * (Windwalker("CompassUpgTotal", 0, 0) / 100) / 100
    )
    * (
        1
        + Windwalker("CompassBonus", 22, 0)
        * getLOG(save.OptionsListAccount[357]) / 100
    )
    * (
        1
        + Windwalker("CompassBonus", 6, 0)
        * len(save.Compass[3]) / 100
    )
    * (
        1
        + (
            Windwalker("CompassBonus", 120, 0)
            + Windwalker("CompassBonus", 124, 0)
            + Windwalker("CompassBonus", 125, 0)
            + Windwalker("CompassBonus", 128, 0)
            + Windwalker("CompassBonus", 131, 0)
            + Windwalker("CompassBonus", 133, 0)
            + Windwalker("CompassBonus", 134, 0)
            + Windwalker("CompassBonus", 136, 0)
            + Windwalker("CompassBonus", 147, 0)
            + Windwalker("CompassBonus", 84, 0) * getLOG(Windwalker("Compass_HP", 0, 0))
            + Windwalker("CompassBonus", 79, 0)
            + Windwalker("CompassBonus", 90, 0)
        ) / 100
    )
```

**Uses:** `Talent`, `Windwalker`, `getLOG`  
**Reads:** `Compass`, `OptionsListAccount`  

### Compass_AttackSpdPCT

```
Windwalker("CompassBonus", 21, 0)
  + (Windwalker("CompassBonus", 69, 0) + EtcBonus("89" = % TEMPEST ATK SPD))
```

**Uses:** `EtcBonus`, `Windwalker`  

### Compass_CRITDMG

```
1 + (
    20
    + (
        Windwalker("CompassBonus", 20, 0)
        + Windwalker("CompassBonus", 123, 0)
    )
    + Windwalker("CompassBonus", 75, 0)
    + EtcBonus("88" = % TEMPEST CRIT DMG)
) / 100
```

**Uses:** `EtcBonus`, `Windwalker`  

### Compass_CRITPCT

```
5 + (Windwalker("CompassBonus", 16, 0)
  + Talent(1, 427 = PUMPIN' POWER)
  * floor(Windwalker("TotBreedzWWz", 0, 0) / 25))
  + Windwalker("CompassBonus", 66, 0)
```

**Uses:** `Talent`, `Windwalker`  

### Compass_DEF

```
(
    1
    + Windwalker("CompassBonus", 29, 0)
    + Windwalker("CompassBonus", 63, 0)
)
    * (
        1
        + Talent(1, 425 = WINDBORNE)
        * (Windwalker("CompassUpgTotal", 0, 0) / 100) / 100
    )
    * (
        1
        + Windwalker("CompassBonus", 30, 0)
        * getLOG(save.OptionsListAccount[358]) / 100
    )
    * (1 + EtcBonus("87" = % TEMPEST DEFENCE) / 100)
    * (
        1
        + (
            Windwalker("CompassBonus", 137, 0)
            + Windwalker("CompassBonus", 138, 0)
            + Windwalker("CompassBonus", 141, 0)
            + Windwalker("CompassBonus", 143, 0)
            + Windwalker("CompassBonus", 144, 0)
            + Windwalker("CompassBonus", 149, 0)
            + Windwalker("CompassBonus", 83, 0)
            + Windwalker("CompassBonus", 91, 0)
        ) / 100
    )
```

**Uses:** `EtcBonus`, `Talent`, `Windwalker`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Compass_DMG

```
cache.DNSM.WWzWepAtk = 0
if "Tempest" in str(save.EquipmentOrder[0][1]):
    i = save.ItemDefinitionsGET[str(save.EquipmentOrder[0][1])].Weapon_Power
      + save.EquipmentMap[0][1].Weapon_Power
    cache.DNSM.WWzWepAtk = i
for _ in range(2):
    if "Tempest" in str(save.EquipmentOrder[0][round(5 + 2 * _)]):
        cache.DNSM.WWzWepAtk += save.ItemDefinitionsGET[str(save.EquipmentOrder[0][round(5
          + 2 * _)])].Weapon_Power + save.EquipmentMap[0][round(5
          + 2 * _)].Weapon_Power
return 5 + (
    Windwalker("CompassBonus", 14, 0)
    + Windwalker("CompassBonus", 15, 0)
    + Windwalker("CompassBonus", 24, 0)
    + Windwalker("CompassBonus", 60, 0)
    + Windwalker("CompassBonus", 81, 0)
)
    * pow(1.05, cache.DNSM.WWzWepAtk)
    * (1 + EtcBonus("86" = % TEMPEST DAMAGE) / 100)
    * (
        1
        + Windwalker("CompassBonus", 23, 0)
        * getLOG(save.OptionsListAccount[360]) / 100
    )
    * pow(
        1
        + Windwalker("CompassBonus", 26, 0) / 100,
        save.OptionsListAccount[232]
    )
    * (
        1
        + Windwalker("CompassBonus", 6, 0)
        * len(save.Compass[3]) / 100
    )
    * (
        1
        + (
            Windwalker("CompassBonus", 119, 0)
            + Windwalker("CompassBonus", 10, 0)
            + Windwalker("CompassBonus", 121, 0)
            + Windwalker("CompassBonus", 122, 0)
            + Windwalker("CompassBonus", 123, 0)
            + Windwalker("CompassBonus", 126, 0)
            + Windwalker("CompassBonus", 127, 0)
            + Windwalker("CompassBonus", 129, 0)
            + Windwalker("CompassBonus", 130, 0)
            + Windwalker("CompassBonus", 132, 0)
            + Windwalker("CompassBonus", 135, 0)
            + Windwalker("CompassBonus", 64, 0)
            + Windwalker("CompassBonus", 78, 0) * getLOG(Windwalker("Compass_HP", 0, 0))
            + Windwalker("CompassBonus", 85, 0)
            + Windwalker("CompassBonus", 94, 0)
            + Talent(1, 420 = TEMPEST FORM)
        ) / 100
    )
```

**Uses:** `EtcBonus`, `Talent`, `Windwalker`, `getLOG`  
**Reads:** `Compass`, `DNSM`, `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`, `OptionsListAccount`  

### Compass_HP

```
(
    10
    + Windwalker("CompassBonus", 28, 0)
    + Windwalker("CompassBonus", 87, 0)
)
    * (
        1
        + (
            Windwalker("CompassBonus", 140, 0)
            + Windwalker("CompassBonus", 146, 0)
            + Windwalker("CompassBonus", 92, 0)
        ) / 100
    )
```

**Uses:** `Windwalker`  

### Compass_InvulnSec

```
2.1 + (
    Windwalker("CompassBonus", 37, 0)
    + Windwalker("CompassBonus", 88, 0)
)
```

**Uses:** `Windwalker`  

### Compass_MASTERY

```
min(0.7, 0.2 + Windwalker("CompassBonus", 70, 0) / 100)
```

**Uses:** `Windwalker`  

### Compass_MoveSpeed

```
Windwalker("CompassBonus", 35, 0)
  + (Windwalker("CompassBonus", 141, 0) + Windwalker("CompassBonus", 62, 0))
```

**Uses:** `Windwalker`  

### Compass_Range

```
Windwalker("CompassBonus", 32, 0) + Windwalker("CompassBonus", 65, 0)
```

**Uses:** `Windwalker`  

### CompassBonus

**Inputs:** `t`

```
if CustomLists.CompassUpg[floor(t)][9] == 1 then (1
  + (Windwalker("CompassBonus", 39, 0) + Windwalker("CompassBonus", 80, 0))
  / 100)
    * save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5]
    else if t == 45 then save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5]
    * pow(2, floor(save.Compass[0][round(t)] / 50))
    else save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5]
```

**Uses:** `Windwalker`  
**Reads:** `Compass`, `CustomLists`  

### CompassDustQTYbase

**Inputs:** `t`

```
if Windwalker("CompassDustType", t, 0) >= 3 then pow(max(1, t - 4999) / 3, 0.9)
    else if Windwalker("CompassDustType", t, 0) >= 2 then pow(max(1, t - 999) / 3, 0.9)
    else if Windwalker("CompassDustType", t, 0) >= 1 then pow(max(1, t - 349)
      / 2, 0.9) else pow(max(1, t) / 2, 0.9)
```

**Uses:** `Windwalker`  

### CompassDustType

**Inputs:** `t`

```
if floor(t) == 145000 or floor(t) == 72000 or floor(t) == 2700 or floor(t) == -1 then 0 else if floor(t) == 310 or floor(t) == 770 or floor(t) == 1500 or floor(t) == 29000 then 1 else if floor(t) == 400000 or floor(t) == 98500 or floor(t) == 865 or floor(t) == -1 then 2 else if floor(t) == 89000 or floor(t) == 12500 or floor(t) == 50000 or floor(t) == -1 then 3 else if t >= 5000 then min(floor(t
  / 35) % 4, 3) else if t >= 1000 then min(floor(t
  / 35) % 3, 2) else if t >= 350 then min(floor(t
  / 35) % 2, 1) else 0
```

### CompassTempest

```
if GetBuffBonuses(420, 1) >= 0.1 and save.NONdummies[67] == 1 and save.BuffsActive[n.__cast(save.PixelHelperActor[2].behaviors.getBehavior("ActorEvents_167"), Ab)._BuffIDsOn.indexOf(420)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `BuffsActive`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`

### CompassUpgCost

**Inputs:** `t`

```
cache.DNSM.WWzCostRed = 1
cache.DNSM.WWzCostSurplus = 0
if t == 45:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 151, 0)
        + Windwalker("CompassBonus", 152, 0)
        + Windwalker("CompassBonus", 153, 0)
    ) / 100
elif t == 43:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 154, 0)
        + Windwalker("CompassBonus", 156, 0)
    ) / 100
elif t == 48:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 155, 0)
        + Windwalker("CompassBonus", 157, 0)
        + Windwalker("CompassBonus", 158, 0)
    ) / 100
elif t == 57:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 159, 0)
        + Windwalker("CompassBonus", 160, 0)
        + Windwalker("CompassBonus", 161, 0)
        + Windwalker("CompassBonus", 168, 0)
    ) / 100
elif t == 51:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 162, 0)
        + Windwalker("CompassBonus", 163, 0)
        + Windwalker("CompassBonus", 164, 0)
        + Windwalker("CompassBonus", 166, 0)
        + Windwalker("CompassBonus", 167, 0)
    ) / 100
elif t == 54:
    cache.DNSM.WWzCostRed = 1 + (
        Windwalker("CompassBonus", 165, 0)
        + Windwalker("CompassBonus", 169, 0)
    ) / 100
if "Path" in str(CustomLists.CompassUpg[floor(t)][10]):
    cache.DNSM.WWzCostSurplus = (
        pow(3 * save.Compass[0][floor(t)], 2) + 12
        * save.Compass[0][floor(t)]
    )
        * pow(1.1, save.Compass[0][floor(t)])
return Summoning("First3MC_CostRedux", 0, 0)
    * Summoning("AllMasterclassCostRedux", 0, 0)
    * (
        cache.DNSM.WWzCostSurplus
        + max(FirebaseStorage.getServerVarLoad("DustCost"), 6.2)
        * (
            1
            / (
                1
                + (
                    Windwalker("CompassBonus", 36, 0)
                    + Windwalker("CompassBonus", 77, 0)
                ) / 100
            )
        )
        * (1 / max(1, cache.DNSM.WWzCostRed))
        * (CustomLists.CompassUpg[floor(t)][1] / 2)
        * max(
            1,
            pow(
                3.69
                - len(CustomLists.RANDOlist[round(105
                  + CustomLists.CompassUpg[floor(t)][10])])
                  / 27,
                CustomLists.RANDOlist[round(105
                  + CustomLists.CompassUpg[floor(t)][10])].indexOf(str(t))
            )
        )
        * pow(
            CustomLists.CompassUpg[floor(t)][2],
            save.Compass[0][floor(t)]
        )
    )
```

**Uses:** `Summoning`, `Windwalker`, `indexOf`  
**Reads:** `Compass`, `CustomLists`, `DNSM`  

**Engine residue:** `index-search`

### CompassUpgTotal

```
if cache.DNSM.CompassTotLV is not set:
    cache.DNSM.CompassTotLV = 0
    for _ in range(len(CustomLists.CompassUpg)):
        cache.DNSM.CompassTotLV += save.Compass[0][_]
return cache.DNSM.CompassTotLV
```

**Reads:** `Compass`, `CustomLists`, `DNSM`  

### CompassUpgXY

**Inputs:** `t`, `i`

```
if i == 0 then if t in n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[14] then round(n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[5][0]
  + n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[4][0]
  + CustomLists.CompassUpg[floor(t)][7]
  * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[1]) else 9999
    else round(
        n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[5][1]
        + n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[4][1]
        + CustomLists.CompassUpg[floor(t)][8]
          * n.__cast(save.PixelHelperActor[26].behaviors.getBehavior("ActorEvents_713"), qb)._GenINFO[1]
    )
```

**Uses:** `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### CurrentEffect

```
if Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 0, 0) and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 2, 0) and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 3, 0) and Windwalker("EffectAmount", 1, 0) > 0 then 1
    else if Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 1, 0) and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 2, 0) and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 3, 0) and Windwalker("EffectAmount", 0, 0) > 0 then 0
    else if Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 0, 0) and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 1, 0) and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 3, 0) and Windwalker("EffectAmount", 2, 0) > 0 then 2
    else if Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 0, 0) and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 1, 0) and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 2, 0) and Windwalker("EffectAmount", 3, 0) > 0 then 3 else -1
```

**Uses:** `Windwalker`  

### EffectAmount

**Inputs:** `t`

```
if t == -1 then 0 else EtcBonus(str(round(80 + t)))
    * (
        1
        + (
            Windwalker("CompassBonus", 8, 0)
            + Windwalker("CompassBonus", 74, 0)
            + Talent(1, 426 = ELEMENTAL MAYHEM)
              * (Windwalker("CompassUpgTotal", 0, 0) / 100)
        ) / 100
    )
```

**Uses:** `EtcBonus`, `Talent`, `Windwalker`  

### ExtraDust

```
(
    1
    + (
        Windwalker("CompassBonus", 31, 0)
        + Windwalker("CompassBonus", 34, 0) * getLOG(save.OptionsListAccount[359])
        + FarmingStuffs("ExoticBonusQTY", 54, 0)
    ) / 100
)
    * (1 + Windwalker("CompassBonus", 38, 0) / 100)
    * Summoning("AllMasterclassDropz", 0, 0)
    * (1 + Summoning2("MeritocBonusz", 25, 0) / 100)
    * (1 + Ninja("PristineBon", 19, 0) / 100)
    * (1 + Thingies("LoreEpiBon", 2, 0) / 100)
    * (
        1
        + (
            EtcBonus("85" = % DUST MULTI)
            + EtcBonus("79" = % EXTRA DUST)
        ) / 100
    )
    * (
        1
        + (
            Thingies("EmperorBon", 4, 0)
            + cache.DNSM.AlchBubbles.A13
        ) / 100
    )
    * (
        1
        + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[132]
        * Talent(1, 423 = ETERNAL HUNT) / 100
    )
    * (
        1
        + (
            Windwalker("CompassBonus", 139, 0)
            + Windwalker("CompassBonus", 142, 0)
            + Windwalker("CompassBonus", 145, 0)
            + Windwalker("CompassBonus", 148, 0)
            + Windwalker("CompassBonus", 150, 0)
            + Windwalker("CompassBonus", 68, 0)
            + Windwalker("CompassBonus", 93, 0)
            + Windwalker("CompassBonus", 89, 0)
            + Talent(1, 421 = COMPASS)
            + ArcadeBonus(47 = +{% Windwalker Dust)
            + MainframeBonus(122)
            + GamingStatType("PaletteBonus", 4, 0)
        ) / 100
    )
```

**Uses:** `ArcadeBonus`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `MainframeBonus`, `Ninja`, `Summoning`, `Summoning2`, `Talent`, `Thingies`, `Windwalker`, `__cast`, `getBehavior`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`

### InitializeTitanHP

```
for _ in range(len(CustomLists.Titans)):
    CustomLists.Titans[_][1] = str((400
      + (123 + 2 * pow(_, 3.5) + 50 * pow(_, 2))
      * pow(2.4, _)))
return 4
```

**Reads:** `CustomLists`  

### MobWeakness

**Inputs:** `t`

```
round(t / 17) % 4
```

### PortalCostQTY

**Inputs:** `t`

```
cache.DNSM.WWzDN2 = 3
    * (
        25
        + 5 * save.CurrentMap
        + CustomLists.MapDetails[floor(t)][0][floor(i)]
          * pow(1.3, (save.CurrentMap - 50 * floor(save.CurrentMap / 50))
          * min(1, floor(save.CurrentMap / 50) + 0.2))
          * pow(4, floor(save.CurrentMap / 50))
    )
return if save.CurrentMap == 1 then 50
    else if cache.DNSM.WWzDN2 < 2000000000 then ceil(cache.DNSM.WWzDN2) else 2000000000
```

**Reads:** `CurrentMap`, `CustomLists`, `DNSM`  

### PortalCostType

```
min(
    floor(save.CurrentMap / 100)
    + floor(save.CurrentMap / 249), 3
)
```

**Reads:** `CurrentMap`  

### StampDoubler

```
100 + (
    AtomCollider("AtomBonuses", 12, 0)
    + (
        Ninja("PristineBon", 20, 0)
        + Windwalker("CompassBonus", 76, 0)
        + GetSetBonus("EMPEROR_SET", "Bonus", 0, 0)
        + 20 * Summoning("EventShopOwned", 18, 0)
        + GamingStatType("PaletteBonus", 23, 0)
        + FarmingStuffs("ExoticBonusQTY", 49, 0)
        + round(save.Spelunk[4][3])
    )
    + Thingies("LegendPTS_bonus", 36, 0)
    + SushiStuff("RoG_BonusQTY", 17, 0)
)
```

**Uses:** `AtomCollider`, `FarmingStuffs`, `GamingStatType`, `GetSetBonus`, `Ninja`, `Summoning`, `SushiStuff`, `Thingies`, `Windwalker`  
**Reads:** `Spelunk`  

### StampDoublersLeft

**Inputs:** `t`

```
if t == 999 then Windwalker("CompassBonus", 44, 0)
  + (save.OptionsListAccount[366] + Summoning("EventShopOwned", 18, 0))
    else round(
        Windwalker("StampDoublersLeft", 999, 0)
        - len(save.Compass[4])
    )
```

**Uses:** `Summoning`, `Windwalker`  
**Reads:** `Compass`, `OptionsListAccount`  

### StoneChancePCT

**Inputs:** `t`

```
if t == 1 then 0
    else GuildBonuses(13 = Bestone) + Holes("GambitBonuses", 4, 0)
```

**Uses:** `GuildBonuses`, `Holes`  

### TempestAllDropBonus

```
if save.OptionsListAccount[365] > 0 then 200
    * (
        1
        + (
            Windwalker("CompassBonus", 7, 0) * max(0, TotalStats("Drop_Rarity") - 1)
            + Windwalker("CompassBonus", 111, 0)
            + Windwalker("CompassBonus", 115, 0)
            + Windwalker("CompassBonus", 116, 0)
        ) / 100
    )
    else 1 + (
        Windwalker("CompassBonus", 7, 0) * max(0, TotalStats("Drop_Rarity") - 1)
        + Windwalker("CompassBonus", 111, 0)
        + Windwalker("CompassBonus", 115, 0)
        + Windwalker("CompassBonus", 116, 0)
    ) / 100
```

**Uses:** `TotalStats`, `Windwalker`  
**Reads:** `OptionsListAccount`  

### TempestMedallionDropChance

```
Windwalker("TempestAllDropBonus", 0, 0)
    * (1 / (5000 * pow(1 + floor(save.CurrentMap / 50), 3)))
    * (
        1
        + (
            Windwalker("CompassBonus", 107, 0)
            + Windwalker("CompassBonus", 72, 0)
        ) / 100
    )
    * (1 + ArcadeBonus(48 = +{% Medallion Chance) / 100)
```

**Uses:** `ArcadeBonus`, `Windwalker`  
**Reads:** `CurrentMap`  

### TempestMultishotPCT

```
Windwalker("CompassBonus", 18, 0)
  + (Windwalker("CompassBonus", 125, 0)
  + Windwalker("CompassBonus", 73, 0)
  + Talent(2, 426 = ELEMENTAL MAYHEM)
  * (Windwalker("CompassUpgTotal", 0, 0) / 100))
```

**Uses:** `Talent`, `Windwalker`  

### TempestNovadustChance

```
0.0001
    * (
        1
        + (
            Windwalker("CompassBonus", 33, 0)
            + Windwalker("CompassBonus", 86, 0)
        ) / 100
    )
```

**Uses:** `Windwalker`  

### TempestRingDrop

**Inputs:** `t`

```
if floor(t / 2) % 42 < 9 then if Windwalker("CompassBonus", 12, 0) >= 1 then floor(t
  / 2) % 42 else -1 else if t == 460 or t == 1260 or t == 2300 or t == 8500 or t == 80000 then 3 else -1
```

**Uses:** `Windwalker`  

### TempestRingDropChance

```
0.0005
    * Windwalker("TempestAllDropBonus", 0, 0)
    * (
        1
        + (
            Windwalker("CompassBonus", 112, 0)
            + Windwalker("CompassBonus", 118, 0)
        ) / 100
    )
```

**Uses:** `Windwalker`  

### TempestStoneDropChance

```
0.0025
    * Windwalker("TempestAllDropBonus", 0, 0)
    * (
        1
        + (
            Windwalker("CompassBonus", 110, 0)
            + Windwalker("CompassBonus", 113, 0)
            + Windwalker("CompassBonus", 82, 0)
        ) / 100
    )
```

**Uses:** `Windwalker`  

### TempestWeaponXtraPowerChance

**Inputs:** `t`

```
if t == 0 then 0
    else if t == 1 then Windwalker("CompassBonus", 117, 0)
    else if t == 2 then Windwalker("CompassBonus", 109, 0)
    else if t == 3 then Windwalker("CompassBonus", 114, 0)
    else Windwalker("CompassBonus", 108, 0)
```

**Uses:** `Windwalker`  

### TempestWepDrop

**Inputs:** `t`

```
if floor(t / 3) % 16 < 5 then if Windwalker("CompassBonus", 3, 0) >= 1 then floor(t
  / 3) % 16 else -1 else if t == 670 or t == 2500 or t == 130000 then 4 else if t == 1850 or t == 7000 or t == 19000 or t == 160000 then 3 else -1
```

**Uses:** `Windwalker`  

### TempestWepDropChance

```
0.000625
    * Windwalker("TempestAllDropBonus", 0, 0)
    * (1 + Windwalker("CompassBonus", 106, 0) / 100)
```

**Uses:** `Windwalker`  

### TitanWeakness

**Inputs:** `t`

```
if CustomLists.Titans[floor(t)][2] < 50 then 0
    else if CustomLists.Titans[floor(t)][2] < 100 then 3
    else if CustomLists.Titans[floor(t)][2] < 150 then 2
    else if CustomLists.Titans[floor(t)][2] < 200 then 1
    else CustomLists.Titans[floor(t)][11] % 4
```

**Reads:** `CustomLists`  

### TotalTitanKills

```
if cache.DNSM.TotalTitanKills is not set:
    cache.DNSM.TotalTitanKills = 0
    for _ in range(len(save.Compass[1])):
        if save.Compass[1][_] == 1:
            cache.DNSM.TotalTitanKills += 1
return cache.DNSM.TotalTitanKills
```

**Reads:** `Compass`, `DNSM`  

### TotalTitansKilled

```
cache.DNSM.WWzDN1 = 0
for _ in range(len(save.Compass[1])):
    if save.Compass[1][_] == 1:
        cache.DNSM.WWzDN1 = round(cache.DNSM.WWzDN1 + 1)
return cache.DNSM.WWzDN1
```

**Reads:** `Compass`, `DNSM`  

### TotBreedzWWz

```
if cache.DNSM.TotBreedzWWz is not set:
    cache.DNSM.TotBreedzWWzDN2 = 0
    for _ in range(4):
        cache.DNSM.TotBreedzWWzDN1 = _
        for i in range(len(save.Breeding[floor(13 + cache.DNSM.TotBreedzWWzDN1)])):
            if save.Breeding[floor(cache.DNSM.TotBreedzWWzDN1 + 13)][i] > 0.5:
                cache.DNSM.TotBreedzWWzDN2 += min(
                    9,
                    floor(pow(Breeding("2ndMulti", "0", cache.DNSM.TotBreedzWWzDN1, i)
                      - 1, 0.8)) + 1
                )
            else:
                cache.DNSM.TotBreedzWWzDN2 += 1
    cache.DNSM.TotBreedzWWz = cache.DNSM.TotBreedzWWzDN2
return cache.DNSM.TotBreedzWWz
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `DNSM`  
