# AFKcode

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AnvilPA](#anvilpa)

---

### AnvilPA

**Inputs:** `t`

```python
for index in range(len(save.AnvilPAselect)):
    AnvilPAselect_entry = floor(save.AnvilPAselect[index])
    AnvilProductionInfo_entry = CustomLists.AnvilProductionInfo[AnvilPAselect_entry][1]
    if save.AnvilPAselect[index] != -1
        and save.AnvilPA[AnvilPAselect_entry][0] < AnvilProduceStats("Cap")
        and (save.AnvilPA[AnvilPAselect_entry][2] = save.AnvilPA[AnvilPAselect_entry][2] + AnvilProduceStats("ProductionSpeed") * t, save.AnvilPA[AnvilPAselect_entry][2] >= AnvilProductionInfo_entry):
        cache.DNSM.AFKgetDN1 = min(
            AnvilProduceStats("Cap")
            - save.AnvilPA[AnvilPAselect_entry][0],
            floor(save.AnvilPA[AnvilPAselect_entry][2] / AnvilProductionInfo_entry)
        )
        save.AnvilPA[AnvilPAselect_entry][2] = min(save.AnvilPA[AnvilPAselect_entry][2]
          - AnvilProductionInfo_entry
          * cache.DNSM.AFKgetDN1, AnvilProductionInfo_entry)
        save.AnvilPA[AnvilPAselect_entry][0] += cache.DNSM.AFKgetDN1
        save.AnvilPA[AnvilPAselect_entry][1] += cache.DNSM.AFKgetDN1
            * AnvilProduceStats("ProdExpBonus")
            * CustomLists.AnvilProductionInfo[AnvilPAselect_entry][3]
        save.AnvilPA[AnvilPAselect_entry][3] += cache.DNSM.AFKgetDN1
        if save.MenuType2 == 17
            and save.PixelHelperActor[3].ActorEvents_201._UIinventoryOn4[0] == 1:
            save.PixelHelperActor[3].ActorEvents_201._GenINFO[5] = 1
```

**Uses:** `AnvilProduceStats`  
**Reads:** `AnvilPA`, `AnvilPAselect`, `CustomLists`, `DNSM`, `MenuType2`, `PixelHelperActor`  

**Follows on to:** [Cap](AnvilProduceStats.md#cap), [ProdExpBonus](AnvilProduceStats.md#prodexpbonus), [ProductionSpeed](AnvilProduceStats.md#productionspeed)

**Engine residue:** `engine-behavior`
