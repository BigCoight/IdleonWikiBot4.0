# DungeonCalc

1.20b → 1.20c. *4 changed.*

### `ArcadeCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if save.ArcadeUpg[floor(t)] == 100 then 5 else if t == 39
-     then round(
+ if save.ArcadeUpg[floor(t)] == 100:
+     return 5
+ elif t == 39:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (5 + 3 * save.ArcadeUpg[floor(t)])
-     ) else if t == 51 or t == 54 or t == 999
-     then round(
+     )
+ elif t == 51
+     or t == 54
+     or t == 999:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (
              10
              + 5 * save.ArcadeUpg[floor(t)]
              + pow(save.ArcadeUpg[floor(t)], 1.43)
          )
-     ) else if t >= 70
-     then round(
+     )
+ elif t >= 70:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (
              20
              + 10 * save.ArcadeUpg[floor(t)]
              + pow(save.ArcadeUpg[floor(t)], 1.92)
          )
-     ) else if t >= 62
-     then round(
+     )
+ elif t >= 62:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (
              20
              + 10 * save.ArcadeUpg[floor(t)]
              + pow(save.ArcadeUpg[floor(t)], 1.69)
          )
-     ) else if t >= 55 and t != 60 and t != 61
-     then round(
+     )
+ elif t >= 55
+     and t != 60
+     and t != 61:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (
              20
… 1 unchanged lines
              + pow(save.ArcadeUpg[floor(t)], 1.83)
          )
      )
-     else round(
+ else:
+     return round(
          max(0.6, 1 - StampBonus("GoldBallz") / 100)
          * (
              5
… 4 unchanged lines
```

### `BonusCalcs`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ i = cache.DNSM
  if cache.DNSM.DungeonStats is not set:
-     cache.DNSM.DungeonStats = new StringMap()
- cache.DNSM.DungeonStatsA is set or cache.DNSM = cache.DNSM
- cache.DNSM.DungeonStatsA = new StringMap()
- cache.DNSM.DungeonStatsB is set or cache.DNSM = cache.DNSM
- cache.DNSM.DungeonStatsB = new StringMap()
- cache.DNSM.DungeonStatsC is set or cache.DNSM = cache.DNSM
+     i = cache.DNSM
+     i.DungeonStats = new StringMap()
+ i = cache.DNSM
+ if cache.DNSM.DungeonStatsA is not set:
+     i = cache.DNSM
+     i.DungeonStatsA = new StringMap()
+ i = cache.DNSM
+ if cache.DNSM.DungeonStatsB is not set:
+     i = cache.DNSM
+     i.DungeonStatsB = new StringMap()
+ i = cache.DNSM
+ if cache.DNSM.DungeonStatsC is not set:
+     i = cache.DNSM
+     i.DungeonStatsC = new StringMap()
+ if t == -1:
+     i = cache.DNSM
+     i.DungeonStats = new StringMap()
+     i = cache.DNSM
+     i.DungeonStatsA = new StringMap()
+     i = cache.DNSM
+     i.DungeonStatsB = new StringMap()
+     i = cache.DNSM
+     i.DungeonStatsC = new StringMap()
+ elif t == 0:
+     for index in range(8):
+         i = cache.DNSM.DungeonStatsA
+         r = str(CustomLists.DungPassiveStats[index][5])
+         i[r] = round(10 * ArbitraryCode5Inputs(str(CustomLists.DungPassiveStats[index][3]), CustomLists.DungPassiveStats[index][1], CustomLists.DungPassiveStats[index][2], save.DungUpg[1][index], 0, 0)) / 10
+ elif t == 1:
+     i = cache.DNSM
      s = new StringMap()
- cache.DNSM.DungeonStatsC = s
- if t == -1:
-     cache.DNSM.DungeonStats = new StringMap()
-     cache.DNSM.DungeonStatsA = new StringMap()
-     cache.DNSM.DungeonStatsB = new StringMap()
-     cache.DNSM.DungeonStatsC = new StringMap()
- elif (t == 0):
-     for e in range(8):
-         r = str(CustomLists.DungPassiveStats[e][5])
-         cache.DNSM.DungeonStatsA[r] = round(10 * ArbitraryCode5Inputs(str(CustomLists.DungPassiveStats[e][3]), CustomLists.DungPassiveStats[e][1], CustomLists.DungPassiveStats[e][2], save.DungUpg[1][e], 0, 0)) / 10
- elif (t == 1):
-     s = new StringMap()
-     cache.DNSM.DungeonStatsB = s
+     i.DungeonStatsB = s
      cache.DNSM.DungeonStatsB.QTYofItemRAR0 = 0
      cache.DNSM.DungeonStatsB.QTYofItemRAR1 = 0
      cache.DNSM.DungeonStatsB.QTYofItemRAR2 = 0
      cache.DNSM.DungeonStatsB.QTYofItemRAR3 = 0
-     e = len(t = keys(save.DungItems))
+     temp = save.DungItems
+     e = len(t = keys(temp))
      o = 0
-     for (o < e):
-         _ = t[o++]
-         r = "QTYofItemRAR" + CustomMaps.DungItems[str(_)][3]
-         s = 1 + s[("QTYofItemRAR" + CustomMaps.DungItems[str(_)][3])]
-         cache.DNSM.DungeonStatsB[r] = s
-         r = str(CustomMaps.DungItems[str(_)][1])
-         s = s[str(CustomMaps.DungItems[str(_)][1])] + (CustomMaps.DungItems[str(_)][6] + CustomMaps.DungItems[str(_)][2] * save.DungUpg[0][floor(_)])
-             * save.DungItems[str(_)]
-         cache.DNSM.DungeonStatsB[r] = s
-         if "allGreyDmg" == CustomMaps.DungItems[str(_)][1]:
-             i = len(save.DungItems = keys(save.DungItems))
+     while o < e:
+         temp = t[o++]
+         i = cache.DNSM.DungeonStatsB
+         r = "QTYofItemRAR" + CustomMaps.DungItems[str(temp)][3]
+         s = cache.DNSM.DungeonStatsB
+         s = 1 + s[("QTYofItemRAR" + CustomMaps.DungItems[str(temp)][3])]
+         i[r] = s
+         i = cache.DNSM.DungeonStatsB
+         r = str(CustomMaps.DungItems[str(temp)][1])
+         s = cache.DNSM.DungeonStatsB
+         s = s[str(CustomMaps.DungItems[str(temp)][1])] + (CustomMaps.DungItems[str(temp)][6] + CustomMaps.DungItems[str(temp)][2] * save.DungUpg[0][floor(temp)])
+             * save.DungItems[str(temp)]
+         i[r] = s
+         if "allGreyDmg" == CustomMaps.DungItems[str(temp)][1]:
+             temp = save.DungItems
+             i = len(temp = keys(temp))
              r = 0
-             for (r < i):
-                 if "0" != CustomMaps.DungItems[str(save.DungItems[r++])][3]:
+             while r < i:
+                 s = temp[r++]
+                 if "0" != CustomMaps.DungItems[str(s)][3]:
                      cache.DNSM.DungeonStatsB.allGreyDmg = 0
- e = len(t = keys(cache.DNSM.DungeonStatsA))
+ temp = cache.DNSM.DungeonStatsA
+ e = len(t = keys(temp))
  o = 0
- for (o < e):
-     _ = t[o++]
-     cache.DNSM.DungeonStats[str(_)] = cache.DNSM.DungeonStatsA[str(_)] + (cache.DNSM.DungeonStatsB[str(_)] + cache.DNSM.DungeonStatsC[str(_)])
- e = len(t = keys(cache.DNSM.DungeonStatsB))
+ while o < e:
+     temp = t[o++]
+     i = cache.DNSM.DungeonStats
+     i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)] + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
+ temp = cache.DNSM.DungeonStatsB
+ e = len(t = keys(temp))
  o = 0
- for (o < e):
-     _ = t[o++]
-     cache.DNSM.DungeonStats[str(_)] = cache.DNSM.DungeonStatsA[str(_)] + (cache.DNSM.DungeonStatsB[str(_)] + cache.DNSM.DungeonStatsC[str(_)])
+ while o < e:
+     temp = t[o++]
+     i = cache.DNSM.DungeonStats
+     i[str(temp)] = cache.DNSM.DungeonStatsA[str(temp)] + (cache.DNSM.DungeonStatsB[str(temp)] + cache.DNSM.DungeonStatsC[str(temp)])
  return 1
```

### `NpcShopCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 0 then 20
+ if t == 0:
+     return 20
          * pow(
              1.27 - 0.03
              * DungeonCalc("TraitBonus", 16),
              save.NONdummies[14]
-     ) else if t == 1 then 30
+         )
+ elif t == 1:
+     return 30
          * pow(
              1.2 - 0.03
              * DungeonCalc("TraitBonus", 16),
              save.NONdummies[15]
-     ) else if t == 2 then 40
+         )
+ elif t == 2:
+     return 40
          * pow(
              1.35 - 0.03
              * DungeonCalc("TraitBonus", 16),
              save.NONdummies[16]
-     ) else if t == 3 then 15
+         )
+ elif t == 3:
+     return 15
          * pow(
              1.11 - 0.015
              * DungeonCalc("TraitBonus", 17),
              save.NONdummies[17]
-     ) else if t == 4 then 15
+         )
+ elif t == 4:
+     return 15
          * pow(
              1.07 - 0.015
              * DungeonCalc("TraitBonus", 17),
              save.NONdummies[18]
-     ) else if t == 5 then 20
+         )
+ elif t == 5:
+     return 20
          * pow(
              1.13 - 0.015
              * DungeonCalc("TraitBonus", 17),
              save.NONdummies[19]
-     ) else if t == 6
-     then (
+         )
+ elif t == 6:
+     return (
          10
          + 7 * save.NONdummies[20]
          + pow(save.NONdummies[20], 1.75)
… 2 unchanged lines
              1.15 - 0.01
              * DungeonCalc("TraitBonus", 18),
              save.NONdummies[20]
-     ) else 99999
+         )
+ else:
+     return 99999
```

### `RNGdropID`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ DungUpg_entry = save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)]
  cache.DNSM.RNGdropIDdn = randomFloatBetween(0, 100)
  cache.DNSM.RNGdropIDdn2 = -1
  if t == -1:
      cache.DNSM.RNGdropIDdn2 = 35
- elif (t == -2):
+ elif t == -2:
      cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
- elif (t == -3):
+ elif t == -3:
      cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
- elif (t == -4):
+ elif t == -4:
      cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
      t = 0
-     for (t < 20 and (t++
-     save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1)):
+     while t < 20
+         and (t++, DungUpg_entry == -1):
          cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
- elif (cache.DNSM.RNGdropIDdn > 99.7 - (0.1 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.06)
+ elif cache.DNSM.RNGdropIDdn > 99.7 - (0.1 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.06)
      and t > 3
-     and (save.NONdummies[21] == 2 or save.NONdummies[21] == 3)):
+     and (save.NONdummies[21] == 2 or save.NONdummies[21] == 3):
      cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(45, 47)
- elif (cache.DNSM.RNGdropIDdn > 99 - (0.3 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.2)
+ elif cache.DNSM.RNGdropIDdn > 99 - (0.3 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 0.2)
      and t > 2
-     and (save.NONdummies[21] == 1 or save.NONdummies[21] == 3)):
+     and (save.NONdummies[21] == 1 or save.NONdummies[21] == 3):
      cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(40, 44)
- elif (cache.DNSM.RNGdropIDdn > 93 - (1.8 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 1.2)
-     and t > 1):
+ elif cache.DNSM.RNGdropIDdn > 93 - (1.8 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 1.2)
+     and t > 1:
      cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(32, 39)
- elif (cache.DNSM.RNGdropIDdn > 78 - (3.75 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 2.5)
-     and t > 0):
+ elif cache.DNSM.RNGdropIDdn > 78 - (3.75 * DungeonCalc("TraitBonus", 21) + CardBonus(70 = +{% RNG item rarity) / 100 * 2.5)
+     and t > 0:
      cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(20, 31)
  else:
      cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
-     for (save.DungUpg[0][floor(cache.DNSM.RNGdropIDdn2)] == -1):
+     while DungUpg_entry == -1:
          cache.DNSM.RNGdropIDdn2 = randomInt(0, 19)
  return cache.DNSM.RNGdropIDdn2
```
