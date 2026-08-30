# HourlyKillRate

6 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Catching](#catching)
- [Choppin](#choppin)
- [Fishing](#fishing)
- [Mining](#mining)
- [Spelunking](#spelunking)
- [SurvivabilityPCT](#survivabilitypct)

---

### Catching

```
round(
    3600
    / (SkillStats("CatchingSpeed") + 0.4)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Catching"))
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`  

### Choppin

```
round(
    3600
    / (SkillStats("ChoppinSpeed") + 0.4)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Choppin")) / 1.15
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`  

### Fishing

```
round(
    3600
    / (SkillStats("FishingSpeed") + 0.4)
    * max(min(afkAttackBonses("D", 4), 3), 1)
)
```

**Uses:** `SkillStats`, `afkAttackBonses`  

### Mining

```
if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
    cache.DummyNumbersStatManager.HourlyKillsMAP.MaxOres = save.MonsterDefinitionsGET[save.MapMonstersList[0].ActorEvents_1._MonsterType].MonsterHPTotal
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

### Spelunking

```
round(
    3600
    / Spelunk("SpelunkingSpeed", 0, 0)
    * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Spelunking"))
)
```

**Uses:** `RunCodeOfTypeXforThingY`, `Spelunk`  

### SurvivabilityPCT

```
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
t = cache.DummyNumbersStatManager.HourlyKillsMAP
i = PlayerHPmax()
t.H = i
t = save.MonsterDefinitionsGET
if "FISHING" == t[save.AFKtarget].AFKtype:
    cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
    for index in range(4):
        t = cache.DummyNumbersStatManager.HourlyKillsMAP
        i = cache.DummyNumbersStatManager.HourlyKillsMAP.D
        s = CustomMaps.FishPools
        i += MonsterDamage(
            s[save.AFKtarget][2][index]
            * (FishingToolkit("Pct" + round(index + 1)) / 100)
        )
        t.D = i
    t = cache.DummyNumbersStatManager.HourlyKillsMAP
    i = 3600 / (SkillStats("FishingSpeed") + 0.4)
else:
    if len(save.MapMonstersList) != 0:
        t = cache.DummyNumbersStatManager.HourlyKillsMAP
        s = save.MonsterDefinitionsGET
        i = MonsterDamage(s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0])
        t.D = i
    else:
        cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
    if Talent(1, 469 = MANA IS LIFE) > 0:
        t = cache.DummyNumbersStatManager.HourlyKillsMAP
        t.D = cache.DummyNumbersStatManager.HourlyKillsMAP.D
            / (1 + Talent(1, 469 = MANA IS LIFE) / 100)
    t = cache.DummyNumbersStatManager.HourlyKillsMAP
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
t = cache.DummyNumbersStatManager.HourlyKillsMAP
t.q = cache.DummyNumbersStatManager.HourlyKillsMAP.D
    * cache.DummyNumbersStatManager.HourlyKillsMAP.r
      - cache.DummyNumbersStatManager.HourlyKillsMAP
if cache.DummyNumbersStatManager.HourlyKillsMAP.q > 0:
    t = cache.DummyNumbersStatManager.HourlyKillsMAP
    t.Q = cache.DummyNumbersStatManager.HourlyKillsMAP.H
        / cache.DummyNumbersStatManager.HourlyKillsMAP.q
    t = cache.DummyNumbersStatManager.HourlyKillsMAP
    t.S = cache.DummyNumbersStatManager.HourlyKillsMAP.Q
        / (
            cache.DummyNumbersStatManager.HourlyKillsMAP.Q
            + AutoRespawnTime() / 3600
        )
    if Dungon() != -1:
        cache.DummyNumbersStatManager.HourlyKillsMAP.S = 1
    return min(round(100 * cache.DummyNumbersStatManager.HourlyKillsMAP.S), 100)
else:
    return 100
```

**Uses:** `AutoRespawnTime`, `Dungon`, `FishingToolkit`, `FoodBonuses`, `MonsterDamage`, `PlayerHPmax`, `SkillStats`, `Talent`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `DummyNumbersStatManager`, `EquipmentOrder`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `MapMonstersList`, `MonsterDefinitionsGET`  
