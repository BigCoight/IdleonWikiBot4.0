# ArcaneType

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [ArcaneUpgTotal](#arcaneupgtotal)
- [ArcaneUpgUNLOCKED](#arcaneupgunlocked)
- [TesseractArcanist](#tesseractarcanist)

---

### ArcaneUpgTotal

```python
if cache.DNSM.ArcaneTotLV is not set:
    cache.DNSM.ArcaneTotLV = 0
    for index in range(len(CustomLists.ArcaneUpg)): # walks save.Arcane[0..len(CustomLists.ArcaneUpg) - 1]
        cache.DNSM.ArcaneTotLV += save.Arcane[index]
return cache.DNSM.ArcaneTotLV
```

**Reads:** `Arcane`, `CustomLists`, `DNSM`  

### ArcaneUpgUNLOCKED

```python
cache.DNSM.ArcaneDN = 0
for index in range(len(CustomLists.ArcaneUpg)):
    if ArcaneType("ArcaneUpgTotal", 0, 0) >= CustomLists.ArcaneUpg[index][6]:
        cache.DNSM.ArcaneDN += 1
return cache.DNSM.ArcaneDN
```

**Uses:** `ArcaneType`  
**Reads:** `CustomLists`, `DNSM`  

### TesseractArcanist

```python
if GetBuffBonuses(585, 1) >= 0.1
    and save.NONdummies[68] == 1
    and save.BuffsActive[save.PixelHelperActor[2].ActorEvents_167._BuffIDsOn.indexOf(585)][1] > 100 then 1 else 0
```

**Uses:** `GetBuffBonuses`, `indexOf`  
**Reads:** `BuffsActive`, `NONdummies`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`, `index-search`
