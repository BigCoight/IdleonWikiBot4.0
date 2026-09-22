# GiveItem

1 rule, rewritten from the game bundle.

[← index](README.md)

## Contents

- [GiveItem](#giveitem)

---

### GiveItem

**The whole function.** It dispatches on no key, so all of it is one rule and every argument is an input.

**Inputs:** `e`, `t` (read, then reused as a counter)

```python
if "Experience" == e.substring(0, 10):
    giveEXP(
        e.substring(10, len(e)), t
        * ArbitraryCode("QuestEXP")
    )
else:
    Engine.engine.gameAttributes.dummyDamageDealt = t
    if not ("SmithingRecipes" not in save.dummyDisplayPopup
        and "TalentBook" not in save.dummyDisplayPopup):
        Engine.engine.gameAttributes.dummyDamageDealt = 1
    i = Engine.engine
    i.gameAttributes.dummyDisplayPopup = str(save.ItemDefinitionsGET[e].displayName)
    if "YESputInChest8910nocap" != save.DummyText2:
        createRecycledActor(
            getActorType(34), 8, 457, 0
        )
    if "COIN" == e:
        i = Engine.engine
        i.gameAttributes.Money = save.Money + t
    elif "Obol" == e.substring(0, 4):
        Engine.engine.gameAttributes.dummyDamageDealt = 1
        if "aObolCircle" == save.ItemDefinitionsGET[e].typeGen:
            Engine.engine.gameAttributes.DummyNumber2 = 0
        elif "aObolSquare" == save.ItemDefinitionsGET[e].typeGen:
            Engine.engine.gameAttributes.DummyNumber2 = 1
        elif "aObolHexagon" == save.ItemDefinitionsGET[e].typeGen:
            Engine.engine.gameAttributes.DummyNumber2 = 2
        else:
            Engine.engine.gameAttributes.DummyNumber2 = 3
        i = Engine.engine
        i.gameAttributes.dummyDisplayPopup = str(save.ItemDefinitionsGET[e].displayName)
        for index in range(floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)])):
            if "Blank" == save.ObolInventoryOrder[floor(save.DummyNumber2)][index]:
                save.ObolInventoryOrder[floor(save.DummyNumber2)][index] = e
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].Speed = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].Reach = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].Weapon_Power = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].STR = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].AGI = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].WIS = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].LUK = 0
                save.ObolInventoryMap[floor(save.DummyNumber2)][index].Defence = 0
                if "0" != save.ItemDefinitionsGET[e].UQ1txt:
                    save.ObolInventoryMap[floor(save.DummyNumber2)][index].UQ1txt = 0
                if "0" != save.ItemDefinitionsGET[e].UQ2txt:
                    save.ObolInventoryMap[floor(save.DummyNumber2)][index].UQ2txt = 0
                break
    else:
        temp = cache.DNSM
        temp.ItemGiverMaxCap = MaxCapacity(str(save.ItemDefinitionsGET[e].typeGen))
        cache.DNSM.ItemGiverAmount = t
        temp = cache.DNSM
        temp.ItemGiverDT22 = save.DummyText2
        if "YESputInChest8910" == save.DummyText2
            or "YESputInChest8910nocap" == save.DummyText2
            or save.PixelHelperActor[5].ActorEvents_232._GenINFO[41] == 0
            and save.MenuType2 == 21:
            for index2 in range(floor(save.ChestSlotsOwned)):
                if save.ChestOrder[index2] == e
                    and (save.ChestQuantity[index2] < cache.DNSM.ItemGiverMaxCap or "YESputInChest8910nocap" == cache.DNSM.ItemGiverDT22)
                    and cache.DNSM.ItemGiverMaxCap > 0:
                    if not (cache.DNSM.ItemGiverAmount + save.ChestQuantity[index2] > cache.DNSM.ItemGiverMaxCap
                        and "YESputInChest8910nocap" != cache.DNSM.ItemGiverDT22):
                        save.ChestQuantity[index2] = min(2000000000, save.ChestQuantity[index2]
                          + cache.DNSM.ItemGiverAmount)
                        cache.DNSM.ItemGiverAmount = 0
                        break
                    temp = cache.DNSM
                    temp.ItemGiverAmount = cache.DNSM.ItemGiverAmount - (
                        cache.DNSM.ItemGiverMaxCap
                        - save.ChestQuantity[index2]
                    )
                    save.ChestQuantity[index2] = cache.DNSM.ItemGiverMaxCap
                if index2 == save.ChestSlotsOwned - 1
                    and cache.DNSM.ItemGiverAmount > 0:
                    for index3 in range(floor(save.ChestSlotsOwned)):
                        if "Blank" == save.ChestOrder[index3]:
                            save.ChestOrder[index3] = e
                            if "a" == str(save.ItemDefinitionsGET[e].typeGen).charAt(0):
                                if "SmithingRecipes" in e:
                                    o = save.ChestMap[index3]
                                    o.Speed = round(e.charAt(15) - 1)
                                    o = save.ChestMap[index3]
                                    o.Reach = cache.DNSM.ItemGiverAmount
                                    cache.DNSM.ItemGiverAmount = 1
                                elif "TalentBook" in e:
                                    o = cache.DNSM
                                    o.ItemGiverAmountDUMMY = str(cache.DNSM.ItemGiverAmount)
                                    o = save.ChestMap[index3]
                                    o.Speed = CustomLists.TalentOrder[floor(str(cache.DNSM.ItemGiverAmountDUMMY).substring(1, floor(str(cache.DNSM.ItemGiverAmountDUMMY).charAt(0)
                                      + 1)))]
                                    o = save.ChestMap[index3]
                                    o.Reach = str(cache.DNSM.ItemGiverAmountDUMMY).substring(floor(str(cache.DNSM.ItemGiverAmountDUMMY).charAt(0)
                                      + 1), len(str(cache.DNSM.ItemGiverAmountDUMMY))
                                      + 1)
                                    cache.DNSM.ItemGiverAmount = 1
                                else:
                                    save.ChestMap[index3].Speed = 0
                                    save.ChestMap[index3].Reach = 0
                                    save.ChestMap[index3].Weapon_Power = 0
                                    save.ChestMap[index3].STR = 0
                                    save.ChestMap[index3].AGI = 0
                                    save.ChestMap[index3].WIS = 0
                                    save.ChestMap[index3].LUK = 0
                                    save.ChestMap[index3].Defence = 0
                                    if "0" != save.ItemDefinitionsGET[e].UQ1txt:
                                        save.ChestMap[index3].UQ1txt = 0
                                    if "0" != save.ItemDefinitionsGET[e].UQ2txt:
                                        save.ChestMap[index3].UQ2txt = 0
                            if "YESputInChest8910nocap" == cache.DNSM.ItemGiverDT22:
                                save.ChestQuantity[index3] = cache.DNSM.ItemGiverAmount
                                cache.DNSM.ItemGiverAmount = 0
                                break
                            if not (cache.DNSM.ItemGiverAmount > cache.DNSM.ItemGiverMaxCap):
                                save.ChestQuantity[index3] = cache.DNSM.ItemGiverAmount
                                cache.DNSM.ItemGiverAmount = 0
                                break
                            o = cache.DNSM
                            o.ItemGiverAmount = cache.DNSM.ItemGiverAmount
                              - cache.DNSM.ItemGiverMaxCap
                            save.ChestQuantity[index3] = cache.DNSM.ItemGiverMaxCap
        else:
            for index4 in range(floor(save.InventorySlotsOwned)):
                if save.InventoryOrder[index4] == e
                    and save.ItemQuantity[index4] < cache.DNSM.ItemGiverMaxCap
                    and cache.DNSM.ItemGiverMaxCap > 0:
                    if not (cache.DNSM.ItemGiverAmount + save.ItemQuantity[index4] > cache.DNSM.ItemGiverMaxCap):
                        save.ItemQuantity[index4] += cache.DNSM.ItemGiverAmount
                        cache.DNSM.ItemGiverAmount = 0
                        break
                    temp = cache.DNSM
                    temp.ItemGiverAmount = cache.DNSM.ItemGiverAmount - (
                        cache.DNSM.ItemGiverMaxCap
                        - save.ItemQuantity[index4]
                    )
                    save.ItemQuantity[index4] = cache.DNSM.ItemGiverMaxCap
                if index4 == save.InventorySlotsOwned - 1
                    and cache.DNSM.ItemGiverAmount > 0:
                    for index5 in range(floor(save.InventorySlotsOwned)):
                        if "Blank" == save.InventoryOrder[index5]:
                            save.InventoryOrder[index5] = e
                            if "a" == str(save.ItemDefinitionsGET[e].typeGen).charAt(0):
                                if "SmithingRecipes" in e:
                                    o = save.ItemMap[index5]
                                    o.Speed = round(e.charAt(15) - 1)
                                    o = save.ItemMap[index5]
                                    o.Reach = cache.DNSM.ItemGiverAmount
                                    cache.DNSM.ItemGiverAmount = 1
                                elif "TalentBook" in e:
                                    o = cache.DNSM
                                    o.ItemGiverAmountDUMMY = str(cache.DNSM.ItemGiverAmount)
                                    o = save.ItemMap[index5]
                                    o.Speed = CustomLists.TalentOrder[floor(str(cache.DNSM.ItemGiverAmountDUMMY).substring(1, floor(str(cache.DNSM.ItemGiverAmountDUMMY).charAt(0)
                                      + 1)))]
                                    o = save.ItemMap[index5]
                                    o.Reach = str(cache.DNSM.ItemGiverAmountDUMMY).substring(floor(str(cache.DNSM.ItemGiverAmountDUMMY).charAt(0)
                                      + 1), len(str(cache.DNSM.ItemGiverAmountDUMMY))
                                      + 1)
                                    cache.DNSM.ItemGiverAmount = 1
                                else:
                                    save.ItemMap[index5].Speed = 0
                                    save.ItemMap[index5].Reach = 0
                                    save.ItemMap[index5].Weapon_Power = 0
                                    save.ItemMap[index5].STR = 0
                                    save.ItemMap[index5].AGI = 0
                                    save.ItemMap[index5].WIS = 0
                                    save.ItemMap[index5].LUK = 0
                                    save.ItemMap[index5].Defence = 0
                                    if "0" != save.ItemDefinitionsGET[e].UQ1txt:
                                        save.ItemMap[index5].UQ1txt = 0
                                    if "0" != save.ItemDefinitionsGET[e].UQ2txt:
                                        save.ItemMap[index5].UQ2txt = 0
                                    if "EquipmentKeychain" in e:
                                        o = save.ItemMap[index5]
                                        o.UQ1txt = str(save.PixelHelperActor[9].ActorEvents_498._GenINFO[85][1])
                                        o = save.ItemMap[index5]
                                        o.UQ1val = save.PixelHelperActor[9].ActorEvents_498._GenINFO[85][2]
                                        o = save.ItemMap[index5]
                                        o.UQ2txt = str(save.PixelHelperActor[9].ActorEvents_498._GenINFO[85][3])
                                        o = save.ItemMap[index5]
                                        o.UQ2val = save.PixelHelperActor[9].ActorEvents_498._GenINFO[85][4]
                            if not (cache.DNSM.ItemGiverAmount > cache.DNSM.ItemGiverMaxCap):
                                save.ItemQuantity[index5] = cache.DNSM.ItemGiverAmount
                                cache.DNSM.ItemGiverAmount = 0
                                break
                            o = cache.DNSM
                            o.ItemGiverAmount = cache.DNSM.ItemGiverAmount
                              - cache.DNSM.ItemGiverMaxCap
                            save.ItemQuantity[index5] = cache.DNSM.ItemGiverMaxCap
return "ok"
```

**Uses:** `ArbitraryCode`, `MaxCapacity`, `charAt`, `giveEXP`, `substring`  
**Reads:** `ChestMap`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CustomLists`, `DummyNumber2`, `DummyNumbersStatManager`, `DummyText2`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType2`, `Money`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `PixelHelperActor`, `dummyDisplayPopup`  

**Follows on to:** [QuestEXP](ArbitraryCode.md#questexp)

**Engine residue:** `engine-behavior`, `engine-namespace`
