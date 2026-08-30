# Ninja

1.20b → 1.20c. *16 changed.*

### `ActionDisp`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (i == -1):
+ if i == -1:
+     s = cache.DNSM
      r = round(
          3
          * save.Ninja[102][0]
          + (2 - min(2, floor(getMouseY() / 150)))
      )
  else:
+     s = cache.DNSM
+     r = save.Ninja[floor(t)][0]
  s.NjaDN1 = r
- return if save.Ninja[floor(t)][1] < 0 then 5 else if cache.DNSM.NjaDN1 == 0 then 0 else if save.Ninja[floor(t)][3] < CustomLists.NinjaInfo[8 = ActionDisp][floor(t)] then 2 else (s = CustomMaps.NjEQ
+ if save.Ninja[floor(t)][1] < 0:
+     return 5
+ elif cache.DNSM.NjaDN1 == 0:
+     return 0
+ elif save.Ninja[floor(t)][3] < CustomLists.NinjaInfo[8 = ActionDisp][floor(t)]:
+     return 2
+ else:
+     s = CustomMaps.NjEQ
      if s[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 1:
-     if max(0, Ninja("DoorMaxHP", cache.DNSM.NjaDN1, 0) - save.Ninja[100][floor(cache.DNSM.NjaDN1)]) > 0:
-         3
+         return if max(
+             0,
+             Ninja(
+                 "DoorMaxHP",
+                 cache.DNSM.NjaDN1, 0
+             )
+             - save.Ninja[100][floor(cache.DNSM.NjaDN1)]
+         ) > 0 then 3 else 1
      else:
-         1
- elif CustomMaps.NjEQ[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 2
-     and n.__cast(save.PixelHelperActor[24].behaviors.getBehavior("ActorEvents_623"), xa)._GenINFO[89][floor(cache.DNSM.NjaDN1)] > 0:
-     4
- else:
-     1)
+         s = CustomMaps.NjEQ
+         return if s[str(save.Ninja[floor(13 + 4 * t)][0])][1] == 2
+             and save.PixelHelperActor[24].ActorEvents_623._GenINFO[89][floor(cache.DNSM.NjaDN1)] > 0 then 4 else 1
```

### `ActionREQ`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`

### `ActionSpd`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`

### `DetectionDEC`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`

### `GenerateItem`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  o = 0
- for (o < floor(Ninja("InvSpace", 0, 0))):
+ u = floor(Ninja("InvSpace", 0, 0))
+ while o < u:
      e = o++
      if "Blank" == save.Ninja[60 + e][0]:
          i = 0
          o = round(
              len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2
          )
-         for (i < o):
-             if ((_ = i++ == round(len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2 - 1) or randomFloat() < CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])][round(1 + 2 * _)]) and (s = cache.DNSM
-             s.NjaDT = CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])][round(2 * _)]
-             Ninja("PlayerUntied", 1, 0) != 0)):
-                 if ("NjItem" not in str(cache.DNSM.NjaDT)):
+         while i < o:
+             if (temp = i++ == round(len(CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])]) / 2 - 1) or randomFloat() < CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])][round(1 + 2 * temp)])
+                 and (s = cache.DNSM, r = CustomLists.NinjaInfo[round(12 + save.Ninja[floor(t)][0])], s.NjaDT = r[round(2 * temp)], Ninja("PlayerUntied", 1, 0) != 0):
+                 if "NjItem" not in str(cache.DNSM.NjaDT):
                      break
-                 if !(randomFloat() < 0.8
+                 if not (randomFloat() < 0.8
                      and cache.DNSM.NjaDT in save.Ninja[106]):
                      break
          save.Ninja[60 + e][0] = cache.DNSM.NjaDT
+         temp = cache.DNSM
          s = randomFloat()
-         cache.DNSM.NjaDN2 = s
+         temp.NjaDN2 = s
          cache.DNSM.NjaDN22 = -1
-         if CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] == 0:
+         u = CustomMaps.NjEQ
+         if u[str(cache.DNSM.NjaDT)][0] == 0:
              save.Ninja[60 + e][1] = 0
          elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] == 2:
              save.Ninja[60 + e][1] = round(min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja("NLbonuses", 11, 0)), Ninja("NLbonuses", 11, 0)))
              if randomFloat() < 0.001 * max(0, 1.5 - save.OptionsListAccount[402] / 80) * (1 + Windwalker("CompassBonus", 54, 0) / 100):
-                 cache.DNSM.NjaDN22 = randomInt(0, 22)
+                 s = cache.DNSM
+                 s.NjaDN22 = randomInt(0, 22)
                  save.Ninja[60 + e][0] = "NjTrP" + cache.DNSM.NjaDN22
              if Ninja("NLbonuses", 17, 0) > 0
                  and randomFloat() < 0.1 * max(0, 2.5 - save.OptionsListAccount[402] / 30):
… 10 unchanged lines
                  and round(save.Ninja[60 + e][1]) == 50:
                  Reg_ach_add_status(370, 10)
              save.OptionsListAccount[402] += 1
-         elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] == 4:
+         else:
+             t = CustomMaps.NjEQ
+             if t[str(cache.DNSM.NjaDT)][0] == 4:
                  save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 3) * Ninja("NLbonuses", 6, 0)), Ninja("NLbonuses", 6, 0))
-         elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][1] == 1:
+             else:
+                 t = CustomMaps.NjEQ
+                 if t[str(cache.DNSM.NjaDT)][1] == 1:
                      save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja("NLbonuses", 12, 0)), Ninja("NLbonuses", 12, 0))
                      if save.Ninja[102][10] <= 1:
                          save.Ninja[102][10] = 1
-         elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][1] == 2:
+                 else:
+                     t = CustomMaps.NjEQ
+                     if t[str(cache.DNSM.NjaDT)][1] == 2:
                          save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja("NLbonuses", 7, 0)), Ninja("NLbonuses", 7, 0))
                          save.Ninja[102][10] = 2
-         elif CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][1] == 3:
+                     else:
+                         t = CustomMaps.NjEQ
+                         if t[str(cache.DNSM.NjaDT)][1] == 3:
                              save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja("NLbonuses", 6, 0)), Ninja("NLbonuses", 6, 0))
                          else:
                              save.Ninja[60 + e][1] = min(ceil(pow(cache.DNSM.NjaDN2, 2) * Ninja("NLbonuses", 10, 0)), Ninja("NLbonuses", 10, 0))
-         cache.DNSM.NjaDT in save.Ninja[106]
-             or save.Ninja[106].push(cache.DNSM.NjaDT)
+         if cache.DNSM.NjaDT not in save.Ninja[106]:
+             save.Ninja[106].push(cache.DNSM.NjaDT)
          if save.Ninja[102][5] == 1
-             and (if cache.DNSM.NjaDN22 == -1 and cache.DNSM.NjaDN2 < 0.8 + save.Lv0[17] / (300 + save.Lv0[17]) * 0.18:
-             if CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] != 0:
-                 if CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] != 4:
-                     i = CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] != 5
-                 else:
-                     i = false
-             else:
-                 i = false
-         else:
-             i = false
-         if i:
-             save.Ninja[60 + e][0] = "Blank"
-             save.Ninja[60 + e][1] = 0
-         save.OptionsListAccount[535] == 1):
+             and (if cache.DNSM.NjaDN22 == -1 and cache.DNSM.NjaDN2 < 0.8 + save.Lv0[17] / (300 + save.Lv0[17]) * 0.18 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), if t[s][0] != 0 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), if t[s][0] != 4 then (t = CustomMaps.NjEQ, s = str(cache.DNSM.NjaDT), i = t[s][0] != 5) else i = false) else i = false) else i = false, i and save.Ninja[60 + e][0] = "Blank", save.Ninja[60 + e][1] = 0, save.OptionsListAccount[535] == 1):
              cache.DNSM.NjaDNsuperTrash = 0
+             t = CustomMaps.NjEQ
              s = str(cache.DNSM.NjaDT)
-             if CustomMaps.NjEQ[s][0] == 0:
+             if t[s][0] == 0:
                  cache.DNSM.NjaDNsuperTrash = 1
              else:
+                 t = CustomMaps.NjEQ
                  s = str(cache.DNSM.NjaDT)
-                 if CustomMaps.NjEQ[s][0] != 1:
-                     o = CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][0] == 2
+                 if t[s][0] != 1:
+                     t = CustomMaps.NjEQ
+                     o = t[str(cache.DNSM.NjaDT)][0] == 2
                  else:
                      o = true
                  if o:
                      cache.DNSM.NjaDRI_real = e
-                     for s in range(88): # walks save.Ninja[12..99]
-                         if save.Ninja[12 + s][0] == cache.DNSM.NjaDT
-                             and save.Ninja[12 + s][1] >= save.Ninja[floor(60 + cache.DNSM.NjaDRI_real)][1]
-                             and 12 + s != 60 + cache.DNSM.NjaDRI_real:
+                     for index in range(88):
+                         if save.Ninja[12 + index][0] == cache.DNSM.NjaDT
+                             and save.Ninja[12 + index][1] >= save.Ninja[floor(60 + cache.DNSM.NjaDRI_real)][1]
+                             and 12 + index != 60 + cache.DNSM.NjaDRI_real:
                              cache.DNSM.NjaDNsuperTrash = 1
                              break
              if cache.DNSM.NjaDNsuperTrash == 1:
                  save.Ninja[60 + e][0] = "Blank"
                  save.Ninja[60 + e][1] = 0
          if Ninja("PlayerUntied", 10, 0) == 1:
-             _ = "Kunai" in str(CustomMaps.NjEQ[str(cache.DNSM.NjaDT)][2])
+             t = CustomMaps.NjEQ
+             temp = "Kunai" in str(t[str(cache.DNSM.NjaDT)][2])
          else:
-             _ = false
-         if cache.DNSM:
+             temp = false
+         if temp:
              save.Ninja[60 + e][0] = "Blank"
              save.Ninja[60 + e][1] = 0
          break
… 1 unchanged lines
```

### `ItemStat`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][0] == 1 then (CustomMaps.NjEQ = CustomMaps.NjEQ
+ NjEQ_entry = CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][3]
+ NjEQ_entry2 = CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][5]
+ if CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][0] == 1:
      if CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][1] == 0:
-     10
-         * CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][3]
+         return 10 * NjEQ_entry
              * (
                  (save.Ninja[floor(t)][1] + 10)
                  / (save.Ninja[floor(t)][1] + 40)
              )
      elif save.Ninja[floor(t)][1] < 111:
-     CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][3]
+         return NjEQ_entry
              * pow(1.23, save.Ninja[floor(t)][1])
              * pow(0.92, max(0, save.Ninja[floor(t)][1] - 80))
              * pow(0.94, max(0, save.Ninja[floor(t)][1] - 110))
      else:
-     CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][3] * pow(1.23, 110) * pow(0.92, 30) * pow(1.063704, max(0, save.Ninja[floor(t)][1] - 110))) else (CustomMaps.NjEQ = CustomMaps.NjEQ
- r = str(save.Ninja[floor(t)][0])
- if CustomMaps.NjEQ[r][0] == 2:
-     r = str(save.Ninja[floor(t)][0])
-     r = str(save.Ninja[floor(t)][0])
-     o = CustomMaps.NjEQ[r][3] + CustomMaps.NjEQ[r][5]
+         return NjEQ_entry * pow(1.23, 110) * pow(0.92, 30) * pow(1.063704, max(0, save.Ninja[floor(t)][1] - 110))
+ elif CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][0] == 2:
+     i = NjEQ_entry
+     o = i + NjEQ_entry2
          * (
              save.Ninja[floor(t)][1]
              / (save.Ninja[floor(t)][1] + 50)
          )
-     i = min(
-         o,
-         CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][5]
-     )
-     o = CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][5]
+     i = min(o, NjEQ_entry2)
+     o = NjEQ_entry2
          * (
              save.Ninja[floor(t)][1]
              / (save.Ninja[floor(t)][1] + 900)
          )
-     i + min(
-         o,
-         CustomMaps.NjEQ[str(save.Ninja[floor(t)][0])][5]
-     )
+     return i + min(o, NjEQ_entry2)
  else:
-     0)
+     return 0
```

### `JadeUpgCost`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
… 3 unchanged lines
          + Ninja("NLbonuses", 0, 0) / 100,
          floor(save.Ninja[103][floor(t)] / 100)
      )
- return if t > 16 then pow(10, floor(2 * (t - 15)))
+ if t > 16:
+     return pow(10, floor(2 * (t - 15)))
          * (
              1
              / (1 + Ninja("NinjaBonus", 11, -1) / 100)
… 8 unchanged lines
              CustomLists.NinjaUpg[floor(t)][8],
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 8 then 1
+         * cache.DNSM.NjaDN3
+ elif t == 8:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 6 unchanged lines
              CustomLists.NinjaUpg[floor(t)][8],
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 0 then pow(10, 45)
+         * cache.DNSM.NjaDN3
+ elif t == 0:
+     return pow(10, 45)
          * (
              1
              / (1 + Ninja("NinjaBonus", 11, -1) / 100)
… 8 unchanged lines
              CustomLists.NinjaUpg[floor(t)][8],
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 13 then 1
+         * cache.DNSM.NjaDN3
+ elif t == 13:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 7 unchanged lines
              / (1 + Ninja("NLbonuses", 18, 0) / 1500),
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 1 then 1
+         * cache.DNSM.NjaDN3
+ elif t == 1:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 7 unchanged lines
              / (1 + Ninja("NLbonuses", 26, 0) / 1500),
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 3 then 1
+         * cache.DNSM.NjaDN3
+ elif t == 3:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 6 unchanged lines
              CustomLists.NinjaUpg[floor(t)][8],
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else if t == 4 then 1
+         * cache.DNSM.NjaDN3
+ elif t == 4:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 6 unchanged lines
              CustomLists.NinjaUpg[floor(t)][8],
              save.Ninja[103][floor(t)]
          )
-     * cache.DNSM.NjaDN3 else 1
+         * cache.DNSM.NjaDN3
+ else:
+     return 1
          / (1 + Ninja("NinjaBonus", 11, -1) / 100)
          / (
              (1 + Ninja("NLbonuses", 1, 0) / 100)
… 9 unchanged lines
```

### `KOtime`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`

### `LVcolour`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t < 5 then 0 else if t < 10 then 1 else if t < 25 then 2 else if t < 50 then 3 else if t < 100 then 4 else 5
+ if t < 5:
+     return 0
+ elif t < 10:
+     return 1
+ elif t < 25:
+     return 2
+ elif t < 50:
+     return 3
+ elif t < 100:
+     return 4
+ else:
+     return 5
```

### `NLbonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if t == 99 then 1 else if t == 11
-     then round(
+ if t == 99:
+     return 1
+ elif t == 11:
+     return round(
          save.Ninja[103][floor(t)] * CustomLists.NinjaUpg[floor(t)][5]
          + save.Ninja[103][3] * save.OptionsListAccount[231]
          + Ninja("NinjaBonus", 21, -1)
          + ceil(Ninja("GemstoneBonus", 7, 0))
          + floor(
              GamingStatType("PaletteBonus", 30, 0)
              + Summoning("VaultUpgBonus", 88, 0)
              + 100 * Dreamstuff("CloudBonus", 53)
          )
-     ) else if t == 6 or t == 7 or t == 10 or t == 12
-     then save.Ninja[103][floor(t)]
+     )
+ elif t in (6, 7, 10, 12):
+     return save.Ninja[103][floor(t)]
          * CustomLists.NinjaUpg[floor(t)][5] + save.Ninja[103][3]
          * save.OptionsListAccount[231]
-     else save.Ninja[103][floor(t)]
+ else:
+     return save.Ninja[103][floor(t)]
          * CustomLists.NinjaUpg[floor(t)][5]
```

### `NinjaBonus`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t == -1):
-     for e in range(12):
-         if cache.DNSM["NJbonusMap" + e] is set:
-             r = "NJbonusMap" + e
+ if cache.DNSM == -1:
+     for index in range(12):
+         s = cache.DNSM
+         if cache.DNSM["NJbonusMap" + index] is set:
+             r = "NJbonusMap" + index
              if cache.DNSM[r] is set:
                  deletet[r]
+     s = cache.DNSM
      if cache.DNSM.NJbonusPerms is set:
          if cache.DNSM.NJbonusPerms is set:
              deletet.NJbonusPerms
      return 0
- if (i == -1):
+ if i == -1:
+     s = cache.DNSM
      if cache.DNSM.NJbonusPerms is not set:
-         cache.DNSM.NJbonusPerms = new StringMap()
-         for e in range(40): # walks save.Ninja[60..99]
-             if "Gold_" in str(CustomMaps.NjEQ[str(save.Ninja[round(60 + e)][0])][2]):
-                 if Ninja("ItemStat", round(60 + e), 0) > cache.DNSM.NJbonusPerms[str(CustomMaps.NjEQ[str(save.Ninja[round(60 + e)][0])][1])]:
-                     s = str(s[str(save.Ninja[round(60 + e)][0])][1])
-                     cache.DNSM.NJbonusPerms[s] = Ninja("ItemStat", round(60 + e), 0)
+         s = cache.DNSM
+         s.NJbonusPerms = new StringMap()
+         for index2 in range(40): # walks save.Ninja[60..99]
+             s = CustomMaps.NjEQ
+             if "Gold_" in str(s[str(save.Ninja[round(60 + index2)][0])][2]):
+                 i = Ninja("ItemStat", round(60 + index2), 0)
+                 temp = cache.DNSM.NJbonusPerms
+                 u = CustomMaps.NjEQ
+                 if i > temp[str(u[str(save.Ninja[round(60 + index2)][0])][1])]:
+                     temp = cache.DNSM.NJbonusPerms
+                     s = CustomMaps.NjEQ
+                     s = str(s[str(save.Ninja[round(60 + index2)][0])][1])
+                     temp[s] = Ninja("ItemStat", round(60 + index2), 0)
                          * (1 + Ninja("GemstoneBonus", 3, 0) / 100)
                          * (1 + Thingies("LegendPTS_bonus", 6, 0) / 100)
                          * (
                              1
                              + Thingies(
                                  "SneakSymbolBon",
-                                 Thingies("ItemIDtoSymbolLVID", round(60 + e), 0), 0
+                                 Thingies("ItemIDtoSymbolLVID", round(60 + index2), 0), 0
                              ) / 100
                          )
-     return cache.DNSM.NJbonusPerms[str(t)]
- if cache.DNSM["NJbonusMap" + t] is not set:
+     return cache.DNSM.NJbonusPerms[str(cache.DNSM)]
+ s = cache.DNSM
+ if cache.DNSM["NJbonusMap" + cache.DNSM] is not set:
+     s = cache.DNSM
      r = new StringMap()
-     cache.DNSM["NJbonusMap" + t] = r
-     for e in range(2):
-         if "Blank" != save.Ninja[round(14 + (e + 4 * t))][0]:
-             g = str(CustomMaps.NjEQ[str(save.Ninja[round(14 + (e + 4 * t))][0])][1])
-             cache.DNSM["NJbonusMap" + t][g] = cache.DNSM["NJbonusMap" + t][str(CustomMaps.NjEQ[str(r[round(14 + (e + 4 * t))][0])][1])] + Ninja("ItemStat", round(14 + e + 4 * t), 0)
+     s["NJbonusMap" + cache.DNSM] = r
+     for index3 in range(2):
+         if "Blank" != save.Ninja[round(14 + (index3 + 4 * cache.DNSM))][0]:
+             s = cache.DNSM[
+                 "NJbonusMap"
+                 + cache.DNSM
+             ]
+             temp = CustomMaps.NjEQ
+             g = str(temp[str(save.Ninja[round(14 + (index3 + 4 * cache.DNSM))][0])][1])
+             u = cache.DNSM[
+                 "NJbonusMap"
+                 + cache.DNSM
+             ]
+             temp = CustomMaps.NjEQ
+             r = save.Ninja
+             s[g] = u[str(temp[str(r[round(14 + (index3 + 4 * cache.DNSM))][0])][1])] + Ninja("ItemStat", round(14 + index3 + 4 * cache.DNSM), 0)
                  * (1 + Ninja("NinjaBonus", 12, -1) / 100)
                  * (
                      1
                      + Thingies(
                          "SneakSymbolBon",
-                         Thingies("ItemIDtoSymbolLVID", round(14 + e + 4 * t), 0), 0
+                         Thingies(
+                             "ItemIDtoSymbolLVID",
+                             round(14 + index3 + 4 * cache.DNSM), 0
+                         ), 0
                      ) / 100
                  )
- if cache.DNSM["NJbonusMap" + t][str(i)] is set:
-     if (i == 2
-         or i == 13
-         or i == 14
-         or i == 19):
+ s = cache.DNSM[
+     "NJbonusMap"
+     + cache.DNSM
+ ]
+ if cache.DNSM["NJbonusMap" + cache.DNSM][str(i)] is set:
+     if i in (2, 13, 14, 19):
          cache.DNSM.Njsolo = 1
-         for e in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames) - 1]
-             if cache.DNSM.NjaDN1 == save.Ninja[e][0]
-                 and e != t:
+         for index4 in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames) - 1]
+             if cache.DNSM.NjaDN1 == save.Ninja[index4][0]
+                 and index4 != cache.DNSM:
                  cache.DNSM.Njsolo = 0
          return if cache.DNSM.Njsolo == 1
-             then cache.DNSM["NJbonusMap" + t][str(i)]
-             * round(2 + floor(i / 13)) else cache.DNSM["NJbonusMap" + t][str(i)]
-     return if i == 6 then if Ninja("DetectionDEC", t, -1) == 0 then 2
-         * cache.DNSM["NJbonusMap" + t][str(i)]
-         else cache.DNSM["NJbonusMap" + t][str(i)]
-         else cache.DNSM["NJbonusMap" + t][str(i)]
+             then cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
+             * round(2 + floor(i / 13))
+             else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
+     return if i == 6
+         then if Ninja(
+             "DetectionDEC",
+             cache.DNSM, -1
+         ) == 0 then 2
+         * cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
+         else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
+         else cache.DNSM["NJbonusMap" + cache.DNSM][str(i)]
  return 0
```

### `Stealth`

- **Added** `s = cache.DNSM`
- **Added** `s = cache.DNSM r = save.Ninja[floor(t)][0]`
- **Retuned** `cache.DNSM.NjaDN3  ->  s = cache.DNSM s.NjaDN3`
- **Retuned** `cache.DNSM.NjaDN3  ->  s = cache.DNSM temp`
- **Added** `s.NjaDN3 = temp`
- **Retuned** `e  ->  index`
- **Added** `s = cache.DNSM s.NjaDN4 =`
- **Removed** `=`
- **Added** `temp = cache.DNSM temp.NjaDN4 =`

### `coin`

- **Added** `s = cache.DNSM`
- **Added** `s = cache.DNSM r = save.Ninja[floor(t)][0]`
- **Retuned** `cache.DNSM.NjaDN3  ->  s = cache.DNSM s.NjaDN3`
- **Retuned** `cache.DNSM.NjaDN3  ->  s = cache.DNSM temp`
- **Added** `s.NjaDN3 = temp`
- **Retuned** `_  ->  temp`
- **Added** `s = save.PlayerDATABASE`
- **Retuned** `save.PlayerDATABASE  ->  s`

### `door`

- **Added** `s = cache.DNSM`
- **Added** `s = cache.DNSM r = save.Ninja[floor(t)][0]`
- **Added** `s = save.PlayerDATABASE`
- **Retuned** `save.PlayerDATABASE  ->  s`

### `untie`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`

### `xp`

- **Retuned** `s.NjaDN1  ->  r = save.Ninja[floor(t)][0] cache.DNSM.NjaDN1`
