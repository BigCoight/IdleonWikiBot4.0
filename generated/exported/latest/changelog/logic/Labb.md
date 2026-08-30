# Labb

1.20b → 1.20c. *6 changed.*

### `BonusLineWidth`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i in n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[114]
-     then if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[114].indexOf(i) < 2
-     * save.GemItemsPurchased[123] then 30 else 0 else if i < 2
-     * save.GemItemsPurchased[123]
-     and Divinity("Bonus_MAJOR", i, 2) == 1 then 30 else 0
+ if i in save.PixelHelperActor[22].ActorEvents_548._GenINFO[114]:
+     return if save.PixelHelperActor[22].ActorEvents_548._GenINFO[114].indexOf(i) < 2
+         * save.GemItemsPurchased[123] then 30 else 0
+ elif i < 2 * save.GemItemsPurchased[123]
+     and Divinity("Bonus_MAJOR", i, 2) == 1:
+     return 30
+ else:
+     return 0
```

### `ChipRepoCHIP`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "QTYowned" == CustomLists.ChipDesc[floor(i)] then e = n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED
- e[str(CustomLists.ChipDesc[floor(i)][round(3 + 2 * s)])]
-     else if "Cost" == CustomLists.ChipDesc[floor(i)]
-     then CustomLists.ChipDesc[floor(i)][round(4 + 2 * s)] else 1
+ if "QTYowned" == CustomLists.ChipDesc[floor(i)]:
+     return save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[str(CustomLists.ChipDesc[floor(i)][round(3 + 2 * s)])]
+ elif "Cost" == CustomLists.ChipDesc[floor(i)]:
+     return CustomLists.ChipDesc[floor(i)][round(4 + 2 * s)]
+ else:
+     return 1
```

### `ChipRepoJEWEL`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if "QTYowned" == CustomLists.JewelDesc[floor(i)] then e = n.__cast(save.PixelHelperActor[5].behaviors.getBehavior("ActorEvents_232"), Pa)._ItemsAndStorageOWNED
- e[str(CustomLists.JewelDesc[floor(i)][round(5 + 2 * s)])]
-     else if "Cost" == CustomLists.JewelDesc[floor(i)]
-     then CustomLists.JewelDesc[floor(i)][round(6 + 2 * s)] else 1
+ if "QTYowned" == CustomLists.JewelDesc[floor(i)]:
+     return save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED[str(CustomLists.JewelDesc[floor(i)][round(5 + 2 * s)])]
+ elif "Cost" == CustomLists.JewelDesc[floor(i)]:
+     return CustomLists.JewelDesc[floor(i)][round(6 + 2 * s)]
+ else:
+     return 1
```

### `Dist`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Gem" == t):
+ if "Gem" == t:
      return if i == 9 or i == 19 then 80 else if i == 21 or i == 22 or i == 23 then 100
          else floor(
              80 * (
… 7 unchanged lines
              + save.Dream[8]
              + Summoning("WinBonus", 4, 0)
          )
- if ("Bonus" == t):
+ if "Bonus" == t:
      return if i == 13 or i == 8 then 80
          else floor(
              80 * (
… 8 unchanged lines
              + Summoning("WinBonus", 4, 0)
          )
  if save.UserInfo[0] == save.GetPlayersUsernames[floor(i)]:
+     e = cache.DNSM
      t = 50 + 2 * save.Lv0[12]
  else:
+     e = cache.DNSM
      t = str(save.GetPlayersUsernames[floor(i)])
      t = 50 + 2 * save.PlayerDATABASE[t].Lv0[12]
  e.LabzzDist = t
  if save.Lab[14][5] == 1
      and DistanceEqn(Labb("Player", "X", i, 0), Labb("Player", "Y", i, 0), CustomLists.JewelDesc[5 = Dist][0], CustomLists.JewelDesc[5 = Dist][1]) < 150:
-     cache.DNSM.LabzzDist = 1.25 * cache.DNSM.LabzzDist
+     e = cache.DNSM
+     e.LabzzDist = 1.25 * cache.DNSM.LabzzDist
  if save.UserInfo[0] == save.GetPlayersUsernames[floor(i)]:
      return floor(
          (
… 13 unchanged lines
              ) / 100
          )
      )
- if (6 in save.Lab[floor(1 + i)]):
+ if 6 in save.Lab[floor(1 + i)]:
+     save.PlayerDATABASE = 0
      cache.DNSM.LabzzDist2 = 0
-     for e in range(7):
+     while save.PlayerDATABASE < 7:
+         e = save.PlayerDATABASE++
          if save.Lab[floor(1 + i)][e] == 6:
-             cache.DNSM.LabzzDist2 += 1
+             e = cache.DNSM
+             e.LabzzDist2 = cache.DNSM.LabzzDist2 + 1
      return floor(
          (
              cache.DNSM.LabzzDist
… 32 unchanged lines
```

### `TotalGreenSigils`

- **Added** `e = cache.DNSM`
- **Retuned** `e  ->  index`

### `TotalPurpleSigils`

- **Added** `e = cache.DNSM`
- **Retuned** `e  ->  index`
