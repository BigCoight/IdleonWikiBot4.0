# RiftStuff

1.20b → 1.20c. *4 changed.*

### `KillroyDMG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if cache.DNSM.KilRoDmg is not set:
      cache.DNSM.KilRoDmg = 0
-     for s in range(len(CustomLists.DeathNoteMobs)):
-         Engine.engine.gameAttributes.DummyNumber3 = s
-         for _ in range(len(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)])):
-             cache.DNSM.KilRoDmg += save.KRbest[str(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)][_])]
+     for index in range(len(CustomLists.DeathNoteMobs)):
+         Engine.engine.gameAttributes.DummyNumber3 = index
+         for index2 in range(len(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)])):
+             o = cache.DNSM.KilRoDmg
+             o += save.KRbest[str(CustomLists.DeathNoteMobs[floor(save.DummyNumber3)][index2])]
+             cache.DNSM.KilRoDmg = o
      cache.DNSM.KilRoDmg = floor(pow(cache.DNSM.KilRoDmg, 0.4))
  return cache.DNSM.KilRoDmg
```

### `RiftSkillETC`

- **Retuned** `s  ->  index`
- **Added** `i = cache.DNSM i.skillLvRanksDN2 =`
- **Removed** `=`
- **Added** `o = cache.DNSM o.skillLvRanksDN2 =`

### `eclipseSkulls`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ i = cache.DNSM
  if cache.DNSM.EclipseSk is not set:
      cache.DNSM.EclipseSk = 0
-     for s in range(6):
-         cache.DNSM["5secDN"] = s
-         for _ in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])])):
+     for index in range(6):
+         cache.DNSM["5secDN"] = index
+         for index2 in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])])):
              i = Engine.engine
-             i.gameAttributes.DummyNumber3 = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])][_])
+             o = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM["5secDN"])][index2])
+             i.gameAttributes.DummyNumber3 = o
              Engine.engine.gameAttributes.DummyNumber4 = 0
              if save.DummyNumber3 >= 0:
                  i = Engine.engine
                  o = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
                  i.gameAttributes.DummyNumber4 = o
+                 i = save.PlayerDATABASE
                  r = 0
-                 for (r < len(o = keys(save.PlayerDATABASE))):
+                 while r < len(o = keys(i)):
                      i = o[r++]
                      if save.UserInfo[0] != i:
-                         _ = Engine.engine
-                         _.gameAttributes.DummyNumber4 = save.DummyNumber4 + (
+                         index2 = Engine.engine
+                         index2.gameAttributes.DummyNumber4 = save.DummyNumber4 + (
                              CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                              - save.PlayerDATABASE[str(i)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
                          )
              if WorkbenchStuff("DeathNoteRank", save.DummyNumber4, 0) >= 15:
-                 cache.DNSM.EclipseSk = round(cache.DNSM.EclipseSk + 1)
+                 i = cache.DNSM
+                 i.EclipseSk = round(cache.DNSM.EclipseSk + 1)
  return 5 * cache.DNSM.EclipseSk
```

### `skillLvRanks`

- **Retuned** `o  ->  cache.DNSM.skillLvTotals`
- **Removed** `o cache.DNSM.skillLvTotals = o o = [] i = o`
- **Retuned** `s  ->  index`
- **Retuned** `_  ->  index2`
- **Added** `o =`
- **Added** `o`
- **Added** `cache.DNSM.skillLvRanksDN = o`
