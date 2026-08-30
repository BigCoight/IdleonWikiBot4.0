# Thingies

1.20b → 1.20c. *1 added, 12 changed.*

**New rules (1):** `Have_ban_i`

### `AccountLV`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.StuffioDN = 0
+ e = save.PlayerDATABASE
  t = 0
- for (t < len(i = keys(save.PlayerDATABASE))):
-     r = keys(save.PlayerDATABASE)[t++]
-     cache.DNSM.StuffioDN += save.PlayerDATABASE[str(r)].Lv0[0]
+ while t < len(i = keys(e)):
+     r = keys(e)[t++]
+     e = cache.DNSM
+     e.StuffioDN = cache.DNSM.StuffioDN + save.PlayerDATABASE[str(r)].Lv0[0]
  return cache.DNSM.StuffioDN
```

### `CoralKidUpgBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 10
-     * save.OptionsListAccount[round(427 + t)] else if t == 1
-     then round(2 * save.OptionsListAccount[round(427 + t)]) else if t == 2
-     then save.OptionsListAccount[round(427 + t)]
-     / (25 + save.OptionsListAccount[round(427 + t)])
-     * 20 else if t == 3
-     then round(save.OptionsListAccount[round(427 + t)]) else if t == 4
-     then round(2 * save.OptionsListAccount[round(427 + t)])
-     else save.OptionsListAccount[round(427 + t)]
+ if t == 0:
+     return 10 * save.OptionsListAccount[round(427 + t)]
+ elif t == 1:
+     return round(2 * save.OptionsListAccount[round(427 + t)])
+ elif t == 2:
+     return save.OptionsListAccount[round(427 + t)]
+         / (25 + save.OptionsListAccount[round(427 + t)]) * 20
+ elif t == 3:
+     return round(save.OptionsListAccount[round(427 + t)])
+ elif t == 4:
+     return round(2 * save.OptionsListAccount[round(427 + t)])
+ else:
+     return save.OptionsListAccount[round(427 + t)]
          / (40 + save.OptionsListAccount[round(427 + t)]) * 100
```

### `EmperorBon`

- **Added** `EmperorBon_entry = CustomLists.EmperorBon[2][floor(cache.DNSM.Stuff6q)]`
- **Removed** `cache.DNSM = r`
- **Retuned** `CustomLists.EmperorBon[2][floor(cache.DNSM.Stuff6q)]  ->  EmperorBon_entry`

### `EventTimeToNextFreeClaimio`

- **Added** `+ 86400 * max(0, save.OptionsListAccount[484] - 9)`

### `FriendBonusQTY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 100 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 1 then 30 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 2 then 50 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 3 then 25 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 4 then 30 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 5 then 40 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else if t == 6 then 10 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5) else 0
+ if t == 0:
+     return 100 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 1:
+     return 30 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 2:
+     return 50 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 3:
+     return 25 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 4:
+     return 30 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 5:
+     return 40 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ elif t == 6:
+     return 10 * min(1.5, 0.25 + min(30000, max(0, i)) / (min(30000, max(0, i)) + 12000) * 1.5)
+ else:
+     return 0
```

### `FriendBonusStatz`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if t != -1:
-     e = "FrendBonzStatz" not in e
+     e = cache.DNSM.FrendBonzStatz is not set
  else:
      e = true
  if e:
      r = []
-     e = r
+     e = cache.DNSM
      cache.DNSM.FrendBonzStatz = r
      i = 0
-     for (i < 20):
-         i++
+     while i < 20:
+         i += 1
          cache.DNSM.FrendBonzStatz.push(0)
-     if ("0" != str(save.OptionsListAccount[476])
-         and "" != str(save.OptionsListAccount[476])):
-         for r in range(floor(min(Thingies("FriendBonusSlots", 0, 0), len(str(save.OptionsListAccount[476]).split(";"))))):
-             if str(str(save.OptionsListAccount[476]).split(";")[r]).split(",")[0] < 18:
-                 cache.DNSM.FrendBonzStatz[floor(str(str(save.OptionsListAccount[476]).split(";")[r]).split(",")[0])] = Thingies("FriendBonusQTY", str(str(save.OptionsListAccount[476]).split(";")[r]).split(",")[0], str(str(save.OptionsListAccount[476]).split(";")[r]).split(",")[1])
+     if "0" != str(save.OptionsListAccount[476])
+         and "" != str(save.OptionsListAccount[476]):
+         for index in range(floor(min(Thingies("FriendBonusSlots", 0, 0), len(str(save.OptionsListAccount[476]).split(";"))))):
+             if str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0] < 18:
+                 cache.DNSM.FrendBonzStatz[floor(str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0])] = Thingies("FriendBonusQTY", str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[0], str(str(save.OptionsListAccount[476]).split(";")[index]).split(",")[1])
  return cache.DNSM.FrendBonzStatz[floor(max(0, t))]
      * Thingies("FriendBonusXtraMulti", 0, 0)
```

### `HaveW6Trophy`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- Utils.mapContainsValue(cache.DNSM, "STw6tr")
-     or (if "Trophy23" in save.Cards[1] then cache.DNSM.STw6tr = 1 else cache.DNSM.STw6tr = 0)
+ if not Utils.mapContainsValue(cache.DNSM, "STw6tr"):
+     if "Trophy23" in save.Cards[1]:
+         cache.DNSM.STw6tr = 1
+     else:
+         cache.DNSM.STw6tr = 0
  return if cache.DNSM.STw6tr == 1 then 10 else 0
```

### `LegendTalent_MaxLV`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if str(t) in ["2", "13", "3", "18", "5"]
-     then floor(ResearchStuff("Grid_Bonus", 130, 1) + CustomLists.LegendTalents[floor(t)][1]) else if str(t) in ["9", "23", "33", "1", "16"]
-     then floor(ResearchStuff("Grid_Bonus", 131, 1) + CustomLists.LegendTalents[floor(t)][1]) else if str(t) in ["20", "31", "19", "27", "8"]
-     then floor(ResearchStuff("Grid_Bonus", 132, 1) + CustomLists.LegendTalents[floor(t)][1]) else if str(t) in ["34", "30", "29", "6", "26"]
-     then floor(
+ if str(t) in ["2", "13", "3", "18", "5"]:
+     return floor(
+         ResearchStuff("Grid_Bonus", 130, 1)
+         + CustomLists.LegendTalents[floor(t)][1]
+     )
+ elif str(t) in ["9", "23", "33", "1", "16"]:
+     return floor(
+         ResearchStuff("Grid_Bonus", 131, 1)
+         + CustomLists.LegendTalents[floor(t)][1]
+     )
+ elif str(t) in ["20", "31", "19", "27", "8"]:
+     return floor(
+         ResearchStuff("Grid_Bonus", 132, 1)
+         + CustomLists.LegendTalents[floor(t)][1]
+     )
+ elif str(t) in ["34", "30", "29", "6", "26"]:
+     return floor(
          ResearchStuff("Grid_Bonus", 152, 1)
          + CustomLists.LegendTalents[floor(t)][1]
      )
-     else CustomLists.LegendTalents[floor(t)][1]
+ else:
+     return CustomLists.LegendTalents[floor(t)][1]
```

### `LoreEpiBon`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if t != -1:
-     e = "LoreEpiBon" not in e
+     e = cache.DNSM.LoreEpiBon is not set
  else:
      e = true
  if e:
      r = []
-     e = r
+     e = cache.DNSM
      cache.DNSM.LoreEpiBon = r
-     for r in range(len(CustomLists.Spelunky[20 = LoreEpiBon])):
+     for r in range(len(CustomLists.Spelunky[20])):
          if save.Spelunk[13][2] > r:
              cache.DNSM.LoreEpiBon.push(
                  (
… 3 unchanged lines
                          + GetSetBonus("TROLL_SET", "Bonus", 0, 0)
                      ) / 100
                  )
-                 * str(CustomLists.Spelunky[21 = LoreEpiBon][r]).split("|")[0]
+                 * str(CustomLists.Spelunky[21][r]).split("|")[0]
                  * max(
                      0,
                      pow(
                          floor(
                              max(
                                  0,
-                                 n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
-                                 - str(CustomLists.Spelunky[21 = LoreEpiBon][r]).split("|")[1]
+                                 save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
+                                 - str(CustomLists.Spelunky[21][r]).split("|")[1]
                              ) / 100
                          ), 0.7
                      )
… 3 unchanged lines
                              floor(
                                  max(
                                      0,
-                                     n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[84]
-                                     - str(CustomLists.Spelunky[21 = LoreEpiBon][r]).split("|")[1]
+                                     save.PixelHelperActor[4].ActorEvents_229._GenInfo[84]
+                                     - str(CustomLists.Spelunky[21][r]).split("|")[1]
                                  ) / 100
                              ), 0.7
                          )
… 2 unchanged lines
              )
          else:
              cache.DNSM.LoreEpiBon.push(0)
+ e = cache.DNSM
  return if cache.DNSM.LoreEpiBon is set
      then cache.DNSM.LoreEpiBon[floor(max(0, t))] else 0
```

### `ReliquariumInPosession`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- cache.DNSM.RelqPoz is set and t != -1 or (cache.DNSM.RelqPoz = 0
+ if not (cache.DNSM.RelqPoz is set
+     and t != -1):
+     cache.DNSM.RelqPoz = 0
      if "Quest105" in save.InventoryOrder:
-     cache.DNSM.RelqPoz = 1)
+         cache.DNSM.RelqPoz = 1
  return cache.DNSM.RelqPoz
```

### `SumStoneType`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.Stuff6r = -1
  i = 0
- for (i < len(getActorsOfType(getActorType(672)))):
+ while i < len(getActorsOfType(getActorType(672))):
      t = getActorsOfType(getActorType(672))[i]
-     ++i
-     null == t or t.dead or t.recycled or "Summz" != t.getAnimation() or cache.DNSM.Stuff6r = t.getCurrentFrame()
+     i += 1
+     if not (null == t
+         or t.dead
+         or t.recycled
+         or "Summz" != t.getAnimation()):
+         cache.DNSM.Stuff6r = t.getCurrentFrame()
  return cache.DNSM.Stuff6r
```

### `TomeWish_chance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] < 0 then 0.008333333333333333
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 6 then 0.03333333333333333
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 5 then 0.025
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 4 then 0.02
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 3 then 0.016666666666666666
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 2 then 0.014285714285714285
-     else if n.__cast(save.PixelHelperActor[4].behaviors.getBehavior("ActorEvents_229"), ob)._GenInfo[86] == 1 then 0.0125 else 0.011111111111111112
+ if save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] < 0:
+     return 0.008333333333333333
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 6:
+     return 0.03333333333333333
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 5:
+     return 0.025
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 4:
+     return 0.02
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 3:
+     return 0.016666666666666666
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 2:
+     return 0.014285714285714285
+ elif save.PixelHelperActor[4].ActorEvents_229._GenInfo[86] == 1:
+     return 0.0125
+ else:
+     return 0.011111111111111112
```
