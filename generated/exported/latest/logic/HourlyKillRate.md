# HourlyKillRate

7 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Catching](#catching)
- [Choppin](#choppin)
- [Fighting](#fighting)
- [Fishing](#fishing)
- [Mining](#mining)
- [Spelunking](#spelunking)
- [SurvivabilityPCT](#survivabilitypct)

---

### Catching

```python
round(
    3600
    / (SkillStats("CatchingSpeed") + 0.4)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Catching"))
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`  

**Follows on to:** [CatchingSpeed](SkillStats.md#catchingspeed)

### Choppin

```python
round(
    3600
    / (SkillStats("ChoppinSpeed") + 0.4)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Choppin")) / 1.15
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`  

**Follows on to:** [ChoppinSpeed](SkillStats.md#choppinspeed)

### Fighting

```python
t.HourlyKillsMAP = i
i = []
t = i
cache.DNSM.HourlyKillsMAPoutput = i
cache.DNSM.HourlyKillsHealsHRdn = 0
t = cache.DNSM.HourlyKillsMAP
t.H = save.MapMonstersList[0].ActorEvents_1._MonsterHPtot
t = cache.DNSM.HourlyKillsMAP
t.D = DamageDealed("Max")
    * (
        DamageDealed("Mastery")
        + (1 - DamageDealed("Mastery")) / 2
    )
    * (
        1
        + (CritDamage() - 1)
        * (CritChance() / 100)
    )
    * (ArbitraryCode("HitChancePCT") / 100)
    * max(afkAttackBonses("D", 0), 1)
t = cache.DNSM.HourlyKillsMAP
t.N = save.MonstersOnScreen[floor(save.CurrentMap)]
t = cache.DNSM.HourlyKillsMAP
t.d = CustomLists.MapDetails[floor(save.CurrentMap)][1][1]
cache.DNSM.HourlyKillsMAP.R = save.MonsterDefinitionsGET[save.MapMonstersList[0].ActorEvents_1._MonsterType].RespawnTime
t = cache.DNSM.HourlyKillsMAP
t.K = min(max(afkAttackBonses("K", 0), 1), 2.2)
t = cache.DNSM.HourlyKillsMAP
t.m = PlayerSpeedBonus()
t = cache.DNSM.HourlyKillsMAP
t.r = ActionWaitTime("AFK")
t = cache.DNSM.HourlyKillsMAP
t.A = ArbitraryCode("HitChancePCT")
t = cache.DNSM
t.HourlyKillsMAPoutput = CalcAwayKills(
    cache.DNSM.HourlyKillsMAP, "Killing"
)
return floor(3600 * cache.DNSM.HourlyKillsMAPoutput[0])
```

**Uses:** `ActionWaitTime`, `ArbitraryCode`, `CalcAwayKills`, `CritChance`, `CritDamage`, `DamageDealed`, `PlayerSpeedBonus`, `afkAttackBonses`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumbersStatManager`, `MapMonstersList`, `MonsterDefinitionsGET`, `MonstersOnScreen`  

**Follows on to:** [AFK](ActionWaitTime.md#afk), [HitChancePCT](ArbitraryCode.md#hitchancepct), [Mastery](DamageDealed.md#mastery), [Max](DamageDealed.md#max)

### Fishing

```python
round(
    3600
    / (SkillStats("FishingSpeed") + 0.4)
    * max(min(afkAttackBonses("D", 4), 3), 1)
)
```

**Uses:** `SkillStats`, `afkAttackBonses`  

**Follows on to:** [FishingSpeed](SkillStats.md#fishingspeed)

### Mining

```python
if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
    cache.DNSM.HourlyKillsMAP.MaxOres = save.MonsterDefinitionsGET[save.MapMonstersList[0].ActorEvents_1._MonsterType].MonsterHPTotal
        * CustomLists.MapDetails[floor(save.CurrentMap)][1][0]
        * (3600 / save.MapMonstersList[0].ActorEvents_1._RespawnTime)
    return round(
        3600
        / (SkillStats("MiningSpeed") + 0.4)
        * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining"))
        * max(min(afkAttackBonses("D", 1), 3), 1) / 1.15
    )
else:
    return 0
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`, `afkAttackBonses`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumbersStatManager`, `MapMonstersList`, `MonsterDefinitionsGET`  

**Follows on to:** [MiningSpeed](SkillStats.md#miningspeed)

### Spelunking

```python
round(
    3600
    / Spelunk("SpelunkingSpeed", 0, 0)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Spelunking"))
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `Spelunk`  

### SurvivabilityPCT

```python
t = save.MonsterDefinitionsGET
if "MINING" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "CHOPPIN" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "CATCHING" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "COOKING" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "DIVINITY" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "LABORATORY" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "SPELUNKING" == t[save.AFKtarget].AFKtype:
    return 100
t = save.MonsterDefinitionsGET
if "Nothing" == t[save.AFKtarget].AFKtype:
    return 100
t = cache.DNSM.HourlyKillsMAP
i = PlayerHPmax()
t.H = i
t = save.MonsterDefinitionsGET
if "FISHING" == t[save.AFKtarget].AFKtype:
    cache.DNSM.HourlyKillsMAP.D = 0
    for index in range(4):
        t = cache.DNSM.HourlyKillsMAP
        i = cache.DNSM.HourlyKillsMAP.D
        s = CustomMaps.FishPools
        i += MonsterDamage(
            s[save.AFKtarget][2][index]
            * (FishingToolkit("Pct" + round(index + 1)) / 100)
        )
        t.D = i
    t = cache.DNSM.HourlyKillsMAP
    i = 3600 / (SkillStats("FishingSpeed") + 0.4)
else:
    if len(save.MapMonstersList) != 0:
        t = cache.DNSM.HourlyKillsMAP
        s = save.MonsterDefinitionsGET
        i = MonsterDamage(s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0])
        t.D = i
    else:
        cache.DNSM.HourlyKillsMAP.D = 0
    if Talent(1, 469 = MANA IS LIFE) > 0:
        t = cache.DNSM.HourlyKillsMAP
        t.D = cache.DNSM.HourlyKillsMAP.D
            / (1 + Talent(1, 469 = MANA IS LIFE) / 100)
    t = cache.DNSM.HourlyKillsMAP
    i = CustomLists.MapDetails[floor(save.CurrentMap)][1][2]
t.r = i
for temp in range(floor(save.FoodSlotsOwned)):
    i = Engine.engine
    t = save.ItemDefinitionsGET
    i.gameAttributes.DummyMap = t[str(save.EquipmentOrder[2][temp])]
    if save.DummyMap.Trigger > 0:
        s = cache.DNSM
        s.HourlyKillsHealsHRdn = cache.DNSM.HourlyKillsHealsHRdn + save.DummyMap.Amount
            * FoodBonuses(
                save.DummyMap.Effect + "EffectBonus"
            )
            / max(
                save.DummyMap.Cooldown
                * FoodBonuses(
                    save.DummyMap.Effect + "CooldownBonus"
                ), 1
            ) * 3600
t = cache.DNSM
t.HourlyKillsHealsHRdn = cache.DNSM.HourlyKillsHealsHRdn
  + cache.DNSM.HourlyKillsHealsHRdn2
    * (Talent(1, 627 = GOBLET OF HEMOGLOBIN) / 100)
    * PlayerHPmax()
t = cache.DNSM.HourlyKillsMAP
t.h = cache.DNSM.HourlyKillsHealsHRdn
t = cache.DNSM.HourlyKillsMAP
t.q = cache.DNSM.HourlyKillsMAP.D
    * cache.DNSM.HourlyKillsMAP.r - cache.DNSM.HourlyKillsMAP.h
if cache.DNSM.HourlyKillsMAP.q > 0:
    t = cache.DNSM.HourlyKillsMAP
    t.Q = cache.DNSM.HourlyKillsMAP.H
        / cache.DNSM.HourlyKillsMAP.q
    t = cache.DNSM.HourlyKillsMAP
    t.S = cache.DNSM.HourlyKillsMAP.Q
        / (
            cache.DNSM.HourlyKillsMAP.Q
            + AutoRespawnTime() / 3600
        )
    if Dungon() != -1:
        cache.DNSM.HourlyKillsMAP.S = 1
    return min(round(100 * cache.DNSM.HourlyKillsMAP.S), 100)
else:
    return 100
```

**Uses:** `AutoRespawnTime`, `Dungon`, `FishingToolkit`, `FoodBonuses`, `MonsterDamage`, `PlayerHPmax`, `SkillStats`, `Talent`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `DummyNumbersStatManager`, `EquipmentOrder`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `MapMonstersList`, `MonsterDefinitionsGET`  

**Follows on to:** [FishingSpeed](SkillStats.md#fishingspeed)
