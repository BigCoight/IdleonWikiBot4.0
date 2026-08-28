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
if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05 then (r = n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._MonsterType
cache.DummyNumbersStatManager.HourlyKillsMAP.MaxOres = save.MonsterDefinitionsGET[r].MonsterHPTotal
    * CustomLists.MapDetails[floor(save.CurrentMap)][1][0]
    * (3600 / n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._RespawnTime)
round(3600 / (SkillStats("MiningSpeed") + 0.4)
  * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining"))
  * max(min(afkAttackBonses("D", 1), 3), 1)
  / 1.15)) else 0
```

**Uses:** `RunCodeOfTypeXforThingY`, `SkillStats`, `__cast`, `afkAttackBonses`, `getBehavior`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumbersStatManager`, `MapMonstersList`, `MonsterDefinitionsGET`  

**Engine residue:** `engine-behavior`, `engine-cast`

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
if "MINING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "CHOPPIN" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "CATCHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "COOKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "DIVINITY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "LABORATORY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
if "Nothing" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    return 100
i = PlayerHPmax()
cache.DummyNumbersStatManager.HourlyKillsMAP.H = i
if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
    cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
    for _ in range(4):
        cache.DummyNumbersStatManager.HourlyKillsMAP.D += MonsterDamage(
            CustomMaps.FishPools[save.AFKtarget][2][_]
            * (FishingToolkit("Pct" + round(_ + 1)) / 100)
        )
    i = 3600 / (SkillStats("FishingSpeed") + 0.4)
else:
    if len(save.MapMonstersList) != 0:
        i = MonsterDamage(save.MonsterDefinitionsGET[n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].Damages[0])
        cache.DummyNumbersStatManager.HourlyKillsMAP.D = i
    else:
        cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
    if Talent(1, 469 = MANA IS LIFE) > 0:
        cache.DummyNumbersStatManager.HourlyKillsMAP.D /= (1
          + Talent(1, 469 = MANA IS LIFE)
          / 100)
save.MonsterDefinitionsGET.r = i
for _ in range(floor(save.FoodSlotsOwned)):
    i = Engine.engine
    i.gameAttributes.DummyMap = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][_])]
    if save.DummyMap.Trigger > 0:
        cache.DNSM.HourlyKillsHealsHRdn += save.DummyMap.Amount
            * FoodBonuses(
                save.DummyMap.Effect + "EffectBonus"
            )
            / max(
                save.DummyMap.Cooldown
                * FoodBonuses(
                    save.DummyMap.Effect + "CooldownBonus"
                ), 1
            ) * 3600
cache.DNSM.HourlyKillsHealsHRdn += cache.DNSM.HourlyKillsHealsHRdn2
    * (Talent(1, 627 = GOBLET OF HEMOGLOBIN) / 100)
    * PlayerHPmax()
cache.DummyNumbersStatManager.HourlyKillsMAP.q = cache.DummyNumbersStatManager.HourlyKillsMAP.D
    * cache.DummyNumbersStatManager.HourlyKillsMAP.r
      - cache.DummyNumbersStatManager.HourlyKillsMAP
return if cache.DummyNumbersStatManager.HourlyKillsMAP.q > 0 then (cache.DummyNumbersStatManager.HourlyKillsMAP = cache.DummyNumbersStatManager.HourlyKillsMAP
cache.DummyNumbersStatManager.HourlyKillsMAP.Q = cache.DummyNumbersStatManager.HourlyKillsMAP.H
    / cache.DummyNumbersStatManager.HourlyKillsMAP.q
cache.DummyNumbersStatManager.HourlyKillsMAP.S = cache.DummyNumbersStatManager.HourlyKillsMAP.Q
    / (
        cache.DummyNumbersStatManager.HourlyKillsMAP.Q
        + AutoRespawnTime() / 3600
    )
if Dungon() != -1:
    cache.DummyNumbersStatManager.HourlyKillsMAP.S = 1
min(round(100 * cache.DummyNumbersStatManager.HourlyKillsMAP.S), 100)) else 100
```

**Uses:** `AutoRespawnTime`, `Dungon`, `FishingToolkit`, `FoodBonuses`, `MonsterDamage`, `PlayerHPmax`, `SkillStats`, `Talent`, `__cast`, `getBehavior`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `DummyNumbersStatManager`, `EquipmentOrder`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `MapMonstersList`, `MonsterDefinitionsGET`  

**Engine residue:** `engine-behavior`, `engine-cast`
