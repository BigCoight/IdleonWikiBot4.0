# TowerStats

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [damage](#damage)

---

### damage

**Inputs:** `t`, `i`

```
cache.DNSM.TBtowDMGe = (1 + AtomCollider("AtomBonuses", 5, 0) / 100)
    * (
        1
        + max(
            0,
            save.Dream[7]
            * n.__cast(save.PixelHelperActor[7].behaviors.getBehavior("ActorEvents_340"), ma)._GenINFO[85]
              / 100
        )
    )
    * (1 + n.__cast(save.PixelHelperActor[7].behaviors.getBehavior("ActorEvents_340"), ma)._GenINFO[56][0][10][9]
      / 100)
if t == 0:
    cache.DNSM.TBtowDMGe *= i * pow(1.2 - 0.193 * i / (15 + i), i)
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 1:
    cache.DNSM.TBtowDMGe *= (2 + 1.4 * i * pow(1.23 - 0.225 * i / (20 + i), i))
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 2:
    cache.DNSM.TBtowDMGe = 3
        * cache.DNSM.TBtowDMGe * i * pow(1.13 - 0.125 * i / (30 + i), i)
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 3:
    cache.DNSM.TBtowDMGe = 3 * cache.DNSM.TBtowDMGe * i
elif t == 4:
    cache.DNSM.TBtowDMGe *= (13 + 5 * i) * pow(1.2 - 0.193 * i / (20 + i), i)
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 5:
    cache.DNSM.TBtowDMGe = 0
elif t == 6:
    cache.DNSM.TBtowDMGe = 2
        * cache.DNSM.TBtowDMGe * i * pow(1.2 - 0.193 * i / (20 + i), i)
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 7:
    cache.DNSM.TBtowDMGe *= (1 + i) * pow(1.2 - 0.193 * i / (20 + i), i)
        * (
            1
            + (save.TowerInfo[floor(9 + t)] - 1)
            * CustomLists.TowerInfo[floor(9 + t)][2] / 100
        )
elif t == 8:
    cache.DNSM.TBtowDMGe *= (8 + 2 * i) * pow(1.2 - 0.193 * i / (20 + i), i)
return if cache.DNSM.TBtowDMGe < 1000000000 then floor(cache.DNSM.TBtowDMGe)
    else cache.DNSM.TBtowDMGe
```

**Uses:** `AtomCollider`, `__cast`, `getBehavior`  
**Reads:** `CustomLists`, `DNSM`, `Dream`, `PixelHelperActor`, `TowerInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`
