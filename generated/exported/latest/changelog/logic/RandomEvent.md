# RandomEvent

1.20b → 1.20c. *5 changed.*

### `BossKilledNice`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if "zFishingD" != getCurrentSceneName():
      save.OptionsListAccount[137] = 1
  cache.DNSM.RandomEventqDNz = 1
- if randomFloat() < RandomEvent("PtySizeLootBonus", n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[75], 0) - 1:
+ if randomFloat() < RandomEvent("PtySizeLootBonus", save.PixelHelperActor[8].ActorEvents_481._GenINFO[75], 0) - 1:
      cache.DNSM.RandomEventqDNz = 2
  e = 0
- for (e < floor(cache.DNSM.RandomEventqDNz)):
-     e++
-     if n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72] >= 0
-         and n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72] <= 4:
-         for l in range(len(CustomLists.RANDOlist[round(82 + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])])):
-             if randomInt(1, round(CustomMaps.RandoMap[str(CustomLists.RANDOlist[round(82 + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])][l])])) == 1:
+ while e < floor(cache.DNSM.RandomEventqDNz):
+     e += 1
+     if save.PixelHelperActor[8].ActorEvents_481._GenINFO[72] >= 0
+         and save.PixelHelperActor[8].ActorEvents_481._GenINFO[72] <= 4:
+         for index in range(len(CustomLists.RANDOlist[round(82 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])])):
+             s = CustomMaps.RandoMap
+             if randomInt(1, round(s[str(CustomLists.RANDOlist[round(82 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])][index])])) == 1:
                  DropSomething(
-                     str(CustomLists.RANDOlist[round(82 + n.__cast(save.PixelHelperActor[8].behaviors.getBehavior("ActorEvents_481"), na)._GenINFO[72])][l]), 1, 0, 6 * l, 6, 0, 0, i, t
+                     str(CustomLists.RANDOlist[round(82 + save.PixelHelperActor[8].ActorEvents_481._GenINFO[72])][index]), 1, 0, 6 * index, 6, 0, 0, i, t
                  )
          r = []
-         _ = r
+         temp = cache.DNSM
          cache.DNSM.RandomEventqDL = r
          cache.DNSM.RandomEventqDL2 = []
          if randomFloat() < 0.12:
… 39 unchanged lines
              else:
                  cache.DNSM.RandomEventqDL.push("SnowC4a")
              cache.DNSM.RandomEventqDL2.push(randomInt(1, 3))
-         for _ in range(len(cache.DNSM.RandomEventqDL)):
+         for temp in range(len(cache.DNSM.RandomEventqDL)):
              DropSomething(
-                 str(cache.DNSM.RandomEventqDL[_]),
-                 cache.DNSM.RandomEventqDL2[_], 0, _,
+                 str(cache.DNSM.RandomEventqDL[temp]),
+                 cache.DNSM.RandomEventqDL2[temp], 0, temp,
                  len(cache.DNSM.RandomEventqDL), 0, 0, i, t
              )
-         if (GetBribeBonus("27" = Random Garbage) == 1):
+         if GetBribeBonus("27" = Random Garbage) == 1:
              s = 0
-             for (s < randomInt(1, 4)):
-                 s++
+             while s < randomInt(1, 4):
+                 s += 1
                  DropSomething("Island0", 1, 0, randomInt(1, 8), 10, 0, 0, i, t)
          if save.Dream[11] > 0:
              save.OptionsListAccount[193] += 1
```

### `EventType`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600) + FirebaseStorage.getServerVarLoad("RandEvntHr")))
  cache.DNSM.RandomEventqDN = FirebaseStorage.getRandom()
- return if cache.DNSM.RandomEventqDN < 0.045 then 0
-     else if cache.DNSM.RandomEventqDN < 0.087 then 1
-     else if cache.DNSM.RandomEventqDN < 0.129 then 2
-     else if cache.DNSM.RandomEventqDN < 0.171 then 3
-     else if cache.DNSM.RandomEventqDN < 0.213 then 4 else -1
+ if cache.DNSM.RandomEventqDN < 0.045:
+     return 0
+ elif cache.DNSM.RandomEventqDN < 0.087:
+     return 1
+ elif cache.DNSM.RandomEventqDN < 0.129:
+     return 2
+ elif cache.DNSM.RandomEventqDN < 0.171:
+     return 3
+ elif cache.DNSM.RandomEventqDN < 0.213:
+     return 4
+ else:
+     return -1
```

### `KillroyBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 1 + save.OptionsListAccount[228]
-     / (300 + save.OptionsListAccount[228]) else if t == 1
-     then 1 + save.OptionsListAccount[229]
-     / (300 + save.OptionsListAccount[229])
-     * 9 else if t == 2 then 1 + save.OptionsListAccount[230]
-     / (300 + save.OptionsListAccount[230])
-     * 2 else if t == 3 then save.OptionsListAccount[467]
-     / (200 + save.OptionsListAccount[467])
-     * 10 else if t == 4 then 1 + save.OptionsListAccount[468]
-     / (200 + save.OptionsListAccount[468])
-     * 1.3 else if t == 5 then 1 + save.OptionsListAccount[469]
-     / (150 + save.OptionsListAccount[469])
-     * 0.8 else if t == 6 then save.OptionsListAccount[470]
-     / (250 + save.OptionsListAccount[470])
-     * 25 else if t == 7 then 1 + save.OptionsListAccount[471]
-     / (200 + save.OptionsListAccount[471]) * 2 else 1
+ if t == 0:
+     return 1 + save.OptionsListAccount[228]
+         / (300 + save.OptionsListAccount[228])
+ elif t == 1:
+     return 1 + save.OptionsListAccount[229]
+         / (300 + save.OptionsListAccount[229]) * 9
+ elif t == 2:
+     return 1 + save.OptionsListAccount[230]
+         / (300 + save.OptionsListAccount[230]) * 2
+ elif t == 3:
+     return save.OptionsListAccount[467]
+         / (200 + save.OptionsListAccount[467]) * 10
+ elif t == 4:
+     return 1 + save.OptionsListAccount[468]
+         / (200 + save.OptionsListAccount[468]) * 1.3
+ elif t == 5:
+     return 1 + save.OptionsListAccount[469]
+         / (150 + save.OptionsListAccount[469]) * 0.8
+ elif t == 6:
+     return save.OptionsListAccount[470]
+         / (250 + save.OptionsListAccount[470]) * 25
+ elif t == 7:
+     return 1 + save.OptionsListAccount[471]
+         / (200 + save.OptionsListAccount[471]) * 2
+ else:
+     return 1
```

### `MapOfEvent`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- r = []
- s = r
- cache.DNSM.RandomEventqDL = r
- r = []
- s = r
- cache.DNSM.RandomEventqDT = r
+ cache.DNSM.RandomEventqDL = []
+ cache.DNSM.RandomEventqDT = []
+ if t in (0, 1, 3, 4):
+     e = 0
+     o = CustomLists.RANDOlist[68]
+     while e < len(o):
+         i = o[e]
+         e += 1
+         cache.DNSM.RandomEventqDL.push(i)
  if t == 0
      or t == 1
-     or t == 3
-     or t == 4:
+     or t == 3:
      e = 0
-     o = n.__cast(CustomLists.RANDOlist[68 = MapOfEvent], Array)
-     for (e < len(o)):
+     o = CustomLists.RANDOlist[69]
+     while e < len(o):
          i = o[e]
-         ++e
+         e += 1
          cache.DNSM.RandomEventqDL.push(i)
- if (t == 0
-     or t == 1
-     or t == 3):
+ if t == 0
+     or t == 2:
      e = 0
-     o = n.__cast(CustomLists.RANDOlist[69 = MapOfEvent], Array)
-     for (e < len(o)):
+     o = CustomLists.RANDOlist[70]
+     while e < len(o):
          i = o[e]
-         ++e
+         e += 1
          cache.DNSM.RandomEventqDL.push(i)
- if (t == 0
-     or t == 2):
-     e = 0
-     o = n.__cast(CustomLists.RANDOlist[70 = MapOfEvent], Array)
-     for (e < len(o)):
-         i = o[e]
-         ++e
-         cache.DNSM.RandomEventqDL.push(i)
- return if t == -1 or len(cache.DNSM.RandomEventqDL) == 0 then 1 else (FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600) + 1 + FirebaseStorage.getServerVarLoad("RandEvntHr")))
+ if t == -1
+     or len(cache.DNSM.RandomEventqDL) == 0:
+     return 1
+ else:
+     FirebaseStorage.makeRandom(round(floor(save.TimeAway.GlobalTime / 3600) + 1 + FirebaseStorage.getServerVarLoad("RandEvntHr")))
      cache.DNSM.RandomEventqDT = cache.DNSM.RandomEventqDL[floor(min(floor(FirebaseStorage.getRandom() * len(cache.DNSM.RandomEventqDL)), len(cache.DNSM.RandomEventqDL) - 1))]
- if cache.DNSM.RandomEventqDT in cache.DNSM.RandomEventqDL:
-     CustomLists.MapName.indexOf(cache.DNSM.RandomEventqDT)
- else:
-     1)
+     return if cache.DNSM.RandomEventqDT in cache.DNSM.RandomEventqDL
+         then CustomLists.MapName.indexOf(cache.DNSM.RandomEventqDT) else 1
```

### `PlayerSwapBG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t >= len(save.GetPlayersUsernames)):
+ if t >= len(save.GetPlayersUsernames):
      return 0
- if (save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]):
+ if save.GetPlayersUsernames[floor(t)] == save.UserInfo[0]:
      cache.DNSM.RandomEventqDN = save.CurrentMap
  else:
      cache.DNSM.RandomEventqDN = save.PlayerDATABASE[str(save.GetPlayersUsernames[floor(t)])].CurrentMap
- return if cache.DNSM.RandomEventqDN >= 300 then 14
-     else if cache.DNSM.RandomEventqDN >= 250 then 12
-     else if cache.DNSM.RandomEventqDN == 216 then 13
-     else if cache.DNSM.RandomEventqDN >= 200 then 8
-     else if cache.DNSM.RandomEventqDN == 166 then 10
-     else if cache.DNSM.RandomEventqDN >= 150 then 7
-     else if cache.DNSM.RandomEventqDN >= 100 then 6
-     else if cache.DNSM.RandomEventqDN == 54
-     or cache.DNSM.RandomEventqDN == 55
-     or cache.DNSM.RandomEventqDN == 61
-     or cache.DNSM.RandomEventqDN == 72 then 5
-     else if cache.DNSM.RandomEventqDN >= 50 then 4
-     else if cache.DNSM.RandomEventqDN == 6
+ if cache.DNSM.RandomEventqDN >= 300:
+     return 14
+ elif cache.DNSM.RandomEventqDN >= 250:
+     return 12
+ elif cache.DNSM.RandomEventqDN == 216:
+     return 13
+ elif cache.DNSM.RandomEventqDN >= 200:
+     return 8
+ elif cache.DNSM.RandomEventqDN == 166:
+     return 10
+ elif cache.DNSM.RandomEventqDN >= 150:
+     return 7
+ elif cache.DNSM.RandomEventqDN >= 100:
+     return 6
+ elif cache.DNSM.RandomEventqDN in (54, 55, 61, 72):
+     return 5
+ elif cache.DNSM.RandomEventqDN >= 50:
+     return 4
+ elif cache.DNSM.RandomEventqDN == 6
      or cache.DNSM.RandomEventqDN == 7
-     or cache.DNSM.RandomEventqDN == 10 then 1
-     else if cache.DNSM.RandomEventqDN == 11
+     or cache.DNSM.RandomEventqDN == 10:
+     return 1
+ elif cache.DNSM.RandomEventqDN == 11
      or cache.DNSM.RandomEventqDN == 12
-     or cache.DNSM.RandomEventqDN == 32 then 11
-     else if cache.DNSM.RandomEventqDN == 16
-     or cache.DNSM.RandomEventqDN == 19
-     or cache.DNSM.RandomEventqDN == 13
-     or cache.DNSM.RandomEventqDN == 18
-     or cache.DNSM.RandomEventqDN == 24
-     or cache.DNSM.RandomEventqDN == 37 then 2
-     else if cache.DNSM.RandomEventqDN == 26
-     or cache.DNSM.RandomEventqDN == 27
-     or cache.DNSM.RandomEventqDN == 28
-     or cache.DNSM.RandomEventqDN == 29 then 3
-     else if cache.DNSM.RandomEventqDN == 8
-     or cache.DNSM.RandomEventqDN == 9
-     or cache.DNSM.RandomEventqDN == 15
-     or cache.DNSM.RandomEventqDN == 38 then 9 else 0
+     or cache.DNSM.RandomEventqDN == 32:
+     return 11
+ elif cache.DNSM.RandomEventqDN in (16, 19, 13, 18, 24, 37):
+     return 2
+ elif cache.DNSM.RandomEventqDN in (26, 27, 28, 29):
+     return 3
+ elif cache.DNSM.RandomEventqDN in (8, 9, 15, 38):
+     return 9
+ else:
+     return 0
```
