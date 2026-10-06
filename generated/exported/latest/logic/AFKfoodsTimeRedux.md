# AFKfoodsTimeRedux

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [AFKfoodsTimeRedux](#afkfoodstimeredux)

---

### AFKfoodsTimeRedux

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e` (read, then reused as a counter), `t`

```python
i = cache.DNSM
i.AFKfoodTimes = []
cache.DNSM.AFKfoodTimesFINAL = []
cache.DNSM.AFKfoodTimesDum = []
s = []
i = cache.DNSM
cache.DNSM.AFKfoodTimesDum2 = s
cache.DNSM.AFKfoodTimesDum3 = 0
cache.DNSM.AFKfoodTimesSortDN = 0
cache.DNSM.AFKfoodTimesSortDN2 = 0
cache.DNSM.AFKfoodTimesSortDN3 = 0
if "RerollDontRecalcFoodCoeff" == save.DummyText3:
    cache.DNSM.AFKfoodTimesSortDN4 = 0
else:
    cache.DNSM.AFKfoodTimesSortDN4 = 1
cache.DNSM.AFKfoodTimesSortDNreturn = 0
s = []
i = cache.DNSM
cache.DNSM.AFKfoodConsumeWARNING = s
cache.DNSM.AFKfooddmgperHrLeftDN = 0
for o in range(floor(save.FoodSlotsOwned)):
    cache.DNSM.AFKfoodTimesDum2 = []
    i = save.ItemDefinitionsGET
    s = str(save.EquipmentOrder[2][o])
    save.DummyMap = i[s]
    if save.DummyMap.Trigger == -1 and "Fighting" == e:
        cache.DNSM.AFKfoodTimesDum2.push(
            3600
            / max(HourlyKillRate("Fighting"), 1)
            * (
                1
                / max(
                    save.DummyMap.Cooldown / 100
                    * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                    * FoodBonuses(
                        save.DummyMap.Effect + "CooldownBonus"
                    ), 0.001
                )
            )
            * save.EquipmentQuantity[2][o]
        )
        cache.DNSM.AFKfoodTimesDum2.push(o)
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
    elif save.DummyMap.Trigger == -2
        and "Choppin" != e
        and "Mining" != e
        and "Fishing" != e
        and "Catching" != e
        and "FillerZ" != e:
        cache.DNSM.AFKfoodTimesDum2.push(
            3600
            / max(HourlyKillRate(e), 1)
            * (
                1
                / max(
                    save.DummyMap.Cooldown / 100
                    * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                    * FoodBonuses(
                        save.DummyMap.Effect + "CooldownBonus"
                    ), 0.001
                )
            )
            * save.EquipmentQuantity[2][o]
        )
        cache.DNSM.AFKfoodTimesDum2.push(o)
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
    elif save.DummyMap.Trigger == -3:
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimesDum2.push(o)
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
    elif save.DummyMap.Trigger >= -23 and save.DummyMap.Trigger <= -4:
        if save.DummyMap.Trigger == -4 and "Mining" == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats("MiningSpeed") + 0.4)
                * (
                    1
                    / max(
                        save.DummyMap.Cooldown / 100
                        * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                        * FoodBonuses(
                            save.DummyMap.Effect + "CooldownBonus"
                        ), 0.001
                    )
                )
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -6 and "Choppin" == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats("ChoppinSpeed") + 0.4)
                * (
                    1
                    / max(
                        save.DummyMap.Cooldown / 100
                        * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                        * FoodBonuses(
                            save.DummyMap.Effect + "CooldownBonus"
                        ), 0.001
                    )
                )
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -7 and "Fishing" == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats("FishingSpeed") + 0.4)
                * (
                    1
                    / max(
                        save.DummyMap.Cooldown / 100
                        * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                        * FoodBonuses(
                            save.DummyMap.Effect + "CooldownBonus"
                        ), 0.001
                    )
                )
                * save.EquipmentQuantity[2][o]
            )
        elif save.DummyMap.Trigger == -8 and "Catching" == e:
            cache.DNSM.AFKfoodTimesDum2.push(
                (SkillStats("CatchingSpeed") + 0.4)
                * (
                    1
                    / max(
                        save.DummyMap.Cooldown / 100
                        * ((100 - ArbitraryCode("FoodNOTconsume")) / 100)
                        * FoodBonuses(
                            save.DummyMap.Effect + "CooldownBonus"
                        ), 0.001
                    )
                )
                * save.EquipmentQuantity[2][o]
            )
        else:
            cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimesDum2.push(o)
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
    elif save.DummyMap.Trigger > 0 and ("Fighting" == e or "Fishing" == e):
        if "Fighting" == e:
            m = cache.DNSM
            i = save.MonsterDefinitionsGET
            s = save.MapMonstersList[0].ActorEvents_1._MonsterType
            m.AFKfooddmgperHrLeftDN = t
                * (
                    MonsterDamage(i[s].Damages[0])
                    * CustomLists.MapDetails[floor(save.CurrentMap)][1][2] / 3600
                )
        elif "Fishing" == e:
            i = cache.DNSM
            s = save.MonsterDefinitionsGET
            s = t
                * (
                    MonsterDamage(s[save.MapMonstersList[0].ActorEvents_1._MonsterType].Damages[0])
                    * CustomLists.MapDetails[floor(save.CurrentMap)][1][2] / 3600
                )
            i.AFKfooddmgperHrLeftDN = s
        if cache.DNSM.AFKfooddmgperHrLeftDN > 0:
            cache.DNSM.AFKfoodTimesDum2.push(
                save.DummyMap.Cooldown
                * FoodBonuses(
                    save.DummyMap.Effect + "CooldownBonus"
                )
                * save.EquipmentQuantity[2][o]
            )
            cache.DNSM.AFKfoodTimesDum2.push(o)
            cache.DNSM.AFKfoodTimesDum2.push(min(round(cache.DNSM.AFKfooddmgperHrLeftDN
              / min(save.DummyMap.Amount * FoodBonuses(save.DummyMap.Effect + "EffectBonus"), PlayerHPmax())), min(t
              / max(save.DummyMap.Cooldown * FoodBonuses(save.DummyMap.Effect + "CooldownBonus"), 1), save.EquipmentQuantity[2][o])))
            cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
            s = cache.DNSM
            s.AFKfooddmgperHrLeftDN = cache.DNSM.AFKfooddmgperHrLeftDN - min(
                t
                / max(
                    save.DummyMap.Cooldown
                    * FoodBonuses(
                        save.DummyMap.Effect + "CooldownBonus"
                    ), 1
                ),
                save.EquipmentQuantity[2][o]
            )
                * save.DummyMap.Amount
                * FoodBonuses(
                    save.DummyMap.Effect + "EffectBonus"
                )
        else:
            cache.DNSM.AFKfoodTimesDum2.push(-1)
            cache.DNSM.AFKfoodTimesDum2.push(o)
            cache.DNSM.AFKfoodTimesDum2.push(0)
            cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
    else:
        cache.DNSM.AFKfoodTimesDum2.push(-1)
        cache.DNSM.AFKfoodTimesDum2.push(o)
        cache.DNSM.AFKfoodTimesDum2.push(0)
        cache.DNSM.AFKfoodTimes.push(cache.DNSM.AFKfoodTimesDum2)
s = []
i = cache.DNSM
cache.DNSM.AFKfoodTimesDum = s
temp = len(cache.DNSM.AFKfoodTimes)
for o in range(temp):
    if cache.DNSM.AFKfoodTimes[o][0] > 0:
        cache.DNSM.AFKfoodTimesDum.push(cache.DNSM.AFKfoodTimes[o])
i = cache.DNSM
s = cache.DNSM.AFKfoodTimesDum
i.AFKfoodTimes = s
r = 0
while r < 20:
    r += 1
    temp = 0
    while temp < len(cache.DNSM.AFKfoodTimes):
        e = temp
        temp += 1
        if e == 0 or cache.DNSM.AFKfoodTimes[e][0] < cache.DNSM.AFKfoodTimesSortDN:
            cache.DNSM.AFKfoodTimesSortDN2 = e
            i = cache.DNSM
            i.AFKfoodTimesSortDN = cache.DNSM.AFKfoodTimes[e][0]
            i = cache.DNSM
            i.AFKfoodTimesSortDum3 = cache.DNSM.AFKfoodTimes[e]
        if e + 1 == len(cache.DNSM.AFKfoodTimes):
            cache.DNSM.AFKfoodTimesFINAL.push(cache.DNSM.AFKfoodTimesSortDum3)
            cache.DNSM.AFKfoodTimes.splice(
                floor(cache.DNSM.AFKfoodTimesSortDN2), 1
            )
cache.DNSM.AFKfoodConsumeWARNING.push(
    t / 3600
    * HourlyKillRate("Fighting")
    * (HourlyKillRate("SurvivabilityPCT") / 100)
)
if len(cache.DNSM.AFKfoodTimesFINAL) > 0:
    for index in range(len(cache.DNSM.AFKfoodTimesFINAL)):
        if not (t > cache.DNSM.AFKfoodTimesFINAL[index][0]):
            if index == 0:
                i = cache.DNSM
                i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn
                  + t / 3600
                    * HourlyKillRate("Fighting")
                    * (HourlyKillRate("SurvivabilityPCT") / 100)
            else:
                s = cache.DNSM
                s.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + (
                    t
                    - cache.DNSM.AFKfoodTimesFINAL[index - 1][0]
                ) / 3600
                    * HourlyKillRate("Fighting")
                    * (HourlyKillRate("SurvivabilityPCT") / 100)
            if cache.DNSM.AFKfoodTimesFINAL[index][2] != -1:
                if cache.DNSM.AFKfoodTimesSortDN4 == 1:
                    save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = round(max(save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])]
                      - cache.DNSM.AFKfoodTimesFINAL[index][2], (cache.DNSM.AFKfoodTimesFINAL[index][0] - t)
                      / cache.DNSM.AFKfoodTimesFINAL[index][0]
                      * save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])]))
            elif cache.DNSM.AFKfoodTimesSortDN4 == 1:
                save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = round((cache.DNSM.AFKfoodTimesFINAL[index][0]
                  - t) / cache.DNSM.AFKfoodTimesFINAL[index][0]
                  * save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])])
            break
        if index == 0:
            i = cache.DNSM
            i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn
              + cache.DNSM.AFKfoodTimesFINAL[index][0]
              / 3600
                * HourlyKillRate("Fighting")
                * (HourlyKillRate("SurvivabilityPCT") / 100)
        else:
            i = cache.DNSM
            i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + (
                cache.DNSM.AFKfoodTimesFINAL[index][0]
                - cache.DNSM.AFKfoodTimesFINAL[index - 1][0]
            ) / 3600
                * HourlyKillRate("Fighting")
                * (HourlyKillRate("SurvivabilityPCT") / 100)
        if save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] <= cache.DNSM.AFKfoodTimesFINAL[index][2]
            or cache.DNSM.AFKfoodTimesFINAL[index][2] == -1:
            if cache.DNSM.AFKfoodTimesSortDN4 == 1:
                save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = 0
                if save.Lab[16][1] == 1:
                    m = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                    e = m[str(save.EquipmentOrder[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])])] > 0
                else:
                    e = false
                if e:
                    e = save.EquipmentQuantity[2]
                    m = floor(cache.DNSM.AFKfoodTimesFINAL[index][1])
                    i = save.PixelHelperActor[5].ActorEvents_232._JustStorageOWNED
                    e[m] = min(MaxCapacity("cFood"), i[str(save.EquipmentOrder[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])])])
                    removeitems(
                        str(save.EquipmentOrder[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])]),
                        save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])], "Storage"
                    )
                else:
                    save.EquipmentOrder[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = "Blank"
        elif cache.DNSM.AFKfoodTimesSortDN4 == 1:
            save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])] = round(save.EquipmentQuantity[2][floor(cache.DNSM.AFKfoodTimesFINAL[index][1])]
              - cache.DNSM.AFKfoodTimesFINAL[index][2])
    if t > cache.DNSM.AFKfoodTimesFINAL[round(len(cache.DNSM.AFKfoodTimesFINAL) - 1)][0]:
        i = cache.DNSM
        i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + (
            t
            - cache.DNSM.AFKfoodTimesFINAL[round(len(cache.DNSM.AFKfoodTimesFINAL)
              - 1)][0]
        ) / 3600
            * HourlyKillRate("Fighting")
            * (HourlyKillRate("SurvivabilityPCT") / 100)
else:
    i = cache.DNSM
    i.AFKfoodTimesSortDNreturn = cache.DNSM.AFKfoodTimesSortDNreturn + t / 3600
        * HourlyKillRate("Fighting")
        * (HourlyKillRate("SurvivabilityPCT") / 100)
cache.DNSM.AFKfoodConsumeWARNING.push(cache.DNSM.AFKfoodTimesSortDNreturn)
return cache.DNSM.AFKfoodTimesSortDNreturn
```

**Uses:** `ArbitraryCode`, `FoodBonuses`, `HourlyKillRate`, `MaxCapacity`, `MonsterDamage`, `PlayerHPmax`, `SkillStats`, `push`, `removeitems`, `splice`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DummyMap`, `DummyText3`, `EquipmentOrder`, `EquipmentQuantity`, `FoodSlotsOwned`, `ItemDefinitionsGET`, `Lab`, `MapMonstersList`, `MonsterDefinitionsGET`, `PixelHelperActor`  

**Follows on to:** [CatchingSpeed](SkillStats.md#catchingspeed), [ChoppinSpeed](SkillStats.md#choppinspeed), [Fighting](HourlyKillRate.md#fighting), [FishingSpeed](SkillStats.md#fishingspeed), [FoodNOTconsume](ArbitraryCode.md#foodnotconsume), [MiningSpeed](SkillStats.md#miningspeed), [SurvivabilityPCT](HourlyKillRate.md#survivabilitypct), [cFood](MaxCapacity.md#cfood)

**Engine residue:** `engine-behavior`, `uncounted-loop`
