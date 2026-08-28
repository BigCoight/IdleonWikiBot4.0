# ArcaneType

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArcaneUpgTotal](#arcaneupgtotal)
- [ArcaneUpgUNLOCKED](#arcaneupgunlocked)
- [TesseractArcanist](#tesseractarcanist)

---

### ArcaneUpgTotal

```
if cache.DNSM.ArcaneTotLV is not set:
    cache.DNSM.ArcaneTotLV = 0
    for i in range(len(CustomLists.ArcaneUpg)): # walks save.Arcane[0..len(CustomLists.ArcaneUpg)
      - 1]
        cache.DNSM.ArcaneTotLV += save.Arcane[i]
return cache.DNSM.ArcaneTotLV
```

**Reads:** `Arcane`, `CustomLists`, `DNSM`  

### ArcaneUpgUNLOCKED

```
cache.DNSM.ArcaneDN = 0
for i in range(len(CustomLists.ArcaneUpg)):
    if ArcaneType("ArcaneUpgTotal", 0, 0) >= CustomLists.ArcaneUpg[i][6]:
        cache.DNSM.ArcaneDN += 1
return cache.DNSM.ArcaneDN
```

**Uses:** `ArcaneType`  
**Reads:** `CustomLists`, `DNSM`  

### TesseractArcanist

```
if GetBuffBonuses(585, 1) >= 0.1 and save.NONdummies[68] == 1 and save.BuffsActive[n.__cast(save.PixelHelperActor[2].behaviors.getBehavior("ActorEvents_167"), Ab)._BuffIDsOn.indexOf(585)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `__cast`, `getBehavior`, `indexOf`  
**Reads:** `BuffsActive`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `engine-cast`, `index-search`
