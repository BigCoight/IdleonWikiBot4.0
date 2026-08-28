# PostOfficeINFO

3 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AvailablePoints](#availablepoints)
- [BonusAmount](#bonusamount)
- [SpecificBonus](#specificbonus)

---

### AvailablePoints

```
cache.DNSM.PostOffInfoDN1 = 0
for s in range(len(save.PostOfficeInfo[3])):
    cache.DNSM.PostOffInfoDN1 += save.PostOfficeInfo[3][s][0]
save.CurrenciesOwned.DeliveryBoxMisc = cache.DNSM.AlchVials.BoxPoints
  + save.OptionsListAccount[131]
return round(
    save.CurrenciesOwned.DeliveryBoxComplete
    + save.CurrenciesOwned.DeliveryBoxStreak
    + (
        save.OptionsListAccount[347]
        + save.CurrenciesOwned.DeliveryBoxMisc
    ) - cache.DNSM.PostOffInfoDN1
)
```

**Reads:** `CurrenciesOwned`, `DNSM`, `OptionsListAccount`, `PostOfficeInfo`  

### BonusAmount

**Inputs:** `t`, `i`

```
cache.DNSM.PostOffInfoDN1 = save.PostOfficeInfo[3][floor(t)][0]
if i == 1:
    cache.DNSM.PostOffInfoDN1 -= CustomLists.PostOffUpgradeInfo[floor(t)][13]
elif i == 2:
    cache.DNSM.PostOffInfoDN1 -= CustomLists.PostOffUpgradeInfo[floor(t)][14]
cache.DNSM.PostOffInfoDN1 = round(cache.DNSM.PostOffInfoDN1)
return if cache.DNSM.PostOffInfoDN1 > 0 then ArbitraryCode5Inputs(
    str(CustomLists.PostOffUpgradeInfo[floor(t)][floor(3 + 4 * i)]),
    CustomLists.PostOffUpgradeInfo[floor(t)][floor(1 + 4 * i)],
    CustomLists.PostOffUpgradeInfo[floor(t)][floor(2 + 4 * i)],
    cache.DNSM.PostOffInfoDN1, 0, 0
) else 0
```

**Uses:** `ArbitraryCode5Inputs`  
**Reads:** `CustomLists`, `DNSM`, `PostOfficeInfo`  

### SpecificBonus

**Inputs:** `i`

```
cache.DNSM.PostOffInfoDN4 = 0
for s in range(len(save.PostOfficeInfo[3])):
    cache.DNSM.PostOffInfoDRI = s
    for s in range(3):
        if CustomLists.PostOffUpgradeInfo[floor(cache.DNSM.PostOffInfoDRI)][16
          + s] == i:
            cache.DNSM.PostOffInfoDN4 += PostOfficeINFO(
                "BonusAmount",
                cache.DNSM.PostOffInfoDRI, str(s)
            )
return cache.DNSM.PostOffInfoDN4
```

**Uses:** `PostOfficeINFO`  
**Reads:** `CustomLists`, `DNSM`, `PostOfficeInfo`  
