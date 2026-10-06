# SceneEvents_46

7 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_ChangeMTX](#_customevent_changemtx)
- [_customEvent_MakePurchase](#_customevent_makepurchase)
- [_customEvent_MtxStuff](#_customevent_mtxstuff)
- [_event_Click](#_event_click)
- [_event_DescriptionBox](#_event_descriptionbox)
- [_event_Drawing](#_event_drawing)
- [init](#init)

---

### _customEvent_ChangeMTX

**Tables:** `MTXinfo[1][1][0]`, `MTXinfo[1][1][0][0]`, `MTXinfo[1][1][0][4]`, `MTXinfo[1][1][1]`, `MTXinfo[1][1][1][0]`, `MTXinfo[1][1][1][4]`

```python
this._PurchaseInfoList = CustomLists.MTXinfo[1][1][0]
this._PurchaseInfoList[0] = "InvBag"
  + round(min(21 + save.GemItemsPurchased[floor(this._PurchaseInfoList[4])], 26))
this._PurchaseInfoList = CustomLists.MTXinfo[1][1][1]
this._PurchaseInfoList[0] = "InvStorage"
  + round(min(31 + save.GemItemsPurchased[floor(this._PurchaseInfoList[4])], 42))
```

**Reads:** `CustomLists`, `GemItemsPurchased`  

### _customEvent_MakePurchase

**Tables:** `MealINFO`

```python
this._PurchasedItem = []
this._PurchasedItem.push(this._PurchaseInfoList[0])
this._PurchasedItem.push(this._PurchaseInfoList[6])
this._PurchasedItem.push(new StringMap())
this._DummyText = "GemsSpent_" + this._PurchasedItem[0]
FirebaseStorage.analyticsEvent(this._DummyText)
if this._GenINFO[0] == 1 and this._GenINFO[1] == 0:
    if this._GenINFO[2] != 0:
        if this._GenINFO[2] == 1:
            this._DummyNumber = randomInt(0, 99)
            this._PurchasedItem[0] = if this._DummyNumber < 34 then "Timecandy1" else if this._DummyNumber < 67 then "Timecandy2" else "Timecandy3"
        elif this._GenINFO[2] == 2:
            this._DummyNumber = randomInt(0, 99)
            this._PurchasedItem[0] = if this._DummyNumber < 50 then "Timecandy2" else if this._DummyNumber < 75 then "Timecandy3" else if this._DummyNumber < 93 then "Timecandy4" else "Timecandy5"
        elif this._GenINFO[2] == 3:
            this._DummyNumber = randomInt(0, 99)
            this._PurchasedItem[0] = if this._DummyNumber < 33 then "Timecandy3" else if this._DummyNumber < 73 then "Timecandy4" else if this._DummyNumber < 95 then "Timecandy5" else "Timecandy6"
    save.PopupType = 0
    save.DummyText2 = str(this._PurchasedItem[0])
    createRecycledActor(
        getActorType(262), 621, 468, 0
    )
    save.gemshopCloudsave = 1
elif this._GenINFO[0] == 2 and this._GenINFO[1] == 1 and this._GenINFO[2] == 4:
    for index in range(2):
        this._DummyNumber = index
        for index2 in range(floor(WorkbenchStuff("CogSlots", 0, 0))):
            if "Blank" == save.CogOrder[108 + index2]:
                if this._DummyNumber == 0:
                    save.CogOrder[108 + index2] = "CogY"
                    save.CogMap[108 + index2].e = 40
                    save.CogMap[108 + index2].g = 40
                    save.CogMap[108 + index2].h = "around"
                    break
                if this._DummyNumber == 1:
                    save.CogOrder[108 + index2] = "CogZA0"
                      + round(save.GemItemsPurchased[115]
                      - 1 - 4 * floor((save.GemItemsPurchased[115] - 1) / 4))
                    save.CogMap[108 + index2].l = 1
                    break
elif this._GenINFO[0] == 0 and this._GenINFO[1] == 0 and this._GenINFO[2] == 1:
    save.Holes[23][floor(this._GenINFO[14])] = 1
elif this._GenINFO[0] == 0 and this._GenINFO[1] == 0 and this._GenINFO[2] == 5:
    save.OptionsListAccount[317] = round(save.OptionsListAccount[317] + 1)
elif this._GenINFO[0] == 1 and this._GenINFO[1] == 5 and this._GenINFO[2] == 0:
    save.Research[7][10] = round(save.Research[7][10] + 1)
elif this._GenINFO[0] == 1 and this._GenINFO[1] == 5 and this._GenINFO[2] == 1:
    save.Research[7][10] = round(save.Research[7][10] + 1)
elif not (this._GenINFO[0] == 1
    and this._GenINFO[1] == 5
    and this._GenINFO[2] == 2
    or this._GenINFO[0] == 1
    and this._GenINFO[1] == 5
    and this._GenINFO[2] == 3):
    if this._GenINFO[0] == 1 and this._GenINFO[1] == 5 and this._GenINFO[2] == 4:
        save.OptionsListAccount[156] = round(save.OptionsListAccount[156] + 1)
        save.PopupType = 0
        save.DummyText2 = str(this._PurchasedItem[0])
        createRecycledActor(
            getActorType(262), 621, 468, 0
        )
    elif this._GenINFO[0] == 1 and this._GenINFO[1] == 5 and this._GenINFO[2] == 5:
        for index3 in range(floor(save.InventorySlotsOwned)):
            if "Blank" == save.InventoryOrder[index3]
                and save.ItemQuantity[index3] == 0:
                save.InventoryOrder[index3] = this._PurchasedItem[0]
                save.ItemQuantity[index3] = 1
                this._PurchasedItem[2].UQ1txt = "%_DROP_CHANCE"
                this._PurchasedItem[2].UQ2txt = "%_DROP_CHANCE"
                this._PurchasedItem[2].UQ1val = 15
                this._PurchasedItem[2].UQ2val = 10
                save.ItemMap[index3] = this._PurchasedItem[2]
                save.PopupType = 0
                save.DummyText2 = str(this._PurchasedItem[0])
                createRecycledActor(
                    getActorType(262), 621, 477, 0
                )
                break
    elif this._GenINFO[0] == 1 and this._GenINFO[1] == 5 and this._GenINFO[2] == 6:
        save.OptionsListAccount[320] = round(save.OptionsListAccount[320] + 1)
    elif this._GenINFO[0] != 1 or this._GenINFO[1] != 5 or this._GenINFO[2] != 7:
        if this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 5:
            save.OptionsListAccount[92] = round(save.OptionsListAccount[92] + 1)
            save.PopupType = 0
            save.DummyText2 = str(this._PurchasedItem[0])
            createRecycledActor(
                getActorType(262), 621, 468, 0
            )
        elif this._GenINFO[0] != 1
            or this._GenINFO[1] != 4
            or this._GenINFO[2] != 5
            and this._GenINFO[2] != 6
            and this._GenINFO[2] != 7:
            if this._GenINFO[0] == 2
                and this._GenINFO[1] == 2
                and this._GenINFO[2] == 7:
                for index4 in range(len(CustomLists.MealINFO)):
                    if save.Meals[0][index4] == 0:
                        save.Meals[0][index4] = 1
                        save.DummyText2 = "CookingMB" + index4
                        save.PopupType = 0
                        createRecycledActor(
                            getActorType(262), 621, 468, 0
                        )
                        break
            elif this._GenINFO[0] == 2 and this._GenINFO[1] == 4:
                if this._GenINFO[2] == 0:
                    save.DummyList2 = []
                    save.DummyList2.push(-1)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.DummyList2.push(0)
                    save.FarmPlot.push(save.DummyList2)
                    save.DummyText2 = str(this._PurchasedItem[0])
                    save.PopupType = 0
                    createRecycledActor(
                        getActorType(262), 621, 468, 0
                    )
                elif this._GenINFO[2] == 1:
                    save.DummyList2 = []
                    e = CustomMaps.NjEQ
                    i = keys(e)
                    t = len(i)
                    n = 0
                    while n < t:
                        if str((e = i[n++])).startswith("NjTrP")
                            and this._GenINFO[13][floor(StringTools.replace(str(e), "NjTrP", ""))] == 0:
                            save.DummyList2.push(StringTools.replace(str(e), "NjTrP", ""))
                    if len(save.DummyList2) > 0.5:
                        this._DummyNumber = save.DummyList2[randomInt(0, len(save.DummyList2)
                          - 1)]
                        this._GenINFO[13][floor(this._DummyNumber)] = 1
                        for index5 in range(39):
                            if "Blank" == save.Ninja[60 + index5][0]:
                                save.Ninja[60 + index5][0] = "NjTrP" + this._DummyNumber
                                save.Ninja[60 + index5][1] = 0
                                break
                        this._PurchasedItem[0] = "NjTrP" + this._DummyNumber
                        save.PopupType = 0
                        save.DummyText2 = str(this._PurchasedItem[0])
                        createRecycledActor(
                            getActorType(262), 621, 468, 0
                        )
                        save.gemshopCloudsave = 1
                        this._customEvent_SaveGameLocalxD()
                        this._GenINFO[16] = 1
                elif this._GenINFO[2] != 3
                    and this._GenINFO[2] != 6
                    and this._GenINFO[2] != 7:
                    if this._GenINFO[2] == 5:
                        save.Summon[3][0] += 1
                    elif this._GenINFO[2] == 4:
                        save.FarmUpg[19] += 2
                    save.DummyText2 = str(this._PurchasedItem[0])
                    save.PopupType = 0
                    createRecycledActor(
                        getActorType(262), 621, 468, 0
                    )
            elif this._GenINFO[0] == 2
                and this._GenINFO[1] == 2
                and this._GenINFO[2] == 2:
                this._DummyNumber = randomInt(0, 21)
                save.Lab[15][floor(this._DummyNumber)] = round(max(0, save.Lab[15][floor(this._DummyNumber)])
                  + 1)
                this._PurchasedItem[0] = "ConsoleChip" + this._DummyNumber
                save.PopupType = 0
                save.DummyText2 = str(this._PurchasedItem[0])
                createRecycledActor(
                    getActorType(262), 621, 468, 0
                )
                save.gemshopCloudsave = 1
                this._customEvent_SaveGameLocalxD()
            elif this._GenINFO[0] == 2
                and this._GenINFO[1] == 2
                and this._GenINFO[2] == 3:
                this._DummyNumber = randomInt(0, 17)
                while save.Lab[14][floor(this._DummyNumber)] == 1:
                    this._DummyNumber = randomInt(0, 17)
                save.Lab[14][floor(this._DummyNumber)] = 1
                this._PurchasedItem[0] = "ConsoleJwl" + this._DummyNumber
                save.PopupType = 0
                save.DummyText2 = str(this._PurchasedItem[0])
                createRecycledActor(
                    getActorType(262), 621, 468, 0
                )
                save.gemshopCloudsave = 1
                this._customEvent_SaveGameLocalxD()
            elif this._GenINFO[0] == 2
                and this._GenINFO[1] == 3
                and this._GenINFO[2] == 0:
                AddChest(0, 0, -113)
            elif this._GenINFO[0] == 2
                and this._GenINFO[1] == 3
                and this._GenINFO[2] == 3:
                this._DummyNumber = randomInt(0, 29)
                while save.Sailing[3][floor(this._DummyNumber)] != 1:
                    this._DummyNumber = randomInt(0, 29)
                save.Sailing[3][floor(this._DummyNumber)] = 2
                this._PurchasedItem[0] = "Arti" + this._DummyNumber
                save.PopupType = 0
                save.DummyText2 = str(this._PurchasedItem[0])
                createRecycledActor(
                    getActorType(262), 616, 495, 0
                )
                save.gemshopCloudsave = 1
                this._customEvent_SaveGameLocalxD()
            elif this._GenINFO[0] == 2
                and this._GenINFO[1] == 3
                and this._GenINFO[2] == 5:
                save.GamingSprout[25][0] = max(1, save.GamingSprout[25][0])
                if str(save.Number2Letter[0]) not in str(save.Gaming[6]):
                    save.Gaming[6] += str(save.Number2Letter[0])
                save.GamingSprout[25][4] = 400
                save.GamingSprout[25][5] = 200
        else:
            if this._GenINFO[2] == 7:
                save.OptionsListAccount[94] = round(save.OptionsListAccount[94] + 300)
            elif this._GenINFO[2] == 6:
                save.OptionsListAccount[94] = round(save.OptionsListAccount[94] + 120)
            else:
                save.OptionsListAccount[94] = round(save.OptionsListAccount[94] + 40)
            save.PopupType = 0
            save.DummyText2 = str(this._PurchasedItem[0])
            createRecycledActor(
                getActorType(262), 621, 468, 0
            )
if "Pdaily0" == this._PurchasedItem[0]:
    s = save.CurrenciesOwned
    s.WorldTeleports = save.CurrenciesOwned.WorldTeleports + 7
if "Pdaily1" == this._PurchasedItem[0]:
    save.OptionsListAccount[33] = 5 + 4 * save.GemItemsPurchased[72]
    e = save.PlayerDATABASE
    i = keys(e)
    t = len(i)
    n = 0
    while n < t:
        e = i[n++]
        s = save.PlayerDATABASE[str(e)].PersonalValuesMap
        s.MinigamePlays = 5 + 4 * save.GemItemsPurchased[72]
    s = save.PersonalValuesMap
    s.MinigamePlays = 5 + 4 * save.GemItemsPurchased[72]
if "GemP11" == this._PurchasedItem[0]:
    save.OptionsListAccount[74] += 30
if "GemP12" == this._PurchasedItem[0]:
    save.OptionsListAccount[74] += 100
if "GemP13" == this._PurchasedItem[0]:
    save.OptionsListAccount[74] += 500
if "GemP15" == this._PurchasedItem[0]:
    save.OptionsListAccount[76] = round(save.OptionsListAccount[76] + 3)
if this._PurchasedItem[1] > 0:
    for index6 in range(floor(save.InventorySlotsOwned)):
        if save.InventoryOrder[index6] == this._PurchasedItem[0]
            and save.ItemQuantity[index6] + this._PurchasedItem[1] <= MaxCapacity(str(save.ItemDefinitionsGET[str(this._PurchasedItem[0])].typeGen))
            or "Blank" == save.InventoryOrder[index6]
            and save.ItemQuantity[index6] == 0:
            save.InventoryOrder[index6] = this._PurchasedItem[0]
            if "PetEgg" == this._PurchasedItem[0]:
                save.ItemQuantity[index6] += randomInt(3, 12)
            else:
                save.ItemQuantity[index6] += this._PurchasedItem[1]
            save.ItemMap[index6] = this._PurchasedItem[2]
            save.PopupType = 0
            save.DummyText2 = str(this._PurchasedItem[0])
            createRecycledActor(
                getActorType(262), 621, 468, 0
            )
            break
    this._customEvent_SaveGameLocalxD()
    save.gemshopCloudsave = 1
if "GemP6" == this._PurchasedItem[0]:
    if len(str(save.OptionsListAccount[32])) < 4:
        save.OptionsListAccount[32] += "0"
    if len(str(save.OptionsListAccount[32])) < 4:
        save.OptionsListAccount[32] += "0"
    if len(str(save.OptionsListAccount[32])) < 4:
        save.OptionsListAccount[32] += "0"
    if len(str(save.OptionsListAccount[32])) < 4:
        save.OptionsListAccount[32] += "0"
    if len(str(save.OptionsListAccount[32])) < 4:
        save.OptionsListAccount[32] += "0"
    this._DummyText = ""
    e = 0
    while e < 4:
        t = e
        e += 1
        if t == this._GenINFO[11]:
            this._DummyText += "1"
        elif t < len(str(save.OptionsListAccount[32])):
            this._DummyText += str(save.OptionsListAccount[32]).charAt(t)
        else:
            this._DummyText += "0"
    save.OptionsListAccount[32] = this._DummyText
    if save.GemItemsPurchased[105] == 4:
        save.OptionsListAccount[32] = "1111"
```

**Uses:** `AddChest`, `MaxCapacity`, `WorkbenchStuff`, `_customEvent_SaveGameLocalxD`, `charAt`, `push`  
**Reads:** `CogMap`, `CogOrder`, `CurrenciesOwned`, `CustomLists`, `CustomMaps`, `DummyList2`, `DummyText2`, `FarmPlot`, `FarmUpg`, `Gaming`, `GamingSprout`, `GemItemsPurchased`, `Holes`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `Lab`, `Meals`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PersonalValuesMap`, `PlayerDATABASE`, `PopupType`, `Research`, `Sailing`, `Summon`, `gemshopCloudsave`  

### _customEvent_MtxStuff

**Tables:** `MTXinfo[*][*][*]`, `MTXinfo[*][*][*][0]`, `MTXinfo[*][*][*][3]`, `MTXinfo[*][*][*][4]`, `MTXinfo[*][*][*][5]`, `MTXinfo[*][*][*][7]`

```python
if "b" in this._mtxTRIGGER:
    for index in range(5):
        this._DummyNumber = index + 4
        for index2 in range(len(this._UIInventoryON[floor(this._DummyNumber)])):
            if this._UIInventoryON[floor(this._DummyNumber)][index2] == 1:
                removeImage(this._UIInventory[floor(this._DummyNumber)][index2])
                this._UIInventoryON[floor(this._DummyNumber)][index2] = 0
if "a" in this._mtxTRIGGER:
    for index3 in range(6):
        if this._UIInventoryON[4][index3] == 0:
            this._UIInventory[4][index3] = addImgInst("MTXshopBase"
              + this._GenINFO[0] + ".png")
            attachImageToHUD(this._UIInventory[4][index3], 7
              + 202 * (index3 - 3 * floor(index3 / 3)), 88
              + 190 * floor(index3 / 3))
            this._UIInventoryON[4][index3] = 1
        if this._UIInventoryON[5][index3] == 0:
            this._UIInventory[5][index3] = addImgInst("MTXshopPic"
              + save.Number2Letter[floor(this._GenINFO[0])]
              + index3 + ".png")
            attachImageToHUD(this._UIInventory[5][index3], 7
              + 202 * (index3 - 3 * floor(index3 / 3)), 88
              + 190 * floor(index3 / 3))
            this._UIInventoryON[5][index3] = 1
    if this._UIInventoryON[6][0] == 0:
        attachImageToHUD(this._UIInventory[6][0], 619, 89)
        this._UIInventoryON[6][0] = 1
    if this._UIInventoryON[6][1] == 0:
        attachImageToHUD(this._UIInventory[6][1], 238, 470)
        this._UIInventoryON[6][1] = 1
    if this._UIInventoryON[6][2] == 0:
        attachImageToHUD(this._UIInventory[6][2], 707, 472)
        this._UIInventoryON[6][2] = 1
    if this._GenINFO[6] != -1:
        setFilterForImage(
            this._UIInventory[6][2],
            createBrightnessFilter(-35)
        )
    this._mtxTRIGGERb = StringTools.replace(this._mtxTRIGGER, "a", "")
    this._mtxTRIGGERb = StringTools.replace(this._mtxTRIGGERb, "b", "")
    this._mtxTRIGGER = "f"
    this._customEvent_MtxStuff()
    this._mtxTRIGGER = this._mtxTRIGGERb
    this._customEvent_MtxStuff()
if "d" in this._mtxTRIGGER:
    this._DummyNumber = 0
    for n in range(len(this._UIInventoryON[floor(this._DummyNumber)])):
        if this._UIInventoryON[floor(this._DummyNumber)][n] == 1:
            removeImage(this._UIInventory[floor(this._DummyNumber)][n])
            this._UIInventoryON[floor(this._DummyNumber)][n] = 0
    this._DummyNumber = 1
    for n in range(len(this._UIInventoryON[floor(this._DummyNumber)])):
        if this._UIInventoryON[floor(this._DummyNumber)][n] == 1:
            removeImage(this._UIInventory[floor(this._DummyNumber)][n])
            this._UIInventoryON[floor(this._DummyNumber)][n] = 0
    if this._UIInventoryON[9] == 1:
        removeImage(this._UIInventory[9])
        this._UIInventoryON[9] = 0
if "c" in this._mtxTRIGGER:
    if this._UIInventoryON[1][0] == 0:
        attachImageToHUD(this._UIInventory[1][0], 26, 335)
        this._UIInventoryON[1][0] = 1
    if this._UIInventoryON[1][1] == 0:
        attachImageToHUD(this._UIInventory[1][1], 255, 335)
        this._UIInventoryON[1][1] = 1
    if this._UIInventoryON[1][2] == 0:
        attachImageToHUD(this._UIInventory[1][2], 484, 335)
        this._UIInventoryON[1][2] = 1
    if this._UIInventoryON[1][3] == 0:
        attachImageToHUD(this._UIInventory[1][3], 713, 335)
        this._UIInventoryON[1][3] = 1
    if this._UIInventoryON[0][0] == 0:
        attachImageToHUD(this._UIInventory[0][0], 26, 113)
        this._UIInventoryON[0][0] = 1
    if this._UIInventoryON[0][1] == 0:
        attachImageToHUD(this._UIInventory[0][1], 255, 113)
        this._UIInventoryON[0][1] = 1
    if this._UIInventoryON[0][2] == 0:
        attachImageToHUD(this._UIInventory[0][2], 484, 113)
        this._UIInventoryON[0][2] = 1
    if this._UIInventoryON[0][3] == 0:
        attachImageToHUD(this._UIInventory[0][3], 713, 113)
        this._UIInventoryON[0][3] = 1
    if this._UIInventoryON[9] == 0:
        attachImageToHUD(this._UIInventory[9], 211, 405)
        this._UIInventoryON[9] = 1
if "e" in this._mtxTRIGGER:
    this._DummyNumber = 7
    for n in range(len(this._UIInventoryON[floor(this._DummyNumber)])):
        if this._UIInventoryON[floor(this._DummyNumber)][n] == 1:
            removeImage(this._UIInventory[floor(this._DummyNumber)][n])
            this._UIInventoryON[floor(this._DummyNumber)][n] = 0
    this._DummyNumber = 8
    for n in range(len(this._UIInventoryON[floor(this._DummyNumber)])):
        if this._UIInventoryON[floor(this._DummyNumber)][n] == 1:
            removeImage(this._UIInventory[floor(this._DummyNumber)][n])
            this._UIInventoryON[floor(this._DummyNumber)][n] = 0
    if this._GenINFO[1] != -1:
        for index4 in range(8):
            if this._UIInventoryON[7][index4] == 0:
                this._UIInventory[7][index4] = addImgInst("MTXboardSquare0.png")
                attachImageToHUD(this._UIInventory[7][index4], 637
                  + 80 * (index4 - 4 * floor(index4 / 4)), 241
                  + 78 * floor(index4 / 4))
                this._UIInventoryON[7][index4] = 1
            if this._UIInventoryON[8][index4] == 0:
                this._UIInventory[8][index4] = addImgInst(CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][index4][0]
                  + ".png")
                attachImageToHUD(this._UIInventory[8][index4], 639
                  + 80 * (index4 - 4 * floor(index4 / 4)), 243
                  + 78 * floor(index4 / 4))
                this._UIInventoryON[8][index4] = 1
if "f" in this._mtxTRIGGER:
    if this._GenINFO[2] == -1:
        this._GenINFO[8] = 1
        for index5 in range(floor(save.InventorySlotsOwned)):
            if "Blank" == save.InventoryOrder[index5]
                and save.ItemQuantity[index5] == 0:
                this._GenINFO[8] = 0
                break
        if this._UIInventoryON[6][2] == 1:
            removeImage(this._UIInventory[6][2])
        if this._GenINFO[8] == 1:
            if Language() >= 0:
                this._UIInventory[6][2] = addImgInst("MTXpurchase"
                  + save.Number2Letter[floor(Language())]
                  + "B.png")
            else:
                this._UIInventory[6][2] = addImgInst("MTXpurchaseB.png")
            attachImageToHUD(this._UIInventory[6][2], 671, 468)
        else:
            this._UIInventory[6][2] = addImgInst("MTXpurchase.png")
            setFilterForImage(
                this._UIInventory[6][2],
                createBrightnessFilter(-35)
            )
            attachImageToHUD(this._UIInventory[6][2], 707, 472)
    else:
        this._PurchaseInfoList = CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])]
        this._GenINFO[9] = 0
        this._GenINFO[8] = 1
        for index6 in range(floor(save.InventorySlotsOwned)):
            if "Blank" == save.InventoryOrder[index6]
                and save.ItemQuantity[index6] == 0:
                this._GenINFO[8] = 0
                break
        if this._UIInventoryON[6][2] == 1:
            removeImage(this._UIInventory[6][2])
        if this._GenINFO[8] == 1:
            if Language() >= 0:
                this._UIInventory[6][2] = addImgInst("MTXpurchase"
                  + save.Number2Letter[floor(Language())]
                  + "B.png")
            else:
                this._UIInventory[6][2] = addImgInst("MTXpurchaseB.png")
            attachImageToHUD(this._UIInventory[6][2], 671, 468)
        else:
            this._UIInventory[6][2] = addImgInst("MTXpurchase.png")
            this._GemCost = round(save.GemItemsPurchased[floor(this._PurchaseInfoList[4])]
              * this._PurchaseInfoList[7]
              + this._PurchaseInfoList[3])
            if save.GemsOwned >= this._GemCost
                and (this._GenINFO[0] != 2 or this._GenINFO[1] != 1 or this._GenINFO[2] != 2 or "1" != str(save.OptionsListAccount[32]).charAt(floor(this._GenINFO[11])))
                and save.GemItemsPurchased[floor(this._PurchaseInfoList[4])] < this._PurchaseInfoList[5]:
                this._GenINFO[9] = 1
            else:
                setFilterForImage(
                    this._UIInventory[6][2],
                    createBrightnessFilter(-35)
                )
            attachImageToHUD(this._UIInventory[6][2], 707, 472)
    this._UIInventoryON[6][2] = 1
```

**Uses:** `Language`, `_customEvent_MtxStuff`, `addImgInst`, `charAt`  
**Reads:** `CustomLists`, `GemItemsPurchased`, `GemsOwned`, `InventoryOrder`, `InventorySlotsOwned`, `ItemQuantity`, `Number2Letter`, `OptionsListAccount`  

### _event_Click

**Tables:** `MTXdescriptions[*][*]`, `MTXinfo[*][*][*][0]`, `MapName[*]`, `MealINFO`

```python
if this.wrapper.enabled and not isTransitioning():
    if IsXYmouseWithinBounds(2, 953, 7, 74) == 1:
        if getMouseX() < 82:
            e = CustomMaps.NonAFKscreens
            if str(save.CurrentMap) in CustomMaps.NonAFKscreens:
                e = CustomMaps.NonAFKscreens
                e = e[str(save.CurrentMap)]
                save.CurrentMap = e
            e = GameModel.get().scenes
            i = e[getIDForScene(str(CustomLists.MapName[floor(save.CurrentMap)]))].getID()
            n = 0
            t = 0
            e = 0
            if null == n:
                n = 0
            if null == t:
                t = 0
            if null == e:
                e = 0
            n = 0
            t = 0
            e = 0
            if null == t:
                t = 0
            if null == e:
                e = 0
            switchScene(
                i,
                createFadeOut(0.5, e << 16 | t << 8 | n),
                createFadeIn(0.3, e << 16 | t << 8 | n)
            )
        elif getMouseX() < 278:
            if save.KillsLeft2Advance[150][0] < 1:
                this._GenINFO[0] = 0
                this._GenINFO[1] = -1
                this._GenINFO[2] = -1
                this._GenINFO[5] = -1
                this._GenINFO[6] = -1
                this._mtxTRIGGER = "dba"
        elif getMouseX() < 458:
            this._GenINFO[0] = 1
            this._GenINFO[1] = -1
            this._GenINFO[2] = -1
            this._GenINFO[5] = -1
            this._GenINFO[6] = -1
            this._mtxTRIGGER = "dba"
        elif getMouseX() < 637:
            this._GenINFO[0] = 2
            this._GenINFO[1] = -1
            this._GenINFO[2] = -1
            this._GenINFO[5] = -1
            this._GenINFO[6] = -1
            this._mtxTRIGGER = "dba"
        elif getMouseX() >= 658:
            this._GenINFO[0] = 3
            this._GenINFO[1] = -1
            this._GenINFO[2] = -1
            this._GenINFO[5] = -1
            this._GenINFO[6] = -1
            this._mtxTRIGGER = "bc"
        if this._GenINFO[0] != this._GenINFO[3]:
            clearFiltersForImage(this._UIInventory[4][0])
            clearFiltersForImage(this._UIInventory[5][0])
            clearFiltersForImage(this._UIInventory[4][1])
            clearFiltersForImage(this._UIInventory[5][1])
            clearFiltersForImage(this._UIInventory[4][2])
            clearFiltersForImage(this._UIInventory[5][2])
            clearFiltersForImage(this._UIInventory[4][3])
            clearFiltersForImage(this._UIInventory[5][3])
            clearFiltersForImage(this._UIInventory[4][4])
            clearFiltersForImage(this._UIInventory[5][4])
            clearFiltersForImage(this._UIInventory[4][5])
            clearFiltersForImage(this._UIInventory[5][5])
            this._GenINFO[3] = this._GenINFO[0]
            if this._GenINFO[0] == 0:
                clearFiltersForImage(this._UIInventory[2][1])
            else:
                setFilterForImage(
                    this._UIInventory[2][1],
                    createBrightnessFilter(-30)
                )
            if this._GenINFO[0] == 1:
                clearFiltersForImage(this._UIInventory[2][2])
            else:
                setFilterForImage(
                    this._UIInventory[2][2],
                    createBrightnessFilter(-30)
                )
            if this._GenINFO[0] == 2:
                clearFiltersForImage(this._UIInventory[2][3])
            else:
                setFilterForImage(
                    this._UIInventory[2][3],
                    createBrightnessFilter(-30)
                )
        this._customEvent_MtxStuff()
    if this._GenINFO[0] != 3:
        if IsXYmouseWithinBounds(7, 603, 88, 457) == 1:
            this._GenINFO[2] = -1
            this._GenINFO[6] = -1
            this._DummyNumber = min(
                5,
                floor((getMouseX() - 7) / 202) + 3
                * floor((getMouseY() - 88) / 190)
            )
            if "COMINGSOON" != CustomLists.MTXdescriptions[floor(this._GenINFO[0])][floor(this._DummyNumber)]:
                if this._GenINFO[0] != 2
                    or this._DummyNumber != 1
                    or save.KillsLeft2Advance[50][0] < 1:
                    if this._GenINFO[0] != 2
                        or this._DummyNumber != 2
                        or save.KillsLeft2Advance[100][0] < 1:
                        if this._GenINFO[0] != 2
                            or this._DummyNumber != 3
                            or save.KillsLeft2Advance[150][0] < 1:
                            if this._GenINFO[0] != 2
                                or this._DummyNumber != 4
                                or save.KillsLeft2Advance[200][0] < 1:
                                if this._GenINFO[0] != 2
                                    or this._DummyNumber != 5
                                    or save.KillsLeft2Advance[250][0] < 1:
                                    this._GenINFO[1] = this._DummyNumber
                                    if this._GenINFO[1] != this._GenINFO[5]:
                                        this._mtxTRIGGER = "e"
                                        this._customEvent_MtxStuff()
                                        this._GenINFO[5] = this._GenINFO[1]
                                        for e in range(6):
                                            if this._GenINFO[1] == e:
                                                clearFiltersForImage(this._UIInventory[4][e])
                                                clearFiltersForImage(this._UIInventory[5][e])
                                            elif not (this._GenINFO[0] == 0 and e >= 3):
                                                setFilterForImage(
                                                    this._UIInventory[4][e],
                                                    createBrightnessFilter(-20)
                                                )
                                                setFilterForImage(
                                                    this._UIInventory[5][e],
                                                    createBrightnessFilter(-20)
                                                )
                                    else:
                                        this._GenINFO[1] = -1
                                        this._GenINFO[5] = this._GenINFO[1]
                                        clearFiltersForImage(this._UIInventory[4][0])
                                        clearFiltersForImage(this._UIInventory[5][0])
                                        clearFiltersForImage(this._UIInventory[4][1])
                                        clearFiltersForImage(this._UIInventory[5][1])
                                        clearFiltersForImage(this._UIInventory[4][2])
                                        clearFiltersForImage(this._UIInventory[5][2])
                                        clearFiltersForImage(this._UIInventory[4][3])
                                        clearFiltersForImage(this._UIInventory[5][3])
                                        clearFiltersForImage(this._UIInventory[4][4])
                                        clearFiltersForImage(this._UIInventory[5][4])
                                        clearFiltersForImage(this._UIInventory[4][5])
                                        clearFiltersForImage(this._UIInventory[5][5])
                                        this._mtxTRIGGER = "e"
                                        this._customEvent_MtxStuff()
                                else:
                                    save.PopupType = 181
                                    save.DummyNumber = 0
                                    createRecycledActor(
                                        getActorType(40),
                                        getMouseX(),
                                        getMouseY(), 0
                                    )
                            else:
                                save.PopupType = 169
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX(),
                                    getMouseY(), 0
                                )
                        else:
                            save.PopupType = 162
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                    else:
                        save.PopupType = 151
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            getMouseY(), 0
                        )
                else:
                    save.PopupType = 150
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
            this._mtxTRIGGER = "f"
            this._customEvent_MtxStuff()
        if this._GenINFO[1] != -1 and IsXYmouseWithinBounds(637, 952, 241, 394) == 1:
            this._DummyNumber = min(
                7,
                floor((getMouseX() - 637) / 80) + 4
                * floor((getMouseY() - 241) / 78)
            )
            if "Blank" != CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._DummyNumber)][0]:
                if this._GenINFO[0] != 1
                    or this._GenINFO[1] != 3
                    or this._DummyNumber != 6
                    or save.KillsLeft2Advance[50][0] < 1:
                    this._GenINFO[2] = this._DummyNumber
                    if this._GenINFO[2] != this._GenINFO[6]:
                        this._GenINFO[6] = this._GenINFO[2]
                        for index in range(8):
                            if this._GenINFO[2] == index:
                                clearFiltersForImage(this._UIInventory[7][index])
                                clearFiltersForImage(this._UIInventory[8][index])
                            else:
                                setFilterForImage(
                                    this._UIInventory[7][index],
                                    createBrightnessFilter(-18)
                                )
                                setFilterForImage(
                                    this._UIInventory[8][index],
                                    createBrightnessFilter(-18)
                                )
                    this._mtxTRIGGER = "f"
                    this._customEvent_MtxStuff()
                else:
                    save.PopupType = 150
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
        if IsXYmouseWithinBounds(710, 891, 475, 527) == 1
            and this._GenINFO[8] == 0
            and this._GenINFO[9] == 1
            and this._GenINFO[0] != -1
            and this._GenINFO[1] != -1
            and this._GenINFO[2] != -1
            and (this._GenINFO[0] != 2 or this._GenINFO[1] != 0 or this._GenINFO[2] != 2 or "1" != str(save.OptionsListAccount[32]).charAt(floor(this._GenINFO[11]))):
            this._DummyNumber2 = 1
            this._DummyNumber = 0
            t = floor(WorkbenchStuff("CogSlots", 0, 0))
            for e in range(t): # walks save.CogOrder[108..107 + t]
                if "Blank" == save.CogOrder[108 + e]:
                    this._DummyNumber += 1
            this._AncientArti = 0
            for e in range(30):
                if save.Sailing[3][e] == 1:
                    this._AncientArti += 1
            if this._GenINFO[0] == 2
                and this._GenINFO[1] == 3
                and this._GenINFO[2] == 3
                and this._AncientArti <= 0:
                this._DummyNumber2 = 0
            if this._GenINFO[0] == 2
                and this._GenINFO[1] == 2
                and this._GenINFO[2] == 7:
                this._DummyNumber2 = 0
                for index2 in range(len(CustomLists.MealINFO)):
                    if save.Meals[0][index2] >= 1:
                        this._DummyNumber2 = round(this._DummyNumber2 + 1)
                if this._DummyNumber2 < len(CustomLists.MealINFO):
                    this._DummyNumber2 = 1
                else:
                    this._DummyNumber2 = 0
            if this._GenINFO[0] == 2
                and this._GenINFO[1] == 4
                and this._GenINFO[2] == 1:
                this._DummyNumber2 = 0
                i = CustomMaps.NjEQ
                i = keys(i)
                e = len(i)
                t = 0
                while t < e:
                    if str((n = i[t++])).startswith("NjTrP")
                        and this._GenINFO[13][floor(StringTools.replace(str(n), "NjTrP", ""))] == 0:
                        this._DummyNumber2 = 1
                for e in range(39):
                    if "Blank" == save.Ninja[60 + e][0]:
                        break
                    if e == 38:
                        this._DummyNumber2 = 0
            if this._GenINFO[0] == 2
                and this._GenINFO[1] == 4
                and this._GenINFO[2] == 5
                and save.Summon[3][0] >= 3:
                this._DummyNumber2 = 0
            if this._GenINFO[0] == 0
                and this._GenINFO[1] == 0
                and this._GenINFO[2] == 1
                and save.Holes[23][floor(this._GenINFO[14])] == 1:
                this._DummyNumber2 = 0
            if this._GenINFO[0] == 0
                and this._GenINFO[1] == 0
                and this._GenINFO[2] == 5
                and save.OptionsListAccount[317] >= 4:
                this._DummyNumber2 = 0
            if str(CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])][0]).startswith("Ribbon"):
                this._DummyNumber2 = 0
                for index3 in range(28): # walks save.Ribbon[0..27]
                    if save.Ribbon[index3] == 0:
                        this._DummyNumber2 = 1
            if "EquipmentStatues30" == CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])][0]:
                this._DummyNumber2 = 0
                for index4 in range(29): # walks save.StatueG[1..29]
                    if save.StatueG[round(index4 + 1)] == 1:
                        this._DummyNumber2 = 1
            if "GemP18" == CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])][0]
                and save.OptionsListAccount[123] >= 4:
                this._DummyNumber2 = 0
            if this._DummyNumber2 == 1
                and (this._GenINFO[0] != 2 or this._GenINFO[1] != 1 or this._GenINFO[2] != 4 or this._DummyNumber > 1.5):
                this._GemCost = round(save.GemItemsPurchased[floor(this._PurchaseInfoList[4])]
                  * this._PurchaseInfoList[7]
                  + this._PurchaseInfoList[3])
                if save.GemsOwned >= this._GemCost:
                    e = floor(save.GemsOwned - this._GemCost)
                    save.GemsOwned = e
                    save.GemItemsPurchased[floor(this._PurchaseInfoList[4])] += 1
                    this._customEvent_MakePurchase()
                    this._customEvent_ChangeMTX()
                    this._mtxTRIGGER = "ef"
                    this._customEvent_MtxStuff()
                    for e in range(8):
                        if this._GenINFO[2] == e:
                            clearFiltersForImage(this._UIInventory[7][e])
                            clearFiltersForImage(this._UIInventory[8][e])
                        else:
                            setFilterForImage(
                                this._UIInventory[7][e],
                                createBrightnessFilter(-18)
                            )
                            setFilterForImage(
                                this._UIInventory[8][e],
                                createBrightnessFilter(-18)
                            )
    elif this._GenINFO[0] == 3 and this._GenINFO[4] == 0 and this._DisablePurch == 0:
        value = FirebaseStorage.getServerVarLoad("PCpurchases") == 1
        if IsXYmouseWithinBounds(26, 921, 110, 380) == 1:
            if this._statusRESTORE == 1:
                this._statusRESTORE = 2
            if getMouseX() < 230:
                if value:
                    this._ProcessPurchaseSTATUS = 2
                    if this._SuperGemPurch == 0:
                        FirebaseStorage.startBuy("gem_a00")
                    else:
                        FirebaseStorage.startBuy("gem_b00")
                    this._GenINFO[4] = 1
            elif getMouseX() >= 255:
                if getMouseX() < 459:
                    if value:
                        this._ProcessPurchaseSTATUS = 2
                        if this._SuperGemPurch == 0:
                            FirebaseStorage.startBuy("gem_b00")
                        else:
                            FirebaseStorage.startBuy("gem_c00")
                        this._GenINFO[4] = 1
                elif getMouseX() >= 488:
                    if getMouseX() < 691:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            if this._SuperGemPurch == 0:
                                FirebaseStorage.startBuy("gem_c00")
                            else:
                                FirebaseStorage.startBuy("gem_d00")
                            this._GenINFO[4] = 1
                    elif not (getMouseX() < 717
                        or this._SuperGemPurch == 1
                        and round(Stuff2("SupernovaStocked", 0, 0) - save.OptionsListAccount[608]) <= 0
                        or FirebaseStorage.getServerVarLoad("PCpurchases") != 1):
                        this._ProcessPurchaseSTATUS = 2
                        if this._SuperGemPurch == 0:
                            FirebaseStorage.startBuy("gem_d00")
                        else:
                            FirebaseStorage.startBuy("gem_f0")
                        this._GenINFO[4] = 1
        elif IsXYmouseWithinBounds(268, 912, 410, 540) == 1:
            if this._statusRESTORE == 1:
                this._statusRESTORE = 2
            if this._GenINFO[10] in "bon_j bon_k bon_l bon_m bon_n bon_o bon_p bon_q bon_r bon_s bon_t bon_u bon_v ban_a ban_b ban_c ban_d ban_e ban_f ban_g ban_h ban_i ban_j".split(" ")
                or "bun_b" == this._GenINFO[10]
                or "bun_c" == this._GenINFO[10]
                or "bun_d" == this._GenINFO[10]
                or "bun_e" == this._GenINFO[10]
                or "bun_f" == this._GenINFO[10]
                or "bun_g" == this._GenINFO[10]
                or "bun_h" == this._GenINFO[10]
                or "bun_i" == this._GenINFO[10]
                or "bun_j" == this._GenINFO[10]
                or "bun_k" == this._GenINFO[10]
                or "bun_l" == this._GenINFO[10]
                or "bun_m" == this._GenINFO[10]
                or "bun_n" == this._GenINFO[10]
                or "bun_o" == this._GenINFO[10]
                or "bun_p" == this._GenINFO[10]
                or "bun_q" == this._GenINFO[10]
                or "bun_r" == this._GenINFO[10]
                or "bun_s" == this._GenINFO[10]
                or "bun_t" == this._GenINFO[10]
                or "bun_u" == this._GenINFO[10]
                or "bun_v" == this._GenINFO[10]
                or "bun_w" == this._GenINFO[10]
                or "bun_x" == this._GenINFO[10]
                or "bun_y" == this._GenINFO[10]
                or "bun_z" == this._GenINFO[10]
                or "bon_a" == this._GenINFO[10]
                or "bon_c" == this._GenINFO[10]
                or "bon_d" == this._GenINFO[10]
                or "bon_e" == this._GenINFO[10]
                or "bon_f" == this._GenINFO[10]
                or "bon_g" == this._GenINFO[10]
                or "bon_h" == this._GenINFO[10]
                or "bon_i" == this._GenINFO[10]
                or "bun_a" == this._GenINFO[10]:
                if "bun_a" == this._GenINFO[10] and save.BundlesReceived.bun_a != 1:
                    this._DummyNumber = 0
                    for index5 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index5]
                            and save.ItemQuantity[index5] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 2:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_b" == this._GenINFO[10] and save.BundlesReceived.bun_b != 1:
                    this._DummyNumber = 0
                    for index6 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index6]
                            and save.ItemQuantity[index6] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 3:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_c" == this._GenINFO[10] and save.BundlesReceived.bun_c != 1:
                    this._DummyNumber = 0
                    for index7 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index7]
                            and save.ItemQuantity[index7] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_d" == this._GenINFO[10] and save.BundlesReceived.bun_d != 1:
                    this._DummyNumber = 0
                    for index8 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index8]
                            and save.ItemQuantity[index8] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 4:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_e" == this._GenINFO[10] and save.BundlesReceived.bun_e != 1:
                    this._DummyNumber = 0
                    for index9 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index9]
                            and save.ItemQuantity[index9] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 3:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_f" == this._GenINFO[10] and save.BundlesReceived.bun_f != 1:
                    this._DummyNumber = 0
                    for index10 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index10]
                            and save.ItemQuantity[index10] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 3:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_g" == this._GenINFO[10] and save.BundlesReceived.bun_g != 1:
                    this._DummyNumber = 0
                    for index11 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index11]
                            and save.ItemQuantity[index11] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_h" == this._GenINFO[10] and save.BundlesReceived.bun_h != 1:
                    this._DummyNumber = 0
                    for index12 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index12]
                            and save.ItemQuantity[index12] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 4:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_i" == this._GenINFO[10] and save.BundlesReceived.bun_i != 1:
                    if value:
                        this._ProcessPurchaseSTATUS = 2
                        FirebaseStorage.startBuy(str(this._GenINFO[10]))
                        this._GenINFO[4] = 1
                elif "bun_j" == this._GenINFO[10] and save.BundlesReceived.bun_j != 1:
                    this._DummyNumber = 0
                    for index13 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index13]
                            and save.ItemQuantity[index13] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 2:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_k" == this._GenINFO[10] and save.BundlesReceived.bun_k != 1:
                    this._DummyNumber = 0
                    for index14 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index14]
                            and save.ItemQuantity[index14] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 3:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_l" == this._GenINFO[10] and save.BundlesReceived.bun_l != 1:
                    this._DummyNumber = 0
                    for index15 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index15]
                            and save.ItemQuantity[index15] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 4:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_m" == this._GenINFO[10] and save.BundlesReceived.bun_m != 1:
                    this._DummyNumber = 0
                    for index16 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index16]
                            and save.ItemQuantity[index16] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_n" == this._GenINFO[10] and save.BundlesReceived.bun_n != 1:
                    this._DummyNumber = 0
                    for index17 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index17]
                            and save.ItemQuantity[index17] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 4:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_o" == this._GenINFO[10] and save.BundlesReceived.bun_o != 1:
                    this._DummyNumber = 0
                    for index18 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index18]
                            and save.ItemQuantity[index18] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_p" == this._GenINFO[10] and save.BundlesReceived.bun_p != 1:
                    this._DummyNumber = 0
                    for index19 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index19]
                            and save.ItemQuantity[index19] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_q" == this._GenINFO[10] and save.BundlesReceived.bun_q != 1:
                    this._DummyNumber = 0
                    for index20 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index20]
                            and save.ItemQuantity[index20] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_r" == this._GenINFO[10] and save.BundlesReceived.bun_r != 1:
                    this._DummyNumber = 0
                    for index21 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index21]
                            and save.ItemQuantity[index21] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 5:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_s" == this._GenINFO[10] and save.BundlesReceived.bun_s != 1:
                    this._DummyNumber = 0
                    for index22 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index22]
                            and save.ItemQuantity[index22] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 0:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_t" == this._GenINFO[10] and save.BundlesReceived.bun_t != 1:
                    this._DummyNumber = 0
                    for index23 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index23]
                            and save.ItemQuantity[index23] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 2:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_u" == this._GenINFO[10] and save.BundlesReceived.bun_u != 1:
                    this._DummyNumber = 0
                    for index24 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index24]
                            and save.ItemQuantity[index24] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_v" == this._GenINFO[10] and save.BundlesReceived.bun_v != 1:
                    this._DummyNumber = 0
                    for index25 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index25]
                            and save.ItemQuantity[index25] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_w" == this._GenINFO[10] and save.BundlesReceived.bun_w != 1:
                    this._DummyNumber = 0
                    for index26 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index26]
                            and save.ItemQuantity[index26] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 2:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                elif "bun_y" == this._GenINFO[10] and save.BundlesReceived.bun_y != 1:
                    if value:
                        this._ProcessPurchaseSTATUS = 2
                        FirebaseStorage.startBuy(str(this._GenINFO[10]))
                        this._GenINFO[4] = 1
                elif "bun_z" == this._GenINFO[10] and save.BundlesReceived.bun_z != 1:
                    this._DummyNumber = 0
                    for index27 in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1], save.ItemQuantity[0..floor(save.InventorySlotsOwned) - 1]
                        if "Blank" == save.InventoryOrder[index27]
                            and save.ItemQuantity[index27] == 0:
                            this._DummyNumber += 1
                    if this._DummyNumber >= 1:
                        if value:
                            this._ProcessPurchaseSTATUS = 2
                            FirebaseStorage.startBuy(str(this._GenINFO[10]))
                            this._GenINFO[4] = 1
                    else:
                        save.PopupType = 142
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 50, 430, 0
                        )
                else:
                    this._customEvent_GemshopClickCont()
        else:
            IsXYmouseWithinBounds(930, 960, 514, 540)
```

**Uses:** `IsXYmouseWithinBounds`, `Stuff2`, `WorkbenchStuff`, `_customEvent_ChangeMTX`, `_customEvent_GemshopClickCont`, `_customEvent_MakePurchase`, `_customEvent_MtxStuff`, `charAt`, `getID`, `split`  
**Reads:** `BundlesReceived`, `CogOrder`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `GemItemsPurchased`, `GemsOwned`, `Holes`, `InventoryOrder`, `InventorySlotsOwned`, `ItemQuantity`, `KillsLeft2Advance`, `Meals`, `Ninja`, `OptionsListAccount`, `PopupType`, `Ribbon`, `Sailing`, `StatueG`, `Summon`  

### _event_DescriptionBox

**Inputs:** `graphics`, `t`, `i`

**Tables:** `GemshopEtcLANG[*][*][*]`, `MTXdescriptions[*][*]`, `MTXinfo[*][*][*]`, `MTXinfo[*][*][*][0]`, `MTXinfo[*][*][*][1]`, `MTXinfo[*][*][*][2]`, `MTXinfo[*][*][*][3]`, `MTXinfo[*][*][*][4]`, `MTXinfo[*][*][*][5]`, `MTXinfo[*][*][*][7]`, `gemshopDescLANG[*][*][*][*][0]`, `gemshopDescLANG[*][*][*][*][1]`

```python
if this.wrapper.enabled:
    graphics.setFont(getFont(261))
    graphics.drawString("*", 9, 497)
    graphics.drawString(
        str(round(save.GemsOwned)), 50, 501
    )
    if this._ProcessPurchaseSTATUS == 1:
        graphics.setFont(getFont(261))
        graphics.drawString("[", 11, 468)
        if this._GenINFO[12] > 15:
            graphics.drawString("}", 11, 418)
        if this._GenINFO[12] == 0:
            this._GenINFO[12] = 1
    elif this._ProcessPurchaseSTATUS == 2:
        graphics.setFont(getFont(261))
        graphics.drawString("(", 11, 468)
    else:
        this._GenINFO[12] = 0
    if this._GenINFO[0] != 3:
        if this._GenINFO[1] == -1:
            graphics.setFont(getFont(259))
            this._DummyText = "WELCOME_TO_THE_GEM_SHOP!"
            graphics.drawString(
                this._DummyText,
                round(805 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 112
            )
        elif this._GenINFO[2] == -1:
            graphics.setFont(getFont(259))
            this._DummyText = "TAP_AN_ITEM_TO_SEE_INFO"
            graphics.drawString(
                this._DummyText,
                round(805 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 112
            )
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._DummyText = str(CustomLists.MTXdescriptions[floor(this._GenINFO[0])][floor(this._GenINFO[1])])
            if Language() >= 0:
                this._DummyText = str(CustomLists.GemshopEtcLANG[floor(Language())][floor(this._GenINFO[0])][floor(this._GenINFO[1])])
            if Language() >= 3:
                this._DummyText2 = ""
                this._DummyList2 = []
                for index in range(len(this._DummyText)):
                    if graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index)) / Engine.SCALE < 311:
                        this._DummyText2 += this._DummyText.charAt(index)
                    else:
                        this._DummyList2.push(this._DummyText2)
                        this._DummyText2 = this._DummyText.charAt(index)
                    if index == round(len(this._DummyText) - 1):
                        this._DummyList2.push(this._DummyText2)
                        this._DummyText2 = ""
            else:
                this._DummyList = this._DummyText.split("temp")
                this._DummyText = ""
                this._DummyList2 = []
                for index2 in range(len(this._DummyList)):
                    if graphics.font.getTextWidth(this._DummyText + "temp" + this._DummyList[index2]) / Engine.SCALE < 311:
                        this._DummyText += "temp" + this._DummyList[index2]
                    else:
                        this._DummyList2.push(this._DummyText)
                        this._DummyText = str(this._DummyList[index2])
                    if index2 == round(len(this._DummyList) - 1):
                        this._DummyList2.push(this._DummyText)
            for n in range(len(this._DummyList2)):
                graphics.drawString(
                    str(this._DummyList2[n]),
                    round(798 - graphics.font.getTextWidth(str(this._DummyList2[n]))
                      / Engine.SCALE / 2), 144
                      + 16 * n
                )
        else:
            this._PurchaseInfoList = CustomLists.MTXinfo[floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])]
            t = CustomMaps.GemShopExtraDisplay
            if str(this._PurchaseInfoList[0]) in CustomMaps.GemShopExtraDisplay:
                graphics.setFont(getFont(348))
                graphics.drawString(
                    str(CustomMaps.GemShopExtraDisplay[str(this._PurchaseInfoList[0])][0]),
                    CustomMaps.GemShopExtraDisplay[str(this._PurchaseInfoList[0])][1],
                    CustomMaps.GemShopExtraDisplay[str(this._PurchaseInfoList[0])][2]
                )
            graphics.setFont(getFont(259))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._DummyText = str(this._PurchaseInfoList[1])
            if Language() >= 0:
                this._DummyText = str(CustomLists.gemshopDescLANG[floor(Language())][floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])][0])
            graphics.drawString(
                this._DummyText,
                round(805 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 112
            )
            graphics.setFont(getFont(109))
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
            this._DummyText = str(this._PurchaseInfoList[2])
            if Language() >= 0:
                this._DummyText = str(CustomLists.gemshopDescLANG[floor(Language())][floor(this._GenINFO[0])][floor(this._GenINFO[1])][floor(this._GenINFO[2])][1])
            if Language() >= 3:
                this._DummyText2 = ""
                this._DummyList2 = []
                for index3 in range(len(this._DummyText)):
                    if graphics.font.getTextWidth(this._DummyText2 + this._DummyText.charAt(index3)) / Engine.SCALE < 311:
                        this._DummyText2 += this._DummyText.charAt(index3)
                    else:
                        this._DummyList2.push(this._DummyText2)
                        this._DummyText2 = this._DummyText.charAt(index3)
                    if index3 == round(len(this._DummyText) - 1):
                        this._DummyList2.push(this._DummyText2)
                        this._DummyText2 = ""
            else:
                this._DummyList = this._DummyText.split("temp")
                this._DummyText = ""
                this._DummyList2 = []
                this._DummyNumber = 311
                if "EquipmentHats" in str(this._PurchaseInfoList[0]):
                    this._DummyNumber = 230
                for index4 in range(len(this._DummyList)):
                    if graphics.font.getTextWidth(this._DummyText + "temp" + this._DummyList[index4]) / Engine.SCALE < this._DummyNumber:
                        this._DummyText += "temp" + this._DummyList[index4]
                    else:
                        this._DummyList2.push(this._DummyText)
                        this._DummyText = str(this._DummyList[index4])
                    if index4 == round(len(this._DummyList) - 1):
                        this._DummyList2.push(this._DummyText)
            for n in range(len(this._DummyList2)):
                if "EquipmentHats" in str(this._PurchaseInfoList[0]):
                    graphics.drawString(str(this._DummyList2[n]), 653, 144 + 16 * n)
                else:
                    graphics.drawString(
                        str(this._DummyList2[n]),
                        round(798 - graphics.font.getTextWidth(str(this._DummyList2[n]))
                          / Engine.SCALE / 2), 140
                          + 16 * n
                    )
            if this._PurchaseInfoList[5] < 50000:
                graphics.setFont(getFont(259))
                this._DummyText = "YOU_HAVE_BOUGHT:temp"
                  + round(save.GemItemsPurchased[floor(this._PurchaseInfoList[4])])
                  + "/" + round(this._PurchaseInfoList[5])
                graphics.drawString(
                    this._DummyText,
                    round(798 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 217
                )
            graphics.setFont(getFont(261))
            this._GemCost = round(save.GemItemsPurchased[floor(this._PurchaseInfoList[4])]
              * this._PurchaseInfoList[7]
              + this._PurchaseInfoList[3])
            this._DummyText = "COST:__" + this._GemCost
            graphics.drawString(
                this._DummyText,
                round(792 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 412
            )
            graphics.drawString(
                "*",
                round(796 + graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 408
            )
```

**Uses:** `LANGUAGEfont`, `Language`, `charAt`, `drawString`, `getTextWidth`, `push`, `setFont`, `split`  
**Reads:** `CustomLists`, `CustomMaps`, `GemItemsPurchased`, `GemsOwned`  

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MealINFO`

```python
if this.wrapper.enabled:
    if this._GenINFO[0] != 3 and this._GenINFO[1] != -1 and this._GenINFO[2] != -1:
        if this._GenINFO[0] == 2 and this._GenINFO[1] == 0 and this._GenINFO[2] == 2:
            graphics.setFont(getFont(33))
            this._DummyText = "<__________________________________________>"
            graphics.drawString(this._DummyText, 635, 190)
            graphics.setFont(getFont(109))
            this._DummyText = "You're_buying_cauldron_for:temp"
            this._DummyText = if this._GenINFO[11] == 0 then this._DummyText
              + "Orange_Bubbles" else if this._GenINFO[11] == 1 then this._DummyText
              + "Green_Bubbles" else if this._GenINFO[11] == 2 then this._DummyText
              + "Purple_Bubbles" else if this._GenINFO[11] == 3 then this._DummyText
              + "Yellow_Bubbles" else this._DummyText
              + "DO_NOT_REDEEM"
            graphics.drawString(
                this._DummyText,
                round(798 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 194
            )
        elif this._GenINFO[0] == 2 and this._GenINFO[1] == 4 and this._GenINFO[2] == 1:
            graphics.setFont(getFont(109))
            this._DummyText = if this._GenINFO[16] == 1 then "Use_the_charm_in_your_Sneaking_Inventory" else "You_own_"
              + this._GenINFO[17] + "/" + this._GenINFO[18]
              + "_Pristine_Charms"
            graphics.drawString(
                this._DummyText,
                round(798 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 194
            )
        elif this._GenINFO[0] == 2 and this._GenINFO[1] == 2 and this._GenINFO[2] == 7:
            graphics.setFont(getFont(109))
            this._DummyNumber2 = 0
            for index in range(len(CustomLists.MealINFO)):
                if save.Meals[0][index] >= 1:
                    this._DummyNumber2 = round(this._DummyNumber2 + 1)
            this._DummyText = "You_currently_own_"
              + this._DummyNumber2 + "/"
              + len(CustomLists.MealINFO)
              + "_meals"
            graphics.drawString(
                this._DummyText,
                round(798 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 211
            )
        elif this._GenINFO[0] == 0 and this._GenINFO[1] == 0 and this._GenINFO[2] == 1:
            graphics.setFont(getFont(33))
            this._DummyText = "temp<________________________________________>"
            graphics.drawString(this._DummyText, 635, 190)
            graphics.setFont(getFont(109))
            this._DummyText = "You're_buying_2x_EXP_for:temp"
            graphics.drawString(
                (this._DummyText += str(str(this._GenINFO[15]).split(",")[floor(this._GenINFO[14])])),
                round(798 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 194
            )
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 0:
            graphics.setFont(getFont(484))
            graphics.drawString("^", 636, 131)
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 1:
            graphics.setFont(getFont(484))
            graphics.drawString("%", 636, 131)
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 2:
            graphics.setFont(getFont(484))
            graphics.drawString("&", 636, 131)
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 3:
            graphics.setFont(getFont(484))
            graphics.drawString("B", 636, 131)
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 6:
            graphics.setFont(getFont(484))
            graphics.drawString("Z", 636, 131)
        elif this._GenINFO[0] == 1 and this._GenINFO[1] == 3 and this._GenINFO[2] == 7:
            graphics.setFont(getFont(484))
            graphics.drawString("A", 636, 131)
    if "bun_c" == this._GenINFO[10]
        and save.OptionsListAccount[45] < 172800
        and this._GenINFO[0] != 3:
        graphics.setFont(getFont(295))
        graphics.drawString("7", 672, 18)
    if this._GenINFO[0] == 3:
        if this._SuperGemPurch == 1:
            getFont(336).set_letterSpacing(-1)
            graphics.setFont(getFont(336))
            graphics.drawString(
                round(
                    Stuff2("SupernovaStocked", 0, 0)
                    - save.OptionsListAccount[608]
                ) + "_left_in_stock",
                round(
                    824
                    - graphics.font.getTextWidth(
                        round(
                            Stuff2("SupernovaStocked", 0, 0)
                            - save.OptionsListAccount[608]
                        ) + "_left_in_stock"
                    ) / Engine.SCALE / 2
                ), 91
            )
            getFont(336).set_letterSpacing(0)
        if "bun_c" == this._GenINFO[10] and save.OptionsListAccount[45] < 172800:
            if save.OptionsListAccount[45] < 86400:
                save.OptionsListAccount[45] = 86400
            if save.OptionsListAccount[46] == 0:
                save.OptionsListAccount[46] = 1
                save.OptionsListAccount[45] = 0
            graphics.setFont(getFont(295))
            graphics.drawString("-", 8, 78)
            graphics.drawString("8", 198, 395)
            graphics.setFont(getFont(259))
            getFont(259).set_letterSpacing(-1)
            graphics.drawString("I'LL_GIVE_YA_900_EXTRA_GEMS_脂_IF_YOU_BUY_TODAY!_WOAH!", 34, 81)
            getFont(259).set_letterSpacing(0)
        if save.OptionsListAccount[44] > 0:
            graphics.setFont(getFont(295))
            graphics.drawString("6", 8, 79)
            graphics.setFont(getFont(259))
            graphics.drawString(
                "PACK_HAS_"
                + save.OptionsListAccount[44] + "_DAYS_OF_350_GEMS_LEFT", 34, 81
            )
    if this._GenINFO[0] == 3
        and this._GenINFO[4] == 0
        and this._DisablePurch == 0
        and this._CanScrollPacks == 1:
        _GenINFO_value = this._GenINFO[10] == FirebaseStorage.getServerVarLoadString("GemBundleOffer2")
        this._DummyNumber = 0
        s = save.BundlesReceived
        if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1:
            this._DummyNumber = round(this._DummyNumber + 1)
        s = save.BundlesReceived
        if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] != 1:
            this._DummyNumber = round(this._DummyNumber + 1)
        s = save.BundlesReceived
        if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1:
            this._DummyNumber = round(this._DummyNumber + 1)
        if this._DummyNumber >= 2:
            graphics.setFont(getFont(734))
            this._DummyText = "越"
            if this._GenINFO[10] == FirebaseStorage.getServerVarLoadString("GemBundleOffer"):
                s = save.BundlesReceived
                if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] == 1:
                    s = save.BundlesReceived
                    s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1
                else:
                    s = true
            else:
                s = false
            if s:
                s = true
            elif _GenINFO_value:
                s = save.BundlesReceived
                s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1
            else:
                s = false
            if s:
                this._DummyText = "超"
            graphics.drawString(this._DummyText, 924, 406)
            this._DummyText = "端"
            if _GenINFO_value:
                s = save.BundlesReceived
                s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1
            else:
                s = false
            if s:
                s = true
            elif this._GenINFO[10] == FirebaseStorage.getServerVarLoadString("GemBundleOffer3"):
                s = save.BundlesReceived
                if s[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] == 1:
                    s = save.BundlesReceived
                    s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1
                else:
                    s = true
            else:
                s = false
            if s:
                this._DummyText = "章"
            graphics.drawString(this._DummyText, 924, 502)
        for index2 in range(floor(this._DummyNumber)):
            this._DummyText = "赶"
            if this._DummyNumber == 3:
                if index2 == 0
                    and this._GenINFO[10] == FirebaseStorage.getServerVarLoadString("GemBundleOffer3")
                    or index2 == 1
                    and _GenINFO_value
                    or index2 == 2
                    and this._GenINFO[10] == FirebaseStorage.getServerVarLoadString("GemBundleOffer"):
                    this._DummyText = "起"
            else:
                if index2 == 0:
                    if this._GenINFO[10] != FirebaseStorage.getServerVarLoadString("GemBundleOffer3"):
                        if _GenINFO_value:
                            s = save.BundlesReceived
                            s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer")] != 1
                        else:
                            s = false
                    else:
                        s = true
                else:
                    s = false
                if s:
                    s = true
                elif index2 == 1:
                    if this._GenINFO[10] != FirebaseStorage.getServerVarLoadString("GemBundleOffer"):
                        if _GenINFO_value:
                            s = save.BundlesReceived
                            s = s[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1
                        else:
                            s = false
                    else:
                        s = true
                else:
                    s = false
                if s:
                    this._DummyText = "起"
            graphics.drawString(this._DummyText, 931, round(439
              + 6 * (3 - this._DummyNumber)
              + index2 * (22 + 8 * (3 - this._DummyNumber))))
```

**Uses:** `Stuff2`, `drawString`, `getTextWidth`, `setFont`, `set_letterSpacing`, `split`  
**Reads:** `BundlesReceived`, `CustomLists`, `Meals`, `OptionsListAccount`  

### init

**Tables:** `MTXinfo[1][1][5][0]`, `MTXinfo[2][0][1][5]`

```python
createRecycledActor(
    getActorType(179), 0, 0, 0
)
this._customEvent_ChangeMTX()
FirebaseStorage.analyticsEvent("tutorial_begin")
CustomLists.MTXinfo[2][0][1][5] = save.FurnaceLevels[0]
save.NONdummies[4] = "GemShoop"
save.NONdummies[5] = 99
if save.OptionsListAccount[51] > 2 and save.OptionsListAccount[50] > 2:
    stopSoundOnChannel(0)
    loopSoundOnChannel(
        getSound(446), 0
    )
    setVolumeForChannel(
        save.OptionsListAccount[51] / 100, 0
    )
    resumeSoundOnChannel(0)
this._LonelyHunter = save.GemsOwned
if save.GemItemsPurchased[56] < 12:
    CustomLists.MTXinfo[1][1][5][0] = "Blank"
else:
    CustomLists.MTXinfo[1][1][5][0] = "InvStorage99"
if save.MenuType == 0.2 and save.MenuType2 == 5:
    save.MenuType = 0
    save.MenuType2 = 0
this._DisablePurch = 0
this._ProcessPurchaseSTATUS = 0
this._statusRESTORE = 0
this._CanScrollPacks = 0
this._GenINFO = []
this._GenINFO.push(save.MTXpreSelect[0])
this._GenINFO.push(save.MTXpreSelect[1])
this._GenINFO.push(save.MTXpreSelect[2])
this._GenINFO.push(save.MTXpreSelect[0])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push("none")
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.MTXpreSelect[3] != -1:
    this._GenINFO.push(save.MTXpreSelect[3])
elif save.OptionsListAccount[45] < 172800
    and save.BundlesReceived.bun_c != 1
    and FirebaseStorage.getServerVarLoad("OfferBunC") == 1:
    this._GenINFO.push("bun_c")
else:
    if "Blank" != FirebaseStorage.getServerVarLoadString("GemBundleOffer3"):
        e = save.BundlesReceived
        e = e[FirebaseStorage.getServerVarLoadString("GemBundleOffer3")] != 1
    else:
        e = false
    if e:
        this._GenINFO.push(FirebaseStorage.getServerVarLoadString("GemBundleOffer3"))
    else:
        if "Blank" != FirebaseStorage.getServerVarLoadString("GemBundleOffer2"):
            e = save.BundlesReceived
            e = e[FirebaseStorage.getServerVarLoadString("GemBundleOffer2")] != 1
        else:
            e = false
        if e:
            this._GenINFO.push(FirebaseStorage.getServerVarLoadString("GemBundleOffer2"))
        else:
            this._GenINFO.push(FirebaseStorage.getServerVarLoadString("GemBundleOffer"))
save.MTXpreSelect[0] = 0
save.MTXpreSelect[1] = -1
save.MTXpreSelect[2] = -1
save.MTXpreSelect[3] = -1
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(FirebaseStorage.deepCopyList(save.Ninja[107]))
for t in range(39): # walks save.Ninja[60..98]
    if str(save.Ninja[60 + t][0]).startswith("NjTrP"):
        this._GenINFO[13][floor(StringTools.replace(str(save.Ninja[60
          + t][0]), "NjTrP", ""))] = 1
this._GenINFO.push(0)
this._GenINFO.push("Explorer,Engineer,Conjuror,Measurer,Librarian,Elder,???,???")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyNumber = 0
e = CustomMaps.NjEQ
e = keys(e)
t = len(e)
i = 0
while i < t:
    n = e[i++]
    if str(n).startswith("NjTrP")
        and this._GenINFO[13][floor(StringTools.replace(str(n), "NjTrP", ""))] == 1:
        this._DummyNumber += 1
this._GenINFO[17] = round(this._DummyNumber)
this._DummyNumber = 0
e = CustomMaps.NjEQ
e = keys(e)
t = len(e)
i = 0
while i < t:
    if str((n = e[i++])).startswith("NjTrP"):
        this._DummyNumber += 1
this._GenINFO[18] = round(this._DummyNumber)
this._UIInventory = []
this._UIInventoryON = []
this._SuperGemPurch = 0
if floor((save.TimeAway.GlobalTime - 1782889199) / 2629756) != save.OptionsListAccount[609]:
    save.OptionsListAccount[608] = 0
    save.OptionsListAccount[609] = floor((save.TimeAway.GlobalTime - 1782889199)
      / 2629756)
if save.ServerGemsReceived >= 16000
    and save.OptionsListAccount[608] < Stuff2("SupernovaStocked", 0, 0):
    this._SuperGemPurch = 1
this._DummyList = []
this._DummyList2 = []
for t in range(4):
    if Language() >= 0:
        if this._SuperGemPurch == 1:
            if t == 3:
                this._DummyList.push(addImgInst("MTXpurch4.png"))
            else:
                this._DummyList.push(addImgInst("MTXpurch"
                  + save.Number2Letter[floor(Language())]
                  + round(t + 1) + ".png"))
        else:
            this._DummyList.push(addImgInst("MTXpurch"
              + save.Number2Letter[floor(Language())]
              + t + ".png"))
    else:
        this._DummyList.push(addImgInst("MTXpurch"
          + round(t + this._SuperGemPurch)
          + ".png"))
    this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
if Language() >= 0:
    this._DummyList.push(addImgInst("MTXpurchCost0.png"))
else:
    this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
if Language() >= 0:
    this._DummyList.push(addImgInst("MTXpurchCost1.png"))
else:
    this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
if Language() >= 0:
    this._DummyList.push(addImgInst("MTXpurchCost2.png"))
else:
    this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
if Language() >= 0:
    this._DummyList.push(addImgInst("MTXpurchCost3.png"))
else:
    this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
e = 0
while e < 5:
    t = e
    e += 1
    if t == 4:
        if Language() >= 0:
            this._DummyList.push(addImgInst("MTXbuttons"
              + save.Number2Letter[floor(Language())]
              + t + ".png"))
        else:
            this._DummyList.push(addImgInst("MTXbuttons" + floor(t) + ".png"))
    else:
        if t != 1 or save.KillsLeft2Advance[150][0] < 1:
            this._DummyList.push(addImgInst("MTXbuttons" + floor(t) + ".png"))
        else:
            this._DummyList.push(addImgInst("Blank.png"))
        this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
if FirebaseStorage.getServerVarLoad("PCpurchases") == 0:
    this._UIInventory[2][4] = addImgInst("MTXbuttons5.png")
this._DummyList = []
this._DummyList2 = []
if save.KillsLeft2Advance[150][0] < 1:
    this._DummyList.push(addImgInst("MTXbuttonsWords0.png"))
else:
    this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXbuttonsWords1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXbuttonsWords2.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopBase0.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MTXshopPic_0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopPic_1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopPic_2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopPic_3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopPic_4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXshopPic_5.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MTXboard.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXName0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXpurchase.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("MTXboardSquare0.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("EquipmentRingsChat1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat5.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat6.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat7.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("EquipmentRingsChat8.png"))
this._DummyList2.push(0)
this._UIInventory.push(this._DummyList)
this._UIInventoryON.push(this._DummyList2)
if "Blank" == this._GenINFO[10]:
    this._UIInventory.push(addImgInst("Blank.png"))
else:
    if save.BundlesReceived[str(this._GenINFO[10])] != 1:
        e = str(this._GenINFO[10]) in CustomMaps.GemPopupBundleMessages
    else:
        e = false
    if e:
        this._UIInventory.push(addImgInst(this._GenINFO[10] + ".png"))
    else:
        this._UIInventory.push(addImgInst("Blank.png"))
this._UIInventoryON.push(0)
this._DummyNumber = 0
for t in range(18):
    if save.Lab[14][t] == 1:
        this._DummyNumber += 1
if this._DummyNumber > 17:
    save.GemItemsPurchased[122] = 2
elif this._DummyNumber > 16 and save.GemItemsPurchased[122] == 0:
    save.GemItemsPurchased[122] = 1
this._DummyNumber = 0
this._AncientArti = 0
for t in range(30):
    if save.Sailing[3][t] == 1:
        this._DummyNumber += 1
this._AncientArti = this._DummyNumber
for t in range(5):
    attachImageToHUD(this._UIInventory[2][t], floor(7
      + 181 * max(t - 1, 0) + 93 * floor((t + 6) / 7)
      + (114 * floor((t + 3) / 7) + -100 * floor(t / 4))), 10)
    this._UIInventoryON[2][t] = 1
attachImageToHUD(this._UIInventory[3][0], 100, 10)
this._UIInventoryON[3][0] = 1
attachImageToHUD(this._UIInventory[3][1], 281, 10)
this._UIInventoryON[3][1] = 1
attachImageToHUD(this._UIInventory[3][2], 462, 10)
this._UIInventoryON[3][2] = 1
this._mtxTRIGGER = if this._GenINFO[0] != 3 then "af" else "c"
this._customEvent_MtxStuff()
if this._GenINFO[0] == 0:
    clearFiltersForImage(this._UIInventory[2][1])
else:
    setFilterForImage(
        this._UIInventory[2][1],
        createBrightnessFilter(-30)
    )
if this._GenINFO[0] == 1:
    clearFiltersForImage(this._UIInventory[2][2])
else:
    setFilterForImage(
        this._UIInventory[2][2],
        createBrightnessFilter(-30)
    )
if this._GenINFO[0] == 2:
    clearFiltersForImage(this._UIInventory[2][3])
else:
    setFilterForImage(
        this._UIInventory[2][3],
        createBrightnessFilter(-30)
    )
if this._GenINFO[1] != -1 or this._GenINFO[2] != -1:
    this._mtxTRIGGER = "ef"
    this._customEvent_MtxStuff()
    if this._GenINFO[0] == 0:
        clearFiltersForImage(this._UIInventory[2][1])
    else:
        setFilterForImage(
            this._UIInventory[2][1],
            createBrightnessFilter(-30)
        )
    if this._GenINFO[0] == 1:
        clearFiltersForImage(this._UIInventory[2][2])
    else:
        setFilterForImage(
            this._UIInventory[2][2],
            createBrightnessFilter(-30)
        )
    if this._GenINFO[0] == 2:
        clearFiltersForImage(this._UIInventory[2][3])
    else:
        setFilterForImage(
            this._UIInventory[2][3],
            createBrightnessFilter(-30)
        )
    for t in range(6):
        if this._GenINFO[1] == t:
            clearFiltersForImage(this._UIInventory[4][t])
            clearFiltersForImage(this._UIInventory[5][t])
        else:
            setFilterForImage(
                this._UIInventory[4][t],
                createBrightnessFilter(-20)
            )
            setFilterForImage(
                this._UIInventory[5][t],
                createBrightnessFilter(-20)
            )
    for t in range(8):
        if this._GenINFO[2] == t:
            clearFiltersForImage(this._UIInventory[7][t])
            clearFiltersForImage(this._UIInventory[8][t])
        else:
            setFilterForImage(
                this._UIInventory[7][t],
                createBrightnessFilter(-18)
            )
            setFilterForImage(
                this._UIInventory[8][t],
                createBrightnessFilter(-18)
            )
runPeriodically(
    1000,
    v(this, this._event_1second), null
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenFocusChanged,
    v(this, this._event_Focus)
)
runPeriodically(
    250,
    v(this, this._event_confirmiOSpurch), null
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_DescriptionBox)
)
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click2)
)
```

**Uses:** `Language`, `Stuff2`, `_customEvent_ChangeMTX`, `_customEvent_MtxStuff`, `addImgInst`, `addListener`, `push`, `v`  
**Reads:** `BundlesReceived`, `CustomLists`, `CustomMaps`, `FurnaceLevels`, `GemItemsPurchased`, `GemsOwned`, `KillsLeft2Advance`, `Lab`, `MTXpreSelect`, `MenuType`, `MenuType2`, `NONdummies`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `Sailing`, `ServerGemsReceived`, `TimeAway`  
