# MainframeBonus

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [MainframeBonus](#mainframebonus)

---

### MainframeBonus

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`

```python
LabMainBonus_entry = CustomLists.LabMainBonus[floor(e)][5]
JewelDesc_entry = CustomLists.JewelDesc[floor(e - 100)][12]
if e >= len(CustomLists.LabMainBonus) and e < 99:
    return 0
t = cache.DNSM
if cache.DNSM.LabMFbonuses is set:
    if len(cache.DNSM.LabMFbonuses) == 0:
        return if e < 100 then CustomLists.LabMainBonus[floor(e)][4] else 0
    else:
        t = cache.DNSM.LabMFbonuses
        if cache.DNSM.LabMFbonuses.YES is set:
            return cache.DNSM.LabMFbonuses[str(e)]
        elif e < 100:
            if save.PixelHelperActor[22].ActorEvents_548._GenINFO[92][floor(e)] == 1:
                if e == 9:
                    return LabMainBonus_entry + MainframeBonus(113)
                elif e == 0:
                    return (LabMainBonus_entry + MainframeBonus(101))
                        * Breeding("TotPetsFound", "0", 0, 0)
                elif e == 3:
                    return LabMainBonus_entry + MainframeBonus(107)
                elif e == 11:
                    return LabMainBonus_entry + MainframeBonus(117)
                elif e == 13:
                    return LabMainBonus_entry
                elif e == 15:
                    return LabMainBonus_entry + MainframeBonus(118)
                elif e == 17:
                    return LabMainBonus_entry + MainframeBonus(120)
                elif e == 8:
                    return LabMainBonus_entry + MainframeBonus(119) / 100
                else:
                    return LabMainBonus_entry
            else:
                return CustomLists.LabMainBonus[floor(e)][4]
        elif save.PixelHelperActor[22].ActorEvents_548._GenINFO[92][floor(e - 100 + len(CustomLists.LabMainBonus))] == 1:
            if e == 100:
                return if MainframeBonus(101) > 0
                    and MainframeBonus(102) > 0 then 2 * JewelDesc_entry
                    * MainframeBonus(8) else JewelDesc_entry
                    * MainframeBonus(8)
            elif e == 103:
                return if MainframeBonus(104) > 0
                    and MainframeBonus(105) > 0
                    and MainframeBonus(106) > 0 then 2 * JewelDesc_entry
                    * MainframeBonus(8) else JewelDesc_entry
                    * MainframeBonus(8)
            elif e == 110:
                return if MainframeBonus(107) > 0
                    and MainframeBonus(108) > 0
                    and MainframeBonus(109) > 0 then 2 * JewelDesc_entry
                    * MainframeBonus(8) else JewelDesc_entry
                    * MainframeBonus(8)
            elif e == 112:
                return if MainframeBonus(111) > 0
                    and MainframeBonus(113) > 0
                    and MainframeBonus(114) > 0
                    and MainframeBonus(115) > 0 then 2 * JewelDesc_entry
                    * MainframeBonus(8) else JewelDesc_entry
                    * MainframeBonus(8)
            elif e == 119:
                return JewelDesc_entry
            else:
                return JewelDesc_entry * MainframeBonus(8)
        else:
            return 0
elif e < 100:
    return CustomLists.LabMainBonus[floor(e)][4]
else:
    return 0
```

**Uses:** `Breeding`, `MainframeBonus`  
**Reads:** `CustomLists`, `DNSM`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`
