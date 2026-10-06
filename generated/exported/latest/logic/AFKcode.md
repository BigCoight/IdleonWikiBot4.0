# AFKcode

6 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AnvilPA](#anvilpa)
- [Cauldron](#cauldron)
- [Construction](#construction)
- [Cooking](#cooking)
- [Forge](#forge)
- [Pets](#pets)

---

### AnvilPA

**Inputs:** `t`

```python
for index in range(len(save.AnvilPAselect)):
    AnvilPAselect_entry = floor(save.AnvilPAselect[index])
    AnvilProductionInfo_entry = CustomLists.AnvilProductionInfo[AnvilPAselect_entry][1]
    if save.AnvilPAselect[index] != -1
        and save.AnvilPA[AnvilPAselect_entry][0] < AnvilProduceStats("Cap"):
        save.AnvilPA[AnvilPAselect_entry][2] += AnvilProduceStats("ProductionSpeed") * t
        if save.AnvilPA[AnvilPAselect_entry][2] >= AnvilProductionInfo_entry:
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

### Cauldron

**Inputs:** `t`

```python
save.PixelHelperActor[5].ActorEvents_232._GenINFO[49] += t
return save.PixelHelperActor[5].ActorEvents_232._GenINFO[49]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Construction

**Inputs:** `t`

```python
save.PixelHelperActor[8].ActorEvents_481._GenINFO[19] += t
return save.PixelHelperActor[8].ActorEvents_481._GenINFO[19]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Cooking

**Inputs:** `t`

```python
save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] += t
return save.PixelHelperActor[21].ActorEvents_510._GenINFO[70]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Forge

**Inputs:** `t`

```python
for s in range(16):
    if "Blank" != save.ForgeItemOrder[3 * s]:
        r = cache.DNSM
        r.forgeAFK = new StringMap()
        cache.DNSM.forgeAFK.i = s
        i = cache.DNSM.forgeAFK
        i.N = save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i)]
        i = cache.DNSM.forgeAFK
        s = save.ItemDefinitionsGET
        s = s[str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)])].Amount
        r = save.ItemDefinitionsGET
        temp = str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)])
        s -= FoodBonuses(r[temp].Effect + "Redux")
        i.n = s
        i = cache.DNSM.forgeAFK
        s = ForgeInterval(cache.DNSM.forgeAFK.i)
            / (
                4
                * ForgeSpeeed(cache.DNSM.forgeAFK.i)
            )
        i.V = s
        if save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i + 1)] != 0
            and "Blank" != save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i + 1)]:
            i = cache.DNSM.forgeAFK
            s = save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i + 1)]
            r = save.ItemDefinitionsGET
            r = r[str(save.ForgeItemOrder[floor(3
              * cache.DNSM.forgeAFK.i + 1)])].Cooldown
            temp = save.ItemDefinitionsGET
            s *= 1
                / (
                    r
                    * FoodBonuses(
                        temp[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)])].Effect + "CooldownBonus"
                    ) / 100
                )
            i.Q = s
        else:
            cache.DNSM.forgeAFK.Q = 0
        i = cache.DNSM.forgeAFK
        i.Q2 = cache.DNSM.forgeAFK.Q
            * cache.DNSM.forgeAFK.V
        i = cache.DNSM.forgeAFK
        i.T = floor(min(t * (1 / cache.DNSM.forgeAFK.V), cache.DNSM.forgeAFK.N
          / cache.DNSM.forgeAFK.n))
        if cache.DNSM.forgeAFK.T < cache.DNSM.forgeAFK.Q or cache.DNSM.forgeAFK.Q == 0:
            save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] += 4
                * ForgeSpeeed(cache.DNSM.forgeAFK.i) * t
            cache.DNSM.forgeAFK.ii = 1
        else:
            save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] += 4
                * ForgeSpeeed(cache.DNSM.forgeAFK.i)
                * cache.DNSM.forgeAFK.Q
                * cache.DNSM.forgeAFK.V
            cache.DNSM.forgeAFK.ii = 2
            i = cache.DNSM.forgeAFK
            i.T = cache.DNSM.forgeAFK.Q
        for r in range(floor(cache.DNSM.forgeAFK.ii)):
            if cache.DNSM.forgeAFK.T >= 1:
                save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] -= ForgeInterval(cache.DNSM.forgeAFK.i)
                    * cache.DNSM.forgeAFK.T
                if "Blank" == str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i + 2)]):
                    save.ForgeItemOrder[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 2)] = save.ForgeItemOrder[floor(3
                      * cache.DNSM.forgeAFK.i)]
                      + "Bar"
                temp = cache.DNSM.forgeAFK
                temp.Zz = ForgeEtcDetails(
                    "BarsMade",
                    cache.DNSM.forgeAFK.i
                )
                    * cache.DNSM.forgeAFK.T
                if randomFloat() > cache.DNSM.forgeAFK.Zz - floor(cache.DNSM.forgeAFK.Zz):
                    save.ForgeItemQuantity[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 2)] = floor(save.ForgeItemQuantity[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 2)] + cache.DNSM.forgeAFK.Zz)
                else:
                    save.ForgeItemQuantity[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 2)] = ceil(save.ForgeItemQuantity[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 2)] + cache.DNSM.forgeAFK.Zz)
                temp = save.ForgeItemQuantity
                o = floor(3 * cache.DNSM.forgeAFK.i)
                u = save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i)]
                g = save.ItemDefinitionsGET
                g = g[str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)])].Amount
                temp[o] = u - max(ceil(g - FoodBonuses(save.ItemDefinitionsGET[str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)])].Effect
                  + "Redux")), 1)
                    * cache.DNSM.forgeAFK.T
                if save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i)] <= 0
                    and "Blank" != save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)]:
                    save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i)] = 0
                    if save.Lab[16][0] == 1:
                        temp = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        temp = temp[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i)])] > 0
                    else:
                        temp = false
                    if temp:
                        temp = save.ForgeItemQuantity
                        o = floor(3 * cache.DNSM.forgeAFK.i)
                        u = ForgeStats(1)
                        g = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        temp[o] = min(u, g[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i)])])
                        removeitems(
                            str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)]),
                            save.ForgeItemQuantity[floor(3
                              * cache.DNSM.forgeAFK.i)], "Storage"
                        )
                        temp = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        o = str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)])
                        u = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        u = u[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i)])]
                          - save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i)]
                        temp[o] = u
                        save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] = 0
                    else:
                        save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i)] = "Blank"
                if "Blank" != str(save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i + 1)]):
                    temp = cache.DNSM.forgeAFK
                    o = cache.DNSM.forgeAFK.T
                    u = save.ItemDefinitionsGET
                    u = u[str(save.ForgeItemOrder[floor(3
                      * cache.DNSM.forgeAFK.i
                      + 1)])].Cooldown
                    g = save.ItemDefinitionsGET
                    o *= u
                        * FoodBonuses(
                            g[str(save.ForgeItemOrder[floor(3
                              * cache.DNSM.forgeAFK.i
                              + 1)])].Effect + "CooldownBonus"
                        ) / 100
                    temp.Z = o
                    if randomFloat() > cache.DNSM.forgeAFK.Z - floor(cache.DNSM.forgeAFK.Z):
                        save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)] = floor(save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)] - cache.DNSM.forgeAFK.Z)
                    else:
                        save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)] = ceil(save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)] - cache.DNSM.forgeAFK.Z)
                if save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i + 1)] <= 0
                    and "Blank" != save.ForgeItemOrder[floor(3 * cache.DNSM.forgeAFK.i + 1)]:
                    save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i + 1)] = 0
                    if save.Lab[16][0] == 1:
                        temp = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        temp = temp[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)])] > 0
                    else:
                        temp = false
                    if temp:
                        temp = save.ForgeItemQuantity
                        o = floor(3 * cache.DNSM.forgeAFK.i + 1)
                        u = ForgeStats(1)
                        g = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        temp[o] = min(u, g[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)])])
                        removeitems(
                            str(save.ForgeItemOrder[floor(3
                              * cache.DNSM.forgeAFK.i
                              + 1)]),
                            save.ForgeItemQuantity[floor(3
                              * cache.DNSM.forgeAFK.i
                              + 1)], "Storage"
                        )
                        temp = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        o = str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)])
                        u = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                        u = u[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)])] - save.ForgeItemQuantity[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)]
                        temp[o] = u
                        save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] = 0
                    else:
                        save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i
                          + 1)] = "Blank"
                if cache.DNSM.forgeAFK.ii == 2 and r == 0:
                    r = cache.DNSM.forgeAFK
                    r.N = save.ForgeItemQuantity[floor(3 * cache.DNSM.forgeAFK.i)]
                    r = cache.DNSM.forgeAFK
                    temp = save.ItemDefinitionsGET
                    temp = temp[str(save.ForgeItemOrder[floor(3
                      * cache.DNSM.forgeAFK.i)])].Amount
                    o = save.ItemDefinitionsGET
                    temp -= FoodBonuses(
                        o[str(save.ForgeItemOrder[floor(3
                          * cache.DNSM.forgeAFK.i)])].Effect
                          + "Redux"
                    )
                    r.n = temp
                    r = cache.DNSM.forgeAFK
                    r.V = ForgeInterval(cache.DNSM.forgeAFK.i)
                        / (
                            4
                            * ForgeSpeeed(cache.DNSM.forgeAFK.i)
                        )
                    r = cache.DNSM.forgeAFK
                    r.T = floor(min((t - cache.DNSM.forgeAFK.Q2)
                      * (1 / cache.DNSM.forgeAFK.V), cache.DNSM.forgeAFK.N
                      / cache.DNSM.forgeAFK.n))
                    save.ForgeIntervalProgress[floor(cache.DNSM.forgeAFK.i)] += 4
                        * ForgeSpeeed(cache.DNSM.forgeAFK.i)
                        * (t - cache.DNSM.forgeAFK.Q2)
```

**Uses:** `FoodBonuses`, `ForgeEtcDetails`, `ForgeInterval`, `ForgeSpeeed`, `ForgeStats`, `removeitems`  
**Reads:** `DNSM`, `ForgeIntervalProgress`, `ForgeItemOrder`, `ForgeItemQuantity`, `ItemDefinitionsGET`, `Lab`, `PixelHelperActor`  

**Engine residue:** `engine-behavior`

### Pets

**Inputs:** `t`

```python
save.PixelHelperActor[22].ActorEvents_548._GenINFO[35] += t
return save.PixelHelperActor[22].ActorEvents_548._GenINFO[35]
```

**Reads:** `PixelHelperActor`  

**Engine residue:** `engine-behavior`
