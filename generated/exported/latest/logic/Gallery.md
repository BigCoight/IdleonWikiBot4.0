# Gallery

19 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [CapevineBonusesSystemON](#capevinebonusessystemon)
- [CapevineBonusMulti](#capevinebonusmulti)
- [GalleryBonusMulti](#gallerybonusmulti)
- [GalleryBonusSystemON](#gallerybonussystemon)
- [HatrackBonusMulti](#hatrackbonusmulti)
- [InitializeCapeBonuses](#initializecapebonuses)
- [InitializeNametagBonuses](#initializenametagbonuses)
- [InitializePremHatBonuses](#initializepremhatbonuses)
- [InitializeTrophyBonuses](#initializetrophybonuses)
- [NametagX_inTown](#nametagx_intown)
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

### CapevineBonusesSystemON

```python
if save.KillsLeft2Advance[100][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  

### CapevineBonusMulti

**Inputs:** `t`

```python
if Stuff2("GoldCapeVinesOwned", 0, 0) > t or t == 999
    then 1 + (
        len(save.Spelunk[54 = Capes on the Cape Vine])
        + Companions(105 = Catherine)
    ) / 100 else 0.25
    * (
        1
        + (
            len(save.Spelunk[54 = Capes on the Cape Vine])
            + Companions(105 = Catherine)
        ) / 100
    )
```

**Uses:** `Companions`, `Stuff2`  
**Reads:** `Spelunk`  

### GalleryBonusMulti

```python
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

```python
if save.KillsLeft2Advance[250][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  

### HatrackBonusMulti

```python
1 + (
    len(save.Spelunk[46 = Hats on the Hat Rack])
    + Companions(31 = Wild Boar)
    + 10 * Summoning("EventShopOwned", 30, 0)
    + Minehead("BonusQTY", 21, 0)
    + SushiStuff("RoG_BonusQTY", 36, 0)
) / 100
```

**Uses:** `Companions`, `Minehead`, `Summoning`, `SushiStuff`  
**Reads:** `Spelunk`  

### InitializeCapeBonuses

**Inputs:** `t` (read, then reused as a counter)

```python
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.CapeVineBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.CapeVineBonTOT = s
    for temp in range(len(save.Spelunk[54 = Capes on the Cape Vine])):
        cache.DNSM.GalleryDN1 = temp
        n = cache.DNSM
        s = save.Spelunk[54 = Capes on the Cape Vine][temp]
        n.GalleryDT2 = s
        for index in range(2):
            s = save.ItemDefinitionsGET
            n = str(cache.DNSM.GalleryDT2)
            if "0" != s[n]["UQ" + round(index + 1) + "txt"]:
                temp = cache.DNSM.CapeVineBonTOT
                n = save.ItemDefinitionsGET
                s = str(cache.DNSM.GalleryDT2)
                s = str(n[s]["UQ" + round(index + 1) + "txt"])
                o = cache.DNSM.CapeVineBonTOT
                u = save.ItemDefinitionsGET
                n = o[str(u[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index + 1) + "txt"])]
                o = Gallery(
                    "CapevineBonusMulti",
                    cache.DNSM.GalleryDN1, 0
                )
                d = save.ItemDefinitionsGET
                d = n + o * d[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index + 1) + "val"]
                temp[s] = d
        cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
        for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
            temp = cache.DNSM.CapeVineBonTOT
            n = str(str(cache.DNSM.GalleryDT).split(",")[o])
            s = cache.DNSM.CapeVineBonTOT
            d = str(str(cache.DNSM.GalleryDT).split(",")[o])
            d = s[d]
            u = Gallery(
                "CapevineBonusMulti",
                cache.DNSM.GalleryDN1, 0
            )
            b = save.ItemDefinitionsGET
            b = b[str(cache.DNSM.GalleryDT2)]
            d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
            temp[n] = d
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializeNametagBonuses

**Inputs:** `t` (read, then reused as a counter)

```python
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.GalleryNametagBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.GalleryNametagBonTOT = s
    for temp in range(len(save.Spelunk[17 = Nametag copies owned])):
        if save.Spelunk[17 = Nametag copies owned][temp] >= 1:
            cache.DNSM.GalleryDN1 = temp
            cache.DNSM.GalleryDT = "1,1.6,2,2.3,2.5"
            if Summoning("EventShopOwned", 72, 0) == 1:
                cache.DNSM.GalleryDT = "1,1.6,2,2.3,3"
            n = cache.DNSM
            n.GalleryDN2 = str(cache.DNSM.GalleryDT).split(",")[floor(min(4, round(save.Spelunk[17 = Nametag copies owned][temp]
              - 1)))]
            s = cache.DNSM
            n = cache.DNSM.GalleryDN2
                * Gallery("GalleryBonusMulti", 0, 0)
            s.GalleryDN2 = n
            cache.DNSM.GalleryDT2 = if temp == 6 then "EquipmentNametag6b" else "EquipmentNametag"
              + temp
            for index in range(2):
                temp = save.ItemDefinitionsGET
                n = str(cache.DNSM.GalleryDT2)
                if "0" != temp[n]["UQ" + round(index + 1) + "txt"]:
                    n = cache.DNSM.GalleryNametagBonTOT
                    o = save.ItemDefinitionsGET
                    s = str(cache.DNSM.GalleryDT2)
                    s = str(o[s]["UQ" + round(index + 1) + "txt"])
                    u = cache.DNSM.GalleryNametagBonTOT
                    d = save.ItemDefinitionsGET
                    o = u[str(d[str(cache.DNSM.GalleryDT2)]["UQ"
                      + round(index + 1) + "txt"])]
                    d = cache.DNSM.GalleryDN2
                    temp = save.ItemDefinitionsGET
                    d = o + d * temp[str(cache.DNSM.GalleryDT2)]["UQ"
                      + round(index + 1) + "val"]
                    n[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                s = cache.DNSM.GalleryNametagBonTOT
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                b = cache.DNSM.GalleryNametagBonTOT
                u = b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                d = cache.DNSM.GalleryDN2
                b = save.ItemDefinitionsGET
                temp = b[str(cache.DNSM.GalleryDT2)]
                temp = u + d * temp[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                s[n] = temp
return 1
```

**Uses:** `Gallery`, `Summoning`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializePremHatBonuses

**Inputs:** `t` (read, then reused as a counter)

```python
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.PremHatBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.PremHatBonTOT = s
    for temp in range(len(save.Spelunk[46 = Hats on the Hat Rack])):
        n = cache.DNSM
        s = save.Spelunk[46 = Hats on the Hat Rack][temp]
        n.GalleryDT2 = s
        for index in range(2):
            s = save.ItemDefinitionsGET
            n = str(cache.DNSM.GalleryDT2)
            if "0" != s[n]["UQ" + round(index + 1) + "txt"]:
                temp = cache.DNSM.PremHatBonTOT
                n = save.ItemDefinitionsGET
                s = str(cache.DNSM.GalleryDT2)
                s = str(n[s]["UQ" + round(index + 1) + "txt"])
                o = cache.DNSM.PremHatBonTOT
                u = save.ItemDefinitionsGET
                n = o[str(u[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index + 1) + "txt"])]
                o = Gallery("HatrackBonusMulti", 0, 0)
                d = save.ItemDefinitionsGET
                d = n + o * d[str(cache.DNSM.GalleryDT2)]["UQ"
                  + round(index + 1) + "val"]
                temp[s] = d
        cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
        for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
            temp = cache.DNSM.PremHatBonTOT
            n = str(str(cache.DNSM.GalleryDT).split(",")[o])
            s = cache.DNSM.PremHatBonTOT
            d = str(str(cache.DNSM.GalleryDT).split(",")[o])
            d = s[d]
            u = Gallery("HatrackBonusMulti", 0, 0)
            b = save.ItemDefinitionsGET
            b = b[str(cache.DNSM.GalleryDT2)]
            d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
            temp[n] = d
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### InitializeTrophyBonuses

**Inputs:** `t` (read, then reused as a counter)

```python
if t != -1:
    n = cache.DNSM
    i = cache.DNSM.GalleryTrophyBonTOT is not set
else:
    i = true
if i:
    n = cache.DNSM
    s = new StringMap()
    n.GalleryTrophyBonTOT = s
    for temp in range(len(save.Spelunk[16])):
        cache.DNSM.GalleryDN1 = temp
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
            for index in range(2):
                s = save.ItemDefinitionsGET
                n = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                if "0" != s[n]["UQ" + round(index + 1) + "txt"]:
                    temp = cache.DNSM.GalleryTrophyBonTOT
                    n = save.ItemDefinitionsGET
                    s = "Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)])
                    s = str(n[s]["UQ" + round(index + 1) + "txt"])
                    o = cache.DNSM.GalleryTrophyBonTOT
                    u = save.ItemDefinitionsGET
                    n = o[str(u[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                      + round(index + 1) + "txt"])]
                    o = cache.DNSM.GalleryDN2
                    d = save.ItemDefinitionsGET
                    d = n + o
                        * d[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]["UQ"
                          + round(index + 1) + "val"]
                    temp[s] = d
            cache.DNSM.GalleryDT = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for o in range(len(str(cache.DNSM.GalleryDT).split(","))):
                temp = cache.DNSM.GalleryTrophyBonTOT
                n = str(str(cache.DNSM.GalleryDT).split(",")[o])
                s = cache.DNSM.GalleryTrophyBonTOT
                d = str(str(cache.DNSM.GalleryDT).split(",")[o])
                d = s[d]
                u = cache.DNSM.GalleryDN2
                b = save.ItemDefinitionsGET
                b = b[("Trophy" + round(save.Spelunk[16][floor(cache.DNSM.GalleryDN1)]))]
                d += u * b[str(str(cache.DNSM.GalleryDT).split(",")[o])]
                temp[n] = d
return 1
```

**Uses:** `Gallery`, `split`  
**Reads:** `DNSM`, `ItemDefinitionsGET`, `Spelunk`  

### NametagX_inTown

**Inputs:** `t`

```python
GalleryDL_entry = cache.DNSM.GalleryDL[round(cache.DNSM.GalleryDN1)]
cache.DNSM.GalleryDL.splice(
    0, 0, 0
)
return round(
    1940
    + 16 * floor(max(0, Gallery("PodiumsOwned", 0, 0) - 10) / 2)
    + (
        cache.DNSM.GalleryDN2 * (t - GalleryDL_entry)
        - cache.DNSM.GalleryDN2 / 2
        * min(
            cache.DNSM.GalleryNametagsOwned - GalleryDL_entry,
            cache.DNSM.GalleryDL[round(cache.DNSM.GalleryDN1 + 1)] - GalleryDL_entry
        )
    )
)
```

**Uses:** `Gallery`, `splice`  
**Reads:** `DNSM`  

### PodiumsOwned

```python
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

```python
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

```python
round(
    floor(save.GemItemsPurchased[40] / 3)
    + min(1, floor(save.Sailing[3][33] / 5))
    + Gallery("PodiumsOwned_Lv4", 0, 0)
)
```

**Uses:** `Gallery`  
**Reads:** `GemItemsPurchased`, `Sailing`  

### PodiumsOwned_Lv4

```python
round(
    min(1, Companions(28 = RIP Tide))
    + min(1, CompLV2(28))
    + Summoning("EventShopOwned", 29, 0)
    + min(1, floor(save.Sailing[3][33] / 6))
    + min(1, floor(save.Sailing[3][33] / 7))
    + Thingies("Have_ban_m", 0, 0)
)
```

**Uses:** `CompLV2`, `Companions`, `Summoning`, `Thingies`  
**Reads:** `Sailing`  

### PodiumX_inGallery

**Inputs:** `t`

```python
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

```python
if max(0, t - 1) % 2 == 1
    then round(1855 + round(33 - floor(Gallery("PodiumsOwned", 0, 0) / 8))
      * floor(max(0, t - 1) / 2))
    else round(1839 + round(33 - floor(Gallery("PodiumsOwned", 0, 0) / 8))
      * floor((t + 1) / 2))
```

**Uses:** `Gallery`  

### PodiumY_inGallery

**Inputs:** `t`

```python
if max(0, t - 1) % 2 == 1 then 81 else 133
```

### PodiumY_inTown

**Inputs:** `t`

```python
if max(0, t - 1) % 2 == 1 then 816 else 846
```

### PremHatBonusesSystemON

```python
if save.KillsLeft2Advance[50][0] <= 0 then 1 else 0
```

**Reads:** `KillsLeft2Advance`  
