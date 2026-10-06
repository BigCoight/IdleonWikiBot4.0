# ActorEvents_44

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_ItemPickupInTheFirstPlace](#_customevent_itempickupinthefirstplace)
- [_event_PickupDUNGEON](#_event_pickupdungeon)
- [init](#init)

---

### _customEvent_ItemPickupInTheFirstPlace

**Tables:** `HolesInfo[26]`, `TalentIconNames[*]`

```python
ItemDefinitionsGET_entry = save.ItemDefinitionsGET[this._DropType]
if this._DungItemStatus == 1:
    if save.DummyNumber4 != 23.34:
        save.BlockMovement = 1.073
else:
    if save.DummyNumber4 != 23.34:
        if save.MenuType != 0:
            if save.MenuType == 6:
                t = save.AttackMoveGET
                i = str(CustomLists.TalentIconNames[floor(max(save.AttackSelected, 14))])
                i = t[i].inputReq != 1
            else:
                i = false
        else:
            i = true
    else:
        i = true
    if i and this._CollectedStatus == 0:
        if this._DungItemStatus == 2:
            if save.DummyNumber4 != 23.34:
                save.BlockMovement = 10000
            save.DummyNumber4 = 0
            this._CollectedStatus = 1
            this._customEvent_DungeonPickup()
        elif not ("DUNGEON_FOOD" == ItemDefinitionsGET_entry.Type
            and save.PlayerHP >= PlayerHPmax()):
            if save.DummyNumber4 != 23.34:
                save.BlockMovement = 10000
            save.DummyNumber4 = 0
        if "COIN" == this._DropType:
            if not (this._DropAmount == 1
                and (save.QuestComplete.Goldric1 == 0 and save.CurrentMap == 58 or save.QuestComplete.Bill_Brr4 == 0 and save.CurrentMap == 112)):
                this._CollectedStatus = 1
        elif "Motherlode" == this._DropType
            or "Bug14" == this._DropType
            or "MotherlodeTREE" == this._DropType
            or "Fish14" == this._DropType:
            if "Fish14" == this._DropType:
                save.Holes[11][6] += this._DropAmount
            else:
                HolesInfo_value = round(2
                  * CustomLists.HolesInfo[26].indexOf(this._DropType))
                save.Holes[11][HolesInfo_value] += this._DropAmount
                if HolesInfo_value == 0:
                    save.Holes[11][32] += this._DropAmount
            this._CollectedStatus = 1
        elif "DUNGEON_FOOD" == ItemDefinitionsGET_entry.Type:
            if save.PlayerHP > 0:
                save.PlayerHP = min(
                    save.PlayerHP
                    + (1 + cache.DNSM.DungeonStats.foodEff / 100)
                      * ItemDefinitionsGET_entry.sellPrice,
                    PlayerHPmax()
                )
                save.dummyDamageDealt = round((1
                  + cache.DNSM.DungeonStats.foodEff
                  / 100) * ItemDefinitionsGET_entry.sellPrice)
                save.dummyDisplayPopup = "HEALTH"
                createRecycledActor(
                    getActorType(34), 8, 457, 0
                )
                this._CollectedStatus = 1
            else:
                runLater(20, this.actor) given t:
                    save.dummyDamageDealt = 0
                    save.dummyDisplayPopup = "FULL_HEALTH"
                    this._CollectedStatus = -1
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    runLater(2000, this.actor):
                        if this._CollectedStatus == -1:
                            this._CollectedStatus = 0
        elif "LootDice" == this._DropType:
            save.PixelHelperActor[9].ActorEvents_498._TRIGGEREDtext = "h"
            save.PixelHelperActor[9].shout("_customEvent_DungeonStuffs3")
            this._CollectedStatus = 1
        elif "DungCredits1" == this._DropType or "DungCredits2" == this._DropType:
            if "DungCredits1" == this._DropType:
                save.OptionsListAccount[71] += this._DropAmount
                save.OptionsListAccount[72 = Dungeon credits] += this._DropAmount
            else:
                save.OptionsListAccount[73] += this._DropAmount
            save.dummyDamageDealt = this._DropAmount
            save.dummyDisplayPopup = str(ItemDefinitionsGET_entry.displayName)
            createRecycledActor(
                getActorType(34), 8, 457, 0
            )
            this._CollectedStatus = 1
        elif "XP" == this._DropType or "XPskill" == this._DropType:
            if "XP" == this._DropType:
                ItemUsed("XP", 0)
            elif "XPskill" == this._DropType:
                ItemUsed("XPskill", randomInt(1, 9))
            this._CollectedStatus = 1
        elif "Cash" == this._DropType:
            save.NONdummies[12] += this._DropAmount
            this._CollectedStatus = 1
        elif "Cashb" == this._DropType:
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[90] += 1
            this._CollectedStatus = 1
        elif "Obol" == this._DropType.substring(0, 4):
            this._DropAmountDisplayed = 1
            save.dummyDamageDealt = 1
            if "aObolCircle" == ItemDefinitionsGET_entry.typeGen:
                save.DummyNumber2 = 0
            elif "aObolSquare" == ItemDefinitionsGET_entry.typeGen:
                save.DummyNumber2 = 1
            elif "aObolHexagon" == ItemDefinitionsGET_entry.typeGen:
                save.DummyNumber2 = 2
            else:
                save.DummyNumber2 = 3
            t = save.ItemDefinitionsGET
            save.dummyDisplayPopup = str(t[this._DropType].displayName)
            for index in range(floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)])):
                if "Blank" == save.ObolInventoryOrder[floor(save.DummyNumber2)][index]:
                    save.ObolInventoryOrder[floor(save.DummyNumber2)][index] = this._DropType
                    this._CollectedStatus = 1
                    break
                if index == 4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)] - 1
                    and this._DropAmount > 0:
                    runLater(20, this.actor) given t:
                        save.dummyDamageDealt = 0
                        save.dummyDisplayPopup = "FULL_INVENTORY"
                        this._CollectedStatus = -1
                        createRecycledActor(
                            getActorType(34), 8, 457, 2
                        )
                        runLater(2000, this.actor):
                            if this._CollectedStatus == -1:
                                this._CollectedStatus = 0
        elif "Cards" == this._DropType.substring(0, 5):
            save.DummyText3 = str(ItemDefinitionsGET_entry.desc_line1)
            t = save.Cards[0]
            i = save.DummyText3
            if t[i] != 0:
                t = save.Cards[0]
                i = save.DummyText3
                i = i not in save.Cards[0]
            else:
                i = true
            if i:
                save.DummyText2 = str(ItemDefinitionsGET_entry.desc_line1)
                save.DummyText3 = "CardPopup"
                createRecycledActor(
                    getActorType(672), 360, 200, 0
                )
                save.DummyText3 = str(ItemDefinitionsGET_entry.desc_line1)
            t = save.Cards[0]
            i = save.DummyText3
            temp = save.Cards[0]
            r = save.DummyText3
            t[i] = temp[r] + this._DropAmount
            t = save.Cards[0]
            if t[save.DummyText3] < 3:
                performETCaction("LootDropOddsReset")
            this._CollectedStatus = 1
            this._DropAmountDisplayed = this._DropAmount
        else:
            TaskProgress(0, 4, "total", 0)
            t = save.ItemDefinitionsGET
            if this._DropType in save.ItemDefinitionsGET:
                this._MaxCap = MaxCapacity(str(ItemDefinitionsGET_entry.typeGen))
            else:
                this._MaxCap = 1
            this._DropAmountDisplayed = this._DropAmount
            save.dummyDamageDealt = this._DropAmount
            t = save.ItemDefinitionsGET
            save.dummyDisplayPopup = str(t[this._DropType].displayName)
            i = 0
            while i < floor(save.InventorySlotsOwned):
                o = i++
                if save.InventoryOrder[o] == this._DropType
                    and save.ItemQuantity[o] < this._MaxCap
                    and this._DropAmount > 0:
                    if not (this._DropAmount + save.ItemQuantity[o] > this._MaxCap):
                        save.ItemQuantity[o] += this._DropAmount
                        save.dummyDamageDealt = this._DropAmount
                        i = Engine.engine
                        save.dummyDisplayPopup = str(ItemDefinitionsGET_entry.displayName)
                        if save.OptionsListAccount[539] != 1:
                            createRecycledActor(
                                getActorType(34), 8, 457, 0
                            )
                        this._DropAmount = 0
                        this._CollectedStatus = 1
                        break
                    UnlockHint(0, 8)
                    this._DropAmount -= this._MaxCap - save.ItemQuantity[o]
                    s = Engine.engine
                    save.dummyDamageDealt = this._MaxCap - save.ItemQuantity[o]
                    r = Engine.engine
                    save.dummyDisplayPopup = str(ItemDefinitionsGET_entry.displayName)
                    if save.OptionsListAccount[539] != 1:
                        createRecycledActor(
                            getActorType(34), 8, 457, 0
                        )
                    save.ItemQuantity[o] = this._MaxCap
                    if "_Ore" not in str(ItemDefinitionsGET_entry.displayName):
                        this._CollectedStatus = 1
                if o == save.InventorySlotsOwned - 1 and this._DropAmount > 0:
                    t = 0
                    while t < floor(save.InventorySlotsOwned):
                        o = t++
                        if "Blank" == save.InventoryOrder[o]:
                            save.InventoryOrder[o] = this._DropType
                            if "a" == str(ItemDefinitionsGET_entry.typeGen).charAt(0):
                                if this._RecipeTAB != -1:
                                    save.ItemMap[o].Speed = this._RecipeTAB
                                    save.ItemMap[o].Reach = this._RecipeITEM
                                else:
                                    save.ItemMap[o].Speed = 0
                                    save.ItemMap[o].Reach = 0
                                    save.ItemMap[o].Weapon_Power = 0
                                    save.ItemMap[o].STR = 0
                                    save.ItemMap[o].AGI = 0
                                    save.ItemMap[o].WIS = 0
                                    save.ItemMap[o].LUK = 0
                                    save.ItemMap[o].Defence = 0
                                    if "0" != ItemDefinitionsGET_entry.UQ1txt:
                                        save.ItemMap[o].UQ1txt = 0
                                    if "0" != ItemDefinitionsGET_entry.UQ2txt:
                                        save.ItemMap[o].UQ2txt = 0
                            if "ItemDropLol420" in this._DroppedMap:
                                if "ItemDropLol420" in this._DroppedMap:
                                    deletes.ItemDropLol420
                                save.ItemMap[o] = this._DroppedMap
                            if "AwesomeStats" in this._DroppedMap:
                                if "AwesomeStats" in this._DroppedMap:
                                    deletes.AwesomeStats
                                save.ItemMap[o] = this._DroppedMap
                            if not (this._DropAmount > this._MaxCap):
                                save.ItemQuantity[o] = this._DropAmount
                                save.dummyDamageDealt = this._DropAmount
                                t = Engine.engine
                                save.dummyDisplayPopup = str(ItemDefinitionsGET_entry.displayName)
                                createRecycledActor(
                                    getActorType(34), 8, 457, 0
                                )
                                this._DropAmount = 0
                                this._CollectedStatus = 1
                                break
                            this._DropAmount -= this._MaxCap
                            save.dummyDamageDealt = this._MaxCap
                            s = Engine.engine
                            save.dummyDisplayPopup = str(ItemDefinitionsGET_entry.displayName)
                            createRecycledActor(
                                getActorType(34), 8, 457, 0
                            )
                            save.ItemQuantity[o] = this._MaxCap
                            if o == save.InventorySlotsOwned - 1
                                and this._DropAmount > 0:
                                runLater(20, this.actor) given t:
                                    save.dummyDamageDealt = 0
                                    save.dummyDisplayPopup = "FULL_INVENTORY"
                                    this._CollectedStatus = -1
                                    createRecycledActor(
                                        getActorType(34), 8, 457, 2
                                    )
                                    runLater(2000, this.actor):
                                        if this._CollectedStatus == -1:
                                            this._CollectedStatus = 0
                        elif o == save.InventorySlotsOwned - 1 and this._DropAmount > 0:
                            runLater(20, this.actor) given t:
                                save.dummyDamageDealt = 0
                                save.dummyDisplayPopup = "FULL_INVENTORY"
                                this._CollectedStatus = -1
                                createRecycledActor(
                                    getActorType(34), 8, 457, 2
                                )
                                runLater(2000, this.actor):
                                    if this._CollectedStatus == -1:
                                        this._CollectedStatus = 0
```

**Uses:** `ItemUsed`, `MaxCapacity`, `PlayerHPmax`, `TaskProgress`, `UnlockHint`, `_customEvent_DungeonPickup`, `charAt`, `indexOf`, `performETCaction`, `shout`, `substring`  
**Reads:** `AttackMoveGET`, `AttackSelected`, `BlockMovement`, `Cards`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber2`, `DummyNumber4`, `DummyText2`, `DummyText3`, `Holes`, `InventoryOrder`, `InventorySlotsOwned`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType`, `NONdummies`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`, `OptionsListAccount`, `PixelHelperActor`, `PlayerHP`, `QuestComplete`, `dummyDamageDealt`, `dummyDisplayPopup`  

### _event_PickupDUNGEON

**Inputs:** `e`

**Tables:** `TalentIconNames[*]`

```python
if this.wrapper.enabled and e == 5 and this._DungItemStatus == 1 and getMouseY() < 475:
    if save.MenuType != 0:
        if save.MenuType == 6:
            e = save.AttackMoveGET
            e = e[str(CustomLists.TalentIconNames[floor(max(save.AttackSelected, 14))])].inputReq != 1
        else:
            e = false
    else:
        e = true
    if e and this._CollectedStatus == 0:
        if not (save.BlockMovement != 0
            and save.BlockMovement != 1.073
            or save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] != 0
            or save.PixelHelperActor[9].ActorEvents_498._GenINFO[24] != -1
            or save.PixelHelperActor[9].ActorEvents_498._GenINFO[46] != 0):
            save.PixelHelperActor[9].ActorEvents_498._GenINFO[46] = 1
            if save.PixelHelperActor[9].ActorEvents_498._GenINFO[33] == 0:
                if "DungRNG" in str(this._DropType):
                    if save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] == 0:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[44] = this.actor
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[10] = 1
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[11] = this._RNGitem
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[9] = len(save.PixelHelperActor[9].ActorEvents_498._GenINFO[11])
                else:
                    if "DungEnhancer" in str(this._DropType):
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[30] = 1
                    else:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[30] = 0
                    if null == save.PixelHelperActor[9].ActorEvents_498._GenINFO[32]:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[32] = this.actor
                    elif save.PixelHelperActor[9].ActorEvents_498._GenINFO[32] == this.actor:
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[30] = -1
                        save.PixelHelperActor[9].ActorEvents_498._GenINFO[32] = null
        if not ("DUNGEON_FOOD" == save.ItemDefinitionsGET[this._DropType].Type
            and save.PlayerHP >= PlayerHPmax()):
            if save.DummyNumber4 != 23.34:
                save.BlockMovement = 1
```

**Uses:** `PlayerHPmax`  
**Reads:** `AttackMoveGET`, `AttackSelected`, `BlockMovement`, `CustomLists`, `DummyNumber4`, `ItemDefinitionsGET`, `MenuType`, `PixelHelperActor`, `PlayerHP`  

### init

**Tables:** `AlchemyVialItems`, `AlchemyVialItemsPCT[*]`, `NinjaInfo[29]`, `RANDOlist[103]`

```python
this.actor.makeAlwaysSimulate()
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
this._SpaceOut = 0
this._PersonalNumb = 0
this._AutoLooted = 0
if "ItemDropFromAFKgainClickZZZ" == save.DummyText3:
    this._SpaceOut = 1
if "DungWeapon" in str(save.dummyDisplayPopup)
    or "DungEquipment" in str(save.dummyDisplayPopup)
    or "DungRNG" in str(save.dummyDisplayPopup)
    or "DungEnhancer" in str(save.dummyDisplayPopup):
    this._DungItemStatus = 1
    if "DungRNG" in str(save.dummyDisplayPopup):
        this._RNGitem = RNGitemdrop(
            str(save.PixelHelperActor[9].ActorEvents_498._GenINFO[45]), 0
        )
        save.DummyList2 = []
        save.DummyNumber = 0
        for i in range(len(this._RNGitem)):
            if this._RNGitem[i] > 44:
                i = Engine.engine
                save.DummyNumber = max(4, save.DummyNumber)
            elif this._RNGitem[i] > 39:
                i = Engine.engine
                save.DummyNumber = max(3, save.DummyNumber)
            elif this._RNGitem[i] > 31:
                i = Engine.engine
                save.DummyNumber = max(2, save.DummyNumber)
            elif this._RNGitem[i] > 19:
                i = Engine.engine
                save.DummyNumber = max(1, save.DummyNumber)
        save.dummyDisplayPopup = "DungRNG" + save.DummyNumber
        save.DummyNumber = 1
else:
    r = save.ItemDefinitionsGET
    this._DungItemStatus = if "DUNGEON_EVAPORATE" == r[save.dummyDisplayPopup].Type then 2 else 0
this._DropType = str(save.dummyDisplayPopup)
this._CardBorderTXT = "none"
if "CardsBorder" in save.DummyText3:
    this._CardBorderTXT = save.DummyText3
    this._CardBorder = addImgInst(
        save.DummyText3 + ".png"
    )
    save.DummyText3 = "nah"
this._BlockAutoLoot = 0
runLater(250, this.actor):
    pass
if "Quest99" == this._DropType:
    this._BlockAutoLoot = 1
this._PlayerDroppedItem = 0
runPeriodically(500, this.actor):
    if save.BundlesReceived.bun_i == 1
        and save.OptionsListAccount[83] == 0
        and this._BlockAutoLoot == 0
        and this._PlayerDroppedItem == 0
        and "LootDice" != this._DropType
        and "DUNGEON_FOOD" != save.ItemDefinitionsGET[this._DropType].Type:
        save.DummyNumber4 = 23.34
        this._AutoLooted = 1
        this._customEvent_ItemPickupInTheFirstPlace()
runLater(15000, this.actor):
    if not ("Quest79" != this._DropType
        and "Quest49" != this._DropType
        and "Quest39" != this._DropType
        and "Quest51" != this._DropType
        or Dungon() != -1):
        save.DummyNumber4 = 23.34
        this._AutoLooted = 1
        this._customEvent_ItemPickupInTheFirstPlace()
runLater(30000, this.actor):
    if not (this._DropAmount > 0 or this._CollectedStatus != 1):
        this._CollectedStatus = 1
r = save.DummyMap
if "ItemDropLol420" in save.DummyMap:
    this._PlayerDroppedItem = 1
    this._DroppedMap = save.DummyMap
    if "Quest47" == this._DropType:
        runLater(4000, this.actor):
            fadeImageTo(this._ImageInst, 0, 1, Easing.linear)
        runLater(5000, this.actor):
            recycleActor(this.actor)
    if this._DungItemStatus == 1:
        runLater(20, this.actor):
            this._CollectedStatus = 1
else:
    this._DroppedMap = new StringMap()
    if this._DungItemStatus == 1:
        r = save.DummyMap
        if "DungRNGstats" in save.DummyMap:
            this._DroppedMap = save.DummyMap
    if not ("EquipmentKeychain" not in this._DropType
        and "Tempest" not in this._DropType
        and "sArc0" not in this._DropType
        and "WWcoin" != this._DropType):
        this._DroppedMap = save.DummyMap
    this._customEvent_Tasks()
s = new StringMap()
save.DummyMap = s
if "COIN" != this._DropType:
    if this._DropType not in save.Cards[1]:
        if this._DropType.indexOf("Cards") != 0 and "Replica" not in this._DropType:
            if this._DropType not in CustomLists.RANDOlist[103]:
                save.Cards[1].push(this._DropType)
    r = save.ItemDefinitionsGET
    if this._DropType in save.ItemDefinitionsGET:
        this._MaxCap = MaxCapacity(str(save.ItemDefinitionsGET[this._DropType].typeGen))
    else:
        this._MaxCap = 1
if "SmithingRecipes" in this._DropType or "TalentBook" in this._DropType:
    this._RecipeTAB = save.DummyNumber
    if "SmithingRecipes" in this._DropType:
        this._RecipeTAB = round(StringTools.replace(this._DropType, "SmithingRecipes", "")
          - 1)
    this._RecipeITEM = save.DummyNumber2
    this._DropAmount = 1
else:
    this._RecipeITEM = -1
    this._RecipeTAB = -1
    this._DropAmount = save.DummyNumber
if this._PlayerDroppedItem == 0:
    if "EquipmentStatues" in this._DropType:
        if randomFloat() < ArcaneType("DoubleItemDropz", 0, 0) / 100:
            this._DropAmount *= round(
                2
                + (
                    Thingies("LegendPTS_bonus", 2, 0)
                    + Spelunk("ShopUpgBonus", 48, 0)
                ) / 100
            )
        if save.BundlesReceived.bon_k == 1:
            this._DropAmount *= 2
    if "FoodG" in this._DropType:
        if randomFloat() < ArcaneType("DoubleItemDropz", 1, 0) / 100:
            this._DropAmount *= round(2 + Thingies("LegendPTS_bonus", 2, 0) / 100)
        if save.BundlesReceived.bon_k == 1:
            this._DropAmount *= 2
if "DungCredits1" == this._DropType:
    this._DropAmount *= DungeonCalc("DungeonCredit_Bonus", 1)
    if randomFloat() < this._DropAmount - floor(this._DropAmount):
        this._DropAmount += 1
    this._DropAmount = floor(this._DropAmount)
elif "DungCredits2" == this._DropType:
    this._DropAmount *= DungeonCalc("DungeonCredit_Bonus2", 1)
    if randomFloat() < this._DropAmount - floor(this._DropAmount):
        this._DropAmount += 1
    this._DropAmount = floor(this._DropAmount)
this._SineType = randomInt(0, 2)
runLater(600000, this.actor):
    this._SineType = 5
this._Yself = this.actor.getY()
this._CollectedStatus = -1
this._SecretDrop = 0
this._ItemN = save.dummyActor[0]
this._ItemM = save.dummyActor[1]
this._ItemNODE = save.dummyActor[2]
this._SpawnDelay = save.dummyActor[3]
this._SpawnDelay += 0.12 * this._ItemN
this._ImageInst = addImgInst("Blank.png")
runLater(300, this.actor) given t:
    if this._PlayerDroppedItem == 0:
        for index in range(floor(Thingies("Filterslots", 0, 0))): # walks save.PrinterXtra[120..119 + floor(Thingies("Filterslots", 0, 0))]
            if this._DropType == save.PrinterXtra[120 + index]:
                recycleActor(this.actor)
if this._DropAmount <= 0:
    if this._DropAmount < 1 and "COIN" == this._DropType:
        this._DropAmount = 1
    else:
        recycleActor(this.actor)
runLater(1000 * this._SpawnDelay, this.actor) given i:
    if "COIN" != this._DropType:
        if "Cards" == this._DropType.substring(0, 5):
            this._ImageInst = addImgInst(this._DropType + ".png")
        else:
            this._ImageInst = addImgInst(this._DropType + "_x1.png")
            for index2 in range(floor(Thingies("Filterslots", 0, 0))):
                if this._DropType == save.PrinterXtra[120 + index2]:
                    this._ImageInst = addImgInst("Blank_x1.png")
                    break
        this._ImageInst.set_alpha(0)
        if "none" != this._CardBorderTXT:
            this._CardBorder.set_alpha(0)
        runLater(20, this.actor):
            attachImageToActor(this._ImageInst, this.actor, 2, 2, 1)
            fadeImageTo(this._ImageInst, 1, 0.14, Easing.linear)
            if "none" != this._CardBorderTXT:
                attachImageToActor(this._CardBorder, this.actor, 2, 2, 1)
                fadeImageTo(this._CardBorder, 1, 0.14, Easing.linear)
        if "WWcoin" != this._DropType and "Quest99" != this._DropType:
            if "bCraft" == save.ItemDefinitionsGET[this._DropType].typeGen:
                runLater(1500000, this.actor):
                    fadeImageTo(this._ImageInst, 0, 0.3, Easing.linear)
                    runLater(600, this.actor):
                        removeImage(this._ImageInst)
                        recycleActor(this.actor)
            else:
                runLater(3600000, this.actor):
                    fadeImageTo(this._ImageInst, 0, 0.3, Easing.linear)
                    runLater(600, this.actor):
                        removeImage(this._ImageInst)
                        recycleActor(this.actor)
    else:
        runLater(50, this.actor) given i:
            if "Tutorial" not in getCurrentSceneName()
                and "Town" not in getCurrentSceneName()
                and save.CurrentMap != 42
                and save.CurrentMap != 73:
                Script.engine.EveryScene
            for index3 in range(floor(totalcointypes(1))):
                if this._DropAmount < pow(100, 1 + index3):
                    this.actor.setAnimation(str(round(1 + index3)))
                    break
                if index3 == totalcointypes(2):
                    this.actor.setAnimation(str(totalcointypes(1)))
            runLater(1200000, this.actor):
                this.actor.fadeTo(0, 0.5, Easing.linear)
                runLater(600, this.actor):
                    recycleActor(this.actor)
    this.actor.setXVelocity((6 * this._ItemM - 12 * (this._ItemM - this._ItemN)) / 3)
    this.actor.setYVelocity(-16)
    for r in range(13):
        runLater(50 * (r + 1), this.actor):
            this.actor.setYVelocity(
                this.actor.getYVelocity() + 2.25
            )
    if this.actor.getX() < save.NodeX[floor(this._ItemNODE)] + 3:
        this.actor.setXVelocity(0)
        this.actor.setX(save.NodeX[floor(this._ItemNODE)])
    if this.actor.getX() > save.NodeLength[floor(this._ItemNODE)] - 39:
        this.actor.setXVelocity(0)
        this.actor.setX(
            save.NodeLength[floor(this._ItemNODE)] - 36
        )
runLater(2000, this.actor) given i:
    if this._CollectedStatus == 0:
        if "Peanut" == this._DropType:
            if save.CurrentMap == 24
                and this.actor.getX() > 1094
                and this.actor.getX() < 1179
                and this.actor.getY() > 600
                and this.actor.getY() < 700:
                if null == save.NPCdialogue.Bushlyte:
                    cache.DNSM.NPCaniTEMP = "Bushlyte"
                    createRecycledActor(
                        getActorType(83), 1124, 616, 0
                    )
                    cache.DNSM.NPCaniTEMP = "Null"
                    save.NPCdialogue.Bushlyte = 0
                    this._SecretDrop = 1
            elif save.CurrentMap == 24
                and this.actor.getX() > 974
                and this.actor.getX() < 1070
                and this.actor.getY() > 600
                and this.actor.getY() < 700
                and save.QuestComplete.Walupiggy2 == 0
                and save.QuestStatus.Walupiggy2[0] == 1:
                save.QuestStatus.Walupiggy2[0] = 2
        elif save.CurrentMap == 50
            and this.actor.getX() > 240
            and this.actor.getX() < 575
            and this.actor.getY() > 284:
            if this._DropType in CustomLists.AlchemyVialItems:
                if CustomLists.AlchemyVialItems.indexOf(this._DropType) < 5:
                    save.MenuType2 = 0
                    save.MenuType = 0
                if "BobJoePickle" == this._DropType and save.Tasks[5][1] == 11:
                    TaskProgress(1, 8, "total", 1)
                if save.CauldronP2W[5][0] > 0:
                    if save.MenuType2 == 21:
                        save.MenuType2 = 0
                        save.MenuType = 0
                    save.DummyNumber = 1 + (
                        floor(cauldronp2wbonuses("CauldronBonus", 2, 1, "1") / 100)
                        + floor(
                            randomFloat()
                            + (
                                cauldronp2wbonuses("CauldronBonus", 2, 1, "1") - 100
                                * floor(cauldronp2wbonuses("CauldronBonus", 2, 1, "1")
                                  / 100)
                            ) / 100
                        )
                    )
                    i = 0
                    while i < floor(save.DummyNumber):
                        s = i
                        i += 1
                        if s > 0.5
                            and save.CauldronInfo[4][CustomLists.AlchemyVialItems.indexOf(this._DropType)] == 0:
                            runLater(1000 * (0.05 + 0.7 * s), this.actor):
                                save.PopupType = 153
                                save.DummyNumber = 0
                                createRecycledActor(
                                    getActorType(40), 295
                                      + 97 * pow(-1, randomInt(1, 2)), 240
                                      + randomInt(15, 45), 0
                                )
                        runLater(1000 * (0.05 + 0.7 * s), this.actor) given t:
                            if save.CauldronInfo[4][CustomLists.AlchemyVialItems.indexOf(this._DropType)] == 0:
                                if not (floor(cauldronp2wbonuses("CauldronBonus", 2, 1, "1") / 100) > 0.5
                                    and randomFloat() < 0.15):
                                    save.CauldronP2W[5][0] -= 1
                                this._VialRNG = randomInt(1, 100)
                                save.PopupType = this._VialRNG
                                save.DummyText2 = "DiceB"
                                t = Engine.engine
                                save.DummyNumber2 = round(
                                    100
                                    - CustomLists.AlchemyVialItemsPCT[CustomLists.AlchemyVialItems.indexOf(this._DropType)]
                                )
                                createRecycledActor(
                                    getActorType(262), 387, 285, 0
                                )
                                if this._VialRNG >= round(100 - CustomLists.AlchemyVialItemsPCT[CustomLists.AlchemyVialItems.indexOf(this._DropType)]):
                                    save.PopupType = 0
                                    save.DummyText2 = "NewVial"
                                    createRecycledActor(
                                        getActorType(262), 408, 295, 0
                                    )
                                    save.CauldronInfo[4][CustomLists.AlchemyVialItems.indexOf(this._DropType)] = 1
                                    save.PixelHelperActor[5].ActorEvents_232._UIinventory6[45][CustomLists.AlchemyVialItems.indexOf(this._DropType)] = addImgInst("aVials1.png")
                                    save.PixelHelperActor[5].ActorEvents_232._UIinventory6[46][CustomLists.AlchemyVialItems.indexOf(this._DropType)] = addImgInst(this._DropType
                                      + ".png")
                                    save.PixelHelperActor[5].ActorEvents_232._UIinventory6[47][CustomLists.AlchemyVialItems.indexOf(this._DropType)] = addImgInst("aVialsOverlay1.png")
                                    t = Engine.engine
                                    save.DummyNumber = TalentCalc(-2)
                                else:
                                    save.PopupType = 138
                                    save.DummyText2 = "Failed"
                                    createRecycledActor(
                                        getActorType(262), 310, 295, 0
                                    )
                                this._SecretDrop = 1
                                SaveGamee()
                else:
                    save.PopupType = 138
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40), 307, 283, 0
                    )
            else:
                save.PopupType = 137
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40), 328, 283, 0
                )
        elif "Quest35" == this._DropType:
            if save.CurrentMap == 52
                and this.actor.getX() > 151
                and this.actor.getX() < 300
                and this.actor.getY() < 352
                and getValueForScene(save.SceneEvents_n, "_FadeRockWall") == 0:
                setValueForScene(
                    save.SceneEvents_n, "_FadeRockWall", 1
                )
                if this._DropAmount > 1:
                    this._DropAmount = round(this._DropAmount - 1)
                else:
                    this._SecretDrop = 1
                CreateMonster("babaHour", 0, 225)
        elif "Quest36" == this._DropType:
            if save.CurrentMap == 64
                and this.actor.getX() > 140
                and this.actor.getX() < 250
                and this.actor.getY() > 500
                and this.actor.getY() < 700
                and getValueForScene(save.SceneEvents_n, "_FadeRockWall") == 0:
                setValueForScene(
                    save.SceneEvents_n, "_FadeRockWall", 1
                )
                if this._DropAmount > 1:
                    this._DropAmount = round(this._DropAmount - 1)
                else:
                    this._SecretDrop = 1
        elif "Quest80" == this._DropType:
            if save.CurrentMap == 258
                and this.actor.getX() < 254
                and this.actor.getY() > 650:
                if this._DropAmount > 1:
                    this._DropAmount = round(this._DropAmount - 1)
                else:
                    this._SecretDrop = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 15
                if FarmingStuffs("BeanTradeQTY", 0, 0) < 100:
                    r = "This_not_many_crop,_but_I_take_I_take._I_give_you..._hmmm..."
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans._Come_back_with_more_crop_soon_yeeees?"
                elif FarmingStuffs("BeanTradeQTY", 0, 0) < 1000:
                    s = Engine.engine
                    r = "Yeees_thank_thank,_these_are_good_crop._I_give_you_"
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans,_now_go_get_me_more_crop."
                elif FarmingStuffs("BeanTradeQTY", 0, 0) < 10000:
                    s = Engine.engine
                    r = "Wowow_big_crop_give!_More_crop_than_expected,_I_give_you_"
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans._Use_them_to_get_more_crop_for_next_time_yeeees?"
                elif FarmingStuffs("BeanTradeQTY", 0, 0) < 100000:
                    s = Engine.engine
                    r = "YEEES_so_many_crop!!_I_have_never_seen_this_one..._or_that_one!_Or_maybe_I_have..._anyway_I_give_"
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans._Pls_come_with_more_crop_yeeees?"
                else:
                    s = Engine.engine
                    r = "You..._you_give_ALL_these_crop_to..._to_me??_Real?_REAL?_YEEEEEES!!!_I_give_"
                      + CommaNotation(FarmingStuffs("BeanTradeQTY", 0, 0))
                      + "_Magic_Beans._I_have_all_crop_in_the_world!!_BUT_maybe_you_give_me_more_later_yeees?"
                save.DummyText = r
                s = Engine.engine
                r = str(DialogueETC("Legumulyte", save.DummyText, 0, 565))
                save.DummyText = r
                if FarmingStuffs("BeanTradeQTY", 0, 0) > 775.9
                    and FarmingStuffs("BeanTradeQTY", 0, 0) < 778.9:
                    Reg_ach_add_status(364, 10)
                if FarmingStuffs("BeanTradeQTY", 0, 0) > save.OptionsListAccount[221]:
                    save.OptionsListAccount[221] = FarmingStuffs("BeanTradeQTY", 0, 0)
                save.FarmUpg[1] += FarmingStuffs("BeanTradeQTY", 0, 0)
                i = save.FarmCrop
                i = keys(i)
                temp = len(i)
                s = 0
                while s < temp:
                    r = i[s++]
                    save.FarmCrop[str(r)] = 0
        elif "Quest19" == this._DropType:
            if save.CurrentMap == 58
                and this.actor.getX() > 22
                and this.actor.getX() < 268
                and save.QuestStatus.Walupiggy4[0] == 3:
                save.QuestStatus.Walupiggy4[0] = 4
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 13
                save.DummyText2 = str(DialogueETC("Goldric", "Ah!_A_dubloon_on_the_floor..._mmmm,_I_do_make_over_50_dubloons_through_passive_income_in_the_time_it_would_take_for_me_to_pick_it_up,_but_I_may_as_well_make_that_51!", 30, 400))
                this._SecretDrop = 1
        elif "Cutter" == this._DropType:
            if save.OptionsListAccount[30] == 0
                and save.CurrentMap == 9
                and this.actor.getX() > 825
                and this.actor.getX() < 910
                and this.actor.getY() > 10
                and this.actor.getY() < 150:
                FirebaseStorage.analyticsEvent("BoltCutterUsed")
                save.OptionsListAccount[30] = 1
                this._SecretDrop = 1
        elif "PeanutS" == this._DropType:
            if save.CurrentMap == 2
                and save.QuestComplete.Bushlyte3 == 1
                and this.actor.getX() > 1379
                and this.actor.getX() < 1451
                and this.actor.getY() > 800
                and this.actor.getY() < 1000
                and null == save.NPCdialogue.Rocklyte:
                cache.DNSM.NPCaniTEMP = "Rocklyte"
                createRecycledActor(
                    getActorType(83), 1411, 889, 0
                )
                cache.DNSM.NPCaniTEMP = "Null"
                save.NPCdialogue.Rocklyte = 0
                this._SecretDrop = 1
        elif "SmithingHammerChisel2" == this._DropType:
            if save.CurrentMap == 0
                and this.actor.getX() > 0
                and this.actor.getX() < 416
                and this.actor.getY() > 0
                and this.actor.getY() < 198
                and save.OptionsListAccount[69] != 1:
                save.OptionsListAccount[69] = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                save.DummyText2 = str(DialogueETC("Statue_Man", "..._and_I_was_just_starting_to_think_I_couldn't_possibly_be_more_magnificent!_Look_at_that_shimmer!", 57, 218))
                this._SecretDrop = 1
                save.PixelHelperActor[0].ActorEvents_29._UIinventory[173] = addImgInst("UIStatuesTabs2.png")
        elif "SmithingHammerChisel3" == this._DropType:
            if save.OptionsListAccount[69] != 2:
                save.OptionsListAccount[69] = 2
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                save.DummyText2 = str(DialogueETC("Statue_Man", "Ahh,_my_true_form..._as_opulent_and_magnificent_as_one_could_possibly_be.", 57, 218))
                this._SecretDrop = 1
        elif "SmithingHammerChisel4" == this._DropType:
            if save.OptionsListAccount[69] != 3:
                save.StatueG[0] = max(save.StatueG[0], 3)
                save.OptionsListAccount[69] = 3
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                save.DummyText2 = str(DialogueETC("Statue_Man", "The_legends_were_true..._Zenith_form,_at_long_last!", 57, 218))
                this._SecretDrop = 1
        elif "Quest27" == this._DropType:
            if save.CurrentMap == 65
                and this.actor.getX() > 70
                and this.actor.getX() < 160
                and this.actor.getY() > 340
                and this.actor.getY() < 500
                and (null == save.NPCdialogue.Cactolyte or save.NPCdialogue.Cactolyte == 0):
                if save.CharacterClass != 2:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 18
                    save.DummyText2 = str(DialogueETC("Cactolyte", "MMMMMMMM_PEANUTS!!!_YUMYUMYUMYUMYUMMMM_@temp'The_blobulyte_snatches_the_bag_of_peanuts,_takes_a_look_at_the_bottom_left_of_your_screen,_then_quickly_goes_back_to_hiding.'", 106, 304))
                else:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 18
                    r = str(DialogueETC("Cactolyte", "MMMMMMMM_PEANUTS!!!_YUMYUMYUMYUMYUMMMM_@temp'The_blobulyte_snatches_the_bag_of_peanuts,_takes_a_look_at_the_bottom_left_of_your_screen,_then_quickly_goe--'temp@_WAIT_NO,_HE_IS_FELLOW_BEGINNER!!!_HI_HI_HI!_PLEASE,_COME_TALK_WITH_ME!", 106, 304))
                    save.DummyText2 = r
                    cache.DNSM.NPCaniTEMP = "Cactolyte"
                    createRecycledActor(
                        getActorType(83), 86, 357, 0
                    )
                    cache.DNSM.NPCaniTEMP = "Null"
                    save.NPCdialogue.Cactolyte = 0
                this._SecretDrop = 1
        elif "Leaf1" == this._DropType:
            if save.CurrentMap == 16 and save.Tasks[5][0] == 17:
                TaskProgress(0, 8, "total", 1)
        elif "BobJoePickle" == this._DropType:
            if this.actor.getX() > 826
                and this.actor.getX() < 1034
                and save.CurrentMap == 53
                and save.QuestStatus.Walupiggy3[0] == 5:
                save.QuestStatus.Walupiggy3[0] = 6
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 13
                save.DummyText2 = str(DialogueETC("Speccius", "zzzzz..._Bobjoe..._turned_himself_into_a_pickle..._hehe..._zzzz...._funniest_thing_Ive_ever_seen..._zzz...", 880, 550))
        elif Ninja("EmporiumBonus", 1, 0) == 1
            and "GOLDEN_FOOD" == save.ItemDefinitionsGET[this._DropType].Type
            and save.CurrentMap == 250:
            save.DummyNumber = floor(CustomLists.NinjaInfo[29].indexOf(this._DropType)
              / 3)
            if round(this._DropAmount) == 10000
                and save.Ninja[104][floor(save.DummyNumber)] == 0:
                PlaySound("aShimmer")
                save.Ninja[104][floor(save.DummyNumber)] = 1
                save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "i"
                save.PixelHelperActor[24].shout("_customEvent_FarmingStuff")
                this._SecretDrop = 1
            elif Ninja("EmporiumBonus", 2, 0) == 1
                and round(this._DropAmount) == 100000
                and save.Ninja[104][floor(save.DummyNumber)] == 1:
                PlaySound("aShimmer2")
                save.Ninja[104][floor(save.DummyNumber)] = 2
                save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "i"
                save.PixelHelperActor[24].shout("_customEvent_FarmingStuff")
                this._SecretDrop = 1
            elif save.OptionsListAccount[475] == 1
                and round(this._DropAmount) == 1000000
                and save.Ninja[104][floor(save.DummyNumber)] == 2:
                PlaySound("aShimmer2")
                save.Ninja[104][floor(save.DummyNumber)] = 3
                save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "i"
                save.PixelHelperActor[24].shout("_customEvent_FarmingStuff")
                this._SecretDrop = 1
        elif "Quest11" == this._DropType:
            if save.CurrentMap == 0
                and save.QuestComplete.Tiki_Chief2 == 0
                and save.QuestStatus.Tiki_Chief2[0] == 0
                and this.actor.getX() > 305
                and this.actor.getX() < 525
                and this.actor.getY() > 10
                and this.actor.getY() < 150:
                save.QuestStatus.Tiki_Chief2[0] = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 18
                save.DummyText2 = str(DialogueETC("Mr_Pigibank", "Hey_lad,_what's_this_ya_got_for_me?_Hmm,_a_flyer_for_a_resort?_Look,_I'm_sure_you_mean_well,_but_I've_gotten_this_far_in_life_by_NOT_accepting_invitations_that_look_like_this._Count_me_out.", 313, 274))
            elif save.CurrentMap == 19
                and save.QuestComplete.Tiki_Chief2 == 0
                and save.QuestStatus.Tiki_Chief2[1] == 0
                and this.actor.getX() > 178
                and this.actor.getX() < 400
                and this.actor.getY() > 600
                and this.actor.getY() < 800:
                save.QuestStatus.Tiki_Chief2[1] = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 15
                save.DummyText2 = str(DialogueETC("Funguy", "Hehehe,_an_invitation_to_a_resort?_Sooounds_killerrrrr_my_dude,_you_should_totally_go!temp...oh,_it's_an_invite_for_me?_Sorry_dude,_but_I'm_uh..._lets_just_say_'booked_up'_that_dayyyy,_hehehe!", 178, 609))
            elif save.CurrentMap == 7
                and save.QuestComplete.Tiki_Chief2 == 0
                and save.QuestStatus.Tiki_Chief2[2] == 0
                and this.actor.getX() > 190
                and this.actor.getX() < 400
                and this.actor.getY() > 1025
                and this.actor.getY() < 1200:
                save.QuestStatus.Tiki_Chief2[2] = 1
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 14
                save.DummyText2 = str(DialogueETC("Krunk", "Hey_human,_what_is_this_wretched_thing?_It's_an_invitation?_To_what,_the_crazy_clown_circus?_Sorry,_I'm_quite_busy_not_being_murdered_by_psychos_in_funny_clothes.", 215, 1010))
        elif this._DropType.indexOf("DungeonA") == 0 or "fillerz" == this._DropType:
            if save.CurrentMap == 40
                and this.actor.getX() > 310
                and this.actor.getX() < 620
                and this.actor.getY() > 700:
                this._SecretDrop = 1
                this._customEvent_itemSuccessfullyDropped()
        elif "Quest68" == this._DropType:
            if this._ItemNODE == 1
                and save.CurrentMap == 105
                and save.OptionsListAccount[96] > 3:
                this._SecretDrop = 1
                i = 0
                temp = getActorsOfType(getActorType(358))
                while i < len(temp):
                    s = temp[i]
                    i += 1
                    if not (null == s or s.dead or s.recycled):
                        if "Snoww" == s.getAnimation():
                            recycleActor(s)
                i = 0
                while i < floor(min(10, floor(pow(save.OptionsListAccount[96] - 3, 0.55)))):
                    s = Engine.engine
                    save.DummyNumber = 2 * randomInt(1, 2)
                    CreateMonster(
                        "mini3a",
                        save.DummyNumber,
                        min(
                            max(
                                save.NodeX[floor(save.DummyNumber)]
                                + (
                                    save.NodeLength[floor(save.DummyNumber)]
                                    - save.NodeX[floor(save.DummyNumber)]
                                ) / 2
                                + 60 * randomInt(-15, 15), save.NodeX[floor(save.DummyNumber)]
                                  + 80
                            ),
                            save.NodeLength[floor(save.DummyNumber)] - 150
                        )
                    )
                save.OptionsListAccount[96] = 0
        else:
            this._customEvent_ItemDroppie()
        if this._SecretDrop == 1:
            this._CollectedStatus = 2
            this.actor.setYVelocity(-4)
            runLater(200, this.actor):
                fadeImageTo(this._ImageInst, 0, 0.3, Easing.linear)
            runLater(670, this.actor):
                if "COIN" != this._DropType:
                    removeImage(this._ImageInst)
                recycleActor(this.actor)
if "Quest105" == this._DropType:
    save.DummyText3 = "KillDialogueEarly"
    save.DummyNumber = 7
    save.DummyText2 = str(DialogueETC("Unstable_Reliquarium", "'Spontaneously_evaporates'", getMouseX()
      + getScreenX(), getMouseY() + getScreenY()))
    this._SecretDrop = 1
    this._CollectedStatus = 2
    this.actor.setYVelocity(-4)
    runLater(200, this.actor):
        fadeImageTo(this._ImageInst, 0, 0.3, Easing.linear)
    runLater(670, this.actor):
        if "COIN" != this._DropType:
            removeImage(this._ImageInst)
        recycleActor(this.actor)
if this._SpaceOut == 1:
    runLater(2100, this.actor) given t:
        t = 0
        save.DummyNumber4 = 0
        i = getActorsOfType(getActorType(44))
        while t < len(i):
            s = [i[t]]
            t += 1
            if null != s[0]
                and not s[0].dead
                and not s[0].recycled
                and s[0] != this.actor
                and s[0].ActorEvents_44._SpaceOut == 1
                and this.actor.getYVelocity() == 0
                and s[0].getYVelocity() == 0
                and this.actor.getXVelocity() == 0
                and s[0].getXVelocity() == 0
                and DistanceEqn(s[0].getX(), 0, this.actor.getX(), 0) < 17:
                NodeX_entry = save.NodeX[floor(s[0].ActorEvents_44._ItemNODE)]
                temp = save.DummyNumber4 + 1
                save.DummyNumber4 = temp
                if s[0].getX() < NodeX_entry + (save.NodeLength[floor(s[0].ActorEvents_44._ItemNODE)] - NodeX_entry) / 2:
                    if s[0].getX() <= NodeX_entry:
                        this.actor.setX(
                            this.actor.getX() + 2
                        )
                    s[0].setXVelocity(12 + 5 * save.DummyNumber4)
                else:
                    if s[0].getX() >= save.NodeLength[floor(s[0].ActorEvents_44._ItemNODE)]:
                        this.actor.setX(
                            this.actor.getX() + -2
                        )
                    s[0].setXVelocity(-5 * save.DummyNumber4 - 12)
                s[0].setYVelocity(-16)
                for temp in range(13):
                    runLater(50 * (temp + 1), this.actor) with e = s:
                        e[0].setYVelocity(e[0].getYVelocity() + 2.25)
                s[0].ActorEvents_44._CollectedStatus = -1
runPeriodically(
    700,
    v(this, this._event_autoloot), this.actor
)
this.addListener(
    this.actor.whenMousedOver,
    v(this, this._event_PICKEDUPCopy2)
)
this.addListener(
    this.actor.whenMousedOver,
    v(this, this._event_PickupDUNGEON)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
runPeriodically(
    600,
    v(this, this._event_PlayerMustTouch), this.actor
)
runPeriodically(
    50,
    v(this, this._event_EveryNsecs), this.actor
)
runPeriodically(
    100,
    v(this, this._event_EveryNsecsCopy), this.actor
)
```

**Uses:** `ArcaneType`, `CommaNotation`, `CreateMonster`, `DialogueETC`, `DistanceEqn`, `DungeonCalc`, `Dungon`, `FarmingStuffs`, `MaxCapacity`, `Ninja`, `PlaySound`, `RNGitemdrop`, `Reg_ach_add_status`, `SaveGamee`, `Spelunk`, `TalentCalc`, `TaskProgress`, `Thingies`, `_customEvent_ItemDroppie`, `_customEvent_ItemPickupInTheFirstPlace`, `_customEvent_Tasks`, `_customEvent_itemSuccessfullyDropped`, `addImgInst`, `addListener`, `cauldronp2wbonuses`, `fadeTo`, `getAnimation`, `getLayerByName`, `getX`, `getXVelocity`, `getY`, `getYVelocity`, `indexOf`, `makeAlwaysSimulate`, `moveToLayer`, `push`, `setAnimation`, `setX`, `setXVelocity`, `setYVelocity`, `set_alpha`, `shout`, `substring`, `totalcointypes`, `v`  
**Reads:** `BundlesReceived`, `Cards`, `CauldronInfo`, `CauldronP2W`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyList2`, `DummyMap`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyNumbersStatManager`, `DummyText`, `DummyText2`, `DummyText3`, `FarmCrop`, `FarmUpg`, `ItemDefinitionsGET`, `MenuType`, `MenuType2`, `NPCdialogue`, `Ninja`, `NodeLength`, `NodeX`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `PrinterXtra`, `QuestComplete`, `QuestStatus`, `SceneEvents_n`, `StatueG`, `Tasks`, `dummyActor`, `dummyDisplayPopup`  
