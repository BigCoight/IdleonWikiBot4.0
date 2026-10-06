# GenerateMonsterDrops

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GenerateMonsterDrops](#generatemonsterdrops)

---

### GenerateMonsterDrops

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter)

```python
i = cache.DNSM
s = []
i.MonsterDropDL = s
r = 0
cache.DNSM.MonsterDropDN2 = 0
t = CustomMaps.MonsterDrops[t]
while r < len(t):
    temp = t[r]
    r += 1
    cache.DNSM.MonsDropNum = 0
    if "N/A" == temp[3] or save.QuestComplete[str(temp[3])] == 0:
        cache.DNSM.MonsDropNum = 1
    if cache.DNSM.MonsDropNum == 1:
        if "SmithingRecipes" in str(temp[0]) or "TalentBook" in str(temp[0]):
            i = cache.DNSM
            i.MonsterDropDN = floor(min(DropOdds(e, temp[1]), 1))
        elif "PremiumGem" in str(temp[0]) or "Timecandy" in str(temp[0]):
            if randomFloat() < temp[1] * pow(TotalStats("Drop_Rarity"), 0.2):
                cache.DNSM.MonsterDropDN = 1.271001
            else:
                cache.DNSM.MonsterDropDN = 0
        else:
            i = cache.DNSM
            i.MonsterDropDN = DropOdds(e, temp[1])
        if cache.DNSM.MonsterDropDN != 0:
            cache.DNSM.MonsDropDL2 = []
            cache.DNSM.MonsDropDL2.push(temp[0])
            cache.DNSM.MonsDropDL2.push(round(temp[2] * cache.DNSM.MonsterDropDN))
            if temp[2] * cache.DNSM.MonsterDropDN > 1000000000:
                cache.DNSM.MonsDropDL2[1] = temp[2] * cache.DNSM.MonsterDropDN
            if cache.DNSM.MonsterDropDN == 1.271001:
                cache.DNSM.MonsDropDL2[1] = floor(max(1, randomFloatBetween(-0.55, 1.35
                  * temp[2])))
            if "DropTable" in str(temp[0]):
                cache.DNSM.MonsDropTxt1 = temp[0]
                i = cache.DNSM
                i.MonsterDropDN2 = cache.DNSM.MonsDropDL2[1]
                i = 0
                temp = CustomMaps.DropTables
                s = str(cache.DNSM.MonsDropTxt1)
                temp = temp[s]
                while i < len(temp):
                    s = temp[i]
                    i += 1
                    cache.DNSM.MonsDropNum = 0
                    if "N/A" == s[3] or save.QuestComplete[str(s[3])] == 0:
                        cache.DNSM.MonsDropNum = 1
                    if cache.DNSM.MonsDropNum == 1:
                        if "SmithingRecipes" in str(s[0]) or "TalentBook" in str(s[0]):
                            o = cache.DNSM
                            o.MonsterDropDN = floor(min(DropOdds(cache.DNSM.MonsterDropDN2, s[1]
                              / max(TotalStats("Drop_Rarity"), 1)), 1))
                        elif "PremiumGem" in str(s[0]) or "Timecandy" in str(s[0]):
                            if randomFloat() < s[1] * pow(TotalStats("Drop_Rarity"), 0.35):
                                o = cache.DNSM
                                o.MonsterDropDN = floor(min(1, DropOdds(cache.DNSM.MonsterDropDN2, s[1]
                                  / max(TotalStats("Drop_Rarity"), 1))))
                            else:
                                cache.DNSM.MonsterDropDN = 0
                        else:
                            o = cache.DNSM
                            o.MonsterDropDN = DropOdds(
                                cache.DNSM.MonsterDropDN2, s[1]
                                * (1 + Talent(1, 29 = RARES EVERYWHERE!) / 100)
                                / max(TotalStats("Drop_Rarity"), 1)
                            )
                        if cache.DNSM.MonsterDropDN != 0:
                            cache.DNSM.MonsDropDL2 = []
                            cache.DNSM.MonsDropDL2.push(s[0])
                            cache.DNSM.MonsDropDL2.push(round(s[2]
                              * cache.DNSM.MonsterDropDN))
                            if "DropTable" in str(s[0]):
                                cache.DNSM.MonsDropTxt1 = s[0]
                                s = cache.DNSM
                                s.MonsterDropDN2 = cache.DNSM.MonsDropDL2[1]
                                s = 0
                                o = CustomMaps.DropTables
                                u = str(cache.DNSM.MonsDropTxt1)
                                o = o[u]
                                while s < len(o):
                                    u = o[s]
                                    s += 1
                                    cache.DNSM.MonsDropNum = 0
                                    if "N/A" == u[3]
                                        or save.QuestComplete[str(u[3])] == 0:
                                        cache.DNSM.MonsDropNum = 1
                                    if cache.DNSM.MonsDropNum == 1:
                                        if "SmithingRecipes" in str(u[0])
                                            or "TalentBook" in str(u[0]):
                                            g = cache.DNSM
                                            g.MonsterDropDN = floor(min(DropOdds(cache.DNSM.MonsterDropDN2, u[1]
                                              / max(TotalStats("Drop_Rarity"), 1)), 1))
                                        elif "PremiumGem" in str(u[0])
                                            or "Timecandy" in str(u[0]):
                                            g = cache.DNSM
                                            g.MonsterDropDN = floor(min(1, DropOdds(cache.DNSM.MonsterDropDN2, u[1]
                                              / max(TotalStats("Drop_Rarity"), 1))))
                                        else:
                                            g = cache.DNSM
                                            g.MonsterDropDN = DropOdds(
                                                cache.DNSM.MonsterDropDN2, u[1]
                                                / max(TotalStats("Drop_Rarity"), 1)
                                            )
                                        if cache.DNSM.MonsterDropDN != 0:
                                            cache.DNSM.MonsDropDL2 = []
                                            cache.DNSM.MonsDropDL2.push(u[0])
                                            cache.DNSM.MonsDropDL2.push(round(u[2]
                                              * cache.DNSM.MonsterDropDN))
                                            u = 0
                                            g = cache.DNSM.MonsterDropDL
                                            while u < len(g):
                                                l = g[u]
                                                u += 1
                                                if cache.DNSM.MonsDropDL2[0] == l[0]:
                                                    if "SmithingRecipes" not in str(l[0])
                                                        and "TalentBook" not in str(l[0]):
                                                        l[1] = round(cache.DNSM.MonsDropDL2[1]
                                                          + l[1])
                                                    cache.DNSM.MonsDropDL2[1] = -1
                                            if cache.DNSM.MonsDropDL2[1] != -1:
                                                cache.DNSM.MonsterDropDL.push(cache.DNSM.MonsDropDL2)
                            else:
                                s = 0
                                o = cache.DNSM.MonsterDropDL
                                while s < len(o):
                                    u = o[s]
                                    s += 1
                                    if cache.DNSM.MonsDropDL2[0] == u[0]:
                                        if "SmithingRecipes" not in str(u[0])
                                            and "TalentBook" not in str(u[0]):
                                            u[1] = round(cache.DNSM.MonsDropDL2[1]
                                              + u[1])
                                        cache.DNSM.MonsDropDL2[1] = -1
                                if cache.DNSM.MonsDropDL2[1] != -1:
                                    cache.DNSM.MonsterDropDL.push(cache.DNSM.MonsDropDL2)
            else:
                if "COIN" == temp[0]:
                    cache.DNSM.MonsDropDL2[1] = ceil(cache.DNSM.MonsDropDL2[1]
                      * (randomFloat() + 0.5)
                      * ArbitraryCode("MonsterCash"))
                i = 0
                temp = cache.DNSM.MonsterDropDL
                while i < len(temp):
                    s = temp[i]
                    i += 1
                    if cache.DNSM.MonsDropDL2[0] == s[0]:
                        if "SmithingRecipes" not in str(s[0])
                            and "TalentBook" not in str(s[0]):
                            s[1] = if "COIN" == s[0]
                                then cache.DNSM.MonsDropDL2[1] + s[1]
                                else round(cache.DNSM.MonsDropDL2[1] + s[1])
                        cache.DNSM.MonsDropDL2[1] = -1
                if cache.DNSM.MonsDropDL2[1] != -1:
                    cache.DNSM.MonsterDropDL.push(cache.DNSM.MonsDropDL2)
r = 0
t = cache.DNSM.MonsterDropDL
while r < len(t):
    temp = t[r]
    r += 1
    if "COIN" == temp[0]:
        temp[1] += 0.01
    elif temp[1] < -10:
        temp[1] = 1000000000
i = cache.DNSM
i.MonsterDropDN = len(cache.DNSM.MonsterDropDL)
for e in range(len(cache.DNSM.MonsterDropDL)):
    i = cache.DNSM
    i.MonsterDropDN2 = cache.DNSM.MonsterDropDN - (1 + e)
    i = cache.DNSM
    i.MonsterDropDT = cache.DNSM.MonsterDropDL[floor(cache.DNSM.MonsterDropDN2)][0]
    for e in range(floor(Thingies("Filterslots", 0, 0))):
        if cache.DNSM.MonsterDropDT == save.PrinterXtra[120 + e]:
            cache.DNSM.MonsterDropDL.splice(
                floor(cache.DNSM.MonsterDropDN2), 1
            )
            break
return cache.DNSM.MonsterDropDL
```

**Uses:** `ArbitraryCode`, `DropOdds`, `Talent`, `Thingies`, `TotalStats`, `push`, `splice`  
**Reads:** `CustomMaps`, `DNSM`, `DummyNumbersStatManager`, `PrinterXtra`, `QuestComplete`  

**Follows on to:** [Drop_Rarity](TotalStats.md#drop_rarity), [MonsterCash](ArbitraryCode.md#monstercash)

**Engine residue:** `uncounted-loop`
