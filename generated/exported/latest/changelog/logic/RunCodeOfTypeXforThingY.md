# RunCodeOfTypeXforThingY

1.20b → 1.20c. *6 changed.*

### `ChanceToHarvest`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if null != n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy:
-     s = n.__cast(
-         n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy.behaviors.getBehavior("ActorEvents_1"), C
-     )._MonsterType
+ r = save.OtherPlayers
+ if null != r[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy:
+     r = cache.DummyNumbersStatManager
+     temp = save.OtherPlayers
+     s = temp[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType
  else:
- save.OtherPlayers.Chnc2HarvTxt = s
+     r = cache.DummyNumbersStatManager
+     s = save.AFKtarget
+ r.Chnc2HarvTxt = s
  if "Mining" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("MiningEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Choppin" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("ChoppinEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Catching" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("CatchingEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Fishing" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("FishingEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Cooking" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("CookingEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Laboratory" == t:
+     r = cache.DummyNumbersStatManager
      s = SkillStats("LaboratoryEfficiency")
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  elif "Spelunking" == t:
+     r = cache.DummyNumbersStatManager
      s = Spelunk("SpelunkingEfficiency", 0, 0)
-     s /= save.MonsterDefinitionsGET[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
-     cache.DummyNumbersStatManager.Chnc2HarvDN = s
+     temp = save.MonsterDefinitionsGET
+     s /= temp[str(cache.DummyNumbersStatManager.Chnc2HarvTxt)].Defence
+     r.Chnc2HarvDN = s
  else:
      cache.DummyNumbersStatManager.Chnc2HarvDN = 0
  return if cache.DummyNumbersStatManager.Chnc2HarvDN >= 0.25
… 5 unchanged lines
```

### `JusticeAccept`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2])):
+ HolesInfo_entry = CustomLists.HolesInfo[62][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])]
+ if t in str(str(HolesInfo_entry).split("|")[2]):
      cache.DNSM.JusticeAcceptzDN = 0
-     for s in range(len(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split("."))):
-         if (t in str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split(".")[s])):
-             cache.DNSM.JusticeAcceptzDN = StringTools.replace(
-                 str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[2]).split(".")[s]), t, ""
-             )
-             if t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[4]):
+     for index in range(len(str(str(HolesInfo_entry).split("|")[2]).split("."))):
+         if t in str(str(str(HolesInfo_entry).split("|")[2]).split(".")[index]):
+             cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(str(HolesInfo_entry).split("|")[2]).split(".")[index]), t, "")
+             if t in str(str(HolesInfo_entry).split("|")[4]):
                  cache.DNSM.JusticeAcceptzDN = round(
                      cache.DNSM.JusticeAcceptzDN
-                     * ceil((n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131] + 1) / 5)
+                     * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1) / 5)
                  )
              if "THE_HARBINGER" == str(RunCodeOfType("Justice_EnemyName"))
                  and "c" == t:
                  cache.DNSM.JusticeAcceptzDN = round(
                      cache.DNSM.JusticeAcceptzDN
-                     * (1 + 0.25 * floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131] / 13))
+                     * (1 + 0.25 * floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] / 13))
                  )
      return cache.DNSM.JusticeAcceptzDN
  return 0
```

### `JusticeReject`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3])):
+ HolesInfo_entry = CustomLists.HolesInfo[62][floor(save.PixelHelperActor[25].ActorEvents_670._GenINFO[141])]
+ if t in str(str(HolesInfo_entry).split("|")[3]):
      cache.DNSM.JusticeAcceptzDN = 0
-     for s in range(len(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split("."))):
-         if t in str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split(".")[s]):
-             cache.DNSM.JusticeAcceptzDN = StringTools.replace(
-                 str(str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[3]).split(".")[s]), t, ""
-             )
-             if t in str(str(CustomLists.HolesInfo[62 = Justice_EnemyName][floor(n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[141])]).split("|")[4]):
+     for index in range(len(str(str(HolesInfo_entry).split("|")[3]).split("."))):
+         if t in str(str(str(HolesInfo_entry).split("|")[3]).split(".")[index]):
+             cache.DNSM.JusticeAcceptzDN = StringTools.replace(str(str(str(HolesInfo_entry).split("|")[3]).split(".")[index]), t, "")
+             if t in str(str(HolesInfo_entry).split("|")[4]):
                  cache.DNSM.JusticeAcceptzDN = round(
                      cache.DNSM.JusticeAcceptzDN
-                     * ceil((n.__cast(save.PixelHelperActor[25].behaviors.getBehavior("ActorEvents_670"), Ha)._GenINFO[131] + 1) / 5)
+                     * ceil((save.PixelHelperActor[25].ActorEvents_670._GenINFO[131] + 1) / 5)
                  )
      return cache.DNSM.JusticeAcceptzDN
  return 0
```

### `OverkillStuffs`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ MonsterDefinitionsGET_entry = save.MonsterDefinitionsGET[save.AFKtarget]
  if save.CurrentMap >= 300:
      cache.DNSM.OverkillEXPONENT = 5
  else:
      cache.DNSM.OverkillEXPONENT = 2
  if t == 0:
-     return if RunCodeOfTypeXforThingY("OverkillStuffs", "2") == 1 then r = save.MonsterDefinitionsGET
-     r[save.AFKtarget].MonsterHPTotal else (r = save.MonsterDefinitionsGET
-     r[save.AFKtarget].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, RunCodeOfTypeXforThingY("OverkillStuffs", "2") - 1))
- if (t == 1):
-     return save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal
+     if RunCodeOfTypeXforThingY("OverkillStuffs", "2") == 1:
+         return MonsterDefinitionsGET_entry.MonsterHPTotal
+     else:
+         return MonsterDefinitionsGET_entry.MonsterHPTotal
+             * cache.DNSM.OverkillEXPONENT
+             * pow(
+                 cache.DNSM.OverkillEXPONENT,
+                 RunCodeOfTypeXforThingY("OverkillStuffs", "2") - 1
+             )
+ if t == 1:
+     return MonsterDefinitionsGET_entry.MonsterHPTotal
          * cache.DNSM.OverkillEXPONENT
          * pow(
              cache.DNSM.OverkillEXPONENT,
              RunCodeOfTypeXforThingY("OverkillStuffs", "2")
          )
- if (t == 2):
+ if t == 2:
      cache.DNSM.S2Nz4 = 1
-     e = 0
-     for (e < 50 and (s = e++
-     DamageDealed("Max") >= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, s + 1))):
-         cache.DNSM.S2Nz4 = s + 2
+     for index in range(50):
+         t = DamageDealed("Max")
+         if t < MonsterDefinitionsGET_entry.MonsterHPTotal * cache.DNSM.OverkillEXPONENT * pow(cache.DNSM.OverkillEXPONENT, index + 1):
+             break
+         cache.DNSM.S2Nz4 = index + 2
      return cache.DNSM.S2Nz4
- return if t == 3 then (t = DamageDealed("Max")
- if t >= save.MonsterDefinitionsGET[save.AFKtarget].MonsterHPTotal * cache.DNSM.OverkillEXPONENT
+ if t == 3:
+     t = DamageDealed("Max")
+     if t >= MonsterDefinitionsGET_entry.MonsterHPTotal * cache.DNSM.OverkillEXPONENT
          and save.TowerInfo[2] > 0.5:
          t = PlayerAccTot()
-     t = t > 1.5
-         * save.MonsterDefinitionsGET[save.AFKtarget].Defence
+         t = t > 1.5 * MonsterDefinitionsGET_entry.Defence
      else:
          t = false
- if t:
-     1
+     return if t then 1 else 0
  else:
-     0) else 1
+     return 1
```

### `RevProwCalc`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.RevProwCalcDN = 1
- if "FIGHTING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+ r = save.MonsterDefinitionsGET
+ if "FIGHTING" == r[save.AFKtarget].AFKtype:
      cache.DNSM.RevProwCalcDN = 1
- elif "MINING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("MiningProwess")
- elif "CHOPPIN" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("ChopProwess")
- elif "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("FishProwess")
- elif "CATCHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("CatchProwess")
- elif "COOKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("CookingProwess")
- elif "LABORATORY" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("LaboratoryProwess")
- elif "SPELUNKING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
-     cache.DNSM.RevProwCalcDN = 0.25 + ArbitraryCode("SpelunkingProwess")
- return if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype then (save.MonsterDefinitionsGET = CustomMaps.FishPools
- save.MonsterDefinitionsGET[save.AFKtarget][3][2] * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)) else (save.MonsterDefinitionsGET = save.MonsterDefinitionsGET
- save.MonsterDefinitionsGET[save.AFKtarget].Defence / 0.1 * pow(round(t), 1 / cache.DNSM.RevProwCalcDN))
+ else:
+     r = save.MonsterDefinitionsGET
+     if "MINING" == r[save.AFKtarget].AFKtype:
+         r = cache.DNSM
+         r.RevProwCalcDN = 0.25 + ArbitraryCode("MiningProwess")
+     else:
+         r = save.MonsterDefinitionsGET
+         if "CHOPPIN" == r[save.AFKtarget].AFKtype:
+             r = cache.DNSM
+             r.RevProwCalcDN = 0.25 + ArbitraryCode("ChopProwess")
+         else:
+             r = save.MonsterDefinitionsGET
+             if "FISHING" == r[save.AFKtarget].AFKtype:
+                 r = cache.DNSM
+                 r.RevProwCalcDN = 0.25 + ArbitraryCode("FishProwess")
+             else:
+                 r = save.MonsterDefinitionsGET
+                 if "CATCHING" == r[save.AFKtarget].AFKtype:
+                     r = cache.DNSM
+                     r.RevProwCalcDN = 0.25 + ArbitraryCode("CatchProwess")
+                 else:
+                     r = save.MonsterDefinitionsGET
+                     if "COOKING" == r[save.AFKtarget].AFKtype:
+                         r = cache.DNSM
+                         r.RevProwCalcDN = 0.25 + ArbitraryCode("CookingProwess")
+                     else:
+                         r = save.MonsterDefinitionsGET
+                         if "LABORATORY" == r[save.AFKtarget].AFKtype:
+                             r = cache.DNSM
+                             r.RevProwCalcDN = 0.25 + ArbitraryCode("LaboratoryProwess")
+                         else:
+                             r = save.MonsterDefinitionsGET
+                             if "SPELUNKING" == r[save.AFKtarget].AFKtype:
+                                 r = cache.DNSM
+                                 r.RevProwCalcDN = 0.25 + ArbitraryCode("SpelunkingProwess")
+ if "FISHING" == save.MonsterDefinitionsGET[save.AFKtarget].AFKtype:
+     return CustomMaps.FishPools[save.AFKtarget][3][2]
+         * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)
+ else:
+     return save.MonsterDefinitionsGET[save.AFKtarget].Defence / 0.1
+         * pow(round(t), 1 / cache.DNSM.RevProwCalcDN)
```

### `SellPrice`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if cache.DNSM.ItemzzSellPricesz[t] is set then cache.DNSM.ItemzzSellPricesz[t] else cache.DNSM.ItemzzSellPricesz = save.ItemDefinitionsGET
+ r = cache.DNSM.ItemzzSellPricesz
  if cache.DNSM.ItemzzSellPricesz[t] is set:
-     round(
+     return cache.DNSM.ItemzzSellPricesz[t]
+ else:
+     r = save.ItemDefinitionsGET
+     return if t in save.ItemDefinitionsGET
+         then round(
              save.ItemDefinitionsGET[t].sellPrice
              * (
                  1
                  + (
                      GetBribeBonus("4" = Artificial Demand)
                      + cache.DNSM.AlchVials.ShopSell
                  ) / 100
              )
-     )
- else:
-     1
+         ) else 1
```
