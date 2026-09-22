# Windwalker

44 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CanWeEnterPortal](#canweenterportal)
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
- [TitanKillReqTown](#titankillreqtown)
- [TitanWeakness](#titanweakness)
- [TotalTitanKills](#totaltitankills)
- [TotalTitansKilled](#totaltitanskilled)
- [TotBreedzWWz](#totbreedzwwz)

---

### CanWeEnterPortal

**Inputs:** `t`, `i`

```python
if Windwalker("CompassTempest", 0, 0) == 1 then if t % 50 == 0 then if i == 0
    then if Windwalker("TotalTitansKilled", 0, 0) >= Windwalker("TitanKillReqTown", t, 0)
    and (
        save.OptionsListAccount[387] != 1
        or save.KillsLeft2Advance[floor(t)][floor(max(0, i))] < 1
    ) then 1 else 0 else 1
    else if t + ("temp" + i) in save.Compass[2] or i < 0 then 1 else 0
    else if ArcaneType("TesseractArcanist", 0, 0) == 1
    then if t + ("temp" + i) in save.Tess[0] or i < 0 then 1 else if t % 50 == 0 then if i == 0
    then if t + ("temp" + i) in save.Tess[0] then 1 else 0 else 1 else 0
    else if save.KillsLeft2Advance[floor(t)][floor(max(0, i))] < 1
    then if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Quest105 >= 1
    then if save.PixelHelperActor[26].ActorEvents_713._GenINFO[140] == 1 then 1 else 0 else 1 else 0
```

**Uses:** `ArcaneType`, `Windwalker`  
**Reads:** `Compass`, `KillsLeft2Advance`, `OptionsListAccount`, `PixelHelperActor`, `Tess`  

**Engine residue:** `engine-behavior`

### Compass_ACC

```python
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
        * getLOG(save.OptionsListAccount[357 = Compass stardust]) / 100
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

```python
Windwalker("CompassBonus", 21, 0)
  + (Windwalker("CompassBonus", 69, 0) + EtcBonus("89" = % TEMPEST ATK SPD))
```

**Uses:** `EtcBonus`, `Windwalker`  

### Compass_CRITDMG

```python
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

```python
5 + (Windwalker("CompassBonus", 16, 0)
  + Talent(1, 427 = PUMPIN' POWER)
  * floor(Windwalker("TotBreedzWWz", 0, 0) / 25))
  + Windwalker("CompassBonus", 66, 0)
```

**Uses:** `Talent`, `Windwalker`  

### Compass_DEF

```python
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
        * getLOG(save.OptionsListAccount[358 = Compass moondust]) / 100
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

```python
cache.DNSM.WWzWepAtk = 0
if "Tempest" in str(save.EquipmentOrder[0][1]):
    i = save.ItemDefinitionsGET[str(save.EquipmentOrder[0][1])].Weapon_Power
      + save.EquipmentMap[0][1].Weapon_Power
    cache.DNSM.WWzWepAtk = i
for index in range(2):
    if "Tempest" in str(save.EquipmentOrder[0][round(5 + 2 * index)]):
        i = cache.DNSM.WWzWepAtk
        i += save.ItemDefinitionsGET[str(save.EquipmentOrder[0][round(5
          + 2 * index)])].Weapon_Power
          + save.EquipmentMap[0][round(5
          + 2 * index)].Weapon_Power
        cache.DNSM.WWzWepAtk = i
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
        * getLOG(save.OptionsListAccount[360 = Compass cooldust]) / 100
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

```python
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

```python
2.1 + (
    Windwalker("CompassBonus", 37, 0)
    + Windwalker("CompassBonus", 88, 0)
)
```

**Uses:** `Windwalker`  

### Compass_MASTERY

```python
min(0.7, 0.2 + Windwalker("CompassBonus", 70, 0) / 100)
```

**Uses:** `Windwalker`  

### Compass_MoveSpeed

```python
Windwalker("CompassBonus", 35, 0)
  + (Windwalker("CompassBonus", 141, 0) + Windwalker("CompassBonus", 62, 0))
```

**Uses:** `Windwalker`  

### Compass_Range

```python
Windwalker("CompassBonus", 32, 0) + Windwalker("CompassBonus", 65, 0)
```

**Uses:** `Windwalker`  

### CompassBonus

**Inputs:** `t`

```python
if CustomLists.CompassUpg[floor(t)][9] == 1
    then (
        1
        + (
            Windwalker("CompassBonus", 39, 0)
            + Windwalker("CompassBonus", 80, 0)
        ) / 100
    )
    * save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5] else if t == 45
    then save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5]
    * pow(2, floor(save.Compass[0][round(t)] / 50))
    else save.Compass[0][round(t)]
    * CustomLists.CompassUpg[floor(t)][5]
```

**Uses:** `Windwalker`  
**Reads:** `Compass`, `CustomLists`  

### CompassDustQTYbase

**Inputs:** `t`

```python
if Windwalker("CompassDustType", t, 0) >= 3:
    return pow(max(1, t - 4999) / 3, 0.9)
elif Windwalker("CompassDustType", t, 0) >= 2:
    return pow(max(1, t - 999) / 3, 0.9)
elif Windwalker("CompassDustType", t, 0) >= 1:
    return pow(max(1, t - 349) / 2, 0.9)
else:
    return pow(max(1, t) / 2, 0.9)
```

**Uses:** `Windwalker`  

### CompassDustType

**Inputs:** `t`

```python
if floor(t) in (145000, 72000, 2700, -1):
    return 0
elif floor(t) in (310, 770, 1500, 29000):
    return 1
elif floor(t) in (400000, 98500, 865, -1):
    return 2
elif floor(t) in (89000, 12500, 50000, -1):
    return 3
elif t >= 5000:
    return min(floor(t / 35) % 4, 3)
elif t >= 1000:
    return min(floor(t / 35) % 3, 2)
elif t >= 350:
    return min(floor(t / 35) % 2, 1)
else:
    return 0
```

### CompassTempest

```python
if GetBuffBonuses(420, 1) >= 0.1
    and save.NONdummies[67] == 1
    and save.BuffsActive[save.PixelHelperActor[2].ActorEvents_167._BuffIDsOn.indexOf(420)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `indexOf`  
**Reads:** `BuffsActive`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### CompassUpgCost

**Inputs:** `t`

```python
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

```python
if cache.DNSM.CompassTotLV is not set:
    cache.DNSM.CompassTotLV = 0
    for index in range(len(CustomLists.CompassUpg)):
        cache.DNSM.CompassTotLV += save.Compass[0][index]
return cache.DNSM.CompassTotLV
```

**Reads:** `Compass`, `CustomLists`, `DNSM`  

### CompassUpgXY

**Inputs:** `t`, `i`

```python
if i == 0
    then if t in save.PixelHelperActor[26].ActorEvents_713._GenINFO[14]
    then round(
        save.PixelHelperActor[26].ActorEvents_713._GenINFO[5][0]
        + save.PixelHelperActor[26].ActorEvents_713._GenINFO[4][0]
        + CustomLists.CompassUpg[floor(t)][7]
          * save.PixelHelperActor[26].ActorEvents_713._GenINFO[1]
    ) else 9999
    else round(
        save.PixelHelperActor[26].ActorEvents_713._GenINFO[5][1]
        + save.PixelHelperActor[26].ActorEvents_713._GenINFO[4][1]
        + CustomLists.CompassUpg[floor(t)][8]
          * save.PixelHelperActor[26].ActorEvents_713._GenINFO[1]
    )
```

**Reads:** `CustomLists`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### CurrentEffect

```python
if Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 0, 0)
    and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 2, 0)
    and Windwalker("EffectAmount", 1, 0) >= Windwalker("EffectAmount", 3, 0)
    and Windwalker("EffectAmount", 1, 0) > 0:
    return 1
elif Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 1, 0)
    and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 2, 0)
    and Windwalker("EffectAmount", 0, 0) >= Windwalker("EffectAmount", 3, 0)
    and Windwalker("EffectAmount", 0, 0) > 0:
    return 0
elif Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 0, 0)
    and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 1, 0)
    and Windwalker("EffectAmount", 2, 0) >= Windwalker("EffectAmount", 3, 0)
    and Windwalker("EffectAmount", 2, 0) > 0:
    return 2
elif Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 0, 0)
    and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 1, 0)
    and Windwalker("EffectAmount", 3, 0) >= Windwalker("EffectAmount", 2, 0)
    and Windwalker("EffectAmount", 3, 0) > 0:
    return 3
else:
    return -1
```

**Uses:** `Windwalker`  

### EffectAmount

**Inputs:** `t`

```python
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

```python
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
        + save.PixelHelperActor[8].ActorEvents_481._GenINFO[132]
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

**Uses:** `ArcadeBonus`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `MainframeBonus`, `Ninja`, `Summoning`, `Summoning2`, `Talent`, `Thingies`, `Windwalker`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### InitializeTitanHP

```python
for index in range(len(CustomLists.Titans)):
    CustomLists.Titans[index][1] = str((400
      + (123 + 2 * pow(index, 3.5) + 50 * pow(index, 2))
      * pow(2.4, index)))
return 4
```

**Reads:** `CustomLists`  

### MobWeakness

**Inputs:** `t`

```python
round(t / 17) % 4
```

### PortalCostQTY

**Inputs:** `t`

```python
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
    else if cache.DNSM.WWzDN2 < 2000000000
    then ceil(cache.DNSM.WWzDN2) else 2000000000
```

**Reads:** `CurrentMap`, `CustomLists`, `DNSM`  

### PortalCostType

```python
min(
    floor(save.CurrentMap / 100)
    + floor(save.CurrentMap / 249), 3
)
```

**Reads:** `CurrentMap`  

### StampDoubler

```python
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
    + JellyOperation("RoG_BonusQTY", 50, 0) / 100
)
```

**Uses:** `AtomCollider`, `FarmingStuffs`, `GamingStatType`, `GetSetBonus`, `JellyOperation`, `Ninja`, `Summoning`, `SushiStuff`, `Thingies`, `Windwalker`  
**Reads:** `Spelunk`  

### StampDoublersLeft

**Inputs:** `t`

```python
if t == 999
    then Windwalker("CompassBonus", 44, 0)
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

```python
if t == 1 then 0
    else GuildBonuses(13 = Bestone) + Holes("GambitBonuses", 4, 0)
```

**Uses:** `GuildBonuses`, `Holes`  

### TempestAllDropBonus

```python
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

**Follows on to:** [Drop_Rarity](TotalStats.md#drop_rarity)

### TempestMedallionDropChance

```python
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

```python
min(
    800, Windwalker("CompassBonus", 18, 0)
    + Windwalker("CompassBonus", 125, 0)
    + Windwalker("CompassBonus", 73, 0)
    + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100)
)
```

**Uses:** `Talent`, `Windwalker`  

### TempestNovadustChance

```python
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

```python
if floor(t / 2) % 42 < 9:
    return if Windwalker("CompassBonus", 12, 0) >= 1 then floor(t / 2) % 42 else -1
elif t in (460, 1260, 2300, 8500, 80000):
    return 3
else:
    return -1
```

**Uses:** `Windwalker`  

### TempestRingDropChance

```python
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

```python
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

```python
if t == 0:
    return 0
elif t == 1:
    return Windwalker("CompassBonus", 117, 0)
elif t == 2:
    return Windwalker("CompassBonus", 109, 0)
elif t == 3:
    return Windwalker("CompassBonus", 114, 0)
else:
    return Windwalker("CompassBonus", 108, 0)
```

**Uses:** `Windwalker`  

### TempestWepDrop

**Inputs:** `t`

```python
if floor(t / 3) % 16 < 5:
    return if Windwalker("CompassBonus", 3, 0) >= 1 then floor(t / 3) % 16 else -1
elif t == 670 or t == 2500 or t == 130000:
    return 4
elif t in (1850, 7000, 19000, 160000):
    return 3
else:
    return -1
```

**Uses:** `Windwalker`  

### TempestWepDropChance

```python
0.000625
    * Windwalker("TempestAllDropBonus", 0, 0)
    * (1 + Windwalker("CompassBonus", 106, 0) / 100)
```

**Uses:** `Windwalker`  

### TitanKillReqTown

**Inputs:** `t`

```python
if t == 0 then 3 else if t == 50 then 8 else if t == 100 then 17 else if t == 150 then 25 else if t == 200 then 30 else 999
```

### TitanWeakness

**Inputs:** `t`

```python
Titans_entry = CustomLists.Titans[floor(t)][2]
if Titans_entry < 50:
    return 0
elif Titans_entry < 100:
    return 3
elif Titans_entry < 150:
    return 2
elif Titans_entry < 200:
    return 1
else:
    return CustomLists.Titans[floor(t)][11] % 4
```

**Reads:** `CustomLists`  

### TotalTitanKills

```python
if cache.DNSM.TotalTitanKills is not set:
    cache.DNSM.TotalTitanKills = 0
    for index in range(len(save.Compass[1])):
        if save.Compass[1][index] == 1:
            cache.DNSM.TotalTitanKills += 1
return cache.DNSM.TotalTitanKills
```

**Reads:** `Compass`, `DNSM`  

### TotalTitansKilled

```python
cache.DNSM.WWzDN1 = 0
for index in range(len(save.Compass[1])):
    if save.Compass[1][index] == 1:
        cache.DNSM.WWzDN1 = round(cache.DNSM.WWzDN1 + 1)
return cache.DNSM.WWzDN1
```

**Reads:** `Compass`, `DNSM`  

### TotBreedzWWz

```python
if cache.DNSM.TotBreedzWWz is not set:
    cache.DNSM.TotBreedzWWzDN2 = 0
    for index in range(4):
        cache.DNSM.TotBreedzWWzDN1 = index
        for index2 in range(len(save.Breeding[floor(13 + cache.DNSM.TotBreedzWWzDN1)])):
            if save.Breeding[floor(cache.DNSM.TotBreedzWWzDN1 + 13)][index2] > 0.5:
                cache.DNSM.TotBreedzWWzDN2 += min(
                    9,
                    floor(pow(Breeding("2ndMulti", "0", cache.DNSM.TotBreedzWWzDN1, index2)
                      - 1, 0.8)) + 1
                )
            else:
                cache.DNSM.TotBreedzWWzDN2 += 1
    cache.DNSM.TotBreedzWWz = cache.DNSM.TotBreedzWWzDN2
return cache.DNSM.TotBreedzWWz
```

**Uses:** `Breeding`  
**Reads:** `Breeding`, `DNSM`  
