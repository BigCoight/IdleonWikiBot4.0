# Gallery

15 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GalleryBonusMulti](#gallerybonusmulti)
- [GalleryBonusSystemON](#gallerybonussystemon)
- [HatrackBonusMulti](#hatrackbonusmulti)
- [InitializeNametagBonuses](#initializenametagbonuses)
- [InitializePremHatBonuses](#initializepremhatbonuses)
- [InitializeTrophyBonuses](#initializetrophybonuses)
- [PodiumsOwned](#podiumsowned)
- [PodiumsOwned_Lv2](#podiumsowned_lv2)
- [PodiumsOwned_Lv3](#podiumsowned_lv3)
- [PodiumsOwned_Lv4](#podiumsowned_lv4)
- [PodiumX_inGallery](#podiumx_ingallery)
- [PodiumX_inTown](#podiumx_intown)
- [PodiumY_inGallery](#podiumy_ingallery)
- [PodiumY_inTown](#podiumy_intown)
- [PremHatBonusesSystemON](#premhatbonusessystemon)

---

### GalleryBonusMulti

```
1 + (
    3 * save.Spelunk[13][4]
    + 10 * chipBonuses("troph")
    + 3 * Thingies("ClamWorkBonus", 7, 0)
    + RandomEvent("KillroyBonuses", 3, 0)
    + min(20, cache.DNSM.AlchBubbles.Y13)
    + min(RunCodeOfTypeXforThingY("CardLv", "w7a11"), 10)
    + Companions(49 = Bubba the Seal)
    + SushiStuff("RoG_BonusQTY", 54, 0)
) / 100
```

**Uses:** `Companions`, `RandomEvent`, `RunCodeOfTypeXforThingY`, `SushiStuff`, `Thingies`, `chipBonuses`  
**Reads:** `DNSM`, `Spelunk`  

### GalleryBonusSystemON

```
if save.KillsLeft2Advance[250][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  

### HatrackBonusMulti

```
1 + (
    len(save.Spelunk[46])
    + Companions(31 = Wild Boar)
    + 10 * Summoning("EventShopOwned", 30, 0)
    + Minehead("BonusQTY", 21, 0)
    + SushiStuff("RoG_BonusQTY", 36, 0)
) / 100
```

**Uses:** `Companions`, `Minehead`, `Summoning`, `SushiStuff`  
**Reads:** `Spelunk`  

### InitializeNametagBonuses

**Inputs:** `t` (read, then reused as a counter)

```
if t != -1:
    i = cache.DNSM.GalleryNametagBonTOT is not set
else:
    i = true
if i:
    s = new StringMap()
    cache.DNSM.GalleryNametagBonTOT = s
    for _ in range(len(save.Spelunk[17])):
        if save.Spelunk[17][_] >= 1:
            cache.DNSM.GalleryDN1 = _
            cache.DNSM.GalleryDT = "1,1.6,2,2.3,2.5"
            s = str(cache.DNSM.GalleryDT).split(",")[floor(min(4, round(save.Spelunk[17][_]
              - 1)))]
            cache.DNSM.GalleryDN2 = s
            n = cache.DNSM.GalleryDN2
                * Gallery("GalleryBonusMulti", 0, 0)
            cache.DNSM.GalleryDN2 = n
            cache.DNSM.GalleryDT2 = if _ == 6 then "EquipmentNametag6b" else "EquipmentNametag"
              + _
            for t in range(2):
                if "0" != save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(t + 1) + "txt"]:
                    s = str(cache.DNSM.GalleryDT2)
                    s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
                    g = str(cache.DNSM.GalleryDT2)
                    d = cache.DNSM.GalleryNametagBonTOT[str(save.ItemDefinitionsGET[g]["UQ"
                      + round(t + 1) + "txt"])]
                      + d
                        * save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ"
                          + round(t + 1) + "val"]
                    cache.DNSM.GalleryNametagBonTOT[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                d = str(str(cache.DNSM.GalleryDT).split(",")[o])
                g = str(cache.DNSM.GalleryDT2)
                _ = cache.DNSM.GalleryNametagBonTOT[cache.DNSM.GalleryDN2]
                  + cache.DNSM.GalleryDN2
                    * _[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                cache.DNSM.GalleryNametagBonTOT[n] = _
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializePremHatBonuses

**Inputs:** `t` (read, then reused as a counter)

```
if t != -1:
    i = cache.DNSM.PremHatBonTOT is not set
else:
    i = true
if i:
    s = new StringMap()
    cache.DNSM.PremHatBonTOT = s
    for _ in range(len(save.Spelunk[46])):
        cache.DNSM.GalleryDT2 = save.Spelunk[46][_]
        for t in range(2):
            if "0" != save.ItemDefinitionsGET[str(cache.DNSM.GalleryDT2)]["UQ"
              + round(t + 1) + "txt"]:
                s = str(cache.DNSM.GalleryDT2)
                s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
                g = str(cache.DNSM.GalleryDT2)
                o = Gallery("HatrackBonusMulti", 0, 0)
                d = cache.DNSM.PremHatBonTOT[str(save.ItemDefinitionsGET[g]["UQ"
                  + round(t + 1) + "txt"])]
                  + o
                    * d[str(cache.DNSM.GalleryDT2)]["UQ" + round(t + 1) + "val"]
                cache.DNSM.PremHatBonTOT[s] = d
        cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
        for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
            n = str(str(cache.DNSM.GalleryDT).split(",")[o])
            d = str(str(cache.DNSM.GalleryDT).split(",")[o])
            u = Gallery("HatrackBonusMulti", 0, 0)
            g = str(cache.DNSM.GalleryDT2)
            cache.DNSM.PremHatBonTOT[d] += u
                * save.ItemDefinitionsGET[g][str(str(cache.DNSM.GalleryDT).split(",")[o])]
            cache.DNSM.PremHatBonTOT[n] = cache.DNSM.PremHatBonTOT[d]
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializeTrophyBonuses

**Inputs:** `t` (read, then reused as a counter)

```
if (t != -1):
    i = cache.DNSM.GalleryTrophyBonTOT is not set
else:
    i = true
if i:
    s = new StringMap()
    cache.DNSM.GalleryTrophyBonTOT = s
    for _ in range(len(save.Spelunk[16])):
        cache.DNSM.GalleryDN1 = _
        cache.DNSM.GalleryDN2 = 0.3
        if cache.DNSM.GalleryDN1 >= 48:
            if Gallery(
                "PodiumsOwned_Lv4", 0, 0
            ) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 2.5
            elif Gallery(
                "PodiumsOwned_Lv3", 0, 0
            ) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 2
            elif Gallery(
                "PodiumsOwned_Lv2", 0, 0
            ) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 1.5
            else:
                cache.DNSM.GalleryDN2 = 1
        s = cache.DNSM.GalleryDN2
            * Gallery("GalleryBonusMulti", 0, 0)
        cache.DNSM.GalleryDN2 = s
        if save.Spelunk[16][floor(cache.DNSM.GalleryDN1)] >= 1:
            for t in range(2):
                if "0" != save.ItemDefinitionsGET[("Trophy"
                  + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                  + round(t + 1) + "txt"]:
                    s = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                    s = str(save.ItemDefinitionsGET[s]["UQ" + round(t + 1) + "txt"])
                    g = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                    d = cache.DNSM.GalleryTrophyBonTOT[str(save.ItemDefinitionsGET[g]["UQ"
                      + round(t + 1) + "txt"])]
                      + cache.DNSM.GalleryDN2
                        * d[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                          + round(t + 1) + "val"]
                    cache.DNSM.GalleryTrophyBonTOT[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                d = str(str(cache.DNSM.GalleryDT).split(",")[o])
                g = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                cache.DNSM.GalleryTrophyBonTOT[d] += cache.DNSM.GalleryDN2
                    * save.ItemDefinitionsGET[g][str(str(cache.DNSM.GalleryDT).split(",")[o])]
                cache.DNSM.GalleryTrophyBonTOT[n] = cache.DNSM.GalleryTrophyBonTOT[d]
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### PodiumsOwned

```
min(
    19, 1
    + ceil(save.Spelunk[13][4] / 4)
    + min(1, Ninja("EmporiumBonus", 42, 0))
    + floor(save.GemItemsPurchased[40])
    + 2 * Spelunk("DoWeHaveLoreN1", 5, 0)
    + min(2, round(save.Sailing[3][33]))
    + Summoning("EventShopOwned", 26, 0)
)
```

**Uses:** `Ninja`, `Spelunk`, `Summoning`  
**Reads:** `GemItemsPurchased`, `Sailing`, `Spelunk`  

### PodiumsOwned_Lv2

```
round(
    2 * Thingies("ClamWorkBonus", 0, 0)
    + min(2, RandomEvent("KillroyBonuses", 3, 0))
    + Companions(42 = Eamsy Earl)
    + floor(save.GemItemsPurchased[40] / 2)
    + Gallery("PodiumsOwned_Lv3", 0, 0)
    + Thingies("LegendPTS_bonus", 9, 0)
    + max(
        0,
        min(2, round(save.Sailing[3][33]) - 2)
        - min(1, floor(save.Sailing[3][33] / 5))
    )
)
```

**Uses:** `Companions`, `Gallery`, `RandomEvent`, `Thingies`  
**Reads:** `GemItemsPurchased`, `Sailing`  

### PodiumsOwned_Lv3

```
round(
    floor(save.GemItemsPurchased[40] / 3)
    + min(1, floor(save.Sailing[3][33] / 5))
    + Gallery("PodiumsOwned_Lv4", 0, 0)
)
```

**Uses:** `Gallery`  
**Reads:** `GemItemsPurchased`, `Sailing`  

### PodiumsOwned_Lv4

```
round(
    min(1, Companions(28 = RIP Tide))
    + min(1, CompLV2(28))
    + Summoning("EventShopOwned", 29, 0)
    + min(1, floor(save.Sailing[3][33] / 6))
)
```

**Uses:** `CompLV2`, `Companions`, `Summoning`  
**Reads:** `Sailing`  

### PodiumX_inGallery

**Inputs:** `t`

```
if max(0, t - 1) % 2 == 1 then round(49
  * floor(max(0, t - 1) / 2) - 24.5
  * floor(max(0, Gallery("PodiumsOwned", 0, 0) - 3) / 2)
  + 242)
    else round(49 * floor((t + 1) / 2)
      - 24.5 * floor(Gallery("PodiumsOwned", 0, 0) / 2)
      + 242)
```

**Uses:** `Gallery`  

### PodiumX_inTown

**Inputs:** `t`

```
if max(0, t - 1) % 2 == 1 then round(1855
  + round(33 - floor(Gallery("PodiumsOwned", 0, 0) / 8))
  * floor(max(0, t - 1) / 2))
    else round(1839 + round(33 - floor(Gallery("PodiumsOwned", 0, 0) / 8))
      * floor((t + 1) / 2))
```

**Uses:** `Gallery`  

### PodiumY_inGallery

**Inputs:** `t`

```
if max(0, t - 1) % 2 == 1 then 81 else 133
```

### PodiumY_inTown

**Inputs:** `t`

```
if max(0, t - 1) % 2 == 1 then 816 else 846
```

### PremHatBonusesSystemON

```
if save.KillsLeft2Advance[50][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  
