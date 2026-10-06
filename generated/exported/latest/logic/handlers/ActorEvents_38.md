# ActorEvents_38

9 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_EquipmentMove](#_customevent_equipmentmove)
- [_event_Drawing](#_event_drawing)
- [_event_InvItem4custom](#_event_invitem4custom)
- [_event_InvItem5custom](#_event_invitem5custom)
- [_event_InvItem6custom](#_event_invitem6custom)
- [_event_InventoryItem](#_event_inventoryitem)
- [_event_InventoryItem2](#_event_inventoryitem2)
- [_event_OBOLInventoryItem](#_event_obolinventoryitem)
- [_event_OBOLequippedItem](#_event_obolequippeditem)

---

### _customEvent_EquipmentMove

**Tables:** `EquipmentTypeReq[*][*]`

```python
if "InvToEquip" in this._TRIGGERtext:
    if this._dummynumber2 == 0 and "InvToEquipNorm" == this._TRIGGERtext:
        this._dummynumber = round(this._dummynumber + 8 * save.OptionsList[19])
    e = save.PlayerMoveMaps[0]
    if e[str(save.UserInfo[0])] != 2 or this._dummynumber2 == 2 or save.Lv0[0] < 10:
        if save.FoodSlotsOwned > this._dummynumber or this._dummynumber2 != 2:
            if save.ItemMap[floor(this._ItemDragID)].Premiumified == 1:
                this._DummyText3 = "aHelmetMTX"
            else:
                e = save.ItemDefinitionsGET
                this._DummyText3 = str(e[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen)
            if CustomLists.EquipmentTypeReq[floor(this._dummynumber2)][floor(this._dummynumber)] == this._DummyText3:
                this._dummynumber3 = 2
                if this._dummynumber2 != 2:
                    this._TRIGGERtext = str(save.InventoryOrder[floor(this._ItemDragID)])
                    this._customEvent_LevelReq()
                else:
                    this._dummynumber3 = 1
                if this._dummynumber3 == 1:
                    if not (save.FoodCooldowns[floor(this._dummynumber)] != 0
                        and this._dummynumber2 == 2):
                        this._DummyText = str(save.EquipmentOrder[floor(this._dummynumber2)][floor(this._dummynumber)])
                        this._DummyMap = save.EquipmentMap[floor(this._dummynumber2)][floor(this._dummynumber)]
                        this._DummyNumber = if "Blank" != this._DummyText then save.EquipmentQuantity[floor(this._dummynumber2)][floor(this._dummynumber)] else 0
                        if save.InventoryOrder[floor(this._ItemDragID)] == this._DummyText
                            and this._dummynumber2 == 2:
                            if save.ItemQuantity[floor(this._ItemDragID)] <= this._MaxCap:
                                save.EquipmentOrder[floor(this._dummynumber2)][floor(this._dummynumber)] = save.InventoryOrder[floor(this._ItemDragID)]
                                save.EquipmentQuantity[floor(this._dummynumber2)][floor(this._dummynumber)] = min(this._MaxCap, this._DummyNumber
                                  + save.ItemQuantity[floor(this._ItemDragID)])
                                save.InventoryOrder[floor(this._ItemDragID)] = this._DummyText
                                save.ItemQuantity[floor(this._ItemDragID)] -= (save.EquipmentQuantity[floor(this._dummynumber2)][floor(this._dummynumber)]
                                  - this._DummyNumber)
                                if save.ItemQuantity[floor(this._ItemDragID)] == 0:
                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                if save.EquipmentQuantity[floor(this._dummynumber2)][floor(this._dummynumber)] == 0:
                                    save.EquipmentOrder[floor(this._dummynumber2)][floor(this._dummynumber)] = "Blank"
                        elif save.InventoryOrder[floor(this._ItemDragID)] not in save.EquipmentOrder[2]
                            and this._dummynumber2 == 2
                            or this._dummynumber2 != 2:
                            save.EquipmentOrder[floor(this._dummynumber2)][floor(this._dummynumber)] = save.InventoryOrder[floor(this._ItemDragID)]
                            save.EquipmentQuantity[floor(this._dummynumber2)][floor(this._dummynumber)] = save.ItemQuantity[floor(this._ItemDragID)]
                            save.EquipmentMap[floor(this._dummynumber2)][floor(this._dummynumber)] = save.ItemMap[floor(this._ItemDragID)]
                            save.InventoryOrder[floor(this._ItemDragID)] = this._DummyText
                            save.ItemQuantity[floor(this._ItemDragID)] = this._DummyNumber
                            save.ItemMap[floor(this._ItemDragID)] = this._DummyMap
                            PlaySound("aEquipped")
                            if save.QuestComplete.Scripticus4 == 0
                                and "EquipmentPunching1" == save.EquipmentOrder[0][1]:
                                save.QuestStatus.Scripticus4[1] = 1
                        else:
                            save.PopupType = 106
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                elif this._dummynumber3 == 2:
                    save.PopupType = 134
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
    else:
        save.PopupType = 110
        createRecycledActor(
            getActorType(40),
            getMouseX(),
            getMouseY(), 0
        )
    save.DummyNumber3 = TotalStats("calcEtcBonuses")
elif "EquipToInv" == this._TRIGGERtext
    and (this._DummyText = str(save.InventoryOrder[floor(this._dummynumber)]), this._DummyMap = save.ItemMap[floor(this._dummynumber)], if "Blank" != save.InventoryOrder[floor(this._dummynumber)] then (this._DummyNumber = save.ItemQuantity[floor(this._dummynumber)]) else (this._DummyNumber = 0), "LockedInvSpace" != save.InventoryOrder[floor(this._dummynumber)]):
    e = save.PlayerMoveMaps[0]
    if e[str(save.UserInfo[0])] != 2 or floor(this._ItemDragID / 100) == 2:
        if (save.InventoryOrder[floor(this._dummynumber)] in save.EquipmentOrder[2] and "Blank" != save.InventoryOrder[floor(this._dummynumber)] or floor(this._ItemDragID / 100) != 2)
            and floor(this._ItemDragID / 100) == 2:
            save.PopupType = 106
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX(),
                getMouseY(), 0
            )
        elif save.PixelHelperActor[0].ActorEvents_29._MenuType2TabPage == 2
            and save.InventoryOrder[floor(this._dummynumber)] == str(save.EquipmentOrder[floor(this._ItemDragID / 100)][floor(this._ItemDragID - 100 * floor(this._ItemDragID / 100))]):
            save.InventoryOrder[floor(this._dummynumber)] = str(save.EquipmentOrder[floor(this._ItemDragID
              / 100)][floor(this._ItemDragID
              - 100 * floor(this._ItemDragID / 100))])
            save.ItemQuantity[floor(this._dummynumber)] = min(this._MaxCap, this._DummyNumber
              + save.EquipmentQuantity[floor(this._ItemDragID
              / 100)][floor(this._ItemDragID
              - 100 * floor(this._ItemDragID / 100))])
            save.EquipmentOrder[floor(this._ItemDragID
              / 100)][floor(this._ItemDragID
              - 100 * floor(this._ItemDragID
              / 100))] = save.InventoryOrder[floor(this._dummynumber)]
            save.EquipmentQuantity[floor(this._ItemDragID
              / 100)][floor(this._ItemDragID
              - 100 * floor(this._ItemDragID
              / 100))] -= (save.ItemQuantity[floor(this._dummynumber)]
              - this._DummyNumber)
            if save.EquipmentQuantity[floor(this._ItemDragID / 100)][floor(this._ItemDragID - 100 * floor(this._ItemDragID / 100))] == 0:
                save.EquipmentOrder[floor(this._ItemDragID
                  / 100)][floor(this._ItemDragID
                  - 100 * floor(this._ItemDragID / 100))] = "Blank"
            if save.ItemQuantity[floor(this._dummynumber)] == 0:
                save.InventoryOrder[floor(this._dummynumber)] = "Blank"
        else:
            this._DummyText3 = str(save.ItemDefinitionsGET[this._DummyText].typeGen)
            if save.ItemMap[floor(this._dummynumber)].Premiumified == 1:
                this._DummyText3 = "aHelmetMTX"
            if "Blank" == save.InventoryOrder[floor(this._dummynumber)]
                or (str(RunCodeOfType("YourClass")) == save.ItemDefinitionsGET[this._DummyText].Class or "ALL" == save.ItemDefinitionsGET[this._DummyText].Class)
                and CustomLists.EquipmentTypeReq[floor(this._ItemDragID / 100)][floor(this._ItemDragID - 100 * floor(this._ItemDragID / 100))] == this._DummyText3:
                e = save.PlayerMoveMaps[0]
                if e[str(save.UserInfo[0])] != 2:
                    this._dummynumber3 = 2
                    this._TRIGGERtext = this._DummyText
                    this._customEvent_LevelReq()
                else:
                    this._dummynumber3 = 1
                if this._dummynumber3 == 1:
                    if "Blank" == save.InventoryOrder[floor(this._dummynumber)]:
                        PlaySound("aUnequip")
                    else:
                        PlaySound("aEquipped")
                    save.InventoryOrder[floor(this._dummynumber)] = str(save.EquipmentOrder[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))])
                    save.ItemQuantity[floor(this._dummynumber)] = save.EquipmentQuantity[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))]
                    save.ItemMap[floor(this._dummynumber)] = save.EquipmentMap[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))]
                    save.EquipmentOrder[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))] = this._DummyText
                    save.EquipmentQuantity[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))] = this._DummyNumber
                    save.EquipmentMap[floor(this._ItemDragID
                      / 100)][floor(this._ItemDragID
                      - 100 * floor(this._ItemDragID / 100))] = this._DummyMap
                else:
                    save.PopupType = 134
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
    else:
        save.PopupType = 110
        createRecycledActor(
            getActorType(40),
            getMouseX(),
            getMouseY(), 0
        )
```

**Uses:** `PlaySound`, `RunCodeOfType`, `TotalStats`, `_customEvent_LevelReq`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyNumber3`, `EquipmentMap`, `EquipmentOrder`, `EquipmentQuantity`, `FoodCooldowns`, `FoodSlotsOwned`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `Lv0`, `OptionsList`, `PixelHelperActor`, `PlayerMoveMaps`, `PopupType`, `QuestComplete`, `QuestStatus`, `UserInfo`  

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `EquipmentBonusMISC[*][*]`, `PlayerInfoStatsLANG[*][10]`, `PlayerInfoStatsLANG[*][3]`, `PlayerInfoStatsLANG[*][4]`, `PlayerInfoStatsLANG[*][5]`, `PlayerInfoStatsLANG[*][6]`, `SpeedNames[*]`

```python
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[this._ItemToDisplayStats]
if this.wrapper.enabled:
    if (this._PixelType in (6, 6.1, 6.01, 6.02)) and Language() >= 2:
        graphics.setFont(LANGUAGEfont())
        this._dummynumber2 = 0
        this._dummynumber3 = 0
        for index in range(len(this._DummyList)):
            if index == 0:
                graphics.drawString(
                    str(this._DummyList[index]),
                    round(117 - graphics.font.getTextWidth(str(this._DummyList[index]))
                      / Engine.SCALE / 2), 10
                )
            else:
                this._dummynumber2 = this._dummynumber3
                this._dummynumber3 += len(str(this._DummyList[index]))
                if this._AsiaNPCdn < this._dummynumber3:
                    graphics.drawString(str(this._DummyList[index]).substring(0, floor(max(1, this._AsiaNPCdn - this._dummynumber2))), 11, 27
                      + 16 * (index - 1))
                    break
                graphics.drawString(str(this._DummyList[index]), 11, 27
                  + 16 * (index - 1))
    if this._PixelType == 5:
        r = save.ItemDefinitionsGET
        temp = save.ItemToDisplayStats
        if "GOLDEN_FOOD" == r[temp].Type:
            UnlockHint(0, 21)
        else:
            r = save.ItemDefinitionsGET
            if "dStone" == r[save.ItemToDisplayStats].typeGen:
                UnlockHint(0, 17)
            else:
                r = save.ItemDefinitionsGET
                if "dCurrency" == r[save.ItemToDisplayStats].typeGen:
                    UnlockHint(0, 22)
        graphics.setFont(getFont(33))
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        if "|" not in str(ItemDefinitionsGET_entry.displayName):
            if Language() >= 2 and len(str(ItemDefinitionsGET_entry.displayName)) > 9:
                graphics.drawString(str(ItemDefinitionsGET_entry.displayName).substring(0, 9), 86, 13)
                graphics.drawString(str(ItemDefinitionsGET_entry.displayName).substring(9, len(str(ItemDefinitionsGET_entry.displayName))), 86, 27)
            else:
                graphics.drawString(str(ItemDefinitionsGET_entry.displayName), 86, 13)
        else:
            graphics.drawString(str(str(ItemDefinitionsGET_entry.displayName).split("|")[0]), 86, 13)
            graphics.drawString(str(str(ItemDefinitionsGET_entry.displayName).split("|")[1]), 86, 27)
        if "aRecipe" != ItemDefinitionsGET_entry.typeGen:
            r = save.ItemDefinitionsGET
            if "aInventoryBag" != r[save.ItemToDisplayStats].typeGen:
                r = save.ItemDefinitionsGET
                o = "aStorageChest" == r[save.ItemToDisplayStats].typeGen
            else:
                o = true
        else:
            o = true
        if o:
            u = true
        else:
            r = save.ItemDefinitionsGET
            if "aCarryBag" != r[save.ItemToDisplayStats].typeGen:
                r = save.ItemDefinitionsGET
                if "aTalentBook" != r[save.ItemToDisplayStats].typeGen:
                    r = save.ItemDefinitionsGET
                    if "aStamp" != r[save.ItemToDisplayStats].typeGen:
                        r = save.ItemDefinitionsGET
                        u = "dStone" == r[save.ItemToDisplayStats].typeGen
                    else:
                        u = true
                else:
                    u = true
            else:
                u = true
        if u:
            if "aInventoryBag" != ItemDefinitionsGET_entry.typeGen:
                r = save.ItemDefinitionsGET
                u = "aCarryBag" == r[save.ItemToDisplayStats].typeGen
            else:
                u = true
            if u:
                graphics.setFont(getFont(75))
                graphics.drawString("Lv_Req;", 87, 72)
                r = save.ItemDefinitionsGET
                if "aCarryBag" == r[save.ItemToDisplayStats].typeGen:
                    r = save.ItemDefinitionsGET
                    this._dummynumber3 = r[save.ItemToDisplayStats].ID
                else:
                    r = save.ItemDefinitionsGET
                    this._dummynumber3 = r[save.ItemToDisplayStats].lvReqToEquip
                if save.Lv0[0] >= this._dummynumber3:
                    graphics.setFont(getFont(33))
                else:
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    str(this._dummynumber3),
                    round(
                        87
                        + getFont(75).getTextWidth("Lv_Req;") / Engine.SCALE
                    ), 71
                )
            this._StatYindex = 0
            graphics.setFont(getFont(75))
            for index2 in range(len(this._DummyList)):
                if str(this._DummyList[index2]).startswith("ZqXd"):
                    graphics.setFont(getFont(74))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index2]), "ZqXd", ""), 13, 106
                      + 18 * this._StatYindex)
                else:
                    if Language() >= 2 and "*" in str(this._DummyList[index2]):
                        graphics.setFont(LANGUAGEfont())
                    else:
                        graphics.setFont(getFont(75))
                    graphics.drawString(str(this._DummyList[index2]), 13, 103
                      + 18 * this._StatYindex
                      - 1)
                this._StatYindex += 1
            if "aTalentBook" == ItemDefinitionsGET_entry.typeGen:
                graphics.setFont(getFont(75))
                graphics.drawString("Class;", 87, 72)
                if str(RunCodeOfType("YourClass")) == ItemDefinitionsGET_entry.Class
                    or "ALL" == ItemDefinitionsGET_entry.Class:
                    graphics.setFont(getFont(33))
                else:
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    str(ItemDefinitionsGET_entry.Class),
                    round(
                        87
                        + getFont(75).getTextWidth("Class;") / Engine.SCALE
                    ), 71
                )
        else:
            if "a" == str(ItemDefinitionsGET_entry.typeGen).charAt(0):
                graphics.setFont(getFont(75))
                graphics.drawString("Class;", 87, 54)
                if str(RunCodeOfType("YourClass")) == ItemDefinitionsGET_entry.Class
                    or "ALL" == ItemDefinitionsGET_entry.Class:
                    graphics.setFont(getFont(33))
                else:
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    str(ItemDefinitionsGET_entry.Class),
                    round(
                        87
                        + getFont(75).getTextWidth("Class;") / Engine.SCALE
                    ), 53
                )
                graphics.setFont(getFont(33))
                graphics.setFont(getFont(75))
                graphics.drawString("Lv_Req;", 87, 72)
                graphics.setFont(getFont(6))
                r = save.ItemDefinitionsGET
                if "aPick" == r[save.ItemToDisplayStats].typeGen:
                    save.DummyNumber4 = 0
                    save.DummyNumber3 = 1
                else:
                    r = save.ItemDefinitionsGET
                    if "aHatchet" == r[save.ItemToDisplayStats].typeGen:
                        save.DummyNumber4 = 2
                        save.DummyNumber3 = 3
                    else:
                        r = save.ItemDefinitionsGET
                        if "aFishingRod" != r[save.ItemToDisplayStats].typeGen:
                            r = save.ItemDefinitionsGET
                            u = "aFishToolkit" == r[save.ItemToDisplayStats].typeGen
                        else:
                            u = true
                        if u:
                            save.DummyNumber4 = 3
                            save.DummyNumber3 = 4
                        else:
                            r = save.ItemDefinitionsGET
                            if "aBugNet" == r[save.ItemToDisplayStats].typeGen:
                                save.DummyNumber4 = 5
                                save.DummyNumber3 = 6
                            else:
                                r = save.ItemDefinitionsGET
                                if "aTrap" == r[save.ItemToDisplayStats].typeGen:
                                    save.DummyNumber4 = 6
                                    save.DummyNumber3 = 7
                                else:
                                    r = save.ItemDefinitionsGET
                                    if "aSkull" == r[save.ItemToDisplayStats].typeGen:
                                        save.DummyNumber4 = 8
                                        save.DummyNumber3 = 9
                                    else:
                                        save.DummyNumber4 = -1
                                        save.DummyNumber3 = 0
                if save.DummyNumber4 != -1:
                    u = str(save.DummyNumber4)
                    o = getFont(75).getTextWidth("Lv_Req;") / Engine.SCALE
                    g = getFont(33)
                    r = save.ItemDefinitionsGET
                    graphics.drawString(
                        u,
                        round(
                            87 + o
                            + g.getTextWidth(str(r[save.ItemToDisplayStats].lvReqToEquip))
                              / Engine.SCALE
                        ), 69
                    )
                u = save.Lv0[floor(save.DummyNumber3)]
                r = save.ItemDefinitionsGET
                if u >= r[save.ItemToDisplayStats].lvReqToEquip:
                    graphics.setFont(getFont(33))
                else:
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    str(ItemDefinitionsGET_entry.lvReqToEquip),
                    round(
                        87
                        + getFont(75).getTextWidth("Lv_Req;") / Engine.SCALE
                    ), 71
                )
            else:
                r = save.ItemDefinitionsGET
                if "FISHING_ACCESSORY" == r[save.ItemToDisplayStats].Type:
                    save.DummyNumber4 = 3
                    save.DummyNumber3 = 4
                    r = save.ItemDefinitionsGET
                    i = r[save.ItemToDisplayStats].lvReqToCraft
                    save.DummyNumber2 = i
                else:
                    r = save.ItemDefinitionsGET
                    if "FillerLol" != r[save.ItemToDisplayStats].Type:
                        save.DummyNumber4 = -1
                        save.DummyNumber3 = 0
                if save.DummyNumber4 != -1:
                    graphics.setFont(getFont(75))
                    graphics.drawString("Lv_Req;", 87, 72)
                    graphics.setFont(getFont(6))
                    graphics.drawString(
                        str(save.DummyNumber4),
                        round(
                            getFont(75).getTextWidth("Lv_Req;") / Engine.SCALE
                            + getFont(33).getTextWidth(str(save.DummyNumber2))
                              / Engine.SCALE + 87
                        ), 69
                    )
                    if save.Lv0[floor(save.DummyNumber3)] >= save.DummyNumber2:
                        graphics.setFont(getFont(33))
                    else:
                        graphics.setFont(getFont(74))
                    graphics.drawString(
                        str(save.DummyNumber2),
                        round(
                            87
                            + getFont(75).getTextWidth("Lv_Req;") / Engine.SCALE
                        ), 71
                    )
            graphics.setFont(getFont(33))
            this._StatYindex = 0
            for index3 in range(len(this._DummyList)):
                if str(this._DummyList[index3]).startswith("ZqXc"):
                    graphics.setFont(getFont(108))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXc", ""), 13, 106
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXg"):
                    graphics.setFont(getFont(652))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXg", ""), 13, 104
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXz"):
                    graphics.setFont(getFont(223))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXz", ""), 13, 107
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXd"):
                    graphics.setFont(getFont(74))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXd", ""), 13, 106
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXnone"):
                    graphics.setFont(getFont(33))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXnone", ""), 13, 106
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXnorm"):
                    graphics.setFont(getFont(109))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXnorm", ""), 13, 106
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                elif str(this._DummyList[index3]).startswith("ZqXnurm"):
                    graphics.alpha = 0.6
                    graphics.setFont(getFont(109))
                    graphics.drawString(StringTools.replace(str(this._DummyList[index3]), "ZqXnurm", ""), 13, 106
                      + 18 * this._StatYindex)
                    this._StatYindex += 1
                    graphics.alpha = 1
                elif index3 == 0
                    or index3 == 11
                    and ItemDefinitionsGET_entry.Upgrade_Slots_Left > 0
                    and "a" == str(ItemDefinitionsGET_entry.typeGen).charAt(0):
                    u = true
                elif this._DummyList[index3] > 0:
                    if index3 >= 9:
                        if index3 > 10:
                            r = save.ItemDefinitionsGET
                            o = "a" == str(r[save.ItemToDisplayStats].typeGen).charAt(0)
                        else:
                            o = false
                        u = o and "ZqXc" not in str(this._DummyList[index3])
                    else:
                        u = true
                else:
                    u = false
                if u:
                    graphics.setFont(getFont(75))
                    if index3 != 2
                        or "Mining" not in save.ItemToDisplayStats
                        and "PICKAXE" != this._DummyList[0]:
                        if index3 == 2 and "Dung" in this._ItemToDisplayStats:
                            graphics.drawString("Dungeon_Power:", 13, 101
                              + 18 * this._StatYindex)
                            this._DummyNumber = getFont(75).getTextWidth("Dungeon_Power:")
                              / Engine.SCALE
                        elif index3 != 2
                            or "Choppin" not in save.ItemToDisplayStats
                            and "HATCHET" != this._DummyList[0]:
                            if index3 != 2
                                or "Fishing" not in save.ItemToDisplayStats
                                and "FISHING_ROD" != this._DummyList[0]:
                                if index3 != 2
                                    or "Catching" not in save.ItemToDisplayStats
                                    and "BUG_CATCHING_NET" != this._DummyList[0]:
                                    if index3 != 2
                                        or "Trapping" not in save.ItemToDisplayStats
                                        and "TRAP_BOX_SET" != this._DummyList[0]:
                                        if index3 != 2
                                            or "Worship" not in save.ItemToDisplayStats
                                            and "WORSHIP_SKULL" != this._DummyList[0]:
                                            if index3 != 2
                                                or "Worship" not in save.ItemToDisplayStats
                                                and "DNA_SPLICER" != this._DummyList[0]:
                                                this._DummyText2 = save.PixelHelperActor[0].ActorEvents_29._ItemStatsDisplayOrder[index3]
                                                  + ":"
                                                if index3 == 8
                                                    and "Dung" in this._ItemToDisplayStats:
                                                    this._DummyText2 = "Block_Chance:"
                                                elif index3 == 3
                                                    and "Dung" in this._ItemToDisplayStats:
                                                    this._DummyText2 = "Damage:"
                                                elif index3 == 4
                                                    and "Dung" in this._ItemToDisplayStats:
                                                    this._DummyText2 = "Move_Speed:"
                                                elif index3 == 5
                                                    and "Dung" in this._ItemToDisplayStats:
                                                    this._DummyText2 = "HP/MP:"
                                                elif index3 == 6
                                                    and "Dung" in this._ItemToDisplayStats:
                                                    this._DummyText2 = "Drop_Rarity:"
                                                if Language() >= 0:
                                                    if "STR:" == this._DummyText2:
                                                        this._DummyText2 = str(CustomLists.PlayerInfoStatsLANG[floor(Language())][3])
                                                    elif "AGI:" == this._DummyText2:
                                                        this._DummyText2 = str(CustomLists.PlayerInfoStatsLANG[floor(Language())][4])
                                                    elif "WIS:" == this._DummyText2:
                                                        this._DummyText2 = str(CustomLists.PlayerInfoStatsLANG[floor(Language())][5])
                                                    elif "LUK:" == this._DummyText2:
                                                        this._DummyText2 = str(CustomLists.PlayerInfoStatsLANG[floor(Language())][6])
                                                    elif "Defence:" == this._DummyText2:
                                                        this._DummyText2 = str(CustomLists.PlayerInfoStatsLANG[floor(Language())][10])
                                                    elif "filler:" == this._DummyText2:
                                                        this._DummyText2 = "filler:"
                                                    if Language() >= 2:
                                                        graphics.setFont(LANGUAGEfont())
                                                        if this._StatYindex > 1:
                                                            this._StatYindex = -0.1111111111111111
                                                              + this._StatYindex
                                                graphics.drawString(this._DummyText2, 13, 101
                                                  + 18 * this._StatYindex)
                                                if Language() >= 2:
                                                    this._DummyNumber = 2
                                                      + LANGUAGEfont().getTextWidth(this._DummyText2)
                                                      / Engine.SCALE
                                                    this._StatYindex = 0.1111111111111111
                                                      + this._StatYindex
                                                else:
                                                    this._DummyNumber = getFont(75).getTextWidth(this._DummyText2)
                                                      / Engine.SCALE
                                            else:
                                                graphics.drawString("Splice_Power:", 13, 101
                                                  + 18 * this._StatYindex)
                                                this._DummyNumber = getFont(75).getTextWidth("Splice_Power:")
                                                  / Engine.SCALE
                                        else:
                                            graphics.drawString("Worship_Power:", 13, 101
                                              + 18 * this._StatYindex)
                                            this._DummyNumber = getFont(75).getTextWidth("Worship_Power:")
                                              / Engine.SCALE
                                    else:
                                        graphics.drawString("Trapping_Power:", 13, 101
                                          + 18 * this._StatYindex)
                                        this._DummyNumber = getFont(75).getTextWidth("Trapping_Power:")
                                          / Engine.SCALE
                                else:
                                    graphics.drawString("Catching_Power:", 13, 101
                                      + 18 * this._StatYindex)
                                    this._DummyNumber = getFont(75).getTextWidth("Catching_Power:")
                                      / Engine.SCALE
                            else:
                                graphics.drawString("Fishing_Power:", 13, 101
                                  + 18 * this._StatYindex)
                                this._DummyNumber = getFont(75).getTextWidth("Fishing_Power:")
                                  / Engine.SCALE
                        else:
                            graphics.drawString("Choppin_Power:", 13, 101
                              + 18 * this._StatYindex)
                            this._DummyNumber = getFont(75).getTextWidth("Choppin_Power:")
                              / Engine.SCALE
                    else:
                        graphics.drawString("Mining_Power:", 13, 101
                          + 18 * this._StatYindex)
                        this._DummyNumber = getFont(75).getTextWidth("Mining_Power:")
                          / Engine.SCALE
                    graphics.setFont(getFont(33))
                    if index3 > 2 and index3 < 7:
                        if index3 != 4
                            and index3 != 6
                            or "Dung" not in this._ItemToDisplayStats:
                            graphics.drawString("+"
                              + this._DummyList[index3], round(13
                              + this._DummyNumber), round(101
                              + 18 * this._StatYindex
                              - 1))
                        else:
                            graphics.drawString("+"
                              + this._DummyList[index3]
                              + "%", round(13 + this._DummyNumber), round(101
                              + 18 * this._StatYindex
                              - 1))
                    else:
                        graphics.drawString(str(this._DummyList[index3]), round(13
                          + this._DummyNumber), round(101
                          + 18 * this._StatYindex
                          - 1))
                    if index3 == 1:
                        if Language() >= 2:
                            graphics.drawString("["
                              + CustomLists.SpeedNames[floor(this._DummyList[index3])]
                              + "\\", round(LANGUAGEfont().getTextWidth(save.PixelHelperActor[0].ActorEvents_29._ItemStatsDisplayOrder[index3]
                              + ":") / Engine.SCALE
                              + LANGUAGEfont().getTextWidth(str(this._DummyList[index3]))
                              / Engine.SCALE + 16), 101
                              + 18 * this._StatYindex
                              - 1)
                        else:
                            graphics.drawString("["
                              + CustomLists.SpeedNames[floor(this._DummyList[index3])]
                              + "\\", round(getFont(75).getTextWidth(save.PixelHelperActor[0].ActorEvents_29._ItemStatsDisplayOrder[index3]
                              + ":") / Engine.SCALE
                              + getFont(33).getTextWidth(str(this._DummyList[index3]))
                              / Engine.SCALE + 16), 101
                              + 18 * this._StatYindex
                              - 1)
                    this._StatYindex += 1
                elif index3 == 11:
                    r = save.ItemDefinitionsGET
                    g = r[save.ItemToDisplayStats].Upgrade_Slots_Left == 0
                else:
                    g = false
                if not g and index3 >= 9:
                    if "DESC" == str(this._DummyList[index3][0]):
                        r = save.ItemDefinitionsGET
                        temp = save.ItemToDisplayStats
                        if "cFood" != r[temp].typeGen:
                            r = save.ItemDefinitionsGET
                            r = "cOil" == r[save.ItemToDisplayStats].typeGen
                        else:
                            r = true
                        if r:
                            r = save.ItemDefinitionsGET
                            r = r[save.ItemToDisplayStats].Amount
                            temp = save.ItemDefinitionsGET
                            this._DummyNumber = r
                                * FoodBonuses(
                                    temp[save.ItemToDisplayStats].Effect + "EffectBonus"
                                )
                            r = save.ItemDefinitionsGET
                            if "HEALTH_FOOD" == r[save.ItemToDisplayStats].Type:
                                this._DummyText = str(round(this._DummyNumber))
                            else:
                                r = save.ItemDefinitionsGET
                                if "GOLDEN_FOOD" != r[save.ItemToDisplayStats].Type:
                                    this._DummyText = str(NotateNumber(this._DummyNumber, "Small"))
                            this._DummyList[index3][1] = StringTools.replace(str(this._DummyList[index3][1]), "[", this._DummyText)
                            r = save.ItemDefinitionsGET
                            r = r[save.ItemToDisplayStats].Cooldown
                            temp = save.ItemDefinitionsGET
                            this._DummyNumber = r
                                * FoodBonuses(
                                    temp[save.ItemToDisplayStats].Effect
                                      + "CooldownBonus"
                                )
                            this._DummyText = str(NotateNumber(this._DummyNumber, "Small"))
                            this._DummyList[index3][1] = StringTools.replace(str(this._DummyList[index3][1]), "]", this._DummyText)
                        else:
                            r = save.ItemDefinitionsGET
                            temp = save.ItemToDisplayStats
                            if "bOre" == r[temp].typeGen:
                                r = save.ItemDefinitionsGET
                                r = r[save.ItemToDisplayStats].Amount
                                temp = save.ItemDefinitionsGET
                                this._DummyNumber = max(
                                    ceil(
                                        r
                                        - FoodBonuses(
                                            temp[save.ItemToDisplayStats].Effect
                                              + "Redux"
                                        )
                                    ), 1
                                )
                                this._DummyText = str(NotateNumber(this._DummyNumber, "Big"))
                                this._DummyList[index3][1] = StringTools.replace(str(this._DummyList[index3][1]), "[", this._DummyText)
                                r = save.ItemDefinitionsGET
                                r = r[save.ItemToDisplayStats].Cooldown
                                temp = save.ItemDefinitionsGET
                                this._DummyNumber = r
                                    / FoodBonuses(
                                        temp[save.ItemToDisplayStats].Effect
                                          + "SmithTime"
                                    )
                                this._DummyNumber /= 4 * ForgeSpeeed(0)
                                this._DummyText = if this._DummyNumber < 60 then ceil(this._DummyNumber)
                                  + "_Seconds" else if this._DummyNumber < 3600 then ceil(this._DummyNumber
                                  / 60) + "_Minutes" else if this._DummyNumber < 86400 then ceil(this._DummyNumber
                                  / 3600) + "_Hours" else ceil(this._DummyNumber
                                  / 86400) + "_Days"
                                this._DummyList[index3][1] = StringTools.replace(str(this._DummyList[index3][1]), "]", str(this._DummyText))
                        graphics.setFont(getFont(75))
                        graphics.drawString(str(this._DummyList[index3][1]), 13, 103
                          + 18 * this._StatYindex
                          - 1)
                        this._StatYindex += 1
                    elif this._DummyList[index3][1] > 0 and index3 < 11:
                        graphics.setFont(getFont(75))
                        if "UQ" == str(save.PixelHelperActor[0].ActorEvents_29._ItemStatsDisplayOrder[index3]).substring(0, 2):
                            graphics.drawString("Misc:", 13, 101
                              + 18 * this._StatYindex)
                            graphics.setFont(getFont(33))
                            if Language() >= 0
                                and Utils.mapContainsValue(CustomMaps.IDforETCbonus, this._DummyList[index3][0]):
                                if Language() >= 2:
                                    graphics.setFont(LANGUAGEfont())
                                r = CustomMaps.IDforETCbonus
                                r = keys(r)
                                temp = len(r)
                                u = 0
                                while u < temp:
                                    o = r[u++]
                                    if CustomMaps.IDforETCbonus[str(o)] == this._DummyList[index3][0]:
                                        graphics.drawString(
                                            "+" + this._DummyList[index3][1]
                                            + CustomLists.EquipmentBonusMISC[floor(Language())][floor(o)], round(13
                                              + getFont(75).getTextWidth("Misc:")
                                              / Engine.SCALE), 101
                                              + 18 * this._StatYindex
                                              - 1
                                        )
                                        break
                            else:
                                graphics.drawString(
                                    "+" + this._DummyList[index3][1]
                                    + this._DummyList[index3][0], round(13
                                      + getFont(75).getTextWidth("Misc:")
                                      / Engine.SCALE), 101
                                      + 18 * this._StatYindex
                                      - 1
                                )
                            graphics.setFont(getFont(75))
                            this._StatYindex += 1
```

**Uses:** `FoodBonuses`, `ForgeSpeeed`, `LANGUAGEfont`, `Language`, `NotateNumber`, `RunCodeOfType`, `UnlockHint`, `charAt`, `drawString`, `getTextWidth`, `setFont`, `split`, `substring`  
**Reads:** `CustomLists`, `CustomMaps`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `ItemDefinitionsGET`, `ItemToDisplayStats`, `Lv0`, `PixelHelperActor`  

### _event_InvItem4custom

**Tables:** `SpelunkChapters[*]`, `SpelunkChapters[*][*][5]`, `SpelunkChapters[*][*][6]`

```python
PlayerStuff_entry = floor(save.PlayerStuff[1])
if this.wrapper.enabled
    and this._PixelType == 2
    and save.MenuType == 1
    and getMouseY() > 135
    and getMouseY() < 430
    and getMouseX() > 640
    and getMouseX() < 935:
    this._dummynumber = round(
        floor((getMouseX() - 640) / 74)
        + 4 * floor((getMouseY() - 135) / 74)
        + 16 * save.InventorySelected
    )
    if this._ItemDragID == this._dummynumber and this._DummyType2Dead == 7:
        if "ResetFrag" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Blank > 0
                and save.ItemQuantity[floor(this._ItemDragID)] >= 10:
                save.ItemQuantity[floor(this._ItemDragID)] -= 10
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                for index in range(floor(save.InventorySlotsOwned)):
                    if "ResetCompleted" == save.InventoryOrder[index]:
                        save.ItemQuantity[index] += 1
                        break
                    if "Blank" == save.InventoryOrder[index]:
                        save.ItemQuantity[index] = 1
                        save.InventoryOrder[index] = "ResetCompleted"
                        save.ItemMap[index] = new StringMap()
                        break
        else:
            i = save.ItemDefinitionsGET
            t = save.InventoryOrder
            if "REPLICA_TROPHY" == i[str(t[floor(this._ItemDragID)])].Type:
                e = 0
                while e < 70:
                    i = e++
                    if round(StringTools.replace(str(save.InventoryOrder[floor(this._ItemDragID)]), "TrophyReplica", "") + (i + 1)) in save.Spelunk[16]:
                        save.InventoryOrder[floor(this._ItemDragID)] = "TrophyReplica"
                          + round(StringTools.replace(str(save.InventoryOrder[floor(this._ItemDragID)]), "TrophyReplica", "")
                          + (i + 1))
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        r = Engine.engine
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        e = Engine.engine
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        break
                    if i == 69:
                        save.InventoryOrder[floor(this._ItemDragID)] = "TrophyReplica0"
            else:
                i = save.ItemDefinitionsGET
                t = save.InventoryOrder
                if "REPLICA_NAMETAG" == i[str(t[floor(this._ItemDragID)])].Type:
                    e = 0
                    while e < len(save.Spelunk[17]):
                        i = e++
                        if save.Spelunk[17][round(StringTools.replace(str(save.InventoryOrder[floor(this._ItemDragID)]), "EquipmentNametagReplica", "") + (i + 1))] >= 1:
                            save.InventoryOrder[floor(this._ItemDragID)] = "EquipmentNametagReplica"
                              + round(StringTools.replace(str(save.InventoryOrder[floor(this._ItemDragID)]), "EquipmentNametagReplica", "")
                              + (i + 1))
                            save.DummyPixelType = 10
                            save.DummyNumber = randomInt(0, 360)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            save.DummyPixelType = 10
                            r = Engine.engine
                            save.DummyNumber = randomInt(0, 360)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = randomInt(0, 360)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            save.DummyPixelType = 10
                            save.DummyNumber = randomInt(0, 360)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            save.DummyPixelType = 10
                            e = Engine.engine
                            save.DummyNumber = randomInt(0, 360)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            break
                        if round(StringTools.replace(str(save.InventoryOrder[floor(this._ItemDragID)]), "EquipmentNametagReplica", "") + (i + 1)) == round(len(save.Spelunk[17]) - 1):
                            save.InventoryOrder[floor(this._ItemDragID)] = "EquipmentNametagReplica0"
                            break
                elif "ResetCompleted" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    if save.CharacterClass == 29
                        and save.OptionsListAccount[387] == 1
                        and save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < 6:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 20
                        save.DummyText = str(DialogueETC("Lava_Flame2", "No_resetting_until_you_reach_World_6,_that's_the_rules.", getScreenX()
                          + 50, getScreenY() + 50))
                    elif Windwalker("CompassTempest", 0, 0) == 0
                        and ArcaneType("TesseractArcanist", 0, 0) == 0:
                        save.ItemQuantity[floor(this._ItemDragID)] -= 1
                        for i in range(floor(min(len(save.SkillLevels), 615))):
                            save.SkillLevels[i] = 0
                        for i in range(floor(min(len(save.TalPresetLISTS[PlayerStuff_entry]), 615))):
                            save.TalPresetLISTS[PlayerStuff_entry][i] = 0
                        r = []
                        save.DummyList2 = r
                        for i in range(6):
                            save.DummyNumber3 = i
                            if i < 5:
                                save.DummyList2.push(0)
                            else:
                                save.DummyNumber4 = 0
                                for index2 in range(65): # walks save.SkillLevels[615..679]
                                    save.DummyNumber4 += save.SkillLevels[index2 + 615]
                                save.DummyList2.push(save.DummyNumber4)
                        for i in range(20):
                            save.Spelunk[round(20
                              + (save.GetPlayersUsernames.indexOf(save.UserInfo[0])
                              + 12 * save.PlayerStuff[1]))][i] = -1
                        save.PixelHelperActor[0].ActorEvents_29._AvailablePoints = TotalTalentPoints(save.DummyList2)
                        save.PopupType = 135
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                        e = 0
                        while e < 6:
                            e += 1
                            save.DummyPixelType = 10
                            save.DummyNumber = 240 + randomInt(-13, 13)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        for i in range(len(save.BuffsActive)):
                            save.BuffsActive[i][1] = 1
                        save.AttackLoadout = []
                        for i in range(10):
                            this._DummyRepeatIndex = i
                            this._dummyList = []
                            this._dummyList.push("Null")
                            this._dummyList.push("Null")
                            this._dummyList.push("Null")
                            this._dummyList.push("Null")
                            this._dummyList.push("Null")
                            this._dummyList.push("Null")
                            save.AttackLoadout.push(this._dummyList)
                        save.TalPresetATTACKS[PlayerStuff_entry] = FirebaseStorage.deepCopyList(save.AttackLoadout)
                        if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                            save.ItemQuantity[floor(this._ItemDragID)] = 0
                            save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                elif "ResetCompletedS" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    save.ItemQuantity[floor(this._ItemDragID)] -= 1
                    for i in range(floor(min(len(save.SkillLevels) - 615, 80))):
                        save.SkillLevels[615 + i] = 0
                        save.TalPresetLISTS[PlayerStuff_entry][615 + i] = 0
                    e = 0
                    while e < 6:
                        e += 1
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(-13, 13)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                    for i in range(floor(min(len(save.TalPresetATTACKS), len(save.AttackLoadout)))):
                        save.DummyNumber = i
                        for index3 in range(6):
                            if "Null" != save.AttackLoadout[floor(save.DummyNumber)][index3]
                                and save.AttackLoadout[floor(save.DummyNumber)][index3] >= 615:
                                save.AttackLoadout[floor(save.DummyNumber)][index3] = "Null"
                            if "Null" != save.TalPresetATTACKS[PlayerStuff_entry][floor(save.DummyNumber)][index3]
                                and save.TalPresetATTACKS[PlayerStuff_entry][floor(save.DummyNumber)][index3] >= 615:
                                save.TalPresetATTACKS[PlayerStuff_entry][floor(save.DummyNumber)][index3] = "Null"
                    if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                else:
                    i = save.ItemDefinitionsGET
                    t = save.InventoryOrder
                    if "dCurrency" == i[str(t[floor(this._ItemDragID)])].typeGen:
                        i = save.ItemDefinitionsGET
                        t = save.InventoryOrder
                        save.DummyMap = i[str(t[floor(this._ItemDragID)])]
                        if save.DummyMap.ID != -1:
                            i = save.CurrenciesOwned
                            e = i[str(save.DummyMap.lvReqToCraft)]
                            s = floor(save.DummyMap.ID)
                            i = save.CurrenciesOwned
                            e[s] = i[str(save.DummyMap.lvReqToCraft)][floor(save.DummyMap.ID)]
                              + save.ItemQuantity[floor(this._ItemDragID)]
                        elif "Gems" == save.DummyMap.lvReqToCraft:
                            if save.OptionsListAccount[68] != 1:
                                save.PixelHelperActor[8].ActorEvents_481._GenINFO[26] = save.GemsOwned
                                  + save.ItemQuantity[floor(this._ItemDragID)]
                            else:
                                save.DummyText3 = "KillDialogueEarly"
                                save.DummyNumber = 20
                                save.DummyText = str(DialogueETC("SYSTEM", "You've_been_caught_cheating._You_are_no_longer_able_to_gain_free_gems._If_you_are_found_cheating_again,_your_account_will_be_disabled.", getScreenX()
                                  + 50, getScreenY() + 300))
                        if "Gems" != save.DummyMap.lvReqToCraft
                            or save.OptionsListAccount[68] != 1:
                            i = save.CurrenciesOwned
                            t = str(save.DummyMap.lvReqToCraft)
                            s = save.CurrenciesOwned
                            r = s[str(save.DummyMap.lvReqToCraft)]
                              + save.ItemQuantity[floor(this._ItemDragID)]
                            i[t] = r
                            if "TixCol" == str(save.InventoryOrder[floor(this._ItemDragID)])
                                and Summoning("VaultUpgBonus", 52, 0) >= 1:
                                i = save.CurrenciesOwned
                                t = str(save.DummyMap.lvReqToCraft)
                                s = save.CurrenciesOwned
                                r = s[str(save.DummyMap.lvReqToCraft)]
                                  + save.ItemQuantity[floor(this._ItemDragID)]
                                i[t] = r
                        e = 0
                        while e < 6:
                            e += 1
                            save.DummyPixelType = 10
                            save.DummyNumber = 30 * randomInt(0, 12)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                    else:
                        i = save.ItemDefinitionsGET
                        t = save.InventoryOrder
                        if "FISHING_ACCESSORY" == i[str(t[floor(this._ItemDragID)])].Type:
                            e = save.Lv0[4]
                            i = save.ItemDefinitionsGET
                            if e >= i[str(save.InventoryOrder[floor(this._ItemDragID)])].lvReqToCraft:
                                e = 0
                                while e < 6:
                                    e += 1
                                    save.DummyPixelType = 10
                                    save.DummyNumber = 55 + 5 * randomInt(0, 4)
                                    createRecycledActor(
                                        getActorType(38),
                                        getMouseX() - randomInt(-20, 20),
                                        getMouseY() - randomInt(-25, 5), 0
                                    )
                                if "Weight" in str(save.InventoryOrder[floor(this._ItemDragID)]):
                                    e = save.FamilyValuesMap.FishingToolkitOwned[0]
                                    i = save.ItemDefinitionsGET
                                    if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID not in e:
                                        e = save.FamilyValuesMap.FishingToolkitOwned[0]
                                        i = save.ItemDefinitionsGET
                                        e.push(i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                                elif "Line" in str(save.InventoryOrder[floor(this._ItemDragID)]):
                                    e = save.FamilyValuesMap.FishingToolkitOwned[1]
                                    i = save.ItemDefinitionsGET
                                    if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID not in e:
                                        e = save.FamilyValuesMap.FishingToolkitOwned[1]
                                        i = save.ItemDefinitionsGET
                                        e.push(i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                save.ItemQuantity[floor(this._ItemDragID)] = 0
                                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                            else:
                                save.PopupType = 134
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                        elif "Pearl5" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                            save.DummyNumber3 = 0
                            save.Exp0[floor(save.DummyNumber3)] += save.ExpReq0[floor(save.DummyNumber3)]
                                * max(0.004, min(0.4, 225
                                  / pow(max(50, save.Lv0[0]), 1.3)
                                  - 0.04))
                            save.ItemQuantity[floor(this._ItemDragID)] -= 1
                            save.DummyPixelType = 10
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                            if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                save.ItemQuantity[floor(this._ItemDragID)] = 0
                                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                        elif "Pearl4" == str(save.InventoryOrder[floor(this._ItemDragID)])
                            or "Pearl6" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                            if save.CurrentMap == 0:
                                save.DummyNumber3 = 2
                            elif save.CurrentMap == 50:
                                save.DummyNumber3 = 5
                            elif save.CurrentMap == 100:
                                save.DummyNumber3 = 8
                            else:
                                save.DummyNumber3 = save.ExpType
                            if not (save.DummyNumber3 != 13
                                and save.DummyNumber3 != 14
                                and save.DummyNumber3 != 15
                                and save.DummyNumber3 != 11):
                                save.DummyNumber3 = 99
                            if save.DummyNumber3 != 0
                                and (save.Lv0[floor(save.DummyNumber3)] < 30 and save.DummyNumber3 < 16 and "Pearl4" == str(save.InventoryOrder[floor(this._ItemDragID)]) or save.Lv0[floor(save.DummyNumber3)] < 50 and save.DummyNumber3 < 16 and "Pearl6" == str(save.InventoryOrder[floor(this._ItemDragID)])):
                                if "Pearl6" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                    save.Exp0[floor(save.DummyNumber3)] += 0.4
                                        * save.ExpReq0[floor(save.DummyNumber3)]
                                else:
                                    save.Exp0[floor(save.DummyNumber3)] += 0.2
                                        * save.ExpReq0[floor(save.DummyNumber3)]
                                save.ItemQuantity[floor(this._ItemDragID)] -= 1
                                save.DummyPixelType = 10
                                save.DummyNumber = 120
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                        else:
                            i = save.ItemDefinitionsGET
                            t = save.InventoryOrder
                            if "EXP_BALLOON" == i[str(t[floor(this._ItemDragID)])].Type:
                                this._TRIGGERtext = "OpenEXPballoon"
                                this._customEvent_OpenEventBox()
                            else:
                                i = save.ItemDefinitionsGET
                                t = save.InventoryOrder
                                if "ANVIL_EXPANSION" == i[str(t[floor(this._ItemDragID)])].Type:
                                    i = save.ItemDefinitionsGET
                                    if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID > save.CurrenciesOwned.AnvilTabsOwned:
                                        save.PopupType = 136
                                    else:
                                        save.PopupType = 105
                                    save.DummyNumber = 0
                                    createRecycledActor(
                                        getActorType(40),
                                        getMouseX(),
                                        getMouseY(), 0
                                    )
                                    i = save.CurrenciesOwned
                                    r = save.CurrenciesOwned.AnvilTabsOwned
                                    s = save.ItemDefinitionsGET
                                    s = max(r, s[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                                    i.AnvilTabsOwned = s
                                    save.PixelHelperActor[0].ActorEvents_29._AnvilItemTabsUnlocked = save.CurrenciesOwned.AnvilTabsOwned
                                    e = 0
                                    while e < 6:
                                        e += 1
                                        save.DummyPixelType = 10
                                        s = Engine.engine
                                        save.DummyNumber = 55 + 5 * randomInt(0, 4)
                                        createRecycledActor(
                                            getActorType(38),
                                            getMouseX() - randomInt(-20, 20),
                                            getMouseY() - randomInt(-25, 5), 0
                                        )
                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                else:
                                    i = save.ItemDefinitionsGET
                                    t = save.InventoryOrder
                                    if "STORAGE_" == i[str(t[floor(this._ItemDragID)])].Type:
                                        i = save.InvStorageUsed
                                        s = save.ItemDefinitionsGET
                                        t = save.InventoryOrder
                                        if str(s[str(t[floor(this._ItemDragID)])].ID) in save.InvStorageUsed:
                                            save.PopupType = 103
                                            save.DummyNumber = 0
                                            createRecycledActor(
                                                getActorType(40),
                                                getMouseX(),
                                                getMouseY(), 0
                                            )
                                        else:
                                            i = save.InvStorageUsed
                                            s = save.ItemDefinitionsGET
                                            temp = str(s[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                                            s = save.ItemDefinitionsGET
                                            i[temp] = s[str(save.InventoryOrder[floor(this._ItemDragID)])].lvReqToCraft
                                            i = save.ItemDefinitionsGET
                                            t = save.InventoryOrder
                                            for i in range(floor(i[str(t[floor(this._ItemDragID)])].lvReqToCraft)):
                                                if "LockedInvSpace" == save.ChestOrder[round(save.ChestSlotsOwned + i)]:
                                                    save.ChestOrder[floor(save.ChestSlotsOwned
                                                      + i)] = "Blank"
                                                    save.ChestQuantity[floor(save.ChestSlotsOwned
                                                      + i)] = 0
                                                    save.ChestMap[floor(save.ChestSlotsOwned
                                                      + i)] = new StringMap()
                                            r = round(54 + 2 * save.TowerInfo[4])
                                            save.ChestSlotsOwned = r
                                            if save.BundlesReceived.bun_i == 1:
                                                s = Engine.engine
                                                save.ChestSlotsOwned = round(save.ChestSlotsOwned
                                                  + 8)
                                            if save.BundlesReceived.bun_c == 1:
                                                s = Engine.engine
                                                save.ChestSlotsOwned = round(save.ChestSlotsOwned
                                                  + 16)
                                            if save.BundlesReceived.bon_a == 1:
                                                s = Engine.engine
                                                save.ChestSlotsOwned = round(save.ChestSlotsOwned
                                                  + 20)
                                            e = save.InvStorageUsed
                                            i = keys(e)
                                            t = len(i)
                                            temp = 0
                                            while temp < t:
                                                r = e[i[temp++]]
                                                s = Engine.engine
                                                save.ChestSlotsOwned += r
                                            save.ChestSlotsOwned = round(
                                                save.ChestSlotsOwned + 9
                                                * save.GemItemsPurchased[109]
                                            )
                                            r = round(
                                                save.ChestSlotsOwned
                                                + Thingies("ExtraStorage", 0, 0)
                                            )
                                            save.ChestSlotsOwned = r
                                            if save.ChestSlotsOwned > 480:
                                                e = 0
                                                while e < floor(max(0, round(24 * ceil(save.ChestSlotsOwned / 24) - len(save.ChestOrder)))):
                                                    e += 1
                                                    save.ChestOrder.push("LockedInvSpace")
                                                    save.ChestQuantity.push(0)
                                                    save.ChestMap.push(new StringMap())
                                                for index4 in range(floor(max(0, ceil(save.ChestSlotsOwned - 480)))): # walks save.ChestOrder[480..479 + floor(max(0, ceil(save.ChestSlotsOwned - 480)))]
                                                    if "LockedInvSpace" == save.ChestOrder[480 + index4]:
                                                        save.ChestOrder[480
                                                          + index4] = "Blank"
                                            e = 0
                                            while e < 8:
                                                e += 1
                                                i = save.ItemDefinitionsGET
                                                r = i[str(save.InventoryOrder[floor(this._ItemDragID)])].Reach
                                                save.DummyPixelType = r
                                                r = Engine.engine
                                                s = save.ItemDefinitionsGET
                                                s = s[str(save.InventoryOrder[floor(this._ItemDragID)])].Speed
                                                  + randomInt(-5, 5)
                                                save.DummyNumber = s
                                                createRecycledActor(
                                                    getActorType(38),
                                                    getMouseX() - randomInt(-20, 20),
                                                    getMouseY() - randomInt(-25, 5), 0
                                                )
                                            save.PopupType = 132
                                            createRecycledActor(
                                                getActorType(40),
                                                getMouseX(),
                                                getMouseY(), 0
                                            )
                                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                            save.ItemQuantity[floor(this._ItemDragID)] = 0
                                            save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                    else:
                                        i = save.ItemDefinitionsGET
                                        if "TIME_CANDY" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                                            if (save.CharacterClass == 4 or save.CharacterClass == 5)
                                                and GetBuffBonuses(45, 1) > 0:
                                                save.PopupType = 165
                                                save.DummyNumber = 0
                                                createRecycledActor(
                                                    getActorType(40),
                                                    getMouseX(),
                                                    getMouseY(), 0
                                                )
                                            else:
                                                if save.CurrentMap < 299
                                                    and save.CurrentMap != 216
                                                    and save.CurrentMap != 200
                                                    and save.CurrentMap != 166
                                                    and save.CurrentMap != 120
                                                    and "Cooking" != save.AFKtarget
                                                    and "Laboratory" != save.AFKtarget:
                                                    if isTransitioning():
                                                        e = false
                                                    else:
                                                        if "Nothing" != save.AFKtarget
                                                            or save.CurrentMap == 72:
                                                            i = CustomMaps.NonAFKscreens
                                                            s = str(save.CurrentMap) not in CustomMaps.NonAFKscreens
                                                        else:
                                                            s = false
                                                        if s:
                                                            i = save.OtherPlayers
                                                            e = i[str(save.UserInfo[0])].getXVelocity() == 0
                                                        else:
                                                            e = false
                                                else:
                                                    e = false
                                                if e:
                                                    save.DummyText2 = "no"
                                                    i = save.OtherPlayers
                                                    if null == i[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy:
                                                        save.DummyText2 = "yes"
                                                    else:
                                                        i = save.OtherPlayers
                                                        if i[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy.ActorEvents_1._MonsterType == save.AFKtarget:
                                                            save.DummyText2 = "yes"
                                                    if "yes" == save.DummyText2:
                                                        save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] = 1
                                                        save.MenuType = 0
                                                        save.MenuType2 = 0
                                                        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
                                                        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
                                                        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
                                                        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
                                                        clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
                                                        i = save.ItemDefinitionsGET
                                                        if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID == 1:
                                                            if randomInt(1, 4) == 3:
                                                                i = save.TimeAway
                                                                r = save.TimeAway.Player
                                                                  - 60 * randomInt(10, 1440)
                                                            else:
                                                                i = save.TimeAway
                                                                r = save.TimeAway.Player
                                                                  - 60 * randomInt(10, 240)
                                                            i.Player = r
                                                        else:
                                                            i = save.ItemDefinitionsGET
                                                            if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID == 2:
                                                                if randomInt(1, 5) == 3:
                                                                    i = save.TimeAway
                                                                    r = save.TimeAway.Player
                                                                      - 60 * randomInt(20, 720)
                                                                else:
                                                                    i = save.TimeAway
                                                                    r = save.TimeAway.Player
                                                                      - 60 * randomInt(20, 180)
                                                                i.Player = r
                                                            else:
                                                                i = save.ItemDefinitionsGET
                                                                if i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID == 3:
                                                                    r = randomFloat()
                                                                    save.DummyNumber3 = r
                                                                    if save.DummyNumber3 < 0.004:
                                                                        i = save.TimeAway
                                                                        i.Player = save.TimeAway.Player
                                                                          - 1800000
                                                                        save.OptionsListAccount[81] = 15
                                                                    elif save.DummyNumber3 < 0.013:
                                                                        i = save.TimeAway
                                                                        i.Player = save.TimeAway.Player
                                                                          - 3600 * randomInt(250, 499)
                                                                        save.OptionsListAccount[81] = 15
                                                                    elif save.DummyNumber3 < 0.025
                                                                        or save.OptionsListAccount[81] <= 1
                                                                        and randomInt(0, 2) == 0:
                                                                        i = save.TimeAway
                                                                        i.Player = save.TimeAway.Player
                                                                          - 3600 * randomInt(100, 250)
                                                                        save.OptionsListAccount[81] = 15
                                                                    else:
                                                                        if save.DummyNumber3 < 0.065:
                                                                            i = save.TimeAway
                                                                            r = save.TimeAway.Player
                                                                              - 3600 * randomInt(50, 100)
                                                                        elif save.DummyNumber3 < 0.205:
                                                                            i = save.TimeAway
                                                                            r = save.TimeAway.Player
                                                                              - 3600 * randomInt(25, 50)
                                                                        elif save.DummyNumber3 < 0.457:
                                                                            i = save.TimeAway
                                                                            r = save.TimeAway.Player
                                                                              - 3600 * randomInt(10, 25)
                                                                        else:
                                                                            i = save.TimeAway
                                                                            r = save.TimeAway.Player
                                                                              - 3600 * randomInt(5, 10)
                                                                        i.Player = r
                                                                    save.OptionsListAccount[81] -= 1
                                                                else:
                                                                    i = save.TimeAway
                                                                    r = save.TimeAway.Player
                                                                    s = save.ItemDefinitionsGET
                                                                    s = r - 60
                                                                      * s[str(save.InventoryOrder[floor(this._ItemDragID)])].ID
                                                                    i.Player = s
                                                        i = save.MonsterDefinitionsGET
                                                        r = AFKgains(
                                                            str(i[save.AFKtarget].AFKtype),
                                                            save.DummyList
                                                        )
                                                        save.DummyMap = r
                                                        save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                                                          - 1)
                                                        if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                                                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                                            save.ItemQuantity[floor(this._ItemDragID)] = 0
                                                            save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                                        SaveGamee()
                                                elif save.CurrentMap == 166:
                                                    save.PopupType = 164
                                                    save.DummyNumber = 0
                                                    createRecycledActor(
                                                        getActorType(40),
                                                        getMouseX(),
                                                        getMouseY(), 0
                                                    )
                                                elif save.CurrentMap == 120:
                                                    save.PopupType = 167
                                                    save.DummyNumber = 0
                                                    createRecycledActor(
                                                        getActorType(40),
                                                        getMouseX(),
                                                        getMouseY(), 0
                                                    )
                                                elif save.CurrentMap == 216:
                                                    save.PopupType = 174
                                                    save.DummyNumber = 0
                                                    createRecycledActor(
                                                        getActorType(40),
                                                        getMouseX(),
                                                        getMouseY(), 0
                                                    )
                                                elif save.CurrentMap >= 300:
                                                    save.PopupType = 178
                                                    save.DummyNumber = 0
                                                    createRecycledActor(
                                                        getActorType(40),
                                                        getMouseX(),
                                                        getMouseY(), 0
                                                    )
                                                elif save.CurrentMap >= 999:
                                                    save.PopupType = 152
                                                    save.DummyNumber = 0
                                                    createRecycledActor(
                                                        getActorType(40),
                                                        getMouseX(),
                                                        getMouseY(), 0
                                                    )
                                        else:
                                            i = save.ItemDefinitionsGET
                                            if "KITCHEN_LADLE" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                i = save.ItemDefinitionsGET
                                                if "MOB_EGG" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                    i = save.ItemDefinitionsGET
                                                    if "BOTTLED_WIND" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                        i = save.ItemDefinitionsGET
                                                        if "GAMER_SOIL" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                            i = save.ItemDefinitionsGET
                                                            if "TIME_SAND" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                i = save.ItemDefinitionsGET
                                                                if "FARM_COMPOST" != i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                    i = save.ItemDefinitionsGET
                                                                    e = "SUMMONER_STONE" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type
                                                                        or "GemP36" == str(save.InventoryOrder[floor(this._ItemDragID)])
                                                                        or "GemP37" == str(save.InventoryOrder[floor(this._ItemDragID)])
                                                                        or "Quest112" == str(save.InventoryOrder[floor(this._ItemDragID)])
                                                                else:
                                                                    e = true
                                                            else:
                                                                e = true
                                                        else:
                                                            e = true
                                                    else:
                                                        e = true
                                                else:
                                                    e = true
                                            else:
                                                e = true
                                            if e:
                                                i = save.ItemDefinitionsGET
                                                if "KITCHEN_LADLE" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                    if save.ItemQuantity[floor(this._ItemDragID)] >= 99999:
                                                        save.DummyPixelType = Dreamstuff(
                                                            "CloudProgressTOTAL,18",
                                                            save.ItemQuantity[floor(this._ItemDragID)]
                                                        )
                                                    e = 0
                                                    while e < 6:
                                                        e += 1
                                                        save.DummyPixelType = 10
                                                        s = Engine.engine
                                                        save.DummyNumber = 140
                                                          + 8 * randomInt(0, 4)
                                                        createRecycledActor(
                                                            getActorType(38),
                                                            getMouseX()
                                                              - randomInt(-20, 20),
                                                            getMouseY()
                                                              - randomInt(-25, 5), 0
                                                        )
                                                    save.CookMaster[1][3] += save.ItemQuantity[floor(this._ItemDragID)]
                                                    save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] += 3600
                                                        * save.ItemQuantity[floor(this._ItemDragID)]
                                                        * (1 + Talent(1, 148 = OVERFLOWING LADLE)
                                                          / 100)
                                                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                                                else:
                                                    i = save.ItemDefinitionsGET
                                                    if "MOB_EGG" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                        if Breeding("TotalEggCapacity", "UsingEggInv", 0, 0) > 0:
                                                            e = 0
                                                            while e < 6:
                                                                e += 1
                                                                save.DummyPixelType = 10
                                                                save.DummyNumber = 8
                                                                  * randomInt(0, 4)
                                                                  - 16
                                                                createRecycledActor(
                                                                    getActorType(38),
                                                                    getMouseX()
                                                                      - randomInt(-20, 20),
                                                                    getMouseY()
                                                                      - randomInt(-25, 5), 0
                                                                )
                                                            save.OptionsListAccount[87] += Breeding("TotalTimeForEgg", "0", 0, 0)
                                                                * min(
                                                                    save.ItemQuantity[floor(this._ItemDragID)],
                                                                    Breeding("TotalEggCapacity", "UsingEggInv", 0, 0)
                                                                )
                                                            save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                              - Breeding("TotalEggCapacity", "UsingEggInv", 0, 0))
                                                    else:
                                                        i = save.ItemDefinitionsGET
                                                        if "BOTTLED_WIND" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                            save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                              - 1)
                                                            save.PixelHelperActor[23].ActorEvents_577._GenINFO[34] = 21600
                                                              + save.PixelHelperActor[23].ActorEvents_577._GenINFO[34]
                                                            e = 0
                                                            while e < 6:
                                                                e += 1
                                                                save.DummyPixelType = 10
                                                                save.DummyNumber = 140
                                                                  + randomInt(-13, 13)
                                                                createRecycledActor(
                                                                    getActorType(38),
                                                                    getMouseX()
                                                                      - randomInt(-20, 20),
                                                                    getMouseY()
                                                                      - randomInt(-25, 5), 0
                                                                )
                                                        else:
                                                            i = save.ItemDefinitionsGET
                                                            if "FARM_COMPOST" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                                  - 1)
                                                                save.PixelHelperActor[24].ActorEvents_623._GenINFO[69] = 14400
                                                                  + save.PixelHelperActor[24].ActorEvents_623._GenINFO[69]
                                                                e = 0
                                                                while e < 6:
                                                                    e += 1
                                                                    save.DummyPixelType = 10
                                                                    save.DummyNumber = randomInt(63, 83)
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                            else:
                                                                i = save.ItemDefinitionsGET
                                                                if "TIME_SAND" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                    save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                                      - 1)
                                                                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[70] = 21600
                                                                      + save.PixelHelperActor[24].ActorEvents_623._GenINFO[70]
                                                                    e = 0
                                                                    while e < 6:
                                                                        e += 1
                                                                        save.DummyPixelType = 10
                                                                        save.DummyNumber = randomInt(-13, 13)
                                                                        createRecycledActor(
                                                                            getActorType(38),
                                                                            getMouseX()
                                                                              - randomInt(-20, 20),
                                                                            getMouseY()
                                                                              - randomInt(-25, 5), 0
                                                                        )
                                                                else:
                                                                    i = save.ItemDefinitionsGET
                                                                    if "SUMMONER_STONE" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                        save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                                          - 1)
                                                                        save.PixelHelperActor[24].ActorEvents_623._GenINFO[140] = 14400
                                                                          + save.PixelHelperActor[24].ActorEvents_623._GenINFO[140]
                                                                        e = 0
                                                                        while e < 6:
                                                                            e += 1
                                                                            save.DummyPixelType = 10
                                                                            save.DummyNumber = randomInt(135, 153)
                                                                            createRecycledActor(
                                                                                getActorType(38),
                                                                                getMouseX()
                                                                                  - randomInt(-20, 20),
                                                                                getMouseY()
                                                                                  - randomInt(-25, 5), 0
                                                                            )
                                                                    else:
                                                                        i = save.ItemDefinitionsGET
                                                                        if "GAMER_SOIL" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                                            save.ItemQuantity[floor(this._ItemDragID)] = max(0, save.ItemQuantity[floor(this._ItemDragID)]
                                                                              - 1)
                                                                            save.PixelHelperActor[23].ActorEvents_577._GenINFO[37] = 28800
                                                                              + save.PixelHelperActor[23].ActorEvents_577._GenINFO[37]
                                                                            e = 0
                                                                            while e < 6:
                                                                                e += 1
                                                                                save.DummyPixelType = 10
                                                                                save.DummyNumber = randomInt(-13, 13)
                                                                                createRecycledActor(
                                                                                    getActorType(38),
                                                                                    getMouseX()
                                                                                      - randomInt(-20, 20),
                                                                                    getMouseY()
                                                                                      - randomInt(-25, 5), 0
                                                                                )
                                                                        elif "GemP36" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                                                            this._TRIGGERtext = "2hrOfPoppyFish"
                                                                            this._customEvent_OpenEventBox2()
                                                                        elif "GemP37" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                                                            this._TRIGGERtext = "2hrOfOrionFeathers"
                                                                            this._customEvent_OpenEventBox2()
                                                                        elif "Quest112" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                                                            this._TRIGGERtext = "2hrOfBubbaMeat"
                                                                            this._customEvent_OpenEventBox2()
                                                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                                                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                            else:
                                                i = save.ItemDefinitionsGET
                                                if "EVENT_WISH" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                    if "Colosseum" not in getCurrentSceneName()
                                                        and save.NONdummies[46] != 1
                                                        and save.MenuType2 == 0
                                                        and save.CurrentMap != 73
                                                        and save.CurrentMap != 42
                                                        and save.CurrentMap != 102
                                                        and save.CurrentMap != 41
                                                        and save.CurrentMap != 72
                                                        and "GrasslandsF" != getCurrentSceneName()
                                                        and "zDesertCalmD" != getCurrentSceneName()
                                                        and "GrasslandsF" != getCurrentSceneName()
                                                        and "BOSS" not in getCurrentSceneName().toUpperCase()
                                                        and "wLavaAhole" != getCurrentSceneName()
                                                        and save.CurrentMap != 166:
                                                        eventStatus()
                                                else:
                                                    i = save.ItemDefinitionsGET
                                                    if "SPELUNKY_PAGE" == i[str(save.InventoryOrder[floor(this._ItemDragID)])].Type:
                                                        if save.OptionsListAccount[410] >= Spelunk("MaxDailyPageReads", 0, 0):
                                                            save.PopupType = 180
                                                            save.DummyNumber = 0
                                                            createRecycledActor(
                                                                getActorType(40),
                                                                getMouseX() - 70,
                                                                getMouseY() - 30, 0
                                                            )
                                                        elif save.ItemQuantity[floor(this._ItemDragID)] < 99.9:
                                                            save.PopupType = 179
                                                            save.DummyNumber = 0
                                                            createRecycledActor(
                                                                getActorType(40),
                                                                getMouseX() - 70,
                                                                getMouseY() - 30, 0
                                                            )
                                                        else:
                                                            i = save.ItemDefinitionsGET
                                                            r = i[str(save.InventoryOrder[floor(this._ItemDragID)])].ID
                                                            save.DummyNumber = r
                                                            e = 0
                                                            while e < len(CustomLists.SpelunkChapters[floor(save.DummyNumber)]):
                                                                i = e++
                                                                if randomFloat() < min(0.5, (i + 0.5) / 4)
                                                                    and save.ItemQuantity[floor(this._ItemDragID)] >= CustomLists.SpelunkChapters[floor(save.DummyNumber)][round(len(CustomLists.SpelunkChapters[floor(save.DummyNumber)]) - (i + 1))][5]
                                                                    or round(len(CustomLists.SpelunkChapters[floor(save.DummyNumber)]) - (i + 1)) == 0:
                                                                    save.OptionsListAccount[410] += 1
                                                                    save.Spelunk[8][round(4
                                                                      * save.DummyNumber
                                                                      + round(len(CustomLists.SpelunkChapters[floor(save.DummyNumber)])
                                                                      - (i + 1)))] += Spelunk("PageReadingLVgains", save.ItemQuantity[floor(this._ItemDragID)], 0)
                                                                    save.PopupType = save.DummyNumber
                                                                    save.DummyText2 = "SpelunkRead"
                                                                    r = Engine.engine
                                                                    save.DummyNumber2 = Spelunk(
                                                                        "PageReadingLVgains",
                                                                        save.ItemQuantity[floor(this._ItemDragID)], 0
                                                                    )
                                                                    save.DummyNumber3 = i
                                                                    createRecycledActor(
                                                                        getActorType(262),
                                                                        min(865, getMouseX()
                                                                          - 12),
                                                                        getMouseY() - 12, 0
                                                                    )
                                                                    save.DummyPixelType = 10
                                                                    e = Engine.engine
                                                                    save.DummyNumber = CustomLists.SpelunkChapters[floor(save.DummyNumber)][i][6]
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    createRecycledActor(
                                                                        getActorType(38),
                                                                        getMouseX()
                                                                          - randomInt(-20, 20),
                                                                        getMouseY()
                                                                          - randomInt(-25, 5), 0
                                                                    )
                                                                    if save.QuestComplete.Toobus_Goobus3 == 0:
                                                                        save.QuestStatus.Toobus_Goobus3[0] = 1
                                                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                                                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                                                                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                                                    SaveGamee()
                                                                    break
```

**Uses:** `AFKgains`, `ArcaneType`, `Breeding`, `DialogueETC`, `Dreamstuff`, `GetBuffBonuses`, `SaveGamee`, `Spelunk`, `Summoning`, `Talent`, `Thingies`, `TotalTalentPoints`, `Windwalker`, `_customEvent_OpenEventBox`, `_customEvent_OpenEventBox2`, `eventStatus`, `getValue`, `getXVelocity`, `indexOf`, `push`, `shout`, `toUpperCase`  
**Reads:** `AFKtarget`, `AttackLoadout`, `BuffsActive`, `BundlesReceived`, `CharacterClass`, `ChestMap`, `ChestOrder`, `ChestQuantity`, `ChestSlotsOwned`, `CookMaster`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyList2`, `DummyMap`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber4`, `DummyPixelType`, `DummyText`, `DummyText2`, `DummyText3`, `Exp0`, `ExpReq0`, `ExpType`, `FamilyValuesMap`, `GemItemsPurchased`, `GemsOwned`, `GetPlayersUsernames`, `InvStorageUsed`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `Lv0`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerStuff`, `PopupType`, `QuestComplete`, `QuestStatus`, `SkillLevels`, `Spelunk`, `TalPresetATTACKS`, `TalPresetLISTS`, `TimeAway`, `TowerInfo`, `UserInfo`  

### _event_InvItem5custom

**Tables:** `RANDOlist[22]`, `RANDOlist[22][*]`, `RANDOlist[23]`, `RANDOlist[23][*]`, `RANDOlist[77]`, `RANDOlist[77][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled
    and this._PixelType == 2
    and save.MenuType == 1
    and getMouseY() > 135
    and getMouseY() < 430
    and getMouseX() > 640
    and getMouseX() < 935:
    this._dummynumber = round(
        floor((getMouseX() - 640) / 74)
        + 4 * floor((getMouseY() - 135) / 74)
        + 16 * save.InventorySelected
    )
    if this._ItemDragID == this._dummynumber and this._DummyType2Dead == 7:
        e = save.ItemDefinitionsGET
        if "dCardPack" == e[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen:
            if save.ItemQuantity[floor(this._ItemDragID)] >= 1:
                if "CardPack1" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.BlockMovement = 2.6
                    for index in range(3):
                        if randomInt(1, 100) > 5:
                            save.DummyNumber = randomInt(1, 100)
                            if save.DummyNumber < 60:
                                r = Engine.engine
                                save.DummyText2 = "CardsA" + round(randomInt(0, 15))
                            elif save.DummyNumber < 97:
                                r = Engine.engine
                                save.DummyText2 = "CardsC" + round(randomInt(1, 12))
                            else:
                                save.DummyText2 = "CardsC16"
                        else:
                            r = Engine.engine
                            save.DummyNumber = randomInt(1, 100)
                            if save.DummyNumber < 10
                                or RunCodeOfTypeXforThingY("CardLv", "wolfC") < 4
                                and RunCodeOfTypeXforThingY("CardLv", "wolfA") > 2
                                and RunCodeOfTypeXforThingY("CardLv", "wolfB") > 2:
                                save.DummyText2 = "CardsZ14"
                            elif save.DummyNumber < 40:
                                save.DummyText2 = "CardsZ0"
                            elif save.DummyNumber < 75:
                                save.DummyText2 = "CardsZ1"
                            else:
                                save.DummyText2 = "CardsZ2"
                        if "CardsA15" == save.DummyText2:
                            save.DummyText2 = "CardsA16"
                        e = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                        o = save.ItemDefinitionsGET
                        save.DummyList2 = e[str(o[save.DummyText2].desc_line1)]
                        r = Engine.engine
                        save.DummyNumber = randomInt(1, 100)
                        if save.DummyNumber < 51:
                            save.DummyNumber = 1
                            save.DummyText3 = "nah"
                        elif save.DummyNumber < 86:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(1, 2) + 1
                            save.DummyText3 = "CardsBorder2"
                        else:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(2, 2) + 1
                            save.DummyText3 = "CardsBorder3"
                        r = save.DummyText2
                        temp = save.DummyNumber
                        e = save.OtherPlayers
                        m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        o = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething(r, temp, 0, index, 2, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                elif "CardPack2" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.BlockMovement = 2.6
                    for index2 in range(4):
                        if randomInt(1, 100) > 13:
                            save.DummyNumber = randomInt(1, 100)
                            if save.DummyNumber < 42:
                                r = Engine.engine
                                save.DummyText2 = "CardsB" + round(randomInt(1, 13))
                            elif save.DummyNumber < 80:
                                r = Engine.engine
                                save.DummyText2 = "CardsD" + round(randomInt(1, 11))
                            else:
                                r = Engine.engine
                                save.DummyText2 = "CardsD" + round(randomInt(16, 21))
                        else:
                            r = Engine.engine
                            save.DummyNumber = randomInt(1, 100)
                            if save.DummyNumber < 5
                                or RunCodeOfTypeXforThingY("CardLv", "Boss2C") < 4
                                and RunCodeOfTypeXforThingY("CardLv", "Boss2A") > 2
                                and RunCodeOfTypeXforThingY("CardLv", "Boss2B") > 2:
                                save.DummyText2 = "CardsZ15"
                            elif save.DummyNumber < 10:
                                save.DummyText2 = "CardsA15"
                            elif save.DummyNumber < 25:
                                save.DummyText2 = "CardsZ0"
                            elif save.DummyNumber < 47:
                                save.DummyText2 = "CardsZ1"
                            elif save.DummyNumber < 66:
                                save.DummyText2 = "CardsZ2"
                            elif save.DummyNumber < 73:
                                save.DummyText2 = "CardsZ4"
                            elif save.DummyNumber < 87:
                                if randomInt(1, 3) == 1:
                                    save.DummyText2 = "CardsZ6"
                                else:
                                    save.DummyText2 = "CardsZ5"
                            elif randomInt(1, 3) == 1:
                                save.DummyText2 = "CardsZ7"
                            else:
                                save.DummyText2 = "CardsZ3"
                        if "CardsD8" == save.DummyText2:
                            r = Engine.engine
                            save.DummyText2 = "CardsD" + round(randomInt(1, 7))
                        if "CardsD4" == save.DummyText2:
                            r = Engine.engine
                            save.DummyText2 = "CardsD" + round(randomInt(1, 3))
                        e = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                        o = save.ItemDefinitionsGET
                        save.DummyList2 = e[str(o[save.DummyText2].desc_line1)]
                        r = Engine.engine
                        save.DummyNumber = randomInt(1, 100)
                        if save.DummyNumber < 27:
                            save.DummyNumber = 1
                            save.DummyText3 = "nah"
                        elif save.DummyNumber < 57:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(1, 2) + 1
                            save.DummyText3 = "CardsBorder2"
                        elif save.DummyNumber < 84:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(2, 2) + 1
                            save.DummyText3 = "CardsBorder3"
                        else:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(3, 2) + 1
                            save.DummyText3 = "CardsBorder4"
                        r = save.DummyText2
                        temp = save.DummyNumber
                        e = save.OtherPlayers
                        m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        o = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething(r, temp, 0, index2, 3, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                elif "CardPack5" == str(save.InventoryOrder[floor(this._ItemDragID)])
                    or "CardPack3" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.BlockMovement = 2.6
                    for index3 in range(4):
                        if randomInt(1, 100) > 10 and index3 != 3:
                            if "CardPack3" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                save.DummyNumber = randomInt(1, 100)
                                if save.DummyNumber < 62:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsE" + round(randomInt(0, 15))
                                elif save.DummyNumber < 65:
                                    save.DummyText2 = "CardsD4"
                                elif save.DummyNumber < 68:
                                    save.DummyText2 = "CardsD8"
                                elif randomFloat() < 0.84:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsF" + round(randomInt(2, 10))
                                else:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsF"
                                      + round(randomInt(17, 18))
                            else:
                                r = Engine.engine
                                save.DummyNumber = randomInt(1, 100)
                                if save.DummyNumber < 76:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsG" + round(randomInt(1, 14))
                                elif save.DummyNumber < 77:
                                    save.DummyText2 = "CardsD4"
                                elif save.DummyNumber < 79:
                                    save.DummyText2 = "CardsD8"
                                elif randomFloat() < 0.08:
                                    save.DummyText2 = "CardsF1"
                                elif randomFloat() < 0.58:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsF"
                                      + round(randomInt(11, 16))
                                else:
                                    r = Engine.engine
                                    save.DummyText2 = "CardsF"
                                      + round(randomInt(19, 23))
                        else:
                            if "CardPack3" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                                r = Engine.engine
                                save.DummyNumber = randomInt(0, 100)
                            else:
                                r = Engine.engine
                                save.DummyNumber = randomInt(64, 133)
                            if save.DummyNumber < 2
                                or "CardPack3" == str(save.InventoryOrder[floor(this._ItemDragID)])
                                and RunCodeOfTypeXforThingY("CardLv", "Boss3C") < 4
                                and RunCodeOfTypeXforThingY("CardLv", "Boss3A") > 2
                                and RunCodeOfTypeXforThingY("CardLv", "Boss3B") > 2:
                                save.DummyText2 = "CardsZ16"
                            elif save.DummyNumber < 4:
                                save.DummyText2 = "CardsA15"
                            elif save.DummyNumber < 6:
                                save.DummyText2 = "CardsZ0"
                            elif save.DummyNumber < 9:
                                save.DummyText2 = "CardsZ1"
                            elif save.DummyNumber < 14:
                                save.DummyText2 = "CardsZ2"
                            elif save.DummyNumber < 18:
                                save.DummyText2 = "CardsZ3"
                            elif save.DummyNumber < 27:
                                save.DummyText2 = "CardsZ4"
                            elif save.DummyNumber < 45:
                                save.DummyText2 = "CardsZ5"
                            elif save.DummyNumber < 64:
                                save.DummyText2 = "CardsZ6"
                            elif save.DummyNumber < 71:
                                save.DummyText2 = "CardsZ12"
                            elif save.DummyNumber < 83:
                                save.DummyText2 = "CardsZ7"
                            elif save.DummyNumber < 94:
                                save.DummyText2 = "CardsZ8"
                            elif save.DummyNumber < 104:
                                save.DummyText2 = "CardsZ9"
                            elif save.DummyNumber < 120:
                                save.DummyText2 = "CardsZ10"
                            elif save.DummyNumber < 125:
                                save.DummyText2 = "CardsZ13"
                            elif save.DummyNumber < 129:
                                save.DummyText2 = "CardsZ17"
                            else:
                                save.DummyText2 = "CardsZ11"
                        e = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                        o = save.ItemDefinitionsGET
                        save.DummyList2 = e[str(o[save.DummyText2].desc_line1)]
                        r = Engine.engine
                        save.DummyNumber = randomInt(1, 100)
                        if save.DummyNumber < 30:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(1, 2) + 1
                            save.DummyText3 = "CardsBorder2"
                        elif save.DummyNumber < 65:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(2, 2) + 1
                            save.DummyText3 = "CardsBorder3"
                        else:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(3, 2) + 1
                            save.DummyText3 = "CardsBorder4"
                        r = save.DummyText2
                        temp = save.DummyNumber
                        e = save.OtherPlayers
                        m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        o = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething(r, temp, 0, index3, 3, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                elif "CardPack4" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.BlockMovement = 2.6
                    for index4 in range(3):
                        if randomInt(1, 100) > 57 and index4 == 2:
                            save.DummyNumber = randomInt(1, 100)
                            if randomInt(1, 100) > 71:
                                if save.DummyNumber < 45:
                                    save.DummyText2 = "CardsX18"
                                elif save.DummyNumber < 77:
                                    save.DummyText2 = "CardsX19"
                                else:
                                    save.DummyText2 = "CardsX20"
                            elif save.DummyNumber < 25:
                                save.DummyText2 = "CardsX3"
                            elif save.DummyNumber < 42:
                                save.DummyText2 = "CardsX4"
                            elif save.DummyNumber < 51
                                or randomInt(0, 1) == 1
                                and save.OptionsListAccount[71] > 10000
                                and RunCodeOfTypeXforThingY("CardLv", "frogGR4") < 3:
                                save.DummyText2 = "CardsX21"
                            elif save.DummyNumber < 63:
                                save.DummyText2 = "CardsX5"
                            elif save.DummyNumber < 80:
                                save.DummyText2 = "CardsX11"
                            elif save.DummyNumber < 93:
                                save.DummyText2 = "CardsX12"
                            else:
                                save.DummyText2 = "CardsX13"
                        else:
                            r = Engine.engine
                            save.DummyNumber = randomInt(1, 100)
                            if save.DummyNumber < 16:
                                save.DummyText2 = "CardsX0"
                            elif save.DummyNumber < 20:
                                save.DummyText2 = "CardsX17"
                            elif save.DummyNumber < 30:
                                save.DummyText2 = "CardsX1"
                            elif save.DummyNumber < 42:
                                save.DummyText2 = "CardsX2"
                            elif save.DummyNumber < 52:
                                save.DummyText2 = "CardsX14"
                            elif save.DummyNumber < 55
                                or randomInt(0, 3) == 1
                                and save.OptionsListAccount[71] > 10000
                                and RunCodeOfTypeXforThingY("CardLv", "frogGG") < 3:
                                save.DummyText2 = "CardsX22"
                            elif save.DummyNumber < 62:
                                save.DummyText2 = "CardsX15"
                            elif save.DummyNumber < 70:
                                save.DummyText2 = "CardsX6"
                            elif save.DummyNumber < 78:
                                save.DummyText2 = "CardsX9"
                            elif save.DummyNumber < 86:
                                save.DummyText2 = "CardsX7"
                            elif save.DummyNumber < 92:
                                save.DummyText2 = "CardsX16"
                            elif save.DummyNumber < 97:
                                save.DummyText2 = "CardsX8"
                            else:
                                save.DummyText2 = "CardsX10"
                        e = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
                        o = save.ItemDefinitionsGET
                        save.DummyList2 = e[str(o[save.DummyText2].desc_line1)]
                        r = Engine.engine
                        save.DummyNumber = randomInt(1, 100)
                        if save.DummyNumber < 36:
                            save.DummyNumber = 1
                            save.DummyText3 = "nah"
                        elif save.DummyNumber < 65:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(1, 2) + 1
                            save.DummyText3 = "CardsBorder2"
                        elif save.DummyNumber < 85:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(2, 2) + 1
                            save.DummyText3 = "CardsBorder3"
                        else:
                            r = Engine.engine
                            save.DummyNumber = save.DummyList2[2] * pow(3, 2) + 1
                            save.DummyText3 = "CardsBorder4"
                        r = save.DummyText2
                        temp = save.DummyNumber
                        e = save.OtherPlayers
                        m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        o = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething(r, temp, 0, index4, 3, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                elif "CardPack6" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    this._TRIGGERtext = "OpenW5Pack"
                    this._customEvent_OpenEventBox()
                elif "CardPack7" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    this._TRIGGERtext = "OpenW6Pack"
                    this._customEvent_OpenEventBox()
                save.ItemQuantity[floor(this._ItemDragID)] -= 1
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                SaveGamee()
                save.CloudSaveCD[0] = 237
                save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
        elif "Quest92" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenGiftmasPresent24"
            this._customEvent_OpenEventBox2()
        elif "Quest91" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenGiftmasGold24"
            this._customEvent_OpenEventBox2()
        elif "Quest49" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenSummerCooler"
            this._customEvent_OpenEventBox2()
        elif "Quest50" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenSummerOyster"
            this._customEvent_OpenEventBox()
        elif "Quest88" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenSummerGoldenOyster"
            this._customEvent_OpenEventBox2()
        elif "Quest39" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenLoveLetter"
            this._customEvent_OpenEventBox()
        elif "Quest40" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenChocoBox"
            this._customEvent_OpenEventBox()
        elif "Quest75" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenSpringBox"
            this._customEvent_OpenEventBox()
        elif "Quest85" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "3rdYearAnni"
            this._customEvent_OpenEventBox2()
        elif "Quest109" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenCropfallBasket"
            this._customEvent_OpenEventBox2()
        elif "Quest113" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "OpenGiftmasPresent25"
            this._customEvent_OpenEventBox3()
        elif "Quest117" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "GoldrushEventBox"
            this._customEvent_OpenEventBox3()
        elif "Quest42" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "EasterEgg"
            this._customEvent_OpenEventBox()
        elif "Quest43" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "EasterCandyBunny"
            this._customEvent_OpenEventBox()
        elif "Quest44" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "EasterGoldEgg"
            this._customEvent_OpenEventBox()
        elif "Quest70" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "iOSbox"
            this._customEvent_OpenEventBox()
        elif "Quest71" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            temp = randomFloatBetween(0, 100)
            save.DummyNumber = temp
            if save.DummyNumber < 0.01:
                for index5 in range(10):
                    save.DummyText2 = "PremiumGem"
                    save.DummyNumber = 1000
                    r = save.DummyText2
                    temp = save.DummyNumber
                    e = save.OtherPlayers
                    m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(r, temp, 0, index5, 10, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif save.DummyNumber < 0.1:
                for index6 in range(4):
                    save.DummyText2 = "PremiumGem"
                    save.DummyNumber = 250
                    r = save.DummyText2
                    temp = save.DummyNumber
                    e = save.OtherPlayers
                    m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(r, temp, 0, index6, 5, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif save.DummyNumber < 1:
                for index7 in range(4):
                    save.DummyText2 = "PremiumGem"
                    save.DummyNumber = 50
                    r = save.DummyText2
                    temp = save.DummyNumber
                    e = save.OtherPlayers
                    m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(r, temp, 0, index7, 5, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif save.DummyNumber < 20:
                for index8 in range(3):
                    save.DummyText2 = "PremiumGem"
                    save.DummyNumber = randomInt(2, 10)
                    r = save.DummyText2
                    temp = save.DummyNumber
                    e = save.OtherPlayers
                    m = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    o = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(r, temp, 0, index8, 3, m, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            else:
                for index9 in range(randomInt(2, 4)):
                    e = save.OtherPlayers
                    r = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    temp = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething("PremiumGem", 1, 0, index9, 5, r, 0, temp, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            save.ItemQuantity[floor(this._ItemDragID)] -= 1
            if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            SaveGamee()
            save.CloudSaveCD[0] = 237
            save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
        elif "Quest64" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            this._TRIGGERtext = "Xmas2021"
            this._customEvent_OpenEventBox()
        elif "Quest86" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            if save.OptionsListAccount[243] == 0:
                save.MenuType = 0
                save.MenuType2 = 0
                save.DummyText3 = "AhoopsBlob"
                createRecycledActor(
                    getActorType(358), 66, 391, 0
                )
            else:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                save.DummyText = str(DialogueETC("Basketball", "You_have_to_wait_another_"
                  + round(save.OptionsListAccount[423 = Hoops cooldown, seconds])
                  + "_seconds_to_play!", getScreenX()
                  + 668, getScreenY() + 79))
        elif "Quest104" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            if save.OptionsListAccount[441 = Darts cooldown, seconds] == 0:
                save.MenuType = 0
                save.MenuType2 = 87
            else:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                save.DummyText = str(DialogueETC("Darts", "You_have_to_wait_another_"
                  + round(save.OptionsListAccount[439])
                  + "_seconds_to_play!", getScreenX()
                  + 668, getScreenY() + 79))
        elif "Quest38" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            temp = randomFloatBetween(0, 250)
            save.DummyNumber = temp
            if save.DummyNumber < 0.5:
                save.DummyText2 = "Trophy9"
                save.DummyNumber = 1
            elif save.DummyNumber < 45.5:
                if save.DummyNumber < 1.2:
                    save.DummyText2 = "FoodPotYe3"
                else:
                    save.DummyText2 = "FoodPotYe2"
                save.DummyNumber = 400
            elif save.DummyNumber < 77.5:
                save.DummyText2 = "PremiumGem"
                save.DummyNumber = 25
            elif save.DummyNumber < 80.5:
                save.DummyText2 = "PremiumGem"
                save.DummyNumber = 69
            elif save.DummyNumber < 150:
                if save.DummyNumber < 102.5:
                    save.DummyText2 = "StoneA3b"
                    save.DummyNumber = 1
                elif save.DummyNumber < 120:
                    save.DummyText2 = "StoneW2"
                    save.DummyNumber = 3
                elif save.DummyNumber < 137.5:
                    save.DummyText2 = "StoneA2"
                    save.DummyNumber = 4
                else:
                    if save.DummyNumber < 138.25:
                        save.DummyText2 = "StonePremLUK"
                    elif save.DummyNumber < 143.75:
                        save.DummyText2 = "StoneHelm6"
                    else:
                        save.DummyText2 = "StoneW6"
                    save.DummyNumber = 1
            elif save.DummyNumber < 187.5:
                if save.DummyNumber < 170:
                    save.DummyText2 = "ExpBalloon1"
                    temp = randomInt(1, 4)
                elif save.DummyNumber < 182.5:
                    save.DummyText2 = "ExpBalloon2"
                    temp = randomInt(1, 3)
                else:
                    save.DummyText2 = "ExpBalloon3"
                    temp = randomInt(1, 2)
                save.DummyNumber = temp
            elif save.DummyNumber < 200:
                save.DummyText2 = "ResetFrag"
                save.DummyNumber = 3
            elif save.DummyNumber < 243.5:
                if save.DummyNumber < 203.75:
                    save.DummyText2 = "Timecandy4"
                elif save.DummyNumber < 210:
                    save.DummyText2 = "Timecandy3"
                elif save.DummyNumber < 222.5:
                    save.DummyText2 = "Timecandy2"
                else:
                    save.DummyText2 = "Timecandy1"
                save.DummyNumber = 1
            else:
                save.DummyText2 = "PremiumGem"
                save.DummyNumber = 25
            r = save.DummyText2
            temp = save.DummyNumber
            m = randomInt(0, 2)
            e = save.OtherPlayers
            o = e[UserInfo_entry].ActorEvents_20._PlayerNode
            e = save.OtherPlayers
            i = e[UserInfo_entry].getXCenter() - 16
            e = save.OtherPlayers
            DropSomething(r, temp, 0, m, 2, o, 0, i, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            save.ItemQuantity[floor(this._ItemDragID)] -= 1
            if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            SaveGamee()
            save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
        elif "GemP9" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "GemP10" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "GemP19" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "GemP25" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "GemP35" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            save.MenuType = 0
            save.MenuType2 = 0
            save.BlockMovement = 2.6
            save.DummyNumberSafe = 0
            for index10 in range(3):
                if "GemP19" != str(save.InventoryOrder[floor(this._ItemDragID)])
                    and "GemP25" != str(save.InventoryOrder[floor(this._ItemDragID)])
                    and "GemP35" != str(save.InventoryOrder[floor(this._ItemDragID)])
                    or not (index10 > 0):
                    temp = randomFloatBetween(0, 100)
                    save.DummyNumber = temp
                    if "GemP9" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        if save.DummyNumber >= 67:
                            save.DummyNumberSafe = 1
                        if save.DummyNumberSafe == 0 and index10 == 2:
                            save.DummyNumber = randomFloatBetween(67, 100)
                        r = floor(len(CustomLists.RANDOlist[22]) / 2)
                        for index11 in range(r):
                            if save.DummyNumber < CustomLists.RANDOlist[22][2 * index11 + 1]:
                                r = Engine.engine
                                save.DummyText2 = str(CustomLists.RANDOlist[22][2
                                  * index11])
                                break
                    elif "GemP19" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        r = Engine.engine
                        save.DummyText2 = str(CustomLists.RANDOlist[77][randomInt(0, round(len(CustomLists.RANDOlist[77])
                          - 1))])
                    elif "GemP25" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        r = Engine.engine
                        save.DummyText2 = "ObolHyper" + randomInt(0, 3)
                    elif "GemP35" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        r = Engine.engine
                        save.DummyText2 = "ObolHyperB" + randomInt(0, 3)
                    else:
                        if save.DummyNumber >= 65:
                            save.DummyNumberSafe = 1
                        if save.DummyNumberSafe == 0 and index10 == 2:
                            save.DummyNumber = randomFloatBetween(65, 100)
                        r = 0
                        while r < floor(len(CustomLists.RANDOlist[23]) / 2):
                            temp = r++
                            if save.DummyNumber < CustomLists.RANDOlist[23][2 * temp + 1]:
                                r = Engine.engine
                                save.DummyText2 = str(CustomLists.RANDOlist[23][2
                                  * temp])
                                break
                    r = save.DummyText2
                    e = save.OtherPlayers
                    temp = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    o = save.OtherPlayers
                    m = o[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(r, 1, 0, index10, 3, temp, 0, m, e[UserInfo_entry].ActorEvents_20._PlayerNode)
            save.ItemQuantity[floor(this._ItemDragID)] -= 1
            if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            SaveGamee()
            save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
```

**Uses:** `DialogueETC`, `DropSomething`, `RunCodeOfTypeXforThingY`, `SaveGamee`, `_customEvent_OpenEventBox`, `_customEvent_OpenEventBox2`, `_customEvent_OpenEventBox3`, `getXCenter`, `shout`  
**Reads:** `BlockMovement`, `CloudSaveCD`, `CustomLists`, `DummyList2`, `DummyNumber`, `DummyNumberSafe`, `DummyText`, `DummyText2`, `DummyText3`, `InventoryOrder`, `InventorySelected`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType`, `MenuType2`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

### _event_InvItem6custom

**Tables:** `RANDOlist[28]`, `RANDOlist[40]`, `RANDOlist[40][*]`, `RANDOlist[41][*]`, `TalentOrder[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled
    and this._PixelType == 2
    and save.MenuType == 1
    and getMouseY() > 135
    and getMouseY() < 430
    and getMouseX() > 640
    and getMouseX() < 935:
    this._dummynumber = round(
        floor((getMouseX() - 640) / 74)
        + 4 * floor((getMouseY() - 135) / 74)
        + 16 * save.InventorySelected
    )
    if this._ItemDragID == this._dummynumber and this._DummyType2Dead == 7:
        if "ClassSwap" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "ClassSwapB" == str(save.InventoryOrder[floor(this._ItemDragID)])
            or "ClassSwapC" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            if save.CharacterClass == 29
                and save.OptionsListAccount[387] == 1
                and save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < 6:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 20
                save.DummyText = str(DialogueETC("Lava_Flame2", "No_resetting,_it's_part_of_the_rules.", getScreenX()
                  + 50, getScreenY() + 50))
            elif "ClassSwapB" == str(save.InventoryOrder[floor(this._ItemDragID)])
                and (save.CharacterClass in (25, 22, 12, 10, 36, 34, 999, 999))
                or "ClassSwap" == str(save.InventoryOrder[floor(this._ItemDragID)])
                and (save.CharacterClass >= 8 and save.CharacterClass <= 9 or save.CharacterClass >= 20 and save.CharacterClass <= 21 or save.CharacterClass >= 32 and save.CharacterClass <= 33)
                or "ClassSwapC" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                for e in range(15):
                    save.SkillLevels[floor(CustomLists.TalentOrder[floor(e
                      + 15 * (save.CharacterClass - 1))])] = 0
                    save.TalPresetLISTS[0][floor(CustomLists.TalentOrder[floor(e
                      + 15 * (save.CharacterClass - 1))])] = 0
                    save.TalPresetLISTS[1][floor(CustomLists.TalentOrder[floor(e
                      + 15 * (save.CharacterClass - 1))])] = 0
                for e in range(floor(min(len(save.SkillLevels), 615))):
                    save.SkillLevels[e] = 0
                for e in range(floor(min(len(save.TalPresetLISTS[0]), 615))):
                    save.TalPresetLISTS[0][e] = 0
                for e in range(floor(min(len(save.TalPresetLISTS[1]), 615))):
                    save.TalPresetLISTS[1][e] = 0
                t = floor(min(len(save.AttackLoadout), len(save.TalPresetATTACKS)))
                for e in range(t):
                    save.DummyNumber = e
                    for index in range(6):
                        if save.DummyNumber < len(save.AttackLoadout)
                            and "Null" != save.AttackLoadout[floor(save.DummyNumber)][index]:
                            save.AttackLoadout[floor(save.DummyNumber)][index] = "Null"
                        if save.DummyNumber < len(save.TalPresetATTACKS[0])
                            and "Null" != save.TalPresetATTACKS[0][floor(save.DummyNumber)][index]:
                            save.TalPresetATTACKS[0][floor(save.DummyNumber)][index] = "Null"
                        if save.DummyNumber < len(save.TalPresetATTACKS[1])
                            and "Null" != save.TalPresetATTACKS[1][floor(save.DummyNumber)][index]:
                            save.TalPresetATTACKS[1][floor(save.DummyNumber)][index] = "Null"
                if "ClassSwapC" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    this._dummynumber3 = 1
                    if "Blank" != save.EquipmentOrder[0][0]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][1]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][2]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][3]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][4]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][5]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][6]:
                        this._dummynumber3 = 0
                    if "Blank" != save.EquipmentOrder[0][7]:
                        this._dummynumber3 = 0
                    if this._dummynumber3 == 1:
                        save.CharacterClass = 1
                        save.Lv0[0] = 5
                        save.Exp0[0] = 0
                        save.ExpReq0[0] = 15
                        save.QuestComplete.Promotheus2 = 0
                        save.QuestComplete.Speccius2 = 0
                        save.QuestComplete.Eliteus2 = 0
                        save.QuestComplete.Masterius2 = 0
                        save.ItemQuantity[floor(this._ItemDragID)] -= 1
                        if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                            save.ItemQuantity[floor(this._ItemDragID)] = 0
                            save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                        i = 0
                        while i < 15:
                            e = i
                            i += 1
                            if e >= 10:
                                save.SkillLevelsMAX[floor(CustomLists.TalentOrder[e])] = -1
                else:
                    if save.CharacterClass >= 8
                        and save.CharacterClass <= 9
                        or save.CharacterClass >= 20
                        and save.CharacterClass <= 21
                        or save.CharacterClass >= 32
                        and save.CharacterClass <= 33:
                        if save.CharacterClass % 2 == 0:
                            t = round(save.CharacterClass + 1)
                        else:
                            e = Engine.engine
                            t = round(save.CharacterClass - 1)
                        save.CharacterClass = t
                    elif save.CharacterClass == 25:
                        save.CharacterClass = 22
                    elif save.CharacterClass == 22:
                        save.CharacterClass = 25
                    elif save.CharacterClass == 12:
                        save.CharacterClass = 10
                    elif save.CharacterClass == 10:
                        save.CharacterClass = 12
                    elif save.CharacterClass == 36:
                        save.CharacterClass = 34
                    elif save.CharacterClass == 34:
                        save.CharacterClass = 36
                    e = Engine.engine
                    save.DummyList = ReturnClasses(save.CharacterClass)
                    for e in range(len(save.DummyList)):
                        save.DummyNumber = e
                        for index2 in range(15):
                            if save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(index2 + 15 * (save.DummyList[floor(save.DummyNumber)] - 1))])] < 100:
                                save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(index2
                                  + 15 * (save.DummyList[floor(save.DummyNumber)]
                                  - 1))])] = 100
                    save.ItemQuantity[floor(this._ItemDragID)] -= 1
                    if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                i = 0
                while i < 6:
                    i += 1
                    save.DummyPixelType = 10
                    save.DummyNumber = 120 + randomInt(-13, 13)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                SaveGamee()
        elif "ResetBox" == str(save.InventoryOrder[floor(this._ItemDragID)]):
            for index3 in range(len(save.PostOfficeInfo[3])):
                save.PostOfficeInfo[3][index3][0] = 0
            save.ItemQuantity[floor(this._ItemDragID)] -= 1
            if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            i = 0
            while i < 6:
                i += 1
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
            SaveGamee()
        elif "FILLERZZZZZLOOOLxD69420" != str(save.InventoryOrder[floor(this._ItemDragID)])
            and "Quest28" != str(save.InventoryOrder[floor(this._ItemDragID)]):
            if "Gfoodcoupon" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                this._dummynumber3 = randomFloat()
                if this._dummynumber3 < 0.05:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG6"
                elif this._dummynumber3 < 0.09:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG5"
                elif this._dummynumber3 < 0.2:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG3"
                elif this._dummynumber3 < 0.35:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG2"
                elif this._dummynumber3 < 0.6:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG1"
                else:
                    save.InventoryOrder[floor(this._ItemDragID)] = "FoodG4"
            elif "GfoodcouponS" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                this._dummynumber3 = randomInt(1, 32)
                if str(save.InventoryOrder[floor(max(0, this._ItemDragID - 4))]).startswith("EquipmentStatues")
                    and randomFloat() < 0.25:
                    this._dummynumber3 = StringTools.replace(str(save.InventoryOrder[floor(max(0, this._ItemDragID - 4))]), "EquipmentStatues", "")
                while save.StatueLevels[round(this._dummynumber3 - 1)][0] < 1
                    and this._dummynumber3 != 1:
                    this._dummynumber3 = randomInt(1, 32)
                    if str(save.InventoryOrder[floor(max(0, this._ItemDragID - 4))]).startswith("EquipmentStatues")
                        and randomFloat() < 0.25:
                        this._dummynumber3 = StringTools.replace(str(save.InventoryOrder[floor(max(0, this._ItemDragID - 4))]), "EquipmentStatues", "")
                save.InventoryOrder[floor(this._ItemDragID)] = "EquipmentStatues"
                  + round(this._dummynumber3)
            elif "Quest57" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.Lv0[8] >= 74.5:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Quest58"
            elif "GemP16" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if not (Dungon() > 0) and save.NONdummies[42] < 2:
                    if len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[79]) == 0:
                        i = 0
                        while i < 6:
                            i += 1
                            if save.ItemQuantity[floor(this._ItemDragID)] > 0:
                                save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                                  - 1)
                                save.PixelHelperActor[9].ActorEvents_498._TRIGGEREDtext = "h"
                                save.PixelHelperActor[9].shout("_customEvent_DungeonStuffs3")
                        if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                            save.ItemQuantity[floor(this._ItemDragID)] = 0
                            save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                        save.MenuType = 0
                        save.MenuType2 = 0
                        SaveGamee()
                        save.CloudSaveCD[0] = 237
                        save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
                else:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 20
                    save.DummyText = str(DialogueETC("Lava_Flame2", "No_no,_not_during_Happy_Hour!_Please_try_using_these_again_outside_of_the_dungeon_when_Happy_Hour_is_over!", getScreenX()
                      + 50, getScreenY() + 300))
            elif "Quest25" == str(save.InventoryOrder[floor(this._ItemDragID)])
                or "ItemsCoupon1" == str(save.InventoryOrder[floor(this._ItemDragID)])
                or "ItemsCoupon2" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if "ItemsCoupon1" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    this._dummynumber2 = randomInt(0, round(len(CustomLists.RANDOlist[40])
                      / 2) - 1)
                    i = str(CustomLists.RANDOlist[40][floor(2 * this._dummynumber2)])
                    t = CustomLists.RANDOlist[40][floor(2 * this._dummynumber2 + 1)]
                    s = randomInt(0, 4)
                    e = save.OtherPlayers
                    temp = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    o = e[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(i, t, 0, s, 5, temp, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                elif "Quest25" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                    if randomInt(1, 75) == 1:
                        e = save.OtherPlayers
                        i = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        t = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething("SmithingRecipes1", 0, 23, 6, 7, i, 0, t, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                    else:
                        i = randomInt(0, 4)
                        e = save.OtherPlayers
                        t = e[UserInfo_entry].ActorEvents_20._PlayerNode
                        e = save.OtherPlayers
                        s = e[UserInfo_entry].getXCenter() - 16
                        e = save.OtherPlayers
                        DropSomething("Grasslands1", 1, 0, i, 5, t, 0, s, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                else:
                    this._dummynumber2 = randomInt(0, round(len(CustomLists.RANDOlist[40])
                      / 2) - 1)
                    i = str(CustomLists.RANDOlist[41][floor(2 * this._dummynumber2)])
                    t = CustomLists.RANDOlist[41][floor(2 * this._dummynumber2 + 1)]
                    s = randomInt(0, 4)
                    e = save.OtherPlayers
                    temp = e[UserInfo_entry].ActorEvents_20._PlayerNode
                    e = save.OtherPlayers
                    o = e[UserInfo_entry].getXCenter() - 16
                    e = save.OtherPlayers
                    DropSomething(i, t, 0, s, 5, temp, 0, o, e[UserInfo_entry].ActorEvents_20._PlayerNode)
                save.ItemQuantity[floor(this._ItemDragID)] -= 1
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif str(save.InventoryOrder[floor(this._ItemDragID)]) in CustomLists.RANDOlist[28]:
                ItemUsed(
                    str(save.InventoryOrder[floor(this._ItemDragID)]),
                    save.ItemQuantity[floor(this._ItemDragID)]
                )
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest56" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.CurrentMap == 69:
                    getValueForScene(save.SceneEvents_n, "_bubbleLights")[0] = 1
                    getValueForScene(save.SceneEvents_n, "_bubbleLights")[1] = 1
                    getValueForScene(save.SceneEvents_n, "_bubbleLights")[2] = 1
            elif "Quest65" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.OptionsListAccount[91] < 1
                    and save.ItemQuantity[floor(this._ItemDragID)] > 2:
                    save.OptionsListAccount[91] = 1
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                    if save.CurrentMap == 150:
                        save.DummyNumber5 = 0
                        save.DummyText3 = "ChipJewel"
                        createRecycledActor(
                            getActorType(358), 1477, 825, 0
                        )
            elif "Quest66" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.OptionsListAccount[91] < 2
                    and save.ItemQuantity[floor(this._ItemDragID)] > 6:
                    save.OptionsListAccount[91] = 2
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                    if save.CurrentMap == 150:
                        save.DummyNumber5 = 1
                        save.DummyText3 = "ChipJewel"
                        createRecycledActor(
                            getActorType(358), 1468, 773, 0
                        )
            elif "Quest76" == str(save.InventoryOrder[floor(this._ItemDragID)])
                or "Quest77" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if "Quest77" != str(save.InventoryOrder[floor(this._ItemDragID)])
                    or "On" != str(eventStatus()):
                    if "Quest76" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        if this._ItemDragID % 4 < 2:
                            e = save.TimeAway
                            t = save.TimeAway.ShopRestock + 900
                        else:
                            e = save.TimeAway
                            t = save.TimeAway.ShopRestock - 900
                        e.ShopRestock = t
                    else:
                        e = save.TimeAway
                        e.ShopRestock = save.TimeAway.ShopRestock - 86400
                        save.OptionsListAccount[39] = round(save.OptionsListAccount[39]
                          + 1)
                        save.OptionsListAccount[315] = 1
                    save.ItemQuantity[floor(this._ItemDragID)] -= 1
                    if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                else:
                    save.PopupType = 173
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            elif "KeyFrag" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.OptionsListAccount[94] = round(save.OptionsListAccount[94]
                  + save.ItemQuantity[floor(this._ItemDragID)])
                save.DummyPixelType = 10
                save.DummyNumber = 120 + randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = 120 + randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = 120 + randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = 120 + randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = 120 + randomInt(-13, 13)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Whetstone" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.AnvilPAstats[0] = round(save.AnvilPAstats[0]
                  + (save.AnvilPAstats[3] + (save.AnvilPAstats[4]
                  + save.AnvilPAstats[5])))
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 360)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 360)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 360)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 360)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 360)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.AnvilPAstats[3] = 0
                save.AnvilPAstats[4] = 0
                save.AnvilPAstats[5] = 0
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest78" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if not isTransitioning():
                    save.BlockMovement = 1.263
                    if Windwalker("CompassTempest", 0, 0) == 1
                        or ArcaneType("TesseractArcanist", 0, 0) == 1:
                        Teleport(0)
                    else:
                        Teleport(120)
            elif "StonePremStatswap" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                ActionBlock("SwapPremStats", "None", this._ItemDragID, 0)
            elif "Quest80" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.MenuType = 0
                save.MenuType2 = 0
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 7
                if FarmingStuffs("BeanTradeQTY", 0, 0) > 1000000000:
                    t = str(DialogueETC("Crop_Transfer_Ticket", "'The_Ticket_says_your_crops_are_worth_a_staggering_"
                      + NotateNumber(FarmingStuffs("BeanTradeQTY", 0, 0), "Big")
                      + "_Magic_Beans._Drop_this_on_top_of_Legumulyte_to_make_the_transfer'", getScreenX()
                      + 280, getScreenY() + 120))
                else:
                    t = str(DialogueETC("Crop_Transfer_Ticket", "'The_Ticket_says_your_crops_are_worth_"
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans._Drop_this_on_top_of_Legumulyte_to_make_the_transfer'", getScreenX()
                      + 280, getScreenY() + 120))
                save.DummyText = t
                save.BlockMovement = 1
            elif "Quest114" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.OptionsListAccount[491] == 1:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    save.DummyText = str(DialogueETC("Wish", "I_already_came_true,_what_more_could_you_wish_for?", getScreenX()
                      + 580, getScreenY() + 140))
                elif save.OptionsListAccount[492] == 1:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    save.DummyText = str(DialogueETC("Wish", "You_already_used_me_today!_Come_back_in_"
                      + TimerDisplay(save.TimeAway.ShopRestock), getScreenX()
                      + 580, getScreenY() + 140))
                else:
                    save.MenuType = 0
                    save.MenuType2 = 0
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    if randomFloat() < Thingies("TomeWish_chance", 0, 0)
                        or round(save.OptionsListAccount[490]) >= 1 / Thingies("TomeWish_chance", 0, 0):
                        save.DummyText = str(DialogueETC("Wish", "YOU_DID_IT!_YOU_REALLY_DID_IT,_I_CAME_TRUEEEE!!!_Go_check_your_inventory,_I'm_a_Top_0.1%_Nametag_now!", getScreenX()
                          + 280, getScreenY() + 120))
                        save.InventoryOrder[floor(this._ItemDragID)] = "EquipmentNametag28"
                        save.ItemQuantity[floor(this._ItemDragID)] = 1
                        save.OptionsListAccount[491] = 1
                    else:
                        save.OptionsListAccount[490] = round(save.OptionsListAccount[490]
                          + 1)
                        save.DummyText = str(DialogueETC("Wish", "It_didn't_come_true._That's_"
                          + round(save.OptionsListAccount[490])
                          + "_days_in_a_row_now..._but_don't_give_up_hope!_Try_again_tomorrow!", getScreenX()
                          + 280, getScreenY() + 120))
                    save.OptionsListAccount[492] = 1
                    save.BlockMovement = 1
            elif "Quest93" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.ItemQuantity[floor(this._ItemDragID)] >= 1000:
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.OptionsListAccount[327] = 1
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest89" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                  + save.ItemQuantity[floor(this._ItemDragID)])
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 0)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 0)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 0)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 0)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 0)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest90" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.Holes[11][84] >= 12:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 7
                    save.DummyText = str(DialogueETC("Cavernous_Echoes", "OooOOooo!temp@_That's_enoooOoough_lanterns_for_you_today!temp@_You_can_use_more_tomorooOoow!", getScreenX()
                      + 580, getScreenY() + 140))
                else:
                    save.Holes[11][84] = round(save.Holes[11][84] + 1)
                    save.PixelHelperActor[25].ActorEvents_670._GenINFO[73] += 7200
                    if Holes("CavernsOwned", 0, 0) >= 4:
                        save.Holes[14][0] += 2
                    if Holes("CavernsOwned", 0, 0) >= 10:
                        save.Holes[14][2] += 2
                    if Holes("CavernsOwned", 0, 0) >= 13:
                        save.Holes[14][4] += 2
                    if Holes("CavernsOwned", 0, 0) >= 19:
                        save.Holes[14][6] += 2
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-10, 10)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.ItemQuantity[floor(this._ItemDragID)] -= 1
                    if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest96" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                this._TRIGGERtext = "1hrAethermoon"
                this._customEvent_OpenEventBox2()
            elif "Quest120" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 3
                if randomFloat() < 0.22:
                    save.DummyText = str(DialogueETC("Skeleton_Key", "You_got_a_Prisma_Bubble_fragment!_Check_it_in_Alchemy,_remember_you_need_10_for_a_full_Prisma!", 700, 150))
                    save.OptionsListAccount[383] = round(save.OptionsListAccount[383]
                      + 1)
                elif randomFloat() < 0.16:
                    save.DummyText = str(DialogueETC("Skeleton_Key", "You_got_a_Cosmic_Ball!_Check_it_in_Arcade_Shop,_use_them_to_double_the_bonus_of_any_LV._100_upgrade!", 700, 150))
                    save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                      + 1)
                else:
                    save.DummyNumber5 = 125
                      * pow(2, floor(9.65 * pow(randomFloat(), 5)))
                    save.OptionsListAccount[75] += save.DummyNumber5
                    save.DummyText = str(DialogueETC("Skeleton_Key", "You_got_"
                      + CommaNotation(save.DummyNumber5)
                      + "_Gold_Balls_for_the_Arcade!", 700, 150))
                save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                  - 1)
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest87" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.MenuType = 0
                save.MenuType2 = 0
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                if save.OptionsListAccount[266] == 1:
                    if not isTransitioning():
                        if Windwalker("CompassTempest", 0, 0) == 1:
                            i = GameModel.get().scenes[3].getID()
                            r = 0
                            s = 0
                            e = 0
                        else:
                            i = GameModel.get().scenes[134].getID()
                            r = 0
                            s = 0
                            e = 0
                        if null == r:
                            r = 0
                        if null == s:
                            s = 0
                        if null == e:
                            e = 0
                        t = createFadeOut(1.5, e << 16 | s << 8 | r)
                        r = 0
                        s = 0
                        e = 0
                        if null == s:
                            s = 0
                        if null == e:
                            e = 0
                        switchScene(
                            i, t,
                            createFadeIn(0.8, e << 16 | s << 8 | r)
                        )
                elif save.CurrentMap < 50 or save.CurrentMap > 99:
                    save.DummyText = str(DialogueETC("Secret_Map", "Wow_you're_uh..._you're_on_the_wrong_world_entirely._Try_a_different_world.", Player("actor")[0].getXCenter()
                      - 116, Player("actor")[0].getY()
                      - 50))
                elif save.CurrentMap == 53:
                    if Player("actor")[0].getXCenter() > 532:
                        save.DummyText = str(DialogueETC("Secret_Map", "Move_to_the_left...", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    elif Player("actor")[0].getXCenter() < 432:
                        save.DummyText = str(DialogueETC("Secret_Map", "Move_to_the_right...", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    elif Player("actor")[0].getY() > 250:
                        save.DummyText = str(DialogueETC("Secret_Map", "Move_up...", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    elif not isTransitioning():
                        i = GameModel.get().scenes[134].getID()
                        r = 0
                        s = 0
                        e = 0
                        if null == s:
                            s = 0
                        if null == e:
                            e = 0
                        t = createFadeOut(1.5, e << 16 | s << 8 | r)
                        r = 0
                        s = 0
                        e = 0
                        if null == s:
                            s = 0
                        if null == e:
                            e = 0
                        switchScene(
                            i, t,
                            createFadeIn(0.8, e << 16 | s << 8 | r)
                        )
                else:
                    if save.CurrentMap in (50, 51, 52, 54, 55, 61, 57, 58, 59):
                        t = str(DialogueETC("Secret_Map", "Move_to_the_right...", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    elif save.CurrentMap in (62, 60, 63, 64, 65):
                        t = str(DialogueETC("Secret_Map", "Move_to_the_left...", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    else:
                        t = str(DialogueETC("Secret_Map", "Where_even_are_you_right_now...??_I_can't_help_you_from_'here',_wherever_here_is.", Player("actor")[0].getXCenter()
                          - 116, Player("actor")[0].getY()
                          - 50))
                    save.DummyText = t
                save.BlockMovement = 1
            elif "Quest98" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.ItemQuantity[floor(this._ItemDragID)] >= 1000:
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(0, 0)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.OptionsListAccount[367] = 1
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest100" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.ItemQuantity[floor(this._ItemDragID)] >= 1000:
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(90, 90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(90, 90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(90, 90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(90, 90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(90, 90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.OptionsListAccount[401] = 1
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest107" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                if save.ItemQuantity[floor(this._ItemDragID)] >= 1000:
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-90, -90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-90, -90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-90, -90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-90, -90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.DummyPixelType = 10
                    save.DummyNumber = randomInt(-90, -90)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                    save.OptionsListAccount[452] = 1
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest108" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                for index4 in range(len(save.Spelunk[3])):
                    save.Spelunk[3][index4] = Spelunk("StaminaMax", index4, 0)
                save.ItemQuantity[floor(this._ItemDragID)] -= 1
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-5, 5)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-5, 5)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-5, 5)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-5, 5)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(-5, 5)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
            elif "Quest115" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.Research[7][3] += 7200
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 365)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 365)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 365)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.DummyPixelType = 10
                save.DummyNumber = randomInt(0, 365)
                createRecycledActor(
                    getActorType(38),
                    getMouseX() - randomInt(-20, 20),
                    getMouseY() - randomInt(-25, 5), 0
                )
                save.ItemQuantity[floor(this._ItemDragID)] -= 1
                if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                    save.ItemQuantity[floor(this._ItemDragID)] = 0
                    save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif "Quest111" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                save.MenuType = 0
                save.MenuType2 = 101
            elif "Quest97" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                this._TRIGGERtext = "1hrCharredBone"
                this._customEvent_OpenEventBox2()
            elif "Quest101" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                this._TRIGGERtext = "1hrArcaneCrystal"
                this._customEvent_OpenEventBox2()
```

**Uses:** `ActionBlock`, `ArcaneType`, `CommaNotation`, `DialogueETC`, `DropSomething`, `Dungon`, `FarmingStuffs`, `Holes`, `ItemUsed`, `NotateNumber`, `Player`, `ReturnClasses`, `SaveGamee`, `Spelunk`, `Teleport`, `Thingies`, `TimerDisplay`, `Windwalker`, `_customEvent_OpenEventBox2`, `eventStatus`, `getID`, `getXCenter`, `getY`, `shout`  
**Reads:** `AnvilPAstats`, `AttackLoadout`, `BlockMovement`, `CharacterClass`, `CloudSaveCD`, `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyNumber5`, `DummyPixelType`, `DummyText`, `DummyText3`, `EquipmentOrder`, `Exp0`, `ExpReq0`, `Holes`, `InventoryOrder`, `InventorySelected`, `ItemMap`, `ItemQuantity`, `Lv0`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PopupType`, `PostOfficeInfo`, `QuestComplete`, `Research`, `SceneEvents_n`, `SkillLevels`, `SkillLevelsMAX`, `Spelunk`, `StatueLevels`, `TalPresetATTACKS`, `TalPresetLISTS`, `TimeAway`, `UserInfo`  

### _event_InventoryItem

**Tables:** `EquiptypeGens[0]`, `EquiptypeGens[1]`, `EquiptypeGens[2]`, `RANDOlist[4]`, `RANDOlist[4][*]`

```python
if this.wrapper.enabled and this._PixelType == 2:
    if save.MenuType == 1:
        if getMouseY() > 135
            and getMouseY() < 430
            and getMouseX() > 640
            and getMouseX() < 935:
            this._dummynumber = round(
                floor((getMouseX() - 640) / 74)
                + 4 * floor((getMouseY() - 135) / 74)
                + 16 * save.InventorySelected
            )
            if (save.LockedSlots[floor(this._dummynumber)] == 0 or save.InventoryOrder[floor(this._dummynumber)] == save.InventoryOrder[floor(this._ItemDragID)])
                and save.LockedSlots[floor(this._ItemDragID)] == 0:
                this._DummyText = str(save.InventoryOrder[floor(this._dummynumber)])
                this._DummyMap = save.ItemMap[floor(this._dummynumber)]
                if "Blank" != save.InventoryOrder[floor(this._dummynumber)]:
                    this._DummyNumber = save.ItemQuantity[floor(this._dummynumber)]
                else:
                    this._DummyNumber = 0
                save.DummyNumber4 = 0
                e = save.ItemDefinitionsGET
                t = save.InventoryOrder
                if "dStone" == e[str(t[floor(this._ItemDragID)])].typeGen:
                    e = save.ItemDefinitionsGET
                    this._dummynumber3 = e[str(save.InventoryOrder[floor(this._ItemDragID)])].ID
                    e = save.ItemDefinitionsGET
                    t = save.InventoryOrder
                    this._DummyText2 = str(e[str(t[floor(this._dummynumber)])].typeGen)
                    if save.ItemMap[floor(this._dummynumber)].Premiumified == 1:
                        this._DummyText2 = "aHelmetMTX"
                    if "RingsTempest" in str(save.InventoryOrder[floor(this._dummynumber)]):
                        this._DummyText2 = "RingsTempest"
                    if "BowsTempest" in str(save.InventoryOrder[floor(this._dummynumber)]):
                        this._DummyText2 = "BowsTempest"
                    if this._dummynumber3 == 0
                        and "aWeapon" == this._DummyText2
                        or this._dummynumber3 == 5
                        and this._DummyText2 in CustomLists.EquiptypeGens[2] == 1
                        or this._dummynumber3 == 1
                        and this._DummyText2 in CustomLists.EquiptypeGens[0] == 1
                        or this._dummynumber3 == 2
                        and this._DummyText2 in CustomLists.EquiptypeGens[1] == 1
                        or this._dummynumber3 == 3
                        and "aObol" in this._DummyText2
                        or this._dummynumber3 == 4
                        and "aHelmet" == this._DummyText2
                        or this._dummynumber3 == 6
                        and "MTX" in this._DummyText2
                        or this._dummynumber3 == 7
                        and "RingsTempest" in this._DummyText2
                        or this._dummynumber3 == 8
                        and "BowsTempest" in this._DummyText2:
                        i = save.ItemMap[floor(this._dummynumber)].Upgrade_Slots_Left
                        e = save.ItemDefinitionsGET
                        s = i + e[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                        e = save.ItemDefinitionsGET
                        t = save.InventoryOrder
                        if round(s - e[str(t[floor(this._ItemDragID)])].Trigger) >= 0:
                            save.DummyNumber4 = 12
                            s = randomFloatBetween(0, 99.99)
                            e = save.ItemDefinitionsGET
                            t = save.InventoryOrder
                            if s < e[str(t[floor(this._ItemDragID)])].Amount + Windwalker("StoneChancePCT", 0, 0)
                                and "Tempest" not in str(save.InventoryOrder[floor(this._dummynumber)]):
                                i = true
                            else:
                                s = randomFloatBetween(0, 99.99)
                                e = save.ItemDefinitionsGET
                                i = (
                                    s < e[str(save.InventoryOrder[floor(this._ItemDragID)])].Amount
                                    or save.ItemQuantity[floor(this._ItemDragID)] >= 500
                                    and Windwalker("CompassBonus", 172, 0) >= 0.01
                                )
                                    and "Tempest" in str(save.InventoryOrder[floor(this._dummynumber)])
                            if i:
                                e = save.ItemDefinitionsGET
                                t = save.InventoryOrder
                                save.DummyList3 = str(e[str(t[floor(this._ItemDragID)])].Effect).split(".")
                                for i in range(len(save.DummyList3)):
                                    s = str(save.DummyList3[i]).split(",")
                                    save.DummyList2 = s
                                    if "Random_Stat" == save.DummyList2[0]
                                        or "Main_Stat" == save.DummyList2[0]:
                                        if "Random_Stat" == save.DummyList2[0]:
                                            this._dummynumber3 = randomInt(1, 4)
                                        elif save.CharacterClass < 7:
                                            this._dummynumber3 = 4
                                        elif save.CharacterClass < 19:
                                            this._dummynumber3 = 1
                                        elif save.CharacterClass < 31:
                                            this._dummynumber3 = 2
                                        else:
                                            this._dummynumber3 = 3
                                        this._DummyText2 = if this._dummynumber3 == 1 then "STR" else if this._dummynumber3 == 2 then "AGI" else if this._dummynumber3 == 3 then "WIS" else "LUK"
                                        e = save.ItemMap[floor(this._dummynumber)]
                                        t = this._DummyText2
                                        e[t] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                          + save.DummyList2[1])
                                    elif "yayaIAmLordeYaya" == save.DummyList2[0]:
                                        this._DummyText2 = "UQ1val"
                                        r = save.ItemMap[floor(this._dummynumber)]
                                        u = this._DummyText2
                                        r[u] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                          + save.DummyList2[1])
                                    elif "STR" == save.DummyList2[0]
                                        or "AGI" == save.DummyList2[0]
                                        or "WIS" == save.DummyList2[0]
                                        or "LUK" == save.DummyList2[0]:
                                        this._DummyText2 = str(save.DummyList2[0])
                                        e = save.ItemMap[floor(this._dummynumber)]
                                        t = this._DummyText2
                                        e[t] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                          + save.DummyList2[1])
                                    elif "Misc_Bonus" == save.DummyList2[0]:
                                        e = save.ItemDefinitionsGET
                                        if e[str(save.InventoryOrder[floor(this._dummynumber)])].UQ1val != 0:
                                            this._DummyText2 = "UQ1val"
                                        else:
                                            this._DummyText2 = "Defence"
                                        e = save.ItemMap[floor(this._dummynumber)]
                                        t = this._DummyText2
                                        e[t] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                          + save.DummyList2[1])
                                    elif "Mystery_Stat" == save.DummyList2[0]:
                                        this._dummynumber3 = randomFloatBetween(0, 1)
                                        if this._dummynumber3 < 0.05:
                                            this._DummyText2 = "Weapon_Power"
                                        elif this._dummynumber3 < 0.2:
                                            this._DummyText2 = "STR"
                                        elif this._dummynumber3 < 0.4:
                                            this._DummyText2 = "AGI"
                                        elif this._dummynumber3 < 0.6:
                                            this._DummyText2 = "WIS"
                                        elif this._dummynumber3 < 0.8:
                                            this._DummyText2 = "LUK"
                                        elif this._dummynumber3 < 0.9
                                            and save.ItemMap[floor(this._dummynumber)].UQ1val != 0:
                                            this._DummyText2 = "UQ1val"
                                            save.DummyList2[1] = 1
                                        elif this._dummynumber3 < 0.84
                                            and save.ItemMap[floor(this._dummynumber)].UQ2val != 0:
                                            this._DummyText2 = "UQ2val"
                                            save.DummyList2[1] = 1
                                        else:
                                            this._DummyText2 = "Defence"
                                        i = save.DummyList2
                                        s = randomInt(1, floor(save.DummyList2[1]))
                                          * pow(-1, randomInt(1, 2))
                                        e = save.ItemDefinitionsGET
                                        i[1] = max(s, -1 * (e[str(save.InventoryOrder[floor(this._dummynumber)])][this._DummyText2]
                                          + save.ItemMap[floor(this._dummynumber)][this._DummyText2]))
                                        if save.DummyList2[1] == 0:
                                            save.DummyList2[1] = 1
                                        e = save.ItemMap[floor(this._dummynumber)]
                                        t = this._DummyText2
                                        e[t] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                          + save.DummyList2[1])
                                    else:
                                        e = save.ItemMap[floor(this._dummynumber)]
                                        t = str(save.DummyList2[0])
                                        i = save.ItemMap[floor(this._dummynumber)]
                                        i = round(
                                            i[str(save.DummyList2[0])]
                                            + save.DummyList2[1]
                                        )
                                        e[t] = i
                                e = save.ItemMap[floor(this._dummynumber)]
                                s = save.ItemMap[floor(this._dummynumber)].Upgrade_Slots_Left
                                r = save.ItemDefinitionsGET
                                i = round(s - r[str(save.InventoryOrder[floor(this._ItemDragID)])].Trigger)
                                e.Upgrade_Slots_Left = i
                                temp = 0
                                while temp < 8:
                                    temp += 1
                                    save.DummyPixelType = 10
                                    r = Engine.engine
                                    save.DummyNumber = randomInt(-25, 10)
                                    createRecycledActor(
                                        getActorType(38),
                                        getMouseX() - randomInt(-20, 20),
                                        getMouseY() - randomInt(-25, 5), 0
                                    )
                                save.PopupType = 112
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                                PlaySound("aEnhanceS")
                            else:
                                PlaySound("aEnhanceF")
                                e = save.ItemDefinitionsGET
                                if e[str(save.InventoryOrder[floor(this._ItemDragID)])].Cooldown == 1
                                    and Windwalker("CompassBonus", 11, 0) < 100 * randomFloat():
                                    e = save.ItemMap[floor(this._dummynumber)]
                                    s = save.ItemMap[floor(this._dummynumber)].Upgrade_Slots_Left
                                    r = save.ItemDefinitionsGET
                                    i = round(s - r[str(save.InventoryOrder[floor(this._ItemDragID)])].Trigger)
                                    e.Upgrade_Slots_Left = i
                                save.PopupType = 113
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                            save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                              - 1)
                            if save.ItemQuantity[floor(this._ItemDragID)] >= 499
                                and "Tempest" in str(save.InventoryOrder[floor(this._dummynumber)])
                                and Windwalker("CompassBonus", 172, 0) >= 0.01:
                                save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                                  - 499)
                            if save.ItemQuantity[floor(this._ItemDragID)] == 0:
                                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                            SaveGamee()
                            save.CloudSaveCD[0] = 237
                            save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
                else:
                    e = save.ItemDefinitionsGET
                    t = save.InventoryOrder
                    if "Dung" not in str(e[str(t[floor(this._dummynumber)])].typeGen):
                        e = save.ItemDefinitionsGET
                        i = "aHelmet" == e[str(save.InventoryOrder[floor(this._dummynumber)])].typeGen
                    else:
                        i = false
                    if i
                        and save.ItemMap[floor(this._dummynumber)].Premiumified != 1
                        and "Ht" == save.InventoryOrder[floor(this._ItemDragID)]:
                        save.DummyNumber4 = 69
                        save.ItemMap[floor(this._dummynumber)] = new StringMap()
                        for index in range(len(CustomLists.RANDOlist[4])):
                            this._DummyText2 = str(CustomLists.RANDOlist[4][index])
                            e = save.ItemMap[floor(this._dummynumber)]
                            t = this._DummyText2
                            r = save.ItemDefinitionsGET
                            s = round(-1 * r[str(save.InventoryOrder[floor(this._dummynumber)])][this._DummyText2])
                            e[t] = s
                            if index < 4:
                                e = save.ItemMap[floor(this._dummynumber)]
                                t = this._DummyText2
                                e[t] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText2]
                                  + 1)
                        e = save.ItemMap[floor(this._dummynumber)]
                        r = save.ItemDefinitionsGET
                        s = 5 - r[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                        e.Upgrade_Slots_Left = s
                        save.ItemMap[floor(this._dummynumber)].Premiumified = 1
                        temp = 0
                        while temp < 8:
                            temp += 1
                            save.DummyPixelType = 10
                            r = Engine.engine
                            save.DummyNumber = randomInt(-25, 10)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                          - 1)
                        if save.ItemQuantity[floor(this._ItemDragID)] == 0:
                            save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        SaveGamee()
                    else:
                        e = save.ItemDefinitionsGET
                        if "aChatRingMTX" == e[str(save.InventoryOrder[floor(this._dummynumber)])].typeGen
                            and "EquipmentRingsChat11" != save.InventoryOrder[floor(this._dummynumber)]:
                            e = save.ItemDefinitionsGET
                            s = round(
                                e[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                                + save.ItemMap[floor(this._dummynumber)].Upgrade_Slots_Left
                            ) != 3
                        else:
                            s = false
                        if s:
                            i = true
                        else:
                            if save.ItemMap[floor(this._dummynumber)].Premiumified != 1:
                                e = save.ItemDefinitionsGET
                                s = "aHelmetMTX" == e[str(save.InventoryOrder[floor(this._dummynumber)])].typeGen
                            else:
                                s = true
                            if s:
                                e = save.ItemDefinitionsGET
                                i = round(
                                    e[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                                    + save.ItemMap[floor(this._dummynumber)].Upgrade_Slots_Left
                                ) != 5
                            else:
                                i = false
                        if i
                            and "StonePremRestore" == save.InventoryOrder[floor(this._ItemDragID)]:
                            save.DummyNumber4 = 69
                            if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Blank > 3:
                                for index2 in range(4):
                                    this._DummyText3 = str(CustomLists.RANDOlist[4][index2])
                                    e = save.ItemDefinitionsGET
                                    this._dummynumber3 = e[str(save.InventoryOrder[floor(this._dummynumber)])][this._DummyText3]
                                      + save.ItemMap[floor(this._dummynumber)][this._DummyText3]
                                    if this._dummynumber3 > 4:
                                        r = save.ItemMap[floor(this._dummynumber)]
                                        u = this._DummyText3
                                        r[u] = round(save.ItemMap[floor(this._dummynumber)][this._DummyText3]
                                          - 5 * floor(this._dummynumber3 / 5))
                                        this._DummyText3 = str(GiveItem("StonePrem"
                                          + this._DummyText3, floor(this._dummynumber3
                                          / 5)))
                                e = save.ItemDefinitionsGET
                                if "aChatRingMTX" == e[str(save.InventoryOrder[floor(this._dummynumber)])].typeGen:
                                    e = save.ItemMap[floor(this._dummynumber)]
                                    r = save.ItemDefinitionsGET
                                    s = 3 - r[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                                elif "EquipmentHats35" == save.InventoryOrder[floor(this._dummynumber)]:
                                    e = save.ItemMap[floor(this._dummynumber)]
                                    r = save.ItemDefinitionsGET
                                    s = 7 - r[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                                else:
                                    e = save.ItemMap[floor(this._dummynumber)]
                                    r = save.ItemDefinitionsGET
                                    s = 5 - r[str(save.InventoryOrder[floor(this._dummynumber)])].Upgrade_Slots_Left
                                e.Upgrade_Slots_Left = s
                                save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                                  - 1)
                                if save.ItemQuantity[floor(this._ItemDragID)] == 0:
                                    save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                SaveGamee()
                            else:
                                save.PopupType = 142
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                if save.DummyNumber4 == 0
                    and "LockedInvSpace" != save.InventoryOrder[floor(this._dummynumber)]:
                    if save.InventoryOrder[floor(this._dummynumber)] == save.InventoryOrder[floor(this._ItemDragID)]:
                        e = save.ItemDefinitionsGET
                        i = "a" != str(e[str(save.InventoryOrder[floor(this._dummynumber)])].typeGen).charAt(0)
                    else:
                        i = false
                    if i:
                        if save.ItemQuantity[floor(this._ItemDragID)] <= this._MaxCap:
                            save.ItemQuantity[floor(this._dummynumber)] = min(this._MaxCap, this._DummyNumber
                              + save.ItemQuantity[floor(this._ItemDragID)])
                            save.ItemQuantity[floor(this._ItemDragID)] -= (save.ItemQuantity[floor(this._dummynumber)]
                              - this._DummyNumber)
                            if save.ItemQuantity[floor(this._ItemDragID)] == 0:
                                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                            if save.ItemQuantity[floor(this._dummynumber)] == 0:
                                save.InventoryOrder[floor(this._dummynumber)] = "Blank"
                                save.ItemMap[floor(this._dummynumber)] = new StringMap()
                            if this._ItemDragID != this._dummynumber:
                                PlaySound("shuffle")
                    else:
                        save.InventoryOrder[floor(this._dummynumber)] = save.InventoryOrder[floor(this._ItemDragID)]
                        save.ItemQuantity[floor(this._dummynumber)] = save.ItemQuantity[floor(this._ItemDragID)]
                        save.ItemMap[floor(this._dummynumber)] = save.ItemMap[floor(this._ItemDragID)]
                        save.InventoryOrder[floor(this._ItemDragID)] = this._DummyText
                        save.ItemQuantity[floor(this._ItemDragID)] = this._DummyNumber
                        save.ItemMap[floor(this._ItemDragID)] = this._DummyMap
                        if this._ItemDragID != this._dummynumber:
                            PlaySound("shuffle")
        if getMouseY() > 137
            and getMouseY() < 428
            and getMouseX() > 336
            and getMouseX() < 568
            and save.MenuType2 == 1:
            this._dummynumber = round(min(floor((getMouseX() - 336) / 74), 2))
            if this._dummynumber == 0:
                e = save.ItemDefinitionsGET
                s = "bOre" == e[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen
            else:
                s = false
            if s:
                i = true
            elif this._dummynumber == 1:
                e = save.ItemDefinitionsGET
                i = "cOil" == e[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen
            else:
                i = false
            if i:
                this._dummynumber = round(
                    this._dummynumber
                    + 3 * floor((getMouseY() - 135) / 74)
                    + 12 * save.MenuType2TabSelected
                )
            this._TRIGGERtext = "InventoryToForge"
            this._customEvent_QuickTap()
        if getMouseX() > 444
            and getMouseX() < 591
            and getMouseY() > 137
            and getMouseY() < 428:
            e = save.ItemDefinitionsGET
            if "dStone" == e[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen
                and save.MenuType2 == 0:
                save.PopupType = 168
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
    if this._DummyType2Dead == 0:
        removeImage(this._ImageInst)
    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[11] = 0
    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[12] = "Blank"
    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[13] = 0
    recycleActor(this.actor)
```

**Uses:** `GiveItem`, `PlaySound`, `SaveGamee`, `Windwalker`, `_customEvent_QuickTap`, `charAt`, `shout`, `split`  
**Reads:** `CharacterClass`, `CloudSaveCD`, `CustomLists`, `DummyList2`, `DummyList3`, `DummyNumber`, `DummyNumber4`, `DummyPixelType`, `InventoryOrder`, `InventorySelected`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `LockedSlots`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `PixelHelperActor`, `PopupType`  

### _event_InventoryItem2

**Tables:** `EquipmentTypeReq[*]`

```python
if this.wrapper.enabled and this._PixelType == 2 and save.MenuType == 1:
    if getMouseY() > 135
        and getMouseY() < 430
        and getMouseX() > 640
        and getMouseX() < 935:
        this._dummynumber = round(
            floor((getMouseX() - 640) / 74)
            + 4 * floor((getMouseY() - 135) / 74)
            + 16 * save.InventorySelected
        )
        if this._ItemDragID == this._dummynumber:
            if this._DummyType2Dead == 3:
                e = save.Lv0[0]
                t = save.ItemDefinitionsGET
                i = save.InventoryOrder
                if e >= t[str(i[floor(this._ItemDragID)])].ID:
                    t = save.ItemDefinitionsGET
                    this._DummyText = str(t[str(save.InventoryOrder[floor(this._ItemDragID)])].Class)
                    t = save.ItemDefinitionsGET
                    i = save.InventoryOrder
                    if t[str(i[floor(this._ItemDragID)])].lvReqToEquip > save.MaxCarryCap[this._DummyText]:
                        t = save.MaxCarryCap
                        i = this._DummyText
                        s = save.ItemDefinitionsGET
                        s = max(
                            s[str(save.InventoryOrder[floor(this._ItemDragID)])].lvReqToEquip,
                            save.MaxCarryCap[this._DummyText]
                        )
                        t[i] = s
                        r = 0
                        while r < 8:
                            r += 1
                            t = save.ItemDefinitionsGET
                            s = t[str(save.InventoryOrder[floor(this._ItemDragID)])].Reach
                            save.DummyPixelType = s
                            t = Engine.engine
                            s = save.ItemDefinitionsGET
                            i = s[str(save.InventoryOrder[floor(this._ItemDragID)])].Speed
                              + randomInt(-20, 20)
                            save.DummyNumber = i
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        save.PopupType = 104
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                    else:
                        save.PopupType = 105
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                else:
                    save.PopupType = 134
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            elif this._DummyType2Dead == 4:
                if save.ItemMap[floor(this._ItemDragID)].Reach > save.SkillLevelsMAX[floor(save.ItemMap[floor(this._ItemDragID)].Speed)]:
                    r = str(RunCodeOfType("YourClass"))
                    t = save.ItemDefinitionsGET
                    i = save.InventoryOrder
                    if r != t[str(i[floor(this._ItemDragID)])].Class:
                        t = save.ItemDefinitionsGET
                        e = "ALL" == t[str(save.InventoryOrder[floor(this._ItemDragID)])].Class
                    else:
                        e = true
                    if e:
                        if "1" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                            save.DummyNumber = 0
                        elif "2" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                            save.DummyNumber = 120
                        elif "3" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                            save.DummyNumber = 306
                        elif "4" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                            save.DummyNumber = 51
                        elif "5" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                            save.DummyNumber = 210
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        if save.SkillLevelsMAX[floor(save.ItemMap[floor(this._ItemDragID)].Speed)] == -1:
                            save.PopupType = 107
                        else:
                            save.PopupType = 108
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                        if save.ItemMap[floor(this._ItemDragID)].Speed >= 0
                            and save.ItemMap[floor(this._ItemDragID)].Speed < 2000:
                            save.SkillLevelsMAX[floor(save.ItemMap[floor(this._ItemDragID)].Speed)] = save.ItemMap[floor(this._ItemDragID)].Reach
                            if "1" == str(save.InventoryOrder[floor(this._ItemDragID)]).charAt(10):
                                r = save.PlayerDATABASE
                                r = keys(r)
                                o = len(r)
                                temp = 0
                                while temp < o:
                                    i = r[temp++]
                                    save.PlayerDATABASE[str(i)].SkillLevelsMAX[floor(save.ItemMap[floor(this._ItemDragID)].Speed)] = save.ItemMap[floor(this._ItemDragID)].Reach
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif this._DummyType2Dead == 6:
                e = save.Lv0[0]
                t = save.ItemDefinitionsGET
                i = save.InventoryOrder
                if e >= t[str(i[floor(this._ItemDragID)])].lvReqToEquip:
                    t = save.InvBagsUsed
                    s = save.ItemDefinitionsGET
                    i = save.InventoryOrder
                    if str(s[str(i[floor(this._ItemDragID)])].ID) in save.InvBagsUsed:
                        save.PopupType = 103
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                    else:
                        t = save.InvBagsUsed
                        s = save.ItemDefinitionsGET
                        e = str(s[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                        s = save.ItemDefinitionsGET
                        t[e] = s[str(save.InventoryOrder[floor(this._ItemDragID)])].lvReqToCraft
                        t = save.ItemDefinitionsGET
                        i = save.InventoryOrder
                        if t[str(i[floor(this._ItemDragID)])].ID > 19:
                            t = save.ItemDefinitionsGET
                            if t[str(save.InventoryOrder[floor(this._ItemDragID)])].ID < 26:
                                e = true
                            else:
                                t = save.ItemDefinitionsGET
                                e = t[str(save.InventoryOrder[floor(this._ItemDragID)])].ID == 112
                        else:
                            e = false
                        if e:
                            r = save.PlayerDATABASE
                            r = keys(r)
                            o = len(r)
                            temp = 0
                            while temp < o:
                                i = r[temp++]
                                t = save.PlayerDATABASE[str(i)].InvBagsUsed
                                s = save.ItemDefinitionsGET
                                e = str(s[str(save.InventoryOrder[floor(this._ItemDragID)])].ID)
                                i = save.ItemDefinitionsGET
                                t[e] = i[str(save.InventoryOrder[floor(this._ItemDragID)])].lvReqToCraft
                        t = save.ItemDefinitionsGET
                        i = save.InventoryOrder
                        for temp in range(floor(t[str(i[floor(this._ItemDragID)])].lvReqToCraft)):
                            if "LockedInvSpace" == save.InventoryOrder[round(save.InventorySlotsOwned + temp)]:
                                save.InventoryOrder[floor(save.InventorySlotsOwned
                                  + temp)] = "Blank"
                                save.ItemQuantity[floor(save.InventorySlotsOwned
                                  + temp)] = 0
                                save.ItemMap[floor(save.InventorySlotsOwned
                                  + temp)] = new StringMap()
                        save.InventorySlotsOwned = 16 + Thingies("ExtraInventory", 0, 0)
                        t = save.InvBagsUsed
                        r = save.InvBagsUsed
                        r = keys(r)
                        o = len(r)
                        temp = 0
                        while temp < o:
                            i = t[r[temp++]]
                            e = Engine.engine
                            save.InventorySlotsOwned += i
                        if save.BundlesReceived.bun_i == 1:
                            save.InventorySlotsOwned += 5
                        e = Engine.engine
                        s = min(112, round(save.InventorySlotsOwned))
                        save.InventorySlotsOwned = s
                        r = 0
                        while r < 8:
                            r += 1
                            t = save.ItemDefinitionsGET
                            s = t[str(save.InventoryOrder[floor(this._ItemDragID)])].Reach
                            save.DummyPixelType = s
                            t = Engine.engine
                            s = save.ItemDefinitionsGET
                            i = s[str(save.InventoryOrder[floor(this._ItemDragID)])].Speed
                              + randomInt(-5, 5)
                            save.DummyNumber = i
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        save.PopupType = 132
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                else:
                    save.PopupType = 134
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            elif this._DummyType2Dead == 5:
                if not isTransitioning():
                    save.BlockMovement = 1.263
                    if save.CurrentMap < 50:
                        Teleport(0)
                    elif save.CurrentMap < 100:
                        Teleport(50)
                    elif save.CurrentMap < 150:
                        Teleport(100)
                    elif save.CurrentMap < 200:
                        Teleport(150)
                    elif save.CurrentMap < 250:
                        Teleport(200)
                    elif save.CurrentMap < 300:
                        Teleport(250)
                    elif save.CurrentMap < 350:
                        Teleport(300)
                    if "Quest67" == str(save.InventoryOrder[floor(this._ItemDragID)]):
                        save.OptionsListAccount[95] = 1
                    save.ItemQuantity[floor(this._ItemDragID)] = round(save.ItemQuantity[floor(this._ItemDragID)]
                      - 1)
                    if save.ItemQuantity[floor(this._ItemDragID)] <= 0:
                        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                        save.ItemQuantity[floor(this._ItemDragID)] = 0
                        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
            elif this._DummyType2Dead == 1:
                if save.ShowItemDescriptionBox == 0:
                    if save.OptionsListAccount[1] == 1 and save.MenuType2 == 6:
                        this._dummynumber = -1
                        for index in range(floor(save.ChestSlotsOwned)):
                            if save.InventoryOrder[floor(this._ItemDragID)] == save.ChestOrder[index]
                                and this._MaxCap > 1:
                                this._dummynumber = index
                                break
                            if index == round(save.ChestSlotsOwned - 1)
                                and this._dummynumber == -1:
                                for index2 in range(floor(save.ChestSlotsOwned)):
                                    if "Blank" == save.ChestOrder[index2]:
                                        this._dummynumber = index2
                                        break
                        if this._dummynumber != -1:
                            this._TRIGGERtext = "InventoryToChest"
                            this._customEvent_QuickTap()
                    elif save.OptionsListAccount[23] == 1 and save.MenuType2 == 1:
                        this._dummynumber = -1
                        for index3 in range(floor(save.FurnaceLevels[0])):
                            t = save.ItemDefinitionsGET
                            if "bOre" == t[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen:
                                if (save.ForgeItemOrder[3 * index3 + 2] == save.InventoryOrder[floor(this._ItemDragID)] + "Bar" or save.ForgeItemOrder[3 * index3] == save.InventoryOrder[floor(this._ItemDragID)] or "Blank" == save.ForgeItemOrder[3 * index3] and "Blank" == save.ForgeItemOrder[3 * index3 + 2])
                                    and save.ForgeItemQuantity[3 * index3] + save.ItemQuantity[floor(this._ItemDragID)] < ForgeStats(1):
                                    this._dummynumber = 3 * index3
                                    break
                            else:
                                s = save.ItemDefinitionsGET
                                if "cOil" == s[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen
                                    and save.ForgeItemOrder[3 * index3 + 1] == str(save.InventoryOrder[floor(this._ItemDragID)])
                                    and save.ForgeItemQuantity[3 * index3 + 1] + save.ItemQuantity[floor(this._ItemDragID)] < ForgeStats(1):
                                    this._dummynumber = 3 * index3 + 1
                                    break
                        if this._dummynumber != -1:
                            this._TRIGGERtext = "InventoryToForge"
                            this._customEvent_QuickTap()
                    elif save.MenuType2 == 4 and save.OptionsListAccount[3] == 1:
                        this._TRIGGERtext = "SellingItem"
                        this._customEvent_ShopTap()
                    else:
                        if save.InventoryOrder[floor(this._ItemDragID)] == save.PixelHelperActor[7].ActorEvents_340._GenINFO[40]
                            and save.MenuType == 1
                            and save.MenuType2 == 0:
                            this._dummynumber2 = -1
                            for temp in range(3):
                                e = CustomLists.EquipmentTypeReq[temp]
                                t = save.ItemDefinitionsGET
                                if t[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen in e:
                                    this._dummynumber2 = temp
                                    break
                            if this._dummynumber2 == 2:
                                for index4 in range(floor(save.FoodSlotsOwned)):
                                    if "Blank" == save.EquipmentOrder[2][index4]
                                        or save.InventoryOrder[floor(this._ItemDragID)] == save.EquipmentOrder[2][index4]:
                                        this._dummynumber = index4
                                        break
                            if this._dummynumber2 != -1:
                                if this._dummynumber2 != 2:
                                    e = CustomLists.EquipmentTypeReq[floor(this._dummynumber2)]
                                    t = save.ItemDefinitionsGET
                                    this._dummynumber = e.indexOf(t[str(save.InventoryOrder[floor(this._ItemDragID)])].typeGen)
                                    if this._dummynumber == 5
                                        and save.NONdummies[43] == 1:
                                        this._dummynumber = 7
                                        save.NONdummies[43] = 0
                                    elif this._dummynumber == 9
                                        and save.NONdummies[43] == 1:
                                        this._dummynumber = 11
                                        save.NONdummies[43] = 0
                                    else:
                                        save.NONdummies[43] = 1
                                    if save.ItemMap[floor(this._ItemDragID)].Premiumified == 1:
                                        this._dummynumber = 8
                                if this._dummynumber2 != -1
                                    and this._dummynumber != -1
                                    and save.PixelHelperActor[7].ActorEvents_340._GenINFO[41] > 0:
                                    this._TRIGGERtext = "InvToEquipQUICK"
                                    this._customEvent_EquipmentMove()
                        elif save.PixelHelperActor[7].ActorEvents_340._GenINFO[42] == 1:
                            if save.MenuType2 == 0
                                and save.LockedSlots[floor(this._ItemDragID)] == 0:
                                save.dummyDisplayPopup = str(save.InventoryOrder[floor(this._ItemDragID)])
                                if "SmithingRecipes" in save.dummyDisplayPopup
                                    or "TalentBook" in save.dummyDisplayPopup:
                                    save.DummyNumber = save.ItemMap[floor(this._ItemDragID)].Speed
                                    save.DummyNumber2 = save.ItemMap[floor(this._ItemDragID)].Reach
                                elif "FILLERZZzz" not in save.dummyDisplayPopup
                                    and "FILLERZZzz" not in save.dummyDisplayPopup:
                                    save.DummyNumber = save.ItemQuantity[floor(this._ItemDragID)]
                                save.dummyActor = []
                                save.dummyActor.push(0)
                                save.dummyActor.push(0)
                                e = save.dummyActor
                                t = save.OtherPlayers
                                e.push(t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)
                                save.dummyActor.push(0)
                                save.DummyMap = save.ItemMap[floor(this._ItemDragID)]
                                save.DummyMap.ItemDropLol420 = "HelloLavaUlad"
                                e = getActorType(44)
                                t = save.OtherPlayers
                                createRecycledActor(
                                    e,
                                    t[str(save.UserInfo[0])].getX() + 24,
                                    save.NodeY[floor(save.dummyActor[2])] - 36, 0
                                )
                                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                                save.ItemQuantity[floor(this._ItemDragID)] = 0
                                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
                                save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[20] = 1
                                PlaySound("aItemDrop")
                        elif save.PixelHelperActor[8].ActorEvents_481._GenINFO[46] == 0:
                            save.ShowItemDescriptionBox = 1
                            save.ItemToDisplayStats = str(save.InventoryOrder[floor(this._ItemDragID)])
                            save.ItemMapToDisplayStats = Utils.copyMap(save.ItemMap[floor(this._ItemDragID)])
                            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = save.ItemQuantity[floor(this._ItemDragID)]
                            save.ItemMapToDisplayStats.SuperFunItemDisplayType = "Inventory"
                        save.PixelHelperActor[7].ActorEvents_340._GenINFO[40] = save.InventoryOrder[floor(this._ItemDragID)]
                        save.PixelHelperActor[7].ActorEvents_340._GenINFO[41] = 0.3
            elif this._DummyType2Dead == 2:
                if save.AnvilCraftStatus[floor(save.ItemMap[floor(this._ItemDragID)].Speed)][floor(save.ItemMap[floor(this._ItemDragID)].Reach)] == -1:
                    r = 0
                    save.AnvilCraftStatus[floor(save.ItemMap[floor(this._ItemDragID)].Speed)][floor(save.ItemMap[floor(this._ItemDragID)].Reach)] = 0
                    while r < 8:
                        r += 1
                        save.DummyPixelType = 10
                        if save.ItemMap[floor(this._ItemDragID)].Speed == 0:
                            save.DummyNumber = -30 + randomInt(-20, 20)
                        elif save.ItemMap[floor(this._ItemDragID)].Speed == 1:
                            save.DummyNumber = 120 + randomInt(-20, 20)
                        elif save.ItemMap[floor(this._ItemDragID)].Speed == 2:
                            t = Engine.engine
                            save.DummyNumber = randomInt(-40, 0)
                        elif save.ItemMap[floor(this._ItemDragID)].Speed == 3:
                            t = Engine.engine
                            save.DummyNumber = 166 + randomInt(-20, 20)
                        else:
                            save.DummyPixelType = 0
                            save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                    save.PopupType = 102
                else:
                    save.PopupType = 103
                    save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
                save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
                save.ItemQuantity[floor(this._ItemDragID)] = 0
                save.ItemMap[floor(this._ItemDragID)] = new StringMap()
    if (getMouseY() < 72 or getMouseX() < 407) and save.MenuType2 == 0:
        save.dummyDisplayPopup = str(save.InventoryOrder[floor(this._ItemDragID)])
        if "SmithingRecipes" in save.dummyDisplayPopup
            or "TalentBook" in save.dummyDisplayPopup:
            save.DummyNumber = save.ItemMap[floor(this._ItemDragID)].Speed
            save.DummyNumber2 = save.ItemMap[floor(this._ItemDragID)].Reach
        elif "FILLERZZzz" not in save.dummyDisplayPopup
            and "FILLERZZzz" not in save.dummyDisplayPopup:
            save.DummyNumber = save.ItemQuantity[floor(this._ItemDragID)]
        save.dummyActor = []
        save.dummyActor.push(0)
        save.dummyActor.push(0)
        e = save.dummyActor
        t = save.OtherPlayers
        e.push(t[str(save.UserInfo[0])].ActorEvents_20._PlayerNode)
        save.dummyActor.push(0)
        save.DummyMap = save.ItemMap[floor(this._ItemDragID)]
        save.DummyMap.ItemDropLol420 = "HelloLavaUlad"
        e = getActorType(44)
        t = save.OtherPlayers
        createRecycledActor(
            e,
            t[str(save.UserInfo[0])].getX() + 24,
            save.NodeY[floor(save.dummyActor[2])] - 36, 0
        )
        save.InventoryOrder[floor(this._ItemDragID)] = "Blank"
        save.ItemQuantity[floor(this._ItemDragID)] = 0
        save.ItemMap[floor(this._ItemDragID)] = new StringMap()
        save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[20] = 1
        PlaySound("aItemDrop")
```

**Uses:** `ForgeStats`, `PlaySound`, `RunCodeOfType`, `Teleport`, `Thingies`, `_customEvent_EquipmentMove`, `_customEvent_QuickTap`, `_customEvent_ShopTap`, `charAt`, `getX`, `indexOf`, `push`  
**Reads:** `AnvilCraftStatus`, `BlockMovement`, `BundlesReceived`, `ChestOrder`, `ChestSlotsOwned`, `CurrentMap`, `CustomLists`, `DummyMap`, `DummyNumber`, `DummyNumber2`, `DummyPixelType`, `EquipmentOrder`, `FoodSlotsOwned`, `ForgeItemOrder`, `ForgeItemQuantity`, `FurnaceLevels`, `InvBagsUsed`, `InventoryOrder`, `InventorySelected`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemMapToDisplayStats`, `ItemQuantity`, `ItemToDisplayStats`, `LockedSlots`, `Lv0`, `MaxCarryCap`, `MenuType`, `MenuType2`, `NONdummies`, `NodeY`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `ShowItemDescriptionBox`, `SkillLevelsMAX`, `UserInfo`, `dummyActor`, `dummyDisplayPopup`  

### _event_OBOLInventoryItem

**Tables:** `ObolShapes[*]`, `ObolXYcoords[*]`, `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`, `ObolXYcoords[*][*][2]`

```python
GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(this._dummynumber)])
if this.wrapper.enabled and this._PixelType == 2.21:
    if save.MenuType == 0.2:
        if getMouseY() > 135
            and getMouseY() < 430
            and getMouseX() > 640
            and getMouseX() < 930:
            this._dummynumber = round(
                floor((getMouseX() - 640) / 74)
                + 4 * floor((getMouseY() - 135) / 74)
                + 4 * save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[floor(24
                  + save.InventorySelected)]
            )
            if this._dummynumber < 4 * save.ObolInventorySlotsOwned[floor(save.InventorySelected)]:
                if this._ItemDragID == this._dummynumber and this._DummyType2Dead == 1:
                    if save.MenuType2 == 5
                        and save.MenuType2TabSelected == 2
                        and save.PixelHelperActor[8].ActorEvents_481._GenINFO[82] == 1:
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = randomInt(0, 360)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                        if save.Tasks[5][1] == 8:
                            TaskProgress(1, 8, "add", 1)
                        e = save.CurrenciesOwned
                        t = save.CurrenciesOwned.ObolFragments
                        i = 1 + AchieveStatus(99 = Golden Obolden!) / 100
                        s = save.ItemDefinitionsGET
                        s = floor(
                            t + i
                            * s[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].sellPrice
                        )
                        e.ObolFragments = s
                        save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = "Blank"
                        save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = new StringMap()
                    elif save.ShowItemDescriptionBox == 0:
                        save.ShowItemDescriptionBox = 1
                        save.ItemToDisplayStats = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])
                        save.ItemMapToDisplayStats = Utils.copyMap(save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)])
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
                        save.ItemMapToDisplayStats.SuperFunItemDisplayType = "Inventory"
                this._DummyText = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)])
                this._DummyMap = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._dummynumber)]
                save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)] = save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)]
                save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._dummynumber)] = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)]
                save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyText
                save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyMap
        if save.PixelHelperActor[23].ActorEvents_577._GenINFO[121] == 1:
            this._dummynumber2 = -1
            this._dummynumber = -1
            for s in range(6):
                if IsXYmouseWithinBounds(26 + 100 * s, 99 + 100 * s, 100, 448) == 1:
                    if s + 6 * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122] < len(save.GetPlayersUsernames):
                        this._dummynumber = s + 6
                          * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122]
                    break
            if this._dummynumber >= 0:
                this._dummynumber2 = round(max(0, min(20, floor((getMouseX() - (26 + 100 * round(this._dummynumber - 6 * floor(this._dummynumber / 6)))) / 38)
                  + 2 * floor((getMouseY() - 99) / 31))))
                if save.UserInfo[0] == save.GetPlayersUsernames[floor(this._dummynumber)]:
                    this._DummyNumber = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(this._dummynumber2)]
                    if "ObolLocked" != str(save.ObolEquippedOrder[0][floor(this._DummyNumber)]).substring(0, 10):
                        if "Blank" != save.ObolEquippedOrder[0][floor(this._DummyNumber)]:
                            e = save.ItemDefinitionsGET
                            temp = e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].typeGen
                            e = save.ItemDefinitionsGET
                            temp = temp == e[str(save.ObolEquippedOrder[0][floor(this._DummyNumber)])].typeGen
                        else:
                            temp = true
                        if temp:
                            e = save.ItemDefinitionsGET
                            if e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]:
                                PlaySound("aEquipped")
                                this._DummyText = str(save.ObolEquippedOrder[0][floor(this._DummyNumber)])
                                this._DummyMap = save.ObolEquippedMap[0][floor(this._DummyNumber)]
                                save.ObolEquippedOrder[0][floor(this._DummyNumber)] = save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)]
                                save.ObolEquippedMap[0][floor(this._DummyNumber)] = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)]
                                save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyText
                                save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyMap
                                save.PixelHelperActor[23].ActorEvents_577._GenINFO[127] = 1
                else:
                    this._DummyNumber = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(this._dummynumber2)]
                    e = save.PlayerDATABASE
                    if "ObolLocked" != str(e[GetPlayersUsernames_entry].ObolEquippedOrder[floor(this._DummyNumber)]).substring(0, 10):
                        e = save.PlayerDATABASE
                        if "Blank" != e[GetPlayersUsernames_entry].ObolEquippedOrder[floor(this._DummyNumber)]:
                            e = save.ItemDefinitionsGET
                            temp = e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].typeGen
                            e = save.ItemDefinitionsGET
                            s = save.PlayerDATABASE
                            temp = temp == e[str(s[GetPlayersUsernames_entry].ObolEquippedOrder[floor(this._DummyNumber)])].typeGen
                        else:
                            temp = true
                        if temp:
                            e = save.ItemDefinitionsGET
                            if e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]:
                                PlaySound("aEquipped")
                                e = save.PlayerDATABASE
                                this._DummyText = str(e[GetPlayersUsernames_entry].ObolEquippedOrder[floor(this._DummyNumber)])
                                e = save.PlayerDATABASE
                                this._DummyMap = e[GetPlayersUsernames_entry].ObolEquippedMap[floor(this._DummyNumber)]
                                e = save.PlayerDATABASE
                                e[GetPlayersUsernames_entry].ObolEquippedOrder[floor(this._DummyNumber)] = save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)]
                                e = save.PlayerDATABASE
                                e[GetPlayersUsernames_entry].ObolEquippedMap[floor(this._DummyNumber)] = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)]
                                save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyText
                                save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyMap
                                save.PixelHelperActor[23].ActorEvents_577._GenINFO[127] = 1
        else:
            if getMouseX() > 260
                and getMouseX() < 599
                and getMouseY() > 128
                and getMouseY() < 457:
                if save.OptionsListAccount[34] == 0:
                    this._DummyNumber = -1
                    this._DummyText = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])
                    e = len(CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)])
                    for index in range(e):
                        if getMouseX() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0]
                            and getMouseX() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0] + 65
                            and getMouseY() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1]
                            and getMouseY() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1] + 65
                            and (CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][2] == -1 or str(save.ItemDefinitionsGET[this._DummyText].typeGen).substring(5, len(str(save.ItemDefinitionsGET[this._DummyText].typeGen)) + 1) == CustomLists.ObolShapes[floor(CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][2])]):
                            this._DummyNumber = index
                            break
                    if this._DummyNumber != -1
                        and "ObolLocked" != str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]).substring(0, 10):
                        if "Blank" != save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]:
                            e = save.ItemDefinitionsGET
                            temp = e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].typeGen
                            e = save.ItemDefinitionsGET
                            temp = temp == e[str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)])].typeGen
                        else:
                            temp = true
                        if temp:
                            PlaySound("aEquipped")
                            this._DummyText = str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)])
                            this._DummyMap = save.ObolEquippedMap[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]
                            save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)] = save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)]
                            save.ObolEquippedMap[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)] = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)]
                            save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyText
                            save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = this._DummyMap
                            if save.MenuType2TabSelected == 2
                                and this._DummyNumber == 0:
                                save.ShowItemDescriptionBox = 1
                                save.ItemToDisplayStats = str(save.ObolEquippedOrder[2][0])
                                save.ItemMapToDisplayStats = save.ObolEquippedMap[2][0]
                                save.ItemMapToDisplayStats.SuperFunItemDisplayType = "ObolUpgradeReroll"
                    save.DummyNumber3 = TotalStats("calcEtcBonuses")
                elif not (save.MenuType == 0.2
                    and save.MenuType2TabSelected == 2
                    and IsXYmouseWithinBounds(320, 593, 363, 423) == 1):
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            if getMouseX() > 320
                and getMouseX() < 593
                and getMouseY() > 363
                and getMouseY() < 423
                and save.MenuType == 0.2
                and save.MenuType2TabSelected == 2:
                temp = 0
                while temp < 12:
                    temp += 1
                    save.DummyPixelType = 10
                    e = save.ItemDefinitionsGET
                    if "BRONZE" in str(e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].displayName):
                        e = Engine.engine
                        save.DummyNumber = -30 + randomInt(-20, 20)
                    else:
                        s = save.ItemDefinitionsGET
                        e = save.ObolInventoryOrder[floor(save.InventorySelected)]
                        if "SILVER" in str(s[str(e[floor(this._ItemDragID)])].displayName):
                            save.DummyPixelType = 9
                            e = Engine.engine
                            save.DummyNumber = 160 + randomInt(-15, 20)
                        else:
                            e = save.ItemDefinitionsGET
                            if "GOLDEN" in str(e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].displayName):
                                e = Engine.engine
                                save.DummyNumber = randomInt(-25, 10)
                            else:
                                e = save.ItemDefinitionsGET
                                if "PLATINUM" in str(e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].displayName):
                                    e = Engine.engine
                                    save.DummyNumber = 166 + randomInt(-20, 20)
                                else:
                                    e = Engine.engine
                                    save.DummyNumber = 235 + randomInt(-20, 20)
                    createRecycledActor(
                        getActorType(38),
                        getMouseX() - randomInt(-20, 20),
                        getMouseY() - randomInt(-25, 5), 0
                    )
                if save.Tasks[5][1] == 8:
                    TaskProgress(1, 8, "add", 1)
                e = save.CurrenciesOwned
                t = save.CurrenciesOwned.ObolFragments
                i = 1 + AchieveStatus(99 = Golden Obolden!) / 100
                s = save.ItemDefinitionsGET
                s = floor(
                    t + i
                    * s[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)])].sellPrice
                )
                e.ObolFragments = s
                save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._ItemDragID)] = "Blank"
                save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._ItemDragID)] = new StringMap()
    if this._DummyType2Dead == 0:
        removeImage(this._ImageInst)
    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[33] = 0
    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[35] = "Blank"
    for s in range(2):
        this._DummyRepeatIndex = s
        e = 0
        while e < floor(this._DummyRepeatIndex + 1):
            if e++ == 0:
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][floor(this._DummyRepeatIndex)]))
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][floor(this._DummyRepeatIndex)]))
            else:
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][2]))
                  + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex)]
                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][2]))
                  + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                  * this._DummyRepeatIndex + 2)]
    recycleActor(this.actor)
```

**Uses:** `AchieveStatus`, `IsXYmouseWithinBounds`, `PlaySound`, `RunCodeOfTypeXforThingY`, `TaskProgress`, `TotalStats`, `substring`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyNumber3`, `DummyPixelType`, `GetPlayersUsernames`, `InventorySelected`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `ObolEquippedMap`, `ObolEquippedOrder`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `ShowItemDescriptionBox`, `Tasks`, `UserInfo`  

### _event_OBOLequippedItem

**Tables:** `ObolShapes[*]`, `ObolXYcoords[*]`, `ObolXYcoords[*][*][0]`, `ObolXYcoords[*][*][1]`, `ObolXYcoords[*][*][2]`

```python
GetPlayersUsernames_entry3 = save.GetPlayersUsernames[floor(this._dummynumber)]
GetPlayersUsernames_entry2 = str(save.GetPlayersUsernames[floor(this._ItemDragID2)])
entry_entry = str(GetPlayersUsernames_entry3)
if this.wrapper.enabled:
    if this._PixelType == 2.23:
        if save.OptionsListAccount[34] == 0:
            if save.MenuType == 0.2:
                if getMouseY() > 135
                    and getMouseY() < 430
                    and getMouseX() > 640
                    and getMouseX() < 930:
                    this._dummynumber = round(
                        floor((getMouseX() - 640) / 74)
                        + 4 * floor((getMouseY() - 135) / 74)
                        + 4 * save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[floor(24
                          + save.InventorySelected)]
                    )
                    if this._dummynumber < 4 * save.ObolInventorySlotsOwned[floor(save.InventorySelected)]:
                        if "Blank" != save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)]:
                            e = save.ItemDefinitionsGET
                            i = e[str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])].typeGen
                            e = save.ItemDefinitionsGET
                            s = i == e[str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)])].typeGen
                        else:
                            s = true
                        if s:
                            PlaySound("aEquipped")
                            this._DummyText = str(save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)])
                            this._DummyMap = save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._dummynumber)]
                            save.ObolInventoryOrder[floor(save.InventorySelected)][floor(this._dummynumber)] = save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)]
                            save.ObolInventoryMap[floor(save.InventorySelected)][floor(this._dummynumber)] = save.ObolEquippedMap[floor(this._dummynumber2)][floor(this._ItemDragID)]
                            save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)] = this._DummyText
                            save.ObolEquippedMap[floor(this._dummynumber2)][floor(this._ItemDragID)] = this._DummyMap
                if getMouseX() > 260
                    and getMouseX() < 599
                    and getMouseY() > 128
                    and getMouseY() < 457:
                    this._DummyNumber = -1
                    this._DummyText = str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])
                    e = len(CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)])
                    for index in range(e):
                        if getMouseX() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0]
                            and getMouseX() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][0] + 65
                            and getMouseY() > CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1]
                            and getMouseY() < CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][1] + 65
                            and (CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][2] == -1 or str(save.ItemDefinitionsGET[this._DummyText].typeGen).substring(5, len(str(save.ItemDefinitionsGET[this._DummyText].typeGen)) + 1) == CustomLists.ObolShapes[floor(CustomLists.ObolXYcoords[floor(save.MenuType2TabSelected)][index][2])]):
                            this._DummyNumber = index
                            break
                    if this._DummyNumber != -1
                        and "ObolLocked" != str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]).substring(0, 10):
                        if "Blank" == save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]
                            or this._dummynumber2 == 2
                            and save.MenuType2TabSelected == 2:
                            s = true
                        else:
                            e = save.ItemDefinitionsGET
                            i = e[str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])].typeGen
                            e = save.ItemDefinitionsGET
                            s = i == e[str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)])].typeGen
                        if s:
                            if this._ItemDragID == this._DummyNumber
                                and this._dummynumber2 == save.MenuType2TabSelected
                                and this._DummyType2Dead == 1
                                and save.ShowItemDescriptionBox == 0:
                                save.ShowItemDescriptionBox = 1
                                save.ItemToDisplayStats = str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])
                                save.ItemMapToDisplayStats = save.ObolEquippedMap[floor(this._dummynumber2)][floor(this._ItemDragID)]
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
                                save.ItemMapToDisplayStats.SuperFunItemDisplayType = "Inventory"
                            this._DummyText = str(save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)])
                            this._DummyMap = save.ObolEquippedMap[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)]
                            save.ObolEquippedOrder[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)] = save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)]
                            save.ObolEquippedMap[floor(save.MenuType2TabSelected)][floor(this._DummyNumber)] = save.ObolEquippedMap[floor(this._dummynumber2)][floor(this._ItemDragID)]
                            save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)] = this._DummyText
                            save.ObolEquippedMap[floor(this._dummynumber2)][floor(this._ItemDragID)] = this._DummyMap
                            if save.MenuType2TabSelected == 2
                                and this._DummyNumber == 0:
                                save.ShowItemDescriptionBox = 1
                                save.ItemToDisplayStats = str(save.ObolEquippedOrder[2][0])
                                save.ItemMapToDisplayStats = Utils.copyMap(save.ObolEquippedMap[2][0])
                                save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
                                save.ItemMapToDisplayStats.SuperFunItemDisplayType = "ObolUpgradeReroll"
                if getMouseX() > 320
                    and getMouseX() < 593
                    and getMouseY() > 363
                    and getMouseY() < 423
                    and save.MenuType == 0.2
                    and save.MenuType2TabSelected == 2:
                    s = 0
                    while s < 12:
                        s += 1
                        save.DummyPixelType = 10
                        e = save.ItemDefinitionsGET
                        if "BRONZE" in str(e[str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])].displayName):
                            e = Engine.engine
                            save.DummyNumber = -30 + randomInt(-20, 20)
                        else:
                            r = save.ItemDefinitionsGET
                            e = save.ObolEquippedOrder
                            if "SILVER" in str(r[str(e[floor(this._dummynumber2)][floor(this._ItemDragID)])].displayName):
                                save.DummyPixelType = 9
                                e = Engine.engine
                                save.DummyNumber = 160 + randomInt(-15, 15)
                            else:
                                e = save.ItemDefinitionsGET
                                if "GOLDEN" in str(e[str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])].displayName):
                                    e = Engine.engine
                                    save.DummyNumber = randomInt(-25, 10)
                                else:
                                    e = save.ItemDefinitionsGET
                                    if "PLATINUM" in str(e[str(save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)])].displayName):
                                        e = Engine.engine
                                        save.DummyNumber = 166 + randomInt(-20, 20)
                                    else:
                                        e = Engine.engine
                                        save.DummyNumber = 235 + randomInt(-20, 20)
                        createRecycledActor(
                            getActorType(38),
                            getMouseX() - randomInt(-20, 20),
                            getMouseY() - randomInt(-25, 5), 0
                        )
                    e = save.CurrenciesOwned
                    i = save.CurrenciesOwned.ObolFragments
                    temp = 1 + AchieveStatus(99 = Golden Obolden!) / 100
                    r = save.ItemDefinitionsGET
                    t = save.ObolEquippedOrder
                    e.ObolFragments = floor(i
                      + temp * r[str(t[floor(this._dummynumber2)][floor(this._ItemDragID)])].sellPrice)
                    save.ObolEquippedOrder[floor(this._dummynumber2)][floor(this._ItemDragID)] = "Blank"
                    save.ObolInventoryMap[floor(this._dummynumber2)][floor(this._ItemDragID)] = new StringMap()
            if this._DummyType2Dead == 0:
                removeImage(this._ImageInst)
            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[33] = 0
            save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[35] = "Blank"
            for t in range(2):
                this._DummyRepeatIndex = t
                e = 0
                while e < floor(this._DummyRepeatIndex + 1):
                    if e++ == 0:
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][floor(this._DummyRepeatIndex)]))
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex
                          + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][floor(this._DummyRepeatIndex)]))
                    else:
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex)] = RunCodeOfTypeXforThingY("ObolRerollCostMoney", str(save.ObolEquippedOrder[2][2]))
                          + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex)]
                        save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex
                          + 2)] = RunCodeOfTypeXforThingY("ObolRerollCostFrag", str(save.ObolEquippedOrder[2][2]))
                          + save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[36][floor(4
                          * this._DummyRepeatIndex
                          + 2)]
        else:
            save.PopupType = 143
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX(),
                getMouseY(), 0
            )
        save.DummyNumber3 = TotalStats("calcEtcBonuses")
        recycleActor(this.actor)
    elif this._PixelType == 2.24:
        this._dummynumber2 = -1
        this._dummynumber = -1
        this._dummynumber3 = 0
        for index2 in range(6):
            if IsXYmouseWithinBounds(26 + 100 * index2, 99 + 100 * index2, 100, 448) == 1:
                if index2 + 6 * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122] < len(save.GetPlayersUsernames):
                    this._dummynumber = index2
                      + 6 * save.PixelHelperActor[23].ActorEvents_577._GenINFO[122]
                break
        if this._GlobObolAll >= 0:
            this._dummynumber = this._GlobObolAll
        if this._dummynumber >= 0:
            this._dummynumber2 = round(max(0, min(20, floor((getMouseX() - (26 + 100 * round(this._dummynumber - 6 * floor(this._dummynumber / 6)))) / 38)
              + 2 * floor((getMouseY() - 99) / 31))))
            this._DummyNumber = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124][floor(this._dummynumber2)]
            if this._GlobObolAll >= 0:
                this._DummyNumber = this._ItemDragID
                this._dummynumber2 = save.PixelHelperActor[23].ActorEvents_577._GenINFO[124].indexOf(this._DummyNumber)
            if save.UserInfo[0] == GetPlayersUsernames_entry3:
                if "ObolLocked" != str(save.ObolEquippedOrder[0][floor(this._DummyNumber)]).substring(0, 10):
                    this._dummynumber3 = 1
                    save.ObolEquippedOrder
            else:
                e = save.PlayerDATABASE
                if "ObolLocked" != str(e[entry_entry].ObolEquippedOrder[floor(this._DummyNumber)]).substring(0, 10):
                    this._dummynumber3 = 1
                    save.PlayerDATABASE
                    GetPlayersUsernames_entry3
            if this._dummynumber3 == 1:
                if GetPlayersUsernames_entry3 == save.UserInfo[0]
                    and this._dummynumber == this._ItemDragID2:
                    if this._GlobObolAll >= 0:
                        s = true
                    else:
                        e = save.ItemDefinitionsGET
                        s = e[str(save.ObolEquippedOrder[0][floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]
                    if s:
                        this._DummyText = str(save.ObolEquippedOrder[0][floor(this._DummyNumber)])
                        this._DummyMap = save.ObolEquippedMap[0][floor(this._DummyNumber)]
                        save.ObolEquippedOrder[0][floor(this._DummyNumber)] = save.ObolEquippedOrder[0][floor(this._ItemDragID)]
                        save.ObolEquippedMap[0][floor(this._DummyNumber)] = save.ObolEquippedMap[0][floor(this._ItemDragID)]
                        save.ObolEquippedOrder[0][floor(this._ItemDragID)] = this._DummyText
                        save.ObolEquippedMap[0][floor(this._ItemDragID)] = this._DummyMap
                if save.GetPlayersUsernames[floor(this._ItemDragID2)] == save.UserInfo[0]
                    and this._dummynumber != this._ItemDragID2:
                    if this._GlobObolAll >= 0:
                        s = true
                    else:
                        e = save.ItemDefinitionsGET
                        s = e[str(save.ObolEquippedOrder[0][floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]
                    if s:
                        e = save.PlayerDATABASE
                        this._DummyText = str(e[entry_entry].ObolEquippedOrder[floor(this._DummyNumber)])
                        e = save.PlayerDATABASE
                        this._DummyMap = e[entry_entry].ObolEquippedMap[floor(this._DummyNumber)]
                        e = save.PlayerDATABASE
                        e[entry_entry].ObolEquippedOrder[floor(this._DummyNumber)] = save.ObolEquippedOrder[0][floor(this._ItemDragID)]
                        e = save.PlayerDATABASE
                        e[entry_entry].ObolEquippedMap[floor(this._DummyNumber)] = save.ObolEquippedMap[0][floor(this._ItemDragID)]
                        save.ObolEquippedOrder[0][floor(this._ItemDragID)] = this._DummyText
                        save.ObolEquippedMap[0][floor(this._ItemDragID)] = this._DummyMap
                if GetPlayersUsernames_entry3 == save.UserInfo[0]
                    and this._dummynumber != this._ItemDragID2:
                    if this._GlobObolAll >= 0:
                        s = true
                    else:
                        e = save.ItemDefinitionsGET
                        r = save.PlayerDATABASE
                        s = e[str(r[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]
                    if s:
                        this._DummyText = str(save.ObolEquippedOrder[0][floor(this._DummyNumber)])
                        this._DummyMap = save.ObolEquippedMap[0][floor(this._DummyNumber)]
                        s = save.ObolEquippedOrder[0]
                        i = floor(this._DummyNumber)
                        e = save.PlayerDATABASE
                        s[i] = e[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)]
                        s = save.ObolEquippedMap[0]
                        i = floor(this._DummyNumber)
                        e = save.PlayerDATABASE
                        s[i] = e[GetPlayersUsernames_entry2].ObolEquippedMap[floor(this._ItemDragID)]
                        e = save.PlayerDATABASE
                        e[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)] = this._DummyText
                        e = save.PlayerDATABASE
                        e[GetPlayersUsernames_entry2].ObolEquippedMap[floor(this._ItemDragID)] = this._DummyMap
                if GetPlayersUsernames_entry3 != save.UserInfo[0]
                    and save.GetPlayersUsernames[floor(this._ItemDragID2)] != save.UserInfo[0]:
                    if this._GlobObolAll >= 0:
                        s = true
                    else:
                        e = save.ItemDefinitionsGET
                        r = save.PlayerDATABASE
                        s = e[str(r[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)])].typeGen == save.PixelHelperActor[23].ActorEvents_577._GenINFO[128][floor(this._dummynumber2)]
                    if s:
                        e = save.PlayerDATABASE
                        this._DummyText = str(e[entry_entry].ObolEquippedOrder[floor(this._DummyNumber)])
                        e = save.PlayerDATABASE
                        this._DummyMap = e[entry_entry].ObolEquippedMap[floor(this._DummyNumber)]
                        e = save.PlayerDATABASE
                        s = e[entry_entry].ObolEquippedOrder
                        i = floor(this._DummyNumber)
                        e = save.PlayerDATABASE
                        s[i] = e[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)]
                        e = save.PlayerDATABASE
                        s = e[entry_entry].ObolEquippedMap
                        i = floor(this._DummyNumber)
                        e = save.PlayerDATABASE
                        s[i] = e[GetPlayersUsernames_entry2].ObolEquippedMap[floor(this._ItemDragID)]
                        e = save.PlayerDATABASE
                        e[GetPlayersUsernames_entry2].ObolEquippedOrder[floor(this._ItemDragID)] = this._DummyText
                        e = save.PlayerDATABASE
                        e[GetPlayersUsernames_entry2].ObolEquippedMap[floor(this._ItemDragID)] = this._DummyMap
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[127] = 1
        save.DummyNumber3 = TotalStats("calcEtcBonuses")
        recycleActor(this.actor)
```

**Uses:** `AchieveStatus`, `IsXYmouseWithinBounds`, `PlaySound`, `RunCodeOfTypeXforThingY`, `TotalStats`, `indexOf`, `substring`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyNumber3`, `DummyPixelType`, `GetPlayersUsernames`, `InventorySelected`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `MenuType`, `MenuType2TabSelected`, `ObolEquippedMap`, `ObolEquippedOrder`, `ObolInventoryMap`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `ShowItemDescriptionBox`, `UserInfo`  
