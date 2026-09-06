# OfficeboxOrders

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [Change](#change)

---

### Change

**Inputs:** `t`

```python
e = 0
save.PostOfficeInfo[0][floor(t)][2] = 0
while e < 3
    and (e++, i = cache.DNSM, n = randomInt(0, round(min(CustomLists.PostOfficePossibleOrders[floor(t)][1][0][1] + save.PostOfficeInfo[1][floor(t)][0] / CustomLists.PostOfficePossibleOrders[floor(t)][1][0][3], round(len(CustomLists.PostOfficePossibleOrders[floor(t)][0]) - 1)))), i.PostOfficeDN = n, n = cache.DNSM, i = CustomLists.PostOfficePossibleOrders[floor(t)][0][floor(cache.DNSM.PostOfficeDN)], n.PostOfficeDL1 = i, n = cache.DNSM, i = cache.DNSM.PostOfficeDL1[2], n.PostOfficeDN2 = i, n = cache.DNSM, i = max(save.PostOfficeInfo[1][floor(t)][1], 0), n.PostOfficeDN3 = i, cache.DNSM.PostOfficeDL1[0] == save.PostOfficeInfo[0][floor(t)][0]):
save.PostOfficeInfo[0][floor(t)][0] = cache.DNSM.PostOfficeDL1[0]
save.PostOfficeInfo[0][floor(t)][1] = round(cache.DNSM.PostOfficeDL1[1]
  * pow(cache.DNSM.PostOfficeDN2
  - (cache.DNSM.PostOfficeDN2 - 1)
  * (min(max(cache.DNSM.PostOfficeDN3, 0), 100)
  / (min(max(cache.DNSM.PostOfficeDN3, 0), 100) + 35)), min(max(cache.DNSM.PostOfficeDN3, 0), 100))
  * randomFloatBetween(1, 1.4))
save.PostOfficeInfo[2][floor(t)][1] = round(CustomLists.PostOfficePossibleOrders[floor(t)][1][0][0])
if save.PostOfficeInfo[1][floor(t)][1] == 0:
    cache.DNSM.PostOfficeDN2 = 0
elif save.PostOfficeInfo[1][floor(t)][1] % 100 == 0:
    cache.DNSM.PostOfficeDN2 = 9
elif save.PostOfficeInfo[1][floor(t)][1] % 50 == 0:
    cache.DNSM.PostOfficeDN2 = 5
elif save.PostOfficeInfo[1][floor(t)][1] % 20 == 0:
    cache.DNSM.PostOfficeDN2 = 3
elif save.PostOfficeInfo[1][floor(t)][1] % 5 == 0:
    cache.DNSM.PostOfficeDN2 = 1
else:
    cache.DNSM.PostOfficeDN2 = 0
save.PostOfficeInfo[2][floor(t)][0] = cache.DNSM.PostOfficeDN2
save.PostOfficeInfo[2][floor(t)][3] = round(RunCodeOfTypeXforThingY("SellPrice", str(save.PostOfficeInfo[0][floor(t)][0]))
  * save.PostOfficeInfo[0][floor(t)][1]
  * randomFloatBetween(1.2, 2.2))
for s in range(5):
    cache.DNSM.PostOfficeDN = randomInt(
        1,
        round(min(CustomLists.PostOfficePossibleOrders[floor(t)][1][0][2]
          + save.PostOfficeInfo[1][floor(t)][0]
          / (2 * CustomLists.PostOfficePossibleOrders[floor(t)][1][0][4]), round(len(CustomLists.PostOfficePossibleOrders[floor(t)][1])
          - 1)))
    )
    if s >= round(CustomLists.PostOfficePossibleOrders[floor(t)][1][floor(cache.DNSM.PostOfficeDN)][2]):
        break
cache.DNSM.PostOfficeDL1 = CustomLists.PostOfficePossibleOrders[floor(t)][1][floor(cache.DNSM.PostOfficeDN)]
save.PostOfficeInfo[2][floor(t)][4] = cache.DNSM.PostOfficeDL1[0]
save.PostOfficeInfo[2][floor(t)][5] = cache.DNSM.PostOfficeDL1[1]
if randomFloatBetween(0, 100) < save.PostOfficeInfo[1][floor(t)][0] / (save.PostOfficeInfo[1][floor(t)][0] + 50) * 40 + save.PostOfficeInfo[1][floor(t)][1] / (save.PostOfficeInfo[1][floor(t)][1] + 20) * 25:
    for index in range(5):
        i = cache.DNSM
        cache.DNSM.PostOfficeDN = randomInt(
            1,
            round(min(CustomLists.PostOfficePossibleOrders[floor(t)][1][0][2]
              + save.PostOfficeInfo[1][floor(t)][0]
              / (2 * CustomLists.PostOfficePossibleOrders[floor(t)][1][0][4]), round(len(CustomLists.PostOfficePossibleOrders[floor(t)][1])
              - 1)))
        )
        if not not (index >= round(CustomLists.PostOfficePossibleOrders[floor(t)][1][floor(cache.DNSM.PostOfficeDN)][2])):
            break
    cache.DNSM.PostOfficeDL1 = CustomLists.PostOfficePossibleOrders[floor(t)][1][floor(cache.DNSM.PostOfficeDN)]
    save.PostOfficeInfo[2][floor(t)][6] = cache.DNSM.PostOfficeDL1[0]
    save.PostOfficeInfo[2][floor(t)][7] = cache.DNSM.PostOfficeDL1[1]
else:
    save.PostOfficeInfo[2][floor(t)][6] = "Blank"
    save.PostOfficeInfo[2][floor(t)][7] = 0
```

**Uses:** `RunCodeOfTypeXforThingY`  
**Reads:** `CustomLists`, `DNSM`, `PostOfficeInfo`  

**Engine residue:** `post-increment`, `uncounted-loop`
