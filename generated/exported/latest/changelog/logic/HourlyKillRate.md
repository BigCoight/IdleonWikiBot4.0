# HourlyKillRate

1.20b → 1.20c. *2 changed.*

### `Mining`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05 then (r = n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._MonsterType
- cache.DummyNumbersStatManager.HourlyKillsMAP.MaxOres = save.MonsterDefinitionsGET[r].MonsterHPTotal
+ if RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining") > 0.05:
+     cache.DummyNumbersStatManager.HourlyKillsMAP.MaxOres = save.MonsterDefinitionsGET[save.MapMonstersList[0].ActorEvents_1._MonsterType].MonsterHPTotal
          * CustomLists.MapDetails[floor(save.CurrentMap)][1][0]
-     * (3600 / n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._RespawnTime)
- round(3600 / (SkillStats("MiningSpeed") + 0.4) * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining")) * max(min(afkAttackBonses("D", 1), 3), 1) / 1.15)) else 0
+         * (3600 / save.MapMonstersList[0].ActorEvents_1._RespawnTime)
+     return round(
+         3600
+         / (SkillStats("MiningSpeed") + 0.4)
+         * min(1, RunCodeOfTypeXforThingY("ChanceToHarvest", "Mining"))
+         * max(min(afkAttackBonses("D", 1), 3), 1) / 1.15
+     )
+ else:
+     return 0
```

### `SurvivabilityPCT`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if "MINING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "MINING" == t[save.AFKtarget].AFKtype:
      return 100
- if "CHOPPIN" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "CHOPPIN" == t[save.AFKtarget].AFKtype:
      return 100
- if "CATCHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "CATCHING" == t[save.AFKtarget].AFKtype:
      return 100
- if "COOKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "COOKING" == t[save.AFKtarget].AFKtype:
      return 100
- if "DIVINITY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "DIVINITY" == t[save.AFKtarget].AFKtype:
      return 100
- if "LABORATORY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "LABORATORY" == t[save.AFKtarget].AFKtype:
      return 100
- if "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "SPELUNKING" == t[save.AFKtarget].AFKtype:
      return 100
- if "Nothing" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t = save.MonsterDefinitionsGET
+ if "Nothing" == t[save.AFKtarget].AFKtype:
      return 100
+ t = cache.DummyNumbersStatManager.HourlyKillsMAP
  i = PlayerHPmax()
- cache.DummyNumbersStatManager.HourlyKillsMAP.H = i
- if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ t.H = i
+ t = save.MonsterDefinitionsGET
+ if "FISHING" == t[save.AFKtarget].AFKtype:
      cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
-     for _ in range(4):
-         cache.DummyNumbersStatManager.HourlyKillsMAP.D += MonsterDamage(
-             CustomMaps.FishPools[save.AFKtarget][2][_]
-             * (FishingToolkit("Pct" + round(_ + 1)) / 100)
+     for index in range(4):
+         t = cache.DummyNumbersStatManager.HourlyKillsMAP
+         i = cache.DummyNumbersStatManager.HourlyKillsMAP.D
+         s = CustomMaps.FishPools
+         i += MonsterDamage(
+             s[save.AFKtarget][2][index]
+             * (FishingToolkit("Pct" + round(index + 1)) / 100)
          )
+         t.D = i
+     t = cache.DummyNumbersStatManager.HourlyKillsMAP
      i = 3600 / (SkillStats("FishingSpeed") + 0.4)
  else:
      if len(save.MapMonstersList) != 0:
-         i = MonsterDamage(save.MonsterDefinitionsGET[n.__cast(save.MapMonstersList[0].behaviors.getBehavior("ActorEvents_1"), C)._MonsterType].Damages[0])
-         cache.DummyNumbersStatManager.HourlyKillsMAP.D = i
+         t = cache.DummyNumbersStatManager.HourlyKillsMAP
+         s = save.MonsterDefinitionsGET
+         i = MonsterDamage(s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0])
+         t.D = i
      else:
          cache.DummyNumbersStatManager.HourlyKillsMAP.D = 0
      if Talent(1, 469 = MANA IS LIFE) > 0:
-         cache.DummyNumbersStatManager.HourlyKillsMAP.D /= (1 + Talent(1, 469 = MANA IS LIFE) / 100)
- save.MonsterDefinitionsGET.r = i
- for _ in range(floor(save.FoodSlotsOwned)):
+         t = cache.DummyNumbersStatManager.HourlyKillsMAP
+         t.D = cache.DummyNumbersStatManager.HourlyKillsMAP.D
+             / (1 + Talent(1, 469 = MANA IS LIFE) / 100)
+     t = cache.DummyNumbersStatManager.HourlyKillsMAP
+     i = CustomLists.MapDetails[floor(save.CurrentMap)][1][2]
+ t.r = i
+ for temp in range(floor(save.FoodSlotsOwned)):
      i = Engine.engine
-     i.gameAttributes.DummyMap = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][_])]
+     t = save.ItemDefinitionsGET
+     i.gameAttributes.DummyMap = t[str(save.EquipmentOrder[2][temp])]
      if save.DummyMap.Trigger > 0:
-         cache.DNSM.HourlyKillsHealsHRdn += save.DummyMap.Amount
+         s = cache.DNSM
+         s.HourlyKillsHealsHRdn = cache.DNSM.HourlyKillsHealsHRdn + save.DummyMap.Amount
              * FoodBonuses(
                  save.DummyMap.Effect + "EffectBonus"
              )
… 3 unchanged lines
                      save.DummyMap.Effect + "CooldownBonus"
                  ), 1
              ) * 3600
- cache.DNSM.HourlyKillsHealsHRdn += cache.DNSM.HourlyKillsHealsHRdn2
+ t = cache.DNSM
+ t.HourlyKillsHealsHRdn = cache.DNSM.HourlyKillsHealsHRdn + cache.DNSM.HourlyKillsHealsHRdn2
      * (Talent(1, 627 = GOBLET OF HEMOGLOBIN) / 100)
      * PlayerHPmax()
- cache.DummyNumbersStatManager.HourlyKillsMAP.q = cache.DummyNumbersStatManager.HourlyKillsMAP.D
+ t = cache.DummyNumbersStatManager.HourlyKillsMAP
+ t.q = cache.DummyNumbersStatManager.HourlyKillsMAP.D
      * cache.DummyNumbersStatManager.HourlyKillsMAP.r - cache.DummyNumbersStatManager.HourlyKillsMAP
- return if cache.DummyNumbersStatManager.HourlyKillsMAP.q > 0 then (cache.DummyNumbersStatManager.HourlyKillsMAP = cache.DummyNumbersStatManager.HourlyKillsMAP
- cache.DummyNumbersStatManager.HourlyKillsMAP.Q = cache.DummyNumbersStatManager.HourlyKillsMAP.H
+ if cache.DummyNumbersStatManager.HourlyKillsMAP.q > 0:
+     t = cache.DummyNumbersStatManager.HourlyKillsMAP
+     t.Q = cache.DummyNumbersStatManager.HourlyKillsMAP.H
          / cache.DummyNumbersStatManager.HourlyKillsMAP.q
- cache.DummyNumbersStatManager.HourlyKillsMAP.S = cache.DummyNumbersStatManager.HourlyKillsMAP.Q
+     t = cache.DummyNumbersStatManager.HourlyKillsMAP
+     t.S = cache.DummyNumbersStatManager.HourlyKillsMAP.Q
          / (
              cache.DummyNumbersStatManager.HourlyKillsMAP.Q
              + AutoRespawnTime() / 3600
          )
      if Dungon() != -1:
          cache.DummyNumbersStatManager.HourlyKillsMAP.S = 1
- min(round(100 * cache.DummyNumbersStatManager.HourlyKillsMAP.S), 100)) else 100
+     return min(round(100 * cache.DummyNumbersStatManager.HourlyKillsMAP.S), 100)
+ else:
+     return 100
```
