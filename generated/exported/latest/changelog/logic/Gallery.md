# Gallery

1.20b → 1.20c. *3 changed.*

### `InitializeNametagBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if t != -1:
+     n = cache.DNSM
      i = cache.DNSM.GalleryNametagBonTOT is not set
  else:
      i = true
  if i:
+     n = cache.DNSM
      s = new StringMap()
-     cache.DNSM.GalleryNametagBonTOT = s
-     for _ in range(len(save.Spelunk[17])):
-         if save.Spelunk[17][_] >= 1:
-             cache.DNSM.GalleryDN1 = _
+     n.GalleryNametagBonTOT = s
+     for index in range(len(save.Spelunk[17])):
+         if save.Spelunk[17][index] >= 1:
+             cache.DNSM.GalleryDN1 = index
              cache.DNSM.GalleryDT = "1,1.6,2,2.3,2.5"
-             s = str(cache.DNSM.GalleryDT).split(",")[floor(min(4, round(save.Spelunk[17][_] - 1)))]
-             cache.DNSM.GalleryDN2 = s
+             n = cache.DNSM
+             n.GalleryDN2 = str(cache.DNSM.GalleryDT).split(",")[floor(min(4, round(save.Spelunk[17][index] - 1)))]
+             s = cache.DNSM
              n = cache.DNSM.GalleryDN2
                  * Gallery("GalleryBonusMulti", 0, 0)
-             cache.DNSM.GalleryDN2 = n
-             cache.DNSM.GalleryDT2 = if _ == 6 then "EquipmentNametag6b" else "EquipmentNametag" + _
-             for t in range(2):
-                 if "0" != save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ" + round(t + 1) + "txt"]:
+             s.GalleryDN2 = n
+             cache.DNSM.GalleryDT2 = if index == 6 then "EquipmentNametag6b" else "EquipmentNametag" + index
+             for index2 in range(2):
+                 index = save.ItemDefinitionsGET
                  n = str(cache.DNSM.GalleryDT2)
-                     s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
+                 if "0" != index[n]["UQ" + round(index2 + 1) + "txt"]:
+                     n = cache.DNSM.GalleryNametagBonTOT
+                     o = save.ItemDefinitionsGET
                      s = str(cache.DNSM.GalleryDT2)
-                     d = cache.DNSM.GalleryNametagBonTOT[str(save.ItemDefinitionsGET[g]["UQ" + round(t + 1) + "txt"])] + d
-                         * save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ" + round(t + 1) + "val"]
-                     cache.DNSM.GalleryNametagBonTOT[s] = d
+                     s = str(o[s]["UQ" + round(index2 + 1) + "txt"])
+                     u = cache.DNSM.GalleryNametagBonTOT
+                     d = save.ItemDefinitionsGET
+                     o = u[str(d[str(cache.DNSM.GalleryDT2)]["UQ" + round(index2 + 1) + "txt"])]
+                     d = cache.DNSM.GalleryDN2
+                     index = save.ItemDefinitionsGET
+                     d = o + d * index[str(cache.DNSM.GalleryDT2)]["UQ" + round(index2 + 1) + "val"]
+                     n[s] = d
              cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
              for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
+                 s = cache.DNSM.GalleryNametagBonTOT
                  n = str(str(cache.DNSM.GalleryDT).split(",")[o])
-                 d = str(str(cache.DNSM.GalleryDT).split(",")[o])
-                 g = str(cache.DNSM.GalleryDT2)
-                 _ = cache.DNSM.GalleryNametagBonTOT[cache.DNSM.GalleryDN2] + cache.DNSM.GalleryDN2
-                     * _[str(str(cache.DNSM.GalleryDT).split(",")[o])]
-                 cache.DNSM.GalleryNametagBonTOT[n] = _
+                 b = cache.DNSM.GalleryNametagBonTOT
+                 u = b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
+                 d = cache.DNSM.GalleryDN2
+                 b = save.ItemDefinitionsGET
+                 index = b[str(cache.DNSM.GalleryDT2)]
+                 index = u + d * index[str(str(cache.DNSM.GalleryDT).split(",")[o])]
+                 s[n] = index
  return 1
```

### `InitializePremHatBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
  if t != -1:
+     n = cache.DNSM
      i = cache.DNSM.PremHatBonTOT is not set
  else:
      i = true
  if i:
+     n = cache.DNSM
      s = new StringMap()
-     cache.DNSM.PremHatBonTOT = s
-     for _ in range(len(save.Spelunk[46])):
-         cache.DNSM.GalleryDT2 = save.Spelunk[46][_]
-         for t in range(2):
-             if "0" != save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ" + round(t + 1) + "txt"]:
+     n.PremHatBonTOT = s
+     for index in range(len(save.Spelunk[46])):
+         n = cache.DNSM
+         s = save.Spelunk[46][index]
+         n.GalleryDT2 = s
+         for index2 in range(2):
+             s = save.ItemDefinitionsGET
              n = str(cache.DNSM.GalleryDT2)
-                 s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
+             if "0" != s[n]["UQ" + round(index2 + 1) + "txt"]:
+                 index = cache.DNSM.PremHatBonTOT
+                 n = save.ItemDefinitionsGET
                  s = str(cache.DNSM.GalleryDT2)
+                 s = str(n[s]["UQ" + round(index2 + 1) + "txt"])
+                 o = cache.DNSM.PremHatBonTOT
+                 u = save.ItemDefinitionsGET
+                 n = o[str(u[str(cache.DNSM.GalleryDT2)]["UQ" + round(index2 + 1) + "txt"])]
                  o = Gallery("HatrackBonusMulti", 0, 0)
-                 d = cache.DNSM.PremHatBonTOT[str(save.ItemDefinitionsGET[g]["UQ" + round(t + 1) + "txt"])] + o
-                     * d[str(cache.DNSM.GalleryDT2)]["UQ" + round(t + 1) + "val"]
-                 cache.DNSM.PremHatBonTOT[s] = d
+                 d = save.ItemDefinitionsGET
+                 d = n + o * d[str(cache.DNSM.GalleryDT2)]["UQ" + round(index2 + 1) + "val"]
+                 index[s] = d
          cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
          for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
+             index = cache.DNSM.PremHatBonTOT
              n = str(str(cache.DNSM.GalleryDT).split(",")[o])
+             s = cache.DNSM.PremHatBonTOT
              d = str(str(cache.DNSM.GalleryDT).split(",")[o])
+             d = s[d]
              u = Gallery("HatrackBonusMulti", 0, 0)
-             g = str(cache.DNSM.GalleryDT2)
-             cache.DNSM.PremHatBonTOT[d] += u
-                 * save.ItemDefinitionsGET[g][str(str(cache.DNSM.GalleryDT).split(",")[o])]
-             cache.DNSM.PremHatBonTOT[n] = cache.DNSM.PremHatBonTOT[d]
+             b = save.ItemDefinitionsGET
+             b = b[str(cache.DNSM.GalleryDT2)]
+             d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
+             index[n] = d
  return 1
```

### `InitializeTrophyBonuses`

*the change could not be isolated to a term, so the rule is shown whole.*

```diff
- if (t != -1):
+ if t != -1:
+     n = cache.DNSM
      i = cache.DNSM.GalleryTrophyBonTOT is not set
  else:
      i = true
  if i:
+     n = cache.DNSM
      s = new StringMap()
-     cache.DNSM.GalleryTrophyBonTOT = s
-     for _ in range(len(save.Spelunk[16])):
-         cache.DNSM.GalleryDN1 = _
+     n.GalleryTrophyBonTOT = s
+     for index in range(len(save.Spelunk[16])):
+         cache.DNSM.GalleryDN1 = index
          cache.DNSM.GalleryDN2 = 0.3
          if cache.DNSM.GalleryDN1 >= 48:
              if Gallery("PodiumsOwned_Lv4", 0, 0) > cache.DNSM.GalleryDN1 - 48:
… 4 unchanged lines
                  cache.DNSM.GalleryDN2 = 1.5
              else:
                  cache.DNSM.GalleryDN2 = 1
+         n = cache.DNSM
          s = cache.DNSM.GalleryDN2
              * Gallery("GalleryBonusMulti", 0, 0)
-         cache.DNSM.GalleryDN2 = s
+         n.GalleryDN2 = s
          if save.Spelunk[16][floor(cache.DNSM.GalleryDN1)] >= 1:
-             for t in range(2):
-                 if "0" != save.ItemDefinitionsGET[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ" + round(t + 1) + "txt"]:
+             for index2 in range(2):
+                 s = save.ItemDefinitionsGET
                  n = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
-                     s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
+                 if "0" != s[n]["UQ" + round(index2 + 1) + "txt"]:
+                     index = cache.DNSM.GalleryTrophyBonTOT
+                     n = save.ItemDefinitionsGET
                      s = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
-                     d = cache.DNSM.GalleryTrophyBonTOT[str(save.ItemDefinitionsGET[g]["UQ" + round(t + 1) + "txt"])] + cache.DNSM.GalleryDN2
-                         * d[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ" + round(t + 1) + "val"]
-                     cache.DNSM.GalleryTrophyBonTOT[s] = d
+                     s = str(n[s]["UQ" + round(index2 + 1) + "txt"])
+                     o = cache.DNSM.GalleryTrophyBonTOT
+                     u = save.ItemDefinitionsGET
+                     n = o[str(u[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ" + round(index2 + 1) + "txt"])]
+                     o = cache.DNSM.GalleryDN2
+                     d = save.ItemDefinitionsGET
+                     d = n + o
+                         * d[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ" + round(index2 + 1) + "val"]
+                     index[s] = d
              cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
              for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
+                 index = cache.DNSM.GalleryTrophyBonTOT
                  n = str(str(cache.DNSM.GalleryDT).split(",")[o])
+                 s = cache.DNSM.GalleryTrophyBonTOT
                  d = str(str(cache.DNSM.GalleryDT).split(",")[o])
-                 g = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
-                 cache.DNSM.GalleryTrophyBonTOT[d] += cache.DNSM.GalleryDN2
-                     * save.ItemDefinitionsGET[g][str(str(cache.DNSM.GalleryDT).split(",")[o])]
-                 cache.DNSM.GalleryTrophyBonTOT[n] = cache.DNSM.GalleryTrophyBonTOT[d]
+                 d = s[d]
+                 u = cache.DNSM.GalleryDN2
+                 b = save.ItemDefinitionsGET
+                 b = b[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]
+                 d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
+                 index[n] = d
  return 1
```
