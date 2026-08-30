# DamageDealed

1.20b → 1.20c. *2 changed.*

### `Max`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ t = cache.DNSM.TotStatMAP
  if cache.DNSM.TotStatMAP.MaxDmg812 is not set:
+     t = cache.DummyNumbersStatManager
+     i = CustomMaps.ClassStatTypes
      i = TotalStats(str(i[str(ReturnClasses(save.CharacterClass)[0])][0]))
          * (
              1
… 8 unchanged lines
                  + cache.DNSM.AlchBubbles.M6
              ) / 100
          )
-     cache.DummyNumbersStatManager.DamageDealtSTATtype = i
+     t.DamageDealtSTATtype = i
      i = []
-     cache.DummyNumbersStatManager = i
+     t = cache.DummyNumbersStatManager
      cache.DummyNumbersStatManager.DamageDealtLIST = i
      cache.DummyNumbersStatManager.DamageDealtLIST.push(
          pow(
… 31 unchanged lines
          if cache.DummyNumbersStatManager.DamageDealtLIST[0] > 15000:
              cache.DummyNumbersStatManager.DamageDealtLIST[0] = 15000 + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[0] - 15000, 0.84), 0)
      cache.DummyNumbersStatManager.DDoTdn = 0
-     cache.DummyNumbersStatManager.DDoTmap = new StringMap()
-     for _ in range(floor(save.FoodSlotsOwned)):
-         if "Blank" != save.EquipmentOrder[2][_]
-             and save.EquipmentQuantity[2][_] != 0:
-             if "BaseDmgBoosts" == save.ItemDefinitionsGET[str(save.EquipmentOrder[2][_])].Effect:
-                 cache.DummyNumbersStatManager.DDoTmap = save.ItemDefinitionsGET[str(save.EquipmentOrder[2][_])]
-                 cache.DummyNumbersStatManager.DDoTdn += cache.DummyNumbersStatManager.DDoTmap.Amount
+     t = cache.DummyNumbersStatManager
+     i = new StringMap()
+     t.DDoTmap = i
+     for index in range(floor(save.FoodSlotsOwned)):
+         if "Blank" != save.EquipmentOrder[2][index]
+             and save.EquipmentQuantity[2][index] != 0:
+             t = save.ItemDefinitionsGET
+             if "BaseDmgBoosts" == t[str(save.EquipmentOrder[2][index])].Effect:
+                 i = cache.DummyNumbersStatManager
+                 t = save.ItemDefinitionsGET
+                 i.DDoTmap = t[str(save.EquipmentOrder[2][index])]
+                 t = cache.DummyNumbersStatManager
+                 t.DDoTdn = cache.DummyNumbersStatManager.DDoTdn + cache.DummyNumbersStatManager.DDoTmap.Amount
                      * FoodBonuses(
                          cache.DummyNumbersStatManager.DDoTmap.Effect + "EffectBonus"
                      )
… 42 unchanged lines
                  + TalentCalc(485 = VIRILE VIALS)
                  + (
                      TalentCalc(305 = LOOTY MC SHOOTY) / 50
-                     + TalentCalc(470 = PAPERWORK, GREAT...) / 10
+                     + TalentCalc(470 = PAPERWORK GREAT...) / 10
                      + Holes("B_UPG", 57, 0)
                  )
                  + Talent(1, 290 = SPEEDNA) * floor(min(PlayerSpeedBonus() - 1, 10) / 0.15)
… 167 unchanged lines
      cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1 + Minehead("BonusQTY", 0, 0) / 100)
          * (1 + Minehead("WepPowDmgPCT", 0, 0) / 100)
          * (1 + RoyalG("StatueBon", 0, 0) / 100)
+     t = save.WeeklyBoss
      if "g" in save.WeeklyBoss:
          cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1 + min(150, save.WeeklyBoss.g) / 100)
      if save.QuestComplete.Cactolyte3 == 0
          and save.CharacterClass == 2
-         and n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._ItemsOwnedMap.Quest47 >= 1:
+         and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Quest47 >= 1:
          cache.DummyNumbersStatManager.DamageDealtLIST[2] = 0.5 * cache.DummyNumbersStatManager.DamageDealtLIST[2]
      if cache.DummyNumbersStatManager.DamageDealtLIST[1] > 100:
          cache.DummyNumbersStatManager.DamageDealtLIST[1] = 100 + max(pow(cache.DummyNumbersStatManager.DamageDealtLIST[1] - 100, 0.86), 0)
… 40 unchanged lines
      cache.DummyNumbersStatManager.DamageDealtLIST[2] *= (1 + cache.DNSM.FamBonusQTYs[80] / 100)
      if Thingies("ReliquariumInPosession", 0, 0) == 1:
          cache.DummyNumbersStatManager.DamageDealtLIST[2] = pow(cache.DummyNumbersStatManager.DamageDealtLIST[2], 4 / (5 + save.OptionsListAccount[473]))
-     cache.DNSM.TotStatMAP.MaxDmg812 = cache.DummyNumbersStatManager.DamageDealtLIST[0]
+     t = cache.DNSM.TotStatMAP
+     t.MaxDmg812 = cache.DummyNumbersStatManager.DamageDealtLIST[0]
          * cache.DummyNumbersStatManager.DamageDealtLIST[1]
          * cache.DummyNumbersStatManager.DamageDealtLIST[2]
  return cache.DNSM.TotStatMAP.MaxDmg812
```

### `RNG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.DamageDealtMAX = DamageDealed("Max")
- return if cache.DNSM.DamageDealtMAX < 1000000000 then (cache.DNSM = cache.DNSM
+ if cache.DNSM.DamageDealtMAX < 1000000000:
      cache.DNSM.DamageDealtMAX = ceil(cache.DNSM.DamageDealtMAX)
- if save.dummyCritDmgMulti == 1:
-     max(
+     return if save.dummyCritDmgMulti == 1
+         then max(
              randomInt(
                  ceil(
                      cache.DNSM.DamageDealtMAX
                      * DamageDealed("Mastery")
                  ),
                  ceil(cache.DNSM.DamageDealtMAX)
              ), 1
          )
+         else max(
+             randomInt(
+                 floor(
+                     cache.DNSM.DamageDealtMAX
+                     * min(DamageDealed("Mastery") + 0.35, 1)
+                 ),
+                 floor(cache.DNSM.DamageDealtMAX)
+             ), 1
+         )
  else:
-     max(randomInt(floor(cache.DNSM.DamageDealtMAX * min(DamageDealed("Mastery") + 0.35, 1)), floor(cache.DNSM.DamageDealtMAX)), 1)) else cache.DNSM.DamageDealtMAX * randomFloatBetween(DamageDealed("Mastery"), 1)
+     return cache.DNSM.DamageDealtMAX
+         * randomFloatBetween(DamageDealed("Mastery"), 1)
```
