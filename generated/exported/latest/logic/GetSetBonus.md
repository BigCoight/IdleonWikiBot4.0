# GetSetBonus

4 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Bonus](#bonus)
- [PartsOn](#partson)
- [PartsReq](#partsreq)
- [PermaUnlock](#permaunlock)

---

### Bonus

**Inputs:** `e`, `n` (read, then reused as a counter)

```python
t = cache.DNSM
if cache.DNSM.SetBonusTOTz is not set or n == -1:
    t = cache.DNSM
    t.SetBonusTOTz = new StringMap()
    t = CustomMaps.EquipmentSets
    i = keys(t)
    s = len(i)
    r = 0
    while r < s:
        temp = i[r++]
        if temp in str(save.OptionsListAccount[379]).split(","):
            t = cache.DNSM.SetBonusTOTz
            t[str(temp)] = CustomMaps.EquipmentSets[str(temp)][3][2]
        elif GetSetBonus(str(temp), "PartsOn", 0, 0) >= GetSetBonus(str(temp), "PartsReq", 0, 0):
            t = cache.DNSM.SetBonusTOTz
            t[str(temp)] = CustomMaps.EquipmentSets[str(temp)][3][2]
            if GetSetBonus("N", "PermaUnlock", 0, 0) == 1
                and str(temp) not in str(save.OptionsListAccount[379]):
                save.OptionsListAccount[379] += ("," + temp)
        else:
            cache.DNSM.SetBonusTOTz[str(temp)] = 0
return cache.DNSM.SetBonusTOTz[e]
```

**Uses:** `GetSetBonus`, `split`  
**Reads:** `CustomMaps`, `DNSM`, `OptionsListAccount`  

**Engine residue:** `post-increment`, `uncounted-loop`

### PartsOn

**Inputs:** `e`

```python
cache.DNSM.SetzuDN1 = 0
for t in range(len(CustomMaps.EquipmentSets[e][0])):
    if CustomMaps.EquipmentSets[e][0][t] in save.EquipmentOrder[0]:
        t = cache.DNSM
        t.SetzuDN1 = cache.DNSM.SetzuDN1 + 1
cache.DNSM.SetzuDN2 = 0
for t in range(len(CustomMaps.EquipmentSets[e][1])):
    if CustomMaps.EquipmentSets[e][1][t] in save.EquipmentOrder[1]
        and round(cache.DNSM.SetzuDN2) < CustomMaps.EquipmentSets[e][3][0]:
        t = cache.DNSM
        t.SetzuDN1 = cache.DNSM.SetzuDN1 + 1
        t = cache.DNSM
        t.SetzuDN2 = cache.DNSM.SetzuDN2 + 1
if CustomMaps.EquipmentSets[e][3][1] == 1:
    for t in range(len(CustomMaps.EquipmentSets[e][2])):
        if CustomMaps.EquipmentSets[e][2][t] in save.EquipmentOrder[0]:
            t = cache.DNSM
            t.SetzuDN1 = cache.DNSM.SetzuDN1 + 1
            break
return round(cache.DNSM.SetzuDN1)
```

**Reads:** `CustomMaps`, `DNSM`, `EquipmentOrder`  

### PartsReq

**Inputs:** `e`

```python
round(
    len(CustomMaps.EquipmentSets[e][0])
    + CustomMaps.EquipmentSets[e][3][0]
    + CustomMaps.EquipmentSets[e][3][1]
)
```

**Reads:** `CustomMaps`  

### PermaUnlock

```python
if save.OptionsListAccount[380] == 1 then 1 else 0
```

**Reads:** `OptionsListAccount`  
