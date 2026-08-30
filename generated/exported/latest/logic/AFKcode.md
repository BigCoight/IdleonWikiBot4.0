# AFKcode

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AnvilPA](#anvilpa)

---

### AnvilPA

**Inputs:** `t`

```
for index in range(len(save.AnvilPAselect)):
    if save.AnvilPAselect[index] != -1
        and save.AnvilPA[floor(save.AnvilPAselect[index])][0] < AnvilProduceStats("Cap")
        and (save.AnvilPA[floor(save.AnvilPAselect[index])][2] = save.AnvilPA[floor(save.AnvilPAselect[index])][2] + AnvilProduceStats("ProductionSpeed") * t, save.AnvilPA[floor(save.AnvilPAselect[index])][2] >= CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1]):
        cache.DNSM.AFKgetDN1 = min(
            AnvilProduceStats("Cap")
            - save.AnvilPA[floor(save.AnvilPAselect[index])][0],
            floor(
                save.AnvilPA[floor(save.AnvilPAselect[index])][2]
                / CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1]
            )
        )
        save.AnvilPA[floor(save.AnvilPAselect[index])][2] = min(save.AnvilPA[floor(save.AnvilPAselect[index])][2]
          - CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1]
          * cache.DNSM.AFKgetDN1, CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][1])
        save.AnvilPA[floor(save.AnvilPAselect[index])][0] += cache.DNSM.AFKgetDN1
        save.AnvilPA[floor(save.AnvilPAselect[index])][1] += cache.DNSM.AFKgetDN1
            * AnvilProduceStats("ProdExpBonus")
            * CustomLists.AnvilProductionInfo[floor(save.AnvilPAselect[index])][3]
        save.AnvilPA[floor(save.AnvilPAselect[index])][3] += cache.DNSM.AFKgetDN1
        if save.MenuType2 == 17
            and save.PixelHelperActor[3].ActorEvents_201._UIinventoryOn4[0] == 1:
            save.PixelHelperActor[3].ActorEvents_201._GenINFO[5] = 1
```

**Uses:** `AnvilProduceStats`  
**Reads:** `AnvilPA`, `AnvilPAselect`, `CustomLists`, `DNSM`, `MenuType2`, `PixelHelperActor`  

**Follows on to:** [Cap](AnvilProduceStats.md#cap), [ProdExpBonus](AnvilProduceStats.md#prodexpbonus), [ProductionSpeed](AnvilProduceStats.md#productionspeed)

**Engine residue:** `engine-behavior`
