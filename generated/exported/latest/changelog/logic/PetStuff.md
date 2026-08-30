# PetStuff

1.20b → 1.20c. *5 changed.*

### `CritChance`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- _ = 5 + PetStuff("TotalFriendlyEffect", "c", 0, 0)
- cache.DNSM.PetszzDN1 = _
- for _ in range(6):
-     if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1
-         and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 9:
+ temp = 5 + PetStuff("TotalFriendlyEffect", "c", 0, 0)
+ cache.DNSM.PetszzDN1 = temp
+ for temp in range(6):
+     if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
+         and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 9:
          cache.DNSM.PetszzDN1 += 10
  if "Basic" != t
-     and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][1] == 8:
+     and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][1] == 8:
      cache.DNSM.PetszzDN1 += 30
  e = 0
- for (e < floor(PetStuff("TotalFriendlyEffect", "d", 0, 0))):
-     e++
+ while e < floor(PetStuff("TotalFriendlyEffect", "d", 0, 0)):
+     e += 1
      cache.DNSM.PetszzDN1 += (100 - cache.DNSM.PetszzDN1) / 8
- for _ in range(6):
-     if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1
-         and save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 29:
+ for temp in range(6):
+     if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1
+         and save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 29:
          cache.DNSM.PetszzDN1 = min(100, cache.DNSM.PetszzDN1 + 20)
  return cache.DNSM.PetszzDN1
```

### `TotalDMG`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- cache.DNSM.PetszzDN1 = save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2]
- for _ in range(6):
-     if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_] != -1:
-         if save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 0:
-             cache.DNSM.PetszzDN1 = 1.2 * cache.DNSM.PetszzDN1
-         elif save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][_])][1] == 31:
+ r = cache.DNSM
+ temp = save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i)])][2]
+ r.PetszzDN1 = temp
+ for temp in range(6):
+     if save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp] != -1:
+         if save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 0:
+             r = cache.DNSM
+             r.PetszzDN1 = 1.2 * cache.DNSM.PetszzDN1
+         elif save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][temp])][1] == 31:
              cache.DNSM.PetszzDN1 = 1.4 * cache.DNSM.PetszzDN1
  e = 0
- for (e < 2):
-     i - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2] = e++ < 0 or i - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2] > 5 or n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2])] == -1 or save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i - 1 + 2 * save.PetsStored[floor(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[22][floor(i)])][2])])][1] != 12 or (cache.DNSM = cache.DNSM
-     cache.DNSM.PetszzDN1 = (1.5 * cache.DNSM.PetszzDN1))
+ while e < 2:
+     if not (i - 1 + 2 * temp = e++ < 0
+         or i - 1 + 2 * temp > 5
+         or save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i - 1 + 2 * temp)] == -1
+         or save.PetsStored[floor(save.PixelHelperActor[22].ActorEvents_548._GenINFO[22][floor(i - 1 + 2 * temp)])][1] != 12):
+         r = cache.DNSM
+         r.PetszzDN1 = 1.5 * cache.DNSM.PetszzDN1
  if "Basic" != t
      and PetStuff("TotalFriendlyEffect", "i", 0, 0) > 0:
-     cache.DNSM.PetszzDN1 = 2.5 * cache.DNSM.PetszzDN1
+     r = cache.DNSM
+     r.PetszzDN1 = 2.5 * cache.DNSM.PetszzDN1
      AddPetEffect("i", 999, -1)
- cache.DNSM.PetszzDN1 *= randomFloatBetween(0.7, 1.3) * PetStuff("PetBonusDMG", "0", 0, 0)
+ r = cache.DNSM
+ r.PetszzDN1 = cache.DNSM.PetszzDN1 * randomFloatBetween(0.7, 1.3)
+     * PetStuff("PetBonusDMG", "0", 0, 0)
  if cache.DNSM.PetszzDN1 < 100000000:
-     cache.DNSM.PetszzDN1 = ceil(cache.DNSM.PetszzDN1)
+     r = cache.DNSM
+     r.PetszzDN1 = ceil(cache.DNSM.PetszzDN1)
  return cache.DNSM.PetszzDN1
```

### `TotalFriendlyEffect`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.PetszzDT2 = ""
- for _ in range(len(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38])):
-     cache.DNSM.PetszzDT2 += str(n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][_][0])
- return if t in str(cache.DNSM.PetszzDT2) then if "c" == t
-     then if n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] < 20
-     then n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 20 + 10
+ for index in range(len(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38])):
+     cache.DNSM.PetszzDT2 += str(save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][index][0])
+ if t in str(cache.DNSM.PetszzDT2):
+     return if "c" == t
+         then if save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] < 20
+         then save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 20 + 10
          * (
-         n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] - 20
+             save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] - 20
          )
          / (
-         n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] + 10
+             save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] + 10
          )
-     else n.__cast(save.PixelHelperActor[22].behaviors.getBehavior("ActorEvents_548"), kb)._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2] else 0
+         else save.PixelHelperActor[22].ActorEvents_548._GenINFO[38][str(cache.DNSM.PetszzDT2).indexOf(t)][2]
+ else:
+     return 0
```

### `TotalTrekkingHR`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  cache.DNSM.PetszzDN2 = 0
- for _ in range(4):
-     if "none" != save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
-         cache.DNSM.PetszzDN2 += PetStuff(
-             "Trekking", "0", _,
+ for temp in range(4):
+     if "none" != save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))]:
+         r = cache.DNSM
+         r.PetszzDN2 = cache.DNSM.PetszzDN2 + PetStuff(
+             "Trekking", "0", temp,
              Breeding("TerritoryID", "0", i, 42)
          )
              * (1 + Summoning("VaultUpgBonus", 56, 0) / 100)
- for _ in range(4):
-     if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 3:
-         cache.DNSM.PetszzDN2 = 1.3 * cache.DNSM.PetszzDN2
+ for temp in range(4):
+     if save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 3:
+         r = cache.DNSM
+         r.PetszzDN2 = 1.3 * cache.DNSM.PetszzDN2
  e = 0
- for (e < 12):
-     if _ = e++ + 4 * (Breeding("TerritoryID", "0", i, 42) - 1) >= 0
-         and save.Pets[floor(27 + (_ + 4 * (Breeding("TerritoryID", "0", i, 42) - 1)))] != -1
-         and save.Pets[floor(_ + (27 + 4 * (Breeding("TerritoryID", "0", i, 42) - 1)))][1] == 18:
-         cache.DNSM.PetszzDN2 = 1.2 * cache.DNSM.PetszzDN2
- for _ in range(4):
-     if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 14:
+ while e < 12:
+     if temp = e++ + 4 * (Breeding("TerritoryID", "0", i, 42) - 1) >= 0
+         and save.Pets[floor(27 + (temp + 4 * (Breeding("TerritoryID", "0", i, 42) - 1)))] != -1
+         and save.Pets[floor(temp + (27 + 4 * (Breeding("TerritoryID", "0", i, 42) - 1)))][1] == 18:
+         r = cache.DNSM
+         r.PetszzDN2 = 1.2 * cache.DNSM.PetszzDN2
+ for temp in range(4):
+     if save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 14:
          cache.DNSM.PetszzDN3 = 1
-         for t in range(4):
-             if "none" != save.Pets[floor(t + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0]
-                 and CustomLists.PetGenes[floor(save.Pets[floor(t + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
+         for index in range(4):
+             if "none" != save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0]
+                 and CustomLists.PetGenes[floor(save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])][1] == 0:
                  cache.DNSM.PetszzDN3 = 0
                  break
          if cache.DNSM.PetszzDN3 == 1:
-             cache.DNSM.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
-     elif (save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 13):
+             r = cache.DNSM
+             r.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
+     elif save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 13:
          cache.DNSM.PetszzDN3 = 0
          for s in range(4):
              if "none" != save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][0]
… 1 unchanged lines
                  cache.DNSM.PetszzDN3 = 1
                  break
          if cache.DNSM.PetszzDN3 == 1:
-             cache.DNSM.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
-     elif (save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 26):
+             s = cache.DNSM
+             s.PetszzDN2 = 1.5 * cache.DNSM.PetszzDN2
+     elif save.Pets[floor(temp + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] == 26:
          cache.DNSM.PetszzDLz = []
-         t = 0
-         for (t < 4 and (s = t++
-         save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] not in cache.DNSM.PetszzDLz)):
-             if s == 3:
-                 cache.DNSM.PetszzDN2 = 4 * cache.DNSM.PetszzDN2
+         for index2 in range(4):
+             if save.Pets[floor(index2 + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1] in cache.DNSM.PetszzDLz:
+                 break
+             if index2 == 3:
+                 index2 = cache.DNSM
+                 index2.PetszzDN2 = 4 * cache.DNSM.PetszzDN2
              else:
-                 cache.DNSM.PetszzDLz.push(save.Pets[floor(s + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])
+                 cache.DNSM.PetszzDLz.push(save.Pets[floor(index2 + (27 + 4 * Breeding("TerritoryID", "0", i, 42)))][1])
  return cache.DNSM.PetszzDN2
```

### `Trekking`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
+ Pets_entry = save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1]
  cache.DNSM.PetszzDN1 = 0
- if CustomLists.PetGenes[floor(save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1])][1] == 1:
+ if CustomLists.PetGenes[floor(Pets_entry)][1] == 1:
      cache.DNSM.PetszzDN1 = save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]
- if save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 2:
+ if Pets_entry == 2:
      cache.DNSM.PetszzDN1 = 2 * cache.DNSM.PetszzDN1
- if save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 15:
-     e = 0
-     for (e < 4 and _ = e++
-     !(save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2] < save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2])):
-         if _ == 3:
+ if Pets_entry == 15:
+     for index in range(4):
+         if not not (save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2] < save.Pets[floor(index + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][2]):
+             break
+         if index == 3:
              cache.DNSM.PetszzDN1 = 3 * cache.DNSM.PetszzDN1
  if s > 0
-     and save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 20
+     and Pets_entry == 20
      and save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 20:
      cache.DNSM.PetszzDN1 = 5 * cache.DNSM.PetszzDN1
  if s > 0
-     and save.Pets[floor(i + (27 + 4 * Breeding("TerritoryID", "0", s, 42)))][1] == 33:
-     for _ in range(4):
-         if save.Pets[floor(_ + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 2:
+     and Pets_entry == 33:
+     for index2 in range(4):
+         if save.Pets[floor(index2 + (27 + 4 * Breeding("TerritoryID", "0", s - 1, 42)))][1] == 2:
              cache.DNSM.PetszzDN1 = 10 * cache.DNSM.PetszzDN1
              break
  return cache.DNSM.PetszzDN1
```
