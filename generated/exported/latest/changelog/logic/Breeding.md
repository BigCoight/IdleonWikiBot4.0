# Breeding

1.20b → 1.20c. *5 changed.*

### `BREED_RIG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if i == 0 and s == 0
-     then if save.Exp0[11] == 0
+ if i == 0
+     and s == 0:
+     return if save.Exp0[11] == 0
          and save.Lv0[11] == 1 then 1
          else if save.Exp0[11] < 5
          * SkillStats("BreedingEXPmulti")
-     and save.Lv0[11] == 1 then 2 else 0 else 0
+         and save.Lv0[11] == 1 then 2 else 0
+ else:
+     return 0
```

### `BaseBreedChance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- return if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[49] == 1 then if i > 1
-     then (1 + save.OptionsListAccount[126] / 100) * pow(0.92, s + 8 * (i - 1))
-     * (
-         0.000001 + 0.002
-         / max(
-             1,
-             CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
-         )
-     )
-     else (1 + save.OptionsListAccount[126] / 100)
-     * (
-         0.000001 + 0.002
-         / max(
-             1,
-             CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
-         )
-     )
-     else if s + 2 > save.Breeding[1][floor(i)] then 1
-     / max(
-         1,
-         CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
-     ) else 1
+ RANDOlist_entry = CustomLists.RANDOlist[54 = BaseBreedChance][floor(CustomLists.PetStats[floor(i)][floor(s)][5])]
+ if save.PixelHelperActor[22].ActorEvents_548._GenINFO[49] == 1:
+     return if i > 1 then (1 + save.OptionsListAccount[126] / 100) * pow(0.92, s + 8 * (i - 1))
+         * (0.000001 + 0.002 / max(1, RANDOlist_entry)) else (1 + save.OptionsListAccount[126] / 100) * (0.000001 + 0.002 / max(1, RANDOlist_entry))
+ elif s + 2 > save.Breeding[1][floor(i)]:
+     return 1 / max(1, RANDOlist_entry)
+ else:
+     return 1
```

### `ShinyBonusS`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Tutorial" not in getCurrentSceneName()):
+ if "Tutorial" not in getCurrentSceneName():
+     r = cache.DNSM
      if cache.DNSM.ShinyBonusS is not set:
-         cache.DNSM.ShinyBonusS = new StringMap()
-         for t in range(4):
-             cache.DNSM.PetszzBrDNq = t
-             for o in range(len(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)])):
-                 if (save.Breeding[floor(22 + cache.DNSM.PetszzBrDNq)][o] > 0):
-                     cache.DNSM.PetszzBrDN2 = CustomLists.RANDOlist[90 = ShinyBonusS][floor(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)][o][5])]
-                     cache.DNSM.ShinyBonusS[str(cache.DNSM.PetszzBrDN2)] += round(Breeding("SpecialPassives", "Lv", cache.DNSM.PetszzBrDNq, o) * CustomLists.RANDOlist[92 = ShinyBonusS][floor(cache.DNSM.PetszzBrDN2)])
+         r = cache.DNSM
+         r.ShinyBonusS = new StringMap()
+         for index in range(4):
+             cache.DNSM.PetszzBrDNq = index
+             for index2 in range(len(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)])):
+                 if save.Breeding[floor(22 + cache.DNSM.PetszzBrDNq)][index2] > 0:
+                     r = cache.DNSM
+                     r.PetszzBrDN2 = CustomLists.RANDOlist[90][floor(CustomLists.PetStats[floor(cache.DNSM.PetszzBrDNq)][index2][5])]
+                     r = cache.DNSM.ShinyBonusS
+                     index2 = cache.DNSM.ShinyBonusS[str(cache.DNSM.PetszzBrDN2)] + round(Breeding("SpecialPassives", "Lv", cache.DNSM.PetszzBrDNq, index2) * CustomLists.RANDOlist[92][floor(cache.DNSM.PetszzBrDN2)])
+                     r[str(cache.DNSM.PetszzBrDN2)] = index2
      return cache.DNSM.ShinyBonusS[str(i)]
  return 0
```

### `SpecialPassives`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if ("Lv" == t):
+ if "Lv" == t:
      cache.DNSM.PetszzBrDN1 = 1
-     for t in range(19):
-         if save.Breeding[floor(i + 22)][floor(s)] > floor((1 + pow(t + 1, 1.6)) * pow(1.7, t + 1)):
-             cache.DNSM.PetszzBrDN1 = t + 2
+     for index in range(19):
+         if save.Breeding[floor(i + 22)][floor(s)] > floor((1 + pow(index + 1, 1.6)) * pow(1.7, index + 1)):
+             cache.DNSM.PetszzBrDN1 = index + 2
      return cache.DNSM.PetszzBrDN1
- return if "REQ" == t then cache.DNSM.PetszzBrDN2 = Breeding("SpecialPassives", "Lv", i, s)
- floor(
+ if "REQ" == t:
+     cache.DNSM.PetszzBrDN2 = Breeding("SpecialPassives", "Lv", i, s)
+     return floor(
          (1 + pow(cache.DNSM.PetszzBrDN2, 1.6))
          * pow(1.7, cache.DNSM.PetszzBrDN2)
- ) else 1
+     )
+ else:
+     return 1
```

### `TotalBreedChance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if cache.DNSM.PetszzBrTOTALKITCHEN is not set:
-     e = 0
-     for (e < 10 and (t = e++
-     cache.DNSM.PetszzBrDN1 = t
-     save.Cooking[t][0] != 0)):
+     for index in range(10):
+         cache.DNSM.PetszzBrDN1 = index
+         if save.Cooking[index][0] == 0:
+             break
          cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][6]
          cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][7]
-         cache.DNSM.PetszzBrTOTALKITCHEN += save.Cooking[floor(cache.DNSM.PetszzBrDN1)][8]
+         temp = cache.DNSM
+         temp.PetszzBrTOTALKITCHEN = cache.DNSM.PetszzBrTOTALKITCHEN + save.Cooking[floor(cache.DNSM.PetszzBrDN1)][8]
  return (1 + 10 * save.GemItemsPurchased[119] / 100)
      * (
          1
          + (
              cache.DNSM.AlchVials.NewPet
              + cache.DNSM.AlchBubbles.NewPetRift
              * save.Rift[0]
          ) / 100
      )
      * (1 + StampBonus("NewPet") / 100)
      * (1 + MealBonus("Npet") / 100)
      * pow(
          max(1, Breeding("PetUpgBONUS", "0", 9, 0)),
          cache.DNSM.PetszzBrTOTALKITCHEN / 100
      )
      * Breeding("BaseBreedChance", "0", i, s)
      * Breeding("1stMulti", "0", i, s)
      * Breeding("2ndMulti", "0", i, s)
      * Breeding("3rdMulti", "0", i, s)
      * Breeding("4thMulti", "0", i, s)
      * Breeding("5thMulti", "0", i, s)
```
