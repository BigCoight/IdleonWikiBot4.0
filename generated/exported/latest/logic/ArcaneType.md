# ArcaneType

37 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Arcane_ACC](#arcane_acc)
- [Arcane_AttackSpdPCT](#arcane_attackspdpct)
- [Arcane_CRITDMG](#arcane_critdmg)
- [Arcane_CRITPCT](#arcane_critpct)
- [Arcane_DEF](#arcane_def)
- [Arcane_DMG](#arcane_dmg)
- [Arcane_HP](#arcane_hp)
- [Arcane_MASTERY](#arcane_mastery)
- [ArcaneMapMulti](#arcanemapmulti)
- [ArcaneMapMulti_bon](#arcanemapmulti_bon)
- [ArcaneMapMulti_bonMAX](#arcanemapmulti_bonmax)
- [ArcaneMobSpawnQTY](#arcanemobspawnqty)
- [ArcaneMultishotPCT](#arcanemultishotpct)
- [ArcaneTachyonQTYbase](#arcanetachyonqtybase)
- [ArcaneTachyonType](#arcanetachyontype)
- [ArcaneUpgBonus](#arcaneupgbonus)
- [ArcaneUpgCost](#arcaneupgcost)
- [ArcaneUpgTotal](#arcaneupgtotal)
- [ArcaneUpgUNLOCKED](#arcaneupgunlocked)
- [CrystalChargeReq](#crystalchargereq)
- [DoubleItemDropz](#doubleitemdropz)
- [ExtraTachyon](#extratachyon)
- [ExtraTachyonMulti](#extratachyonmulti)
- [is_NBLB_on](#is_nblb_on)
- [KillsReq](#killsreq)
- [NaNaTestTestNah](#nanatesttestnah)
- [NBLB_bubbleLVrangeDisp](#nblb_bubblelvrangedisp)
- [NBLB_bubbleQTY](#nblb_bubbleqty)
- [PrismaBonusMult](#prismabonusmult)
- [PrismaBubDropChance](#prismabubdropchance)
- [RingDropChance](#ringdropchance)
- [RingDropQuality](#ringdropquality)
- [TenteyeclePCT](#tenteyeclepct)
- [TesseractArcanist](#tesseractarcanist)
- [TimeLeft](#timeleft)
- [WepDropChance](#wepdropchance)
- [WepDropQuality](#wepdropquality)

---

### Arcane_ACC

```python
(
    2
    + ArcaneType("ArcaneUpgBonus", 1, 0)
    + ArcaneType("ArcaneUpgBonus", 9, 0)
    + ArcaneType("ArcaneUpgBonus", 19, 0)
    + ArcaneType("ArcaneUpgBonus", 38, 0)
    + ArcaneType("ArcaneUpgBonus", 52, 0)
)
    * (
        1
        + Talent(1, 591 = GHOULISH POWER)
        * (ArcaneType("ArcaneUpgTotal", 0, 0) / 100) / 100
    )
    * (
        1
        + (
            ArcaneType("ArcaneUpgBonus", 22, 0)
            + ArcaneType("ArcaneUpgBonus", 44, 0)
            + ArcaneType("ArcaneUpgBonus", 55, 0)
        ) / 100
    )
    * (
        1
        + ArcaneType("ArcaneUpgBonus", 27, 0)
        * getLOG(save.OptionsListAccount[389]) / 100
    )
    * (1 + EtcBonus("94" = % ARCANIST ACC) / 100)
```

**Uses:** `ArcaneType`, `EtcBonus`, `Talent`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Arcane_AttackSpdPCT

```python
Talent(2, 590 = GHASTLY POWER)
    * (ArcaneType("ArcaneUpgTotal", 0, 0) / 100) + ArcaneType("ArcaneUpgBonus", 21, 0)
```

**Uses:** `ArcaneType`, `Talent`  

### Arcane_CRITDMG

```python
1 + (20 + ArcaneType("ArcaneUpgBonus", 14, 0)) / 100
```

**Uses:** `ArcaneType`  

### Arcane_CRITPCT

```python
5 + ArcaneType("ArcaneUpgBonus", 8, 0) + Talent(1, 592 = LABOTOMIZER)
    * floor(save.Lv0[12] / 10)
```

**Uses:** `ArcaneType`, `Talent`  
**Reads:** `Lv0`  

### Arcane_DEF

```python
(
    ArcaneType("ArcaneUpgBonus", 2, 0)
    + ArcaneType("ArcaneUpgBonus", 11, 0)
    + ArcaneType("ArcaneUpgBonus", 29, 0)
    + ArcaneType("ArcaneUpgBonus", 46, 0)
)
    * (
        1
        + Talent(1, 591 = GHOULISH POWER)
        * (ArcaneType("ArcaneUpgTotal", 0, 0) / 100) / 100
    )
    * (
        1
        + (
            ArcaneType("ArcaneUpgBonus", 22, 0)
            + ArcaneType("ArcaneUpgBonus", 44, 0)
            + ArcaneType("ArcaneUpgBonus", 55, 0)
        ) / 100
    )
    * (
        1
        + ArcaneType("ArcaneUpgBonus", 41, 0)
        * getLOG(save.OptionsListAccount[391]) / 100
    )
```

**Uses:** `ArcaneType`, `Talent`, `getLOG`  
**Reads:** `OptionsListAccount`  

### Arcane_DMG

```python
(
    cache.DNSM.ACzWepAtk = 0,
    "EquipmentWandsArc" in str(save.EquipmentOrder[0][1])
    and (
        i = str(save.EquipmentOrder[0][1]),
        i = save.ItemDefinitionsGET[i].Weapon_Power
        + save.EquipmentMap[0][1].Weapon_Power,
        cache.DNSM.ACzWepAtk = i
    ),
    (
        5
        + ArcaneType("ArcaneUpgBonus", 0, 0)
        + ArcaneType("ArcaneUpgBonus", 6, 0)
        + ArcaneType("ArcaneUpgBonus", 15, 0)
        + ArcaneType("ArcaneUpgBonus", 36, 0)
        + ArcaneType("ArcaneUpgBonus", 50, 0)
    )
    * (
        1
        + Talent(1, 590 = GHASTLY POWER)
        * (ArcaneType("ArcaneUpgTotal", 0, 0) / 100) / 100
    )
    * pow(1.04, max(0, cache.DNSM.ACzWepAtk))
    * (1 + Talent(1, 585 = ARCANIST FORM) / 100)
    * (
        1
        + (
            ArcaneType("ArcaneUpgBonus", 12, 0) * getLOG(save.OptionsListAccount[388])
            + ArcaneType("ArcaneUpgBonus", 4, 0)
            + ArcaneType("ArcaneUpgBonus", 24, 0)
            + ArcaneType("ArcaneUpgBonus", 31, 0)
            + ArcaneType("ArcaneUpgBonus", 42, 0)
            + ArcaneType("ArcaneUpgBonus", 53, 0)
        ) / 100
    )
    * (1 + EtcBonus("93" = % ARCANIST DMG) / 100)
)
```

**Uses:** `ArcaneType`, `EtcBonus`, `Talent`, `getLOG`  
**Reads:** `DNSM`, `EquipmentMap`, `EquipmentOrder`, `ItemDefinitionsGET`, `OptionsListAccount`  

### Arcane_HP

```python
1
```

### Arcane_MASTERY

```python
0.25
```

### ArcaneMapMulti

**Inputs:** `t`

```python
if t < 1 then 0 else (2 * max(0, getLOG(t) - 3.5) + max(0, Log2(t) - 12))
  * (getLOG(t) / 2.5) + (min(2, t / 1000) + max(5 * (getLOG(t) - 5), 0))
```

**Uses:** `Log2`, `getLOG`  

### ArcaneMapMulti_bon

**Inputs:** `t`, `i` (read, then reused as a counter)

```python
if len(save.MapBon[floor(save.CurrentMap)]) < 3 then 0
    else (
        e = cache.DNSM, "ArcMultBon" in e and i != 99 or i = [],
        e = cache.DNSM.ArcMultBon = i,
        cache.DNSM.ArcMultBon.push(min(ArcaneType("ArcaneMapMulti_bonMAX", 0, 0), ArcaneType("ArcaneMapMulti", save.MapBon[floor(save.CurrentMap)][0], 0))),
        cache.DNSM.ArcMultBon.push(min(ArcaneType("ArcaneMapMulti_bonMAX", 0, 0), ArcaneType("ArcaneMapMulti", save.MapBon[floor(save.CurrentMap)][1], 0))),
        cache.DNSM.ArcMultBon.push(min(ArcaneType("ArcaneMapMulti_bonMAX", 0, 0), ArcaneType("ArcaneMapMulti", save.MapBon[floor(save.CurrentMap)][2], 0))),
        cache.DNSM.ArcMultBon[floor(t)]
    )
```

**Uses:** `ArcaneType`, `push`  
**Reads:** `CurrentMap`, `DNSM`, `MapBon`  

### ArcaneMapMulti_bonMAX

```python
100
    * (getbonus2(1, 589, -1) - 1) + min(10, ArcaneType("ArcaneUpgBonus", 58, 0))
```

**Uses:** `ArcaneType`, `getbonus2`  

### ArcaneMobSpawnQTY

```python
round(
    Talent(1, 588 = ARCANE CRYSTALS)
    + floor(min(3, randomFloat() + ArcaneType("ArcaneUpgBonus", 26, 0) / 100))
)
```

**Uses:** `ArcaneType`, `Talent`  

### ArcaneMultishotPCT

```python
0
```

### ArcaneTachyonQTYbase

**Inputs:** `t`

```python
if ArcaneType("ArcaneTachyonType", t, 0) >= 5 then pow(max(1, t - 9999) / 8, 0.83)
    else if ArcaneType("ArcaneTachyonType", t, 0) >= 4 then pow(max(1, t - 3999)
      / 6, 0.87)
    else if ArcaneType("ArcaneTachyonType", t, 0) >= 3 then if t == 1850 then 40 else if t == 2500 then 80 else max(5, pow(max(1, t
      - 2749) / 5, 0.9))
    else if ArcaneType("ArcaneTachyonType", t, 0) >= 2 then max(3, pow(max(1, t - 799)
      / 3, 0.9))
    else if ArcaneType("ArcaneTachyonType", t, 0) >= 1 then pow(max(1, t - 249)
      / 2, 0.9) else pow(max(1, t) / 2, 0.9)
```

**Uses:** `ArcaneType`  

### ArcaneTachyonType

**Inputs:** `t`

```python
if t == 500000 then 5 else if t == 12500 or t == 400000 then 4 else if t == 2500 or t == 1850 then 3 else if t in (770, 1500, 870, 22000, 230000) then 2 else if t == 6000 or t == 200000 then 1 else if t == 8500 or t == 17000 or t == 175000 then 0 else if t >= 10000 then min(floor(t
  / 71) % 6, 5) else if t >= 4000 then min(floor(t
  / 71) % 5, 4) else if t >= 2750 then min(floor(t
  / 35) % 4, 3) else if t >= 800 then min(floor(t
  / 35) % 3, 2) else if t >= 250 then min(floor(t
  / 35) % 2, 1) else 0
```

### ArcaneUpgBonus

**Inputs:** `t`, `i`

```python
if t in (3, 7, 8, 10, 13, 16, 20, 25, 26, 28, 33, 35, 39, 40, 43, 45, 48, 57, 58) then if i == 999 then 0 else save.Arcane[floor(t)]
    * CustomLists.ArcaneUpg[floor(t)][5] else if i == 999 then 69.42
    else save.Arcane[floor(t)]
    * CustomLists.ArcaneUpg[floor(t)][5]
    * (1 + ArcaneType("ArcaneUpgBonus", 39, 0) / 100)
```

**Uses:** `ArcaneType`  
**Reads:** `Arcane`, `CustomLists`  

### ArcaneUpgCost

**Inputs:** `t`

```python
Summoning("First3MC_CostRedux", 0, 0)
    * Summoning("AllMasterclassCostRedux", 0, 0) * 3
    * (1 / (1 + ArcaneType("ArcaneUpgBonus", 49, 0)
      * getLOG(save.OptionsListAccount[392])
      / 100)) * pow(1.04, t)
    * (
        save.Arcane[round(t)]
        + (
            CustomLists.ArcaneUpg[floor(t)][1]
            + save.Arcane[round(t)]
        )
        * pow(
            CustomLists.ArcaneUpg[floor(t)][2] + 0.01,
            save.Arcane[round(t)]
        )
    )
```

**Uses:** `ArcaneType`, `Summoning`, `getLOG`  
**Reads:** `Arcane`, `CustomLists`, `OptionsListAccount`  

### ArcaneUpgTotal

```python
if cache.DNSM.ArcaneTotLV is not set:
    cache.DNSM.ArcaneTotLV = 0
    for index in range(len(CustomLists.ArcaneUpg)): # walks save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]
        cache.DNSM.ArcaneTotLV += save.Arcane[index]
return cache.DNSM.ArcaneTotLV
```

**Reads:** `Arcane`, `CustomLists`, `DNSM`  

### ArcaneUpgUNLOCKED

```python
cache.DNSM.ArcaneDN = 0
for index in range(len(CustomLists.ArcaneUpg)):
    if ArcaneType("ArcaneUpgTotal", 0, 0) >= CustomLists.ArcaneUpg[index][6]:
        cache.DNSM.ArcaneDN += 1
return cache.DNSM.ArcaneDN
```

**Uses:** `ArcaneType`  
**Reads:** `CustomLists`, `DNSM`  

### CrystalChargeReq

```python
ceil(max(50, 200 - (min(100, ArcaneType("ArcaneUpgBonus", 13, 0))
  + min(10, Talent(2, 599 = BACKUP ENERGY)))))
```

**Uses:** `ArcaneType`, `Talent`  

### DoubleItemDropz

**Inputs:** `t`

```python
if t == 0
    then ArcaneType("ArcaneUpgBonus", 18, 0)
      + (Talent(1, 647 = STATUE METALLURGY)
      + (GamingStatType("PaletteBonus", 19, 0)
      + min(10, Divinity("Bonus_Minor", -1, 8)))) else if t == 1
    then ArcaneType("ArcaneUpgBonus", 30, 0)
      + (GamingStatType("PaletteBonus", 24, 0) + Spelunk("BigFishBonuses", 5, 0)) else 0
```

**Uses:** `ArcaneType`, `Divinity`, `GamingStatType`, `Spelunk`, `Talent`  

### ExtraTachyon

```python
(
    1
    + (
        ArcaneType("ArcaneUpgBonus", 17, 0)
        + Talent(1, 586 = TESSERACT)
        + ArcaneType("ArcaneUpgBonus", 34, 0) * getLOG(save.OptionsListAccount[390])
        + ArcaneType("ArcaneUpgBonus", 56, 0) * getLOG(save.OptionsListAccount[393])
        + EtcBonus("95" = % EXTRA TACHYONS)
        + MainframeBonus(123)
        + ArcadeBonus(50 = +{% Arcane Tachyons)
        + GamingStatType("PaletteBonus", 29, 0)
        + FarmingStuffs("ExoticBonusQTY", 55, 0)
    ) / 100
)
    * (
        1
        + (
            Thingies("EmperorBon", 6, 0)
            + cache.DNSM.AlchBubbles.M13
        ) / 100
    )
    * Summoning("AllMasterclassDropz", 0, 0)
    * (1 + Summoning2("MeritocBonusz", 25, 0) / 100)
    * (1 + Thingies("LoreEpiBon", 6, 0) / 100)
    * (1 + Ninja("PristineBon", 22, 0) / 100)
    * max(1, Talent(1, 599 = BACKUP ENERGY))
    * ArcaneType("ExtraTachyonMulti", 0, 0)
```

**Uses:** `ArcadeBonus`, `ArcaneType`, `EtcBonus`, `FarmingStuffs`, `GamingStatType`, `MainframeBonus`, `Ninja`, `Summoning`, `Summoning2`, `Talent`, `Thingies`, `getLOG`  
**Reads:** `DNSM`, `OptionsListAccount`  

### ExtraTachyonMulti

```python
if save.BundlesReceived.bun_x == 1 then 1.2 else 1
```

**Reads:** `BundlesReceived`  

### is_NBLB_on

```python
if MainframeBonus(3) > 0.5
    or save.BundlesReceived.bun_s == 1
    or Summoning("EventShopOwned", 2, 0) == 1 then 1 else 0
```

**Uses:** `MainframeBonus`, `Summoning`  
**Reads:** `BundlesReceived`  

### KillsReq

```python
if save.CurrentMap < 25 then 5
    else if save.CurrentMap == 159 then 30
    else if save.CurrentMap == 151 then 45
    else "10 20 40 70 80 100 250 250".split(" ")[floor(save.CurrentMap / 50)]
```

**Uses:** `split`  
**Reads:** `CurrentMap`  

### NaNaTestTestNah

```python
1
```

### NBLB_bubbleLVrangeDisp

**Inputs:** `t`

```python
(
    e = Engine.engine,
    i = max(1, MainframeBonus(3) - 1), e.gameAttributes.DummyNumber = i, t != 0
    and (
        e = Engine.engine,
        i = round(save.DummyNumber + 1), e.gameAttributes.DummyNumber = i,
        save.BundlesReceived.bun_s == 1
        and (
            e = Engine.engine,
            i = round(save.DummyNumber + 3), e.gameAttributes.DummyNumber = i,
            MainframeBonus(3) > 0.5 and e = Engine.engine,
            i = round(save.DummyNumber + 1), e.gameAttributes.DummyNumber = i
        ),
        Summoning("EventShopOwned", 2, 0) == 1 and e = Engine.engine,
        i = round(save.DummyNumber + 2), e.gameAttributes.DummyNumber = i,
        getbonus2(1, 598, -1) >= 1 and e = Engine.engine,
        i = round(save.DummyNumber + 3), e.gameAttributes.DummyNumber = i
    ),
    round(save.DummyNumber)
)
```

**Uses:** `MainframeBonus`, `Summoning`, `getbonus2`  
**Reads:** `BundlesReceived`, `DummyNumber`  

### NBLB_bubbleQTY

**Inputs:** `t`

```python
min(
    10,
    max(
        3,
        round(
            min(4, MainframeBonus(3) + 2)
            + Sailing("ArtifactBonus", 12, 0)
            + Sailing("ArtifactBonus", 12, 1)
            + save.Tasks[2][3][6]
            + floor(
                min(1, randomFloatBetween(0, t))
                + 0.2 * GamingStatType("SuperBitType", 4, 0)
                + 0.3 * GamingStatType("SuperBitType", 22, 0)
            )
        )
    )
)
```

**Uses:** `GamingStatType`, `MainframeBonus`, `Sailing`  
**Reads:** `Tasks`  

### PrismaBonusMult

```python
min(
    4, 2
    + (
        ArcaneType("ArcaneUpgBonus", 45, 0)
        + (
            ArcadeBonus(54 = +{% Prisma Bonuses)
            + (
                SushiStuff("RoG_BonusQTY", 23, 0)
                + JellyOperation("RoG_BonusQTY", 36, 0)
            )
            + Thingies("HaveW6Trophy", 0, 0)
            + GamingStatType("PaletteBonus", 28, 0)
            + 0.2 * Labb("TotalPurpleSigils", "0", 0, 0)
            + FarmingStuffs("ExoticBonusQTY", 48, 0)
        )
        + Thingies("LegendPTS_bonus", 36, 0)
        + 50 * Companions(88 = Rift Hivemind)
    ) / 100
)
```

**Uses:** `ArcadeBonus`, `ArcaneType`, `Companions`, `FarmingStuffs`, `GamingStatType`, `JellyOperation`, `Labb`, `SushiStuff`, `Thingies`  

### PrismaBubDropChance

```python
if ArcaneType("ArcaneUpgBonus", 3, 0) == 0 then 0 else 1
    / (
        1000
        * pow(
            1.27,
            save.OptionsListAccount[395 = Prisma bubbles found]
            + save.PixelHelperActor[26].ActorEvents_713._GenINFO[43]
        )
    )
    * max(
        1,
        (TotalStats("Drop_Rarity") - 1)
        * (ArcaneType("ArcaneUpgBonus", 51, 0) / 100)
    )
    * max(
        1,
        Talent(1, 594 = PRIMO PRISMA)
        * pow(1.5, floor(save.CurrentMap / 50))
    )
```

**Uses:** `ArcaneType`, `Talent`, `TotalStats`  
**Reads:** `CurrentMap`, `OptionsListAccount`, `PixelHelperActor`  

**Follows on to:** [Drop_Rarity](TotalStats.md#drop_rarity)

**Engine residue:** `engine-behavior`

### RingDropChance

```python
1 / (500 * (1 + save.OptionsListAccount[397] / 100))
```

**Reads:** `OptionsListAccount`  

### RingDropQuality

```python
ArcaneType("ArcaneUpgBonus", 23, 0)
```

**Uses:** `ArcaneType`  

### TenteyeclePCT

```python
if ArcaneType("TesseractArcanist", 0, 0) == 1
    then min(
        ArcaneType("ArcaneUpgBonus", 7, 0),
        Talent(1, 483 = TENTEYECLE)
    )
    else Talent(1, 483 = TENTEYECLE)
```

**Uses:** `ArcaneType`, `Talent`  

### TesseractArcanist

```python
if GetBuffBonuses(585, 1) >= 0.1
    and save.NONdummies[68] == 1
    and save.BuffsActive[save.PixelHelperActor[2].ActorEvents_167._BuffIDsOn.indexOf(585)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `indexOf`  
**Reads:** `BuffsActive`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`

### TimeLeft

```python
"360 270 230 210 200 190 180 180".split(" ")[floor(save.CurrentMap / 50)]
```

**Uses:** `split`  
**Reads:** `CurrentMap`  

### WepDropChance

```python
1 / (300 * (1 + save.OptionsListAccount[396] / 100))
```

**Reads:** `OptionsListAccount`  

### WepDropQuality

```python
ArcaneType("ArcaneUpgBonus", 5, 0)
```

**Uses:** `ArcaneType`  
