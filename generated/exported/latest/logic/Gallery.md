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
    n = cache.DNSM
    i = cache.DNSM.GalleryNametagBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.GalleryNametagBonTOT = s
    for index in range(len(save.Spelunk[17])):
        if save.Spelunk[17][index] >= 1:
            cache.DNSM.GalleryDN1 = index
            cache.DNSM.GalleryDT = "1,1.6,2,2.3,2.5"
            n = cache.DNSM
            n.GalleryDN2 = str(cache.DNSM.GalleryDT).split(",")[floor(min(4, round(save.Spelunk[17][index]
              - 1)))]
            s = cache.DNSM
            n = cache.DNSM.GalleryDN2
                * Gallery("GalleryBonusMulti", 0, 0)
            s.GalleryDN2 = n
            cache.DNSM.GalleryDT2 = if index == 6 then "EquipmentNametag6b" else "EquipmentNametag"
              + index
            for index2 in range(2):
                index = save.ItemDefinitionsGET
                n = str(cache.DNSM.GalleryDT2)
                if "0" != index[n]["UQ" + round(index2 + 1) + "txt"]:
                    n = cache.DNSM.GalleryNametagBonTOT
                    o = save.ItemDefinitionsGET
                    s = str(cache.DNSM.GalleryDT2)
                    s = str(o[s]["UQ" + round(index2 + 1) + "txt"])
                    u = cache.DNSM.GalleryNametagBonTOT
                    d = save.ItemDefinitionsGET
                    o = u[str(d[str(cache.DNSM.GalleryDT2)]["UQ"
                      + round(index2 + 1) + "txt"])]
                    d = cache.DNSM.GalleryDN2
                    index = save.ItemDefinitionsGET
                    d = o + d * index[str(cache.DNSM.GalleryDT2)]["UQ"
                      + round(index2 + 1) + "val"]
                    n[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                s = cache.DNSM.GalleryNametagBonTOT
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                b = cache.DNSM.GalleryNametagBonTOT
                u = b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                d = cache.DNSM.GalleryDN2
                b = save.ItemDefinitionsGET
                index = b[str(cache.DNSM.GalleryDT2)]
                index = u + d * index[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                s[n] = index
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializePremHatBonuses

**Inputs:** `t` (read, then reused as a counter)

```
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.PremHatBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.PremHatBonTOT = s
    for index in range(len(save.Spelunk[46])):
        n = cache.DNSM
        s = save.Spelunk[46][index]
        n.GalleryDT2 = s
        for index2 in range(2):
            s = save.ItemDefinitionsGET
            n = str(cache.DNSM.GalleryDT2)
            if "0" != s[n]["UQ" + round(index2 + 1) + "txt"]:
                index = cache.DNSM.PremHatBonTOT
                n = save.ItemDefinitionsGET
                s = str(cache.DNSM.GalleryDT2)
                s = str(n[s]["UQ" + round(index2 + 1) + "txt"])
                o = cache.DNSM.PremHatBonTOT
                u = save.ItemDefinitionsGET
                n = o[str(u[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index2 + 1) + "txt"])]
                o = Gallery("HatrackBonusMulti", 0, 0)
                d = save.ItemDefinitionsGET
                d = n + o * d[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index2 + 1) + "val"]
                index[s] = d
        cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
        for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
            index = cache.DNSM.PremHatBonTOT
            n = str(str(cache.DNSM.GalleryDT).split(",")[o])
            s = cache.DNSM.PremHatBonTOT
            d = str(str(cache.DNSM.GalleryDT).split(",")[o])
            d = s[d]
            u = Gallery("HatrackBonusMulti", 0, 0)
            b = save.ItemDefinitionsGET
            b = b[str(cache.DNSM.GalleryDT2)]
            d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
            index[n] = d
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializeTrophyBonuses

**Inputs:** `t` (read, then reused as a counter)

```
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.GalleryTrophyBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.GalleryTrophyBonTOT = s
    for index in range(len(save.Spelunk[16])):
        cache.DNSM.GalleryDN1 = index
        cache.DNSM.GalleryDN2 = 0.3
        if cache.DNSM.GalleryDN1 >= 48:
            if Gallery("PodiumsOwned_Lv4", 0, 0) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 2.5
            elif Gallery("PodiumsOwned_Lv3", 0, 0) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 2
            elif Gallery("PodiumsOwned_Lv2", 0, 0) > cache.DNSM.GalleryDN1 - 48:
                cache.DNSM.GalleryDN2 = 1.5
            else:
                cache.DNSM.GalleryDN2 = 1
        n = cache.DNSM
        s = cache.DNSM.GalleryDN2
            * Gallery("GalleryBonusMulti", 0, 0)
        n.GalleryDN2 = s
        if save.Spelunk[16][floor(cache.DNSM.GalleryDN1)] >= 1:
            for index2 in range(2):
                s = save.ItemDefinitionsGET
                n = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                if "0" != s[n]["UQ" + round(index2 + 1) + "txt"]:
                    index = cache.DNSM.GalleryTrophyBonTOT
                    n = save.ItemDefinitionsGET
                    s = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                    s = str(n[s]["UQ" + round(index2 + 1) + "txt"])
                    o = cache.DNSM.GalleryTrophyBonTOT
                    u = save.ItemDefinitionsGET
                    n = o[str(u[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                      + round(index2 + 1) + "txt"])]
                    o = cache.DNSM.GalleryDN2
                    d = save.ItemDefinitionsGET
                    d = n + o
                        * d[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                          + round(index2 + 1) + "val"]
                    index[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                index = cache.DNSM.GalleryTrophyBonTOT
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                s = cache.DNSM.GalleryTrophyBonTOT
                d = str(str(cache.DNSM.GalleryDT).split(",")[o])
                d = s[d]
                u = cache.DNSM.GalleryDN2
                b = save.ItemDefinitionsGET
                b = b[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]
                d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                index[n] = d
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
if max(0, t - 1) % 2 == 1
    then round(49 * floor(max(0, t - 1) / 2)
      - 24.5 * floor(max(0, Gallery("PodiumsOwned", 0, 0) - 3) / 2)
      + 242)
    else round(49 * floor((t + 1) / 2)
      - 24.5 * floor(Gallery("PodiumsOwned", 0, 0) / 2)
      + 242)
```

**Uses:** `Gallery`  

### PodiumX_inTown

**Inputs:** `t`

```
if max(0, t - 1) % 2 == 1
    then round(1855 + round(33 - floor(Gallery("PodiumsOwned", 0, 0) / 8))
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
