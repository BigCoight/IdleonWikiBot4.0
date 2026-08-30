# WorkbenchStuff

1.20b → 1.20c. *5 changed.*

### `CogBuildClaims`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- e = 0
  cache.DNSM.ConstructDN1 = 0
- for (e < 100 and (i = e++
- save.TowerInfo[floor(62 + t)] >= WorkbenchStuff("CogBuildReq", t, i))):
-     cache.DNSM.ConstructDN1 = i + 1
+ for index in range(100):
+     if save.TowerInfo[floor(62 + t)] < WorkbenchStuff("CogBuildReq", t, index):
+         break
+     cache.DNSM.ConstructDN1 = index + 1
  return cache.DNSM.ConstructDN1
```

### `ConstMasteryBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.Rift[0] < 40
-     or len(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO) < 113 then 0 else if t == 0
-     then max(0, floor(n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] / 10)) else if t == 1
-     then max(
+ if save.Rift[0] < 40
+     or len(save.PixelHelperActor[8].ActorEvents_481._GenINFO) < 113:
+     return 0
+ elif t == 0:
+     return max(0, floor(save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] / 10))
+ elif t == 1:
+     return max(
          0, 2
          * floor(
              (
-                 n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111]
-                 - n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][2]
+                 save.PixelHelperActor[8].ActorEvents_481._GenINFO[111]
+                 - save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][2]
              ) / 10
          )
-     ) else if t == 2
-     then max(
+     )
+ elif t == 2:
+     return max(
          0, 5
          * floor(
              (
-                 n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111]
-                 - n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][4]
+                 save.PixelHelperActor[8].ActorEvents_481._GenINFO[111]
+                 - save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][4]
              ) / 10
          )
      )
-     else if t == 3
-     and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][1] then 35
-     else if t == 4
-     and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][3] or t == 5
-     and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][5] then 100
-     else if t == 6
-     and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[111] >= n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[112][6] then 30 else 0
+ elif t == 3
+     and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][1]:
+     return 35
+ elif t == 4
+     and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][3]
+     or t == 5
+     and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][5]:
+     return 100
+ elif t == 6
+     and save.PixelHelperActor[8].ActorEvents_481._GenINFO[111] >= save.PixelHelperActor[8].ActorEvents_481._GenINFO[112][6]:
+     return 30
+ else:
+     return 0
```

### `DeathNoteRank`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 7842 then if t < 100 then 0 else if t < 250 then 1 else if t < 1000 then 2 else if t < 5000 then 3 else if t < 25000 then 4 else if t < 100000 then 5 else if t < 1000000 then 7 else 10 else if t < 25000 then 0 else if t < 100000 then 1 else if t < 250000 then 2 else if t < 500000 then 3 else if t < 1000000 then 4 else if t < 5000000 then 5 else if t < 100000000 then 7 else if t > 1000000000 and RiftStuff("riftBonus", 3) == 1 then 20 else 10
+ if i == 7842:
+     if t < 100:
+         return 0
+     elif t < 250:
+         return 1
+     elif t < 1000:
+         return 2
+     elif t < 5000:
+         return 3
+     elif t < 25000:
+         return 4
+     elif t < 100000:
+         return 5
+     elif t < 1000000:
+         return 7
+     else:
+         return 10
+ elif t < 25000:
+     return 0
+ elif t < 100000:
+     return 1
+ elif t < 250000:
+     return 2
+ elif t < 500000:
+     return 3
+ elif t < 1000000:
+     return 4
+ elif t < 5000000:
+     return 5
+ elif t < 100000000:
+     return 7
+ elif t > 1000000000
+     and RiftStuff("riftBonus", 3) == 1:
+     return 20
+ else:
+     return 10
```

### `ExtraMaxLvAtom`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 50
-     then round(
+ if t == 50:
+     return round(
          2 * save.Atoms[5]
          + WorkbenchStuff("ConstMasteryBonus", 6, 0)
          + 100 * Holes("GambitBonuses", 9, 0)
-     ) else if t == 101
-     then WorkbenchStuff("ConstMasteryBonus", 4, 0) else if t == 100
-     then if i >= 18 and save.Spelunk[4][6] > i - 18
+     )
+ elif t == 101:
+     return WorkbenchStuff("ConstMasteryBonus", 4, 0)
+ elif t == 100:
+     return if i >= 18 and save.Spelunk[4][6] > i - 18
          then round(
              WorkbenchStuff("ConstMasteryBonus", 5, 0) + 100
              + SushiStuff("RoG_BonusQTY", 58, 0)
          )
          else round(
              WorkbenchStuff("ConstMasteryBonus", 5, 0)
              + SushiStuff("RoG_BonusQTY", 58, 0)
-     ) else if t == 15
-     then WorkbenchStuff("ConstMasteryBonus", 3, 0) else 0
+         )
+ elif t == 15:
+     return WorkbenchStuff("ConstMasteryBonus", 3, 0)
+ else:
+     return 0
```

### `OverkillQTY`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.OKqtyZZdn1 = 0
+ e = cache.DNSM
  if cache.DNSM.OKqtyZZ is set
      and t != -1:
      return cache.DNSM.OKqtyZZ[floor(t)]
  s = []
- cache.DNSM = s
  cache.DNSM.OKqtyZZ = s
  e = 0
- for (e < 8):
-     if (i = e++ == 7):
+ while e < 8:
+     if i = e++ == 7:
          Engine.engine.gameAttributes.DummyNumber5 = 0
-         for s in range(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
-             Engine.engine.gameAttributes.DummyNumber4 = save.Ninja[105][s]
+         for index in range(len(CustomLists.NinjaInfo[30 = OverkillQTY])):
              r = Engine.engine
-             s.gameAttributes.DummyNumber5 = save.DummyNumber5 + WorkbenchStuff(
+             r.gameAttributes.DummyNumber4 = save.Ninja[105][index]
+             index = Engine.engine
+             index.gameAttributes.DummyNumber5 = save.DummyNumber5 + WorkbenchStuff(
                  "DeathNoteRank",
                  save.DummyNumber4, 7842
              )
      else:
          cache.DNSM.OKqtyZZdn1 = i
          Engine.engine.gameAttributes.DummyNumber5 = 0
-         for r in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)])):
+         for index2 in range(len(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)])):
              s = Engine.engine
-             s.gameAttributes.DummyNumber3 = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)][r])
+             temp = CustomLists.MapAFKtarget.indexOf(CustomLists.DeathNoteMobs[floor(cache.DNSM.OKqtyZZdn1)][index2])
+             s.gameAttributes.DummyNumber3 = temp
              Engine.engine.gameAttributes.DummyNumber4 = 0
              if save.DummyNumber3 >= 0:
                  s = Engine.engine
                  s.gameAttributes.DummyNumber4 = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0] - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
-                 _ = len(r = keys(save.PlayerDATABASE))
+                 s = save.PlayerDATABASE
+                 temp = len(index2 = keys(s))
                  o = 0
-                 for (o < _):
-                     s = r[o++]
+                 while o < temp:
+                     s = index2[o++]
                      if save.UserInfo[0] != s:
                          Engine.engine.gameAttributes.DummyNumber4 = save.DummyNumber4 + (
                              CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
… 9 unchanged lines
```
