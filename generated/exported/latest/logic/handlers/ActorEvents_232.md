# ActorEvents_232

19 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_BubbleHoldDown](#_customevent_bubbleholddown)
- [_customEvent_ChangeAlchemy](#_customevent_changealchemy)
- [_customEvent_ChangeAlchemy2](#_customevent_changealchemy2)
- [_customEvent_ChangeInfo](#_customevent_changeinfo)
- [_customEvent_LocalSave](#_customevent_localsave)
- [_customEvent_PostOfficeIMG](#_customevent_postofficeimg)
- [_customEvent_decant](#_customevent_decant)
- [_event_](#_event_)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_7](#_event_7)
- [_event_CAULDRON](#_event_cauldron)
- [_event_coinshopP2w](#_event_coinshopp2w)
- [_event_postoffice](#_event_postoffice)
- [_event_released](#_event_released)
- [init](#init)

---

### _customEvent_BubbleHoldDown

**Tables:** `AlchemyDescription[*][*][*]`

```python
if "bubbleNormal" == this._TRIGGERtext2:
    this._DummyNumber3 = 1
    for t in range(4):
        if this._UIinventoryOn6[36][t] == 1:
            this._DummyNumber = this._ItemsAndStorageOWNED[str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
              + t])]
            this._DummyNumber2 = CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], t)
            if this._DummyNumber < this._DummyNumber2:
                this._DummyNumber3 = 0
                break
    if this._DummyNumber3 == 1:
        for index in range(4):
            if "Blank" != CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + index]:
                removeitems(
                    str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
                      + index]),
                    CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], index), "InventoryStorage"
                )
        this._DummyNumber4 = cache.DNSM.AlchBubbles.DoubleBubbleUpg
        if randomInt(1, 100) < this._DummyNumber4 - 100 * floor(this._DummyNumber4 / 100):
            this._DummyNumber4 = round(1 + ceil(this._DummyNumber4 / 100))
        else:
            this._DummyNumber4 = round(ceil(this._DummyNumber4 / 100))
        this._DummyNumber4 = max(this._DummyNumber4, 1)
        save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])] += this._DummyNumber4
        save.PopupType = 5
        save.DummyNumber = this._DummyNumber4
        createRecycledActor(
            getActorType(40), randomInt(floor(this._GenINFO[32][0]
              + 208), floor(this._GenINFO[32][0]
              + 266)), randomInt(floor(this._GenINFO[32][1]
              + 153), floor(this._GenINFO[32][1]
              + 167)), 0
        )
        this._TRIGGERtext = "z"
        this._customEvent_PostOfficeIMG()
        this._GenINFO[21] = -1
        save.OptionsListAccount[62] = 0
        AdjustImgInst("width", this._UIinventory6[32][floor(this._GenINFO[39][1]
          - 5 * floor(this._GenINFO[39][1] / 5)
          + 5 * this._GenINFO[39][0])], 150)
        AdjustImgInst("height", this._UIinventory6[32][floor(this._GenINFO[39][1]
          - 5 * floor(this._GenINFO[39][1] / 5)
          + 5 * this._GenINFO[39][0])], 45)
        GrowImgInstREAL(this._UIinventory6[32][floor(this._GenINFO[39][1]
          - 5 * floor(this._GenINFO[39][1] / 5)
          + 5 * this._GenINFO[39][0])], 100, 100, 1.1, "Bounce Out")
        if this._UIinventoryOn6[74][floor(this._GenINFO[39][1] - 5 * floor(this._GenINFO[39][1] / 5) + 5 * this._GenINFO[39][0])] == 1:
            AdjustImgInst("width", this._UIinventory6[74][floor(this._GenINFO[39][1]
              - 5 * floor(this._GenINFO[39][1] / 5)
              + 5 * this._GenINFO[39][0])], 150)
            AdjustImgInst("height", this._UIinventory6[74][floor(this._GenINFO[39][1]
              - 5 * floor(this._GenINFO[39][1] / 5)
              + 5 * this._GenINFO[39][0])], 45)
            GrowImgInstREAL(this._UIinventory6[74][floor(this._GenINFO[39][1]
              - 5 * floor(this._GenINFO[39][1] / 5)
              + 5 * this._GenINFO[39][0])], 100, 100, 1.1, "Bounce Out")
        if this._GenINFO[39][0] == 1
            and this._GenINFO[39][1] == 2
            and save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])] >= 10:
            Reg_ach_add_status(75, 1)
        elif this._GenINFO[39][0] == 0
            and this._GenINFO[39][1] == 8
            and save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])] >= 30:
            Reg_ach_add_status(94, 1)
        elif this._GenINFO[39][0] == 2
            and this._GenINFO[39][1] == 13
            and save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])] >= 50:
            Reg_ach_add_status(108, 1)
elif "bubbleParticle" == this._TRIGGERtext2
    and this._ParticleAfford == 1
    and save.OptionsListAccount[135] > 0
    and save.Atoms[4] > 0.5:
    for index2 in range(4):
        if str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + index2]).startswith("Liquid")
            and "Blank" != CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + index2]:
            removeitems(
                str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
                  + index2]),
                CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], index2), "InventoryStorage"
            )
    save.Divinity[39] -= AtomCollider("AtomBubbleUpgCost", this._GenINFO[39][1], CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], 0))
    save.OptionsListAccount[135] -= 1
    this._DummyNumber4 = cache.DNSM.AlchBubbles.DoubleBubbleUpg
    if randomInt(1, 100) < this._DummyNumber4 - 100 * floor(this._DummyNumber4 / 100):
        this._DummyNumber4 = round(1 + ceil(this._DummyNumber4 / 100))
    else:
        this._DummyNumber4 = round(1 + floor(this._DummyNumber4 / 100))
    this._DummyNumber4 = max(this._DummyNumber4, 1)
    save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])] += this._DummyNumber4
    save.PopupType = 5
    save.DummyNumber = this._DummyNumber4
    createRecycledActor(
        getActorType(40), randomInt(floor(this._GenINFO[32][0]
          + 208), floor(this._GenINFO[32][0]
          + 266)), randomInt(floor(this._GenINFO[32][1]
          + 153), floor(this._GenINFO[32][1]
          + 167)), 0
    )
    this._TRIGGERtext = "z"
    this._customEvent_PostOfficeIMG()
    this._GenINFO[21] = -1
    save.OptionsListAccount[62] = 0
```

**Uses:** `AdjustImgInst`, `AtomCollider`, `CauldronStats`, `GrowImgInstREAL`, `Reg_ach_add_status`, `_customEvent_PostOfficeIMG`, `removeitems`  
**Reads:** `Atoms`, `CauldronInfo`, `CustomLists`, `DNSM`, `Divinity`, `DummyNumber`, `OptionsListAccount`, `PopupType`  

### _customEvent_ChangeAlchemy

**Tables:** `AlchemyCoords[*][*]`, `AlchemyCoords[*][*][0]`, `AlchemyCoords[*][*][1]`, `AlchemyCoords[4][*]`, `AlchemyCoords[4][*][0]`, `AlchemyCoords[4][*][1]`, `AlchemyVialItems`, `AlchemyVialItems[*]`

```python
CauldronInfo_entry = save.CauldronInfo[7][floor(this._DummyRepeatIndex)]
if "a" in this._TRIGGERtext:
    for index in range(8):
        this._DummyNumber = index + 28
        if index == 6:
            this._DummyNumber = 73
        if index == 7:
            this._DummyNumber = 74
        for index2 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
            if this._UIinventoryOn6[floor(this._DummyNumber)][index2] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)][index2])
                this._UIinventoryOn6[floor(this._DummyNumber)][index2] = 0
if "b" in this._TRIGGERtext:
    attachImageToActor(this._UIinventory6[28][0], this.actor, 25, 331, 1)
    this._UIinventoryOn6[28][0] = 1
    attachImageToActor(this._UIinventory6[28][1], this.actor, 209, 319, 1)
    this._UIinventoryOn6[28][1] = 1
    attachImageToActor(this._UIinventory6[28][2], this.actor, 393, 331, 1)
    this._UIinventoryOn6[28][2] = 1
    attachImageToActor(this._UIinventory6[28][3], this.actor, 577, 319, 1)
    this._UIinventoryOn6[28][3] = 1
    for index3 in range(4):
        this._DummyRepeatIndex = index3
        if index3 == 0:
            this._TRIGGERtext = "j0"
            this._DummyText = "O"
        elif index3 == 1:
            this._TRIGGERtext = "j1"
            this._DummyText = "G"
        elif index3 == 2:
            this._TRIGGERtext = "j2"
            this._DummyText = "P"
        else:
            this._TRIGGERtext = "j3"
            this._DummyText = "Y"
        this._customEvent_ChangeAlchemy()
        attachImageToActor(this._UIinventory6[30][index3], this.actor, 25
          + 184 * index3, 57 - 12 * (index3 - 2 * floor(index3 / 2)), 1)
        setOrderForImage(
            this._UIinventory6[29][index3],
            getOrderForImage(this._UIinventory6[28][3]) + 1
        )
        this._UIinventoryOn6[30][index3] = 1
        attachImageToActor(this._UIinventory6[29][index3], this.actor, 67
          + 184 * index3, 297 - 12 * (index3 - 2 * floor(index3 / 2)), 1)
        setOrderForImage(this._UIinventory6[30][index3], 9)
        this._UIinventoryOn6[29][index3] = 1
        this._TRIGGERtext = "h"
        this._customEvent_ChangeAlchemy()
if "c" in this._TRIGGERtext:
    for index4 in range(6):
        this._DummyNumber = round(index4 + 38)
        for index5 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
            if this._UIinventoryOn6[floor(this._DummyNumber)][index5] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)][index5])
                this._UIinventoryOn6[floor(this._DummyNumber)][index5] = 0
if "d" in this._TRIGGERtext:
    for t in range(9):
        if this._UIinventoryOn6[38][t] == 1:
            removeImage(this._UIinventory6[38][t])
        this._UIinventory6[38][t] = addImgInst("aShopItems"
          + (t + 9 * this._GenINFO[97])
          + ".png")
        attachImageToActor(this._UIinventory6[38][t], this.actor, 254
          + 98 * (t - 3 * floor(t / 3)), 69
          + 88 * floor(t / 3), 1)
        this._UIinventoryOn6[38][t] = 1
    for t in range(4):
        attachImageToActor(this._UIinventory6[39][t], this.actor, 46 + 186 * t, 357, 1)
        this._UIinventoryOn6[39][t] = 1
        if this._GenINFO[56] > t:
            this._UIinventory6[39][t].set_alpha(1)
            attachImageToActor(this._UIinventory6[40][t], this.actor, 57
              + 186 * t, 319, 1)
            this._UIinventoryOn6[40][t] = 1
            attachImageToActor(this._UIinventory6[41][t], this.actor, 6, 71 + 39 * t, 1)
            this._UIinventoryOn6[41][t] = 1
            attachImageToActor(this._UIinventory6[42][t], this.actor, 17, 99
              + 39 * t, 1)
            this._UIinventoryOn6[42][t] = 1
        else:
            this._UIinventory6[39][t].set_alpha(0)
if "e" in this._TRIGGERtext:
    for index6 in range(5):
        this._DummyNumber = round(index6 + 44)
        for index7 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
            if this._UIinventoryOn6[floor(this._DummyNumber)][index7] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)][index7])
                this._UIinventoryOn6[floor(this._DummyNumber)][index7] = 0
    this._DummyNumber = 71
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._DummyNumber = 72
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
if "f" in this._TRIGGERtext:
    for t in range(len(CustomLists.AlchemyVialItems)):
        if save.CauldronInfo[4][t] == 0
            and "BallJoePickle" != CustomLists.AlchemyVialItems[t]:
            if this._UIinventoryOn6[72] == 0:
                this._UIinventory6[72] = addImgInst(CustomLists.AlchemyVialItems[t]
                  + "_x1.png")
                attachImageToActor(this._UIinventory6[71], this.actor, 332, 16, 1)
                attachImageToActor(this._UIinventory6[72], this.actor, 380, 14, 1)
                this._UIinventoryOn6[71] = 1
                this._UIinventoryOn6[72] = 1
            break
    for t in range(20):
        this._DummyList = CustomLists.AlchemyCoords[4][floor(min(t
          + 20 * this._GenINFO[25][t], len(CustomLists.AlchemyVialItems)
          - 1))]
        attachImageToActor(this._UIinventory6[45][t], this.actor, round(this._DummyList[0]
          + this._GenINFO[22]), floor(this._DummyList[1]), 1)
        setOrderForImage(
            this._UIinventory6[45][t],
            getOrderForImage(this._UIinventory6[25]) + 1
        )
        this._UIinventoryOn6[45][t] = 1
        attachImageToActor(this._UIinventory6[44][t], this.actor, round(this._DummyList[0]
          + this._GenINFO[22]) + 40, 65, 1)
        this._UIinventoryOn6[44][t] = 1
        if save.CauldronInfo[4][floor(t + 20 * this._GenINFO[25][t])] == 0:
            this._UIinventory6[44][t].set_alpha(0)
        else:
            this._UIinventory6[44][t].set_alpha(1)
        attachImageToActor(this._UIinventory6[46][t], this.actor, round(this._DummyList[0]
          + this._GenINFO[22]) + 12, round(this._DummyList[1]
          + 22), 1)
        setOrderForImage(
            this._UIinventory6[46][t],
            getOrderForImage(this._UIinventory6[45][t]) + 1
        )
        this._UIinventoryOn6[46][t] = 1
        if save.CauldronInfo[4][floor(t + 20 * this._GenINFO[25][t])] == 0:
            this._UIinventory6[46][t].set_alpha(0)
        else:
            this._UIinventory6[46][t].set_alpha(1)
        attachImageToActor(this._UIinventory6[47][t], this.actor, round(this._DummyList[0]
          + this._GenINFO[22] - 6), round(this._DummyList[1]), 1)
        setOrderForImage(
            this._UIinventory6[47][t],
            getOrderForImage(this._UIinventory6[46][t]) + 1
        )
        this._UIinventoryOn6[47][t] = 1
    for t in range(20):
        setOrderForImage(
            this._UIinventory6[44][t],
            getOrderForImage(this._UIinventory6[45][19])
        )
if "g" in this._TRIGGERtext:
    this._DummyNumber = this._DummyNumber2
    this._GenINFO[32][0] = if this._DummyNumber
      - 353 > 15 then this._DummyNumber
      - 353 else this._DummyNumber + 96
    this._GenINFO[32][1] = max(70, min(219, this._DummyNumber3 - 30))
if "h" in this._TRIGGERtext:
    for index8 in range(8):
        CauldronInfo_entry = save.CauldronInfo[7][index8 - 4 * floor(index8 / 4)]
        if this._UIinventoryOn6[31][index8] == 1:
            removeImage(this._UIinventory6[31][index8])
            this._UIinventoryOn6[31][index8] = 0
        if index8 < 4:
            this._UIinventory6[31][index8] = addImgInst("aBubArrows0.png")
            if 5 * (CauldronInfo_entry + 1) <= len(save.CauldronInfo[index8 - 4 * floor(index8 / 4)]) - 1
                and save.CauldronInfo[index8 - 4 * floor(index8 / 4)][floor(5 * (CauldronInfo_entry + 1))] > 0:
                this._UIinventory6[31][index8] = addImgInst("aBubArrows"
                  + round(index8 - 4 * floor(index8 / 4) + 1)
                  + ".png")
        else:
            this._UIinventory6[31][index8] = addImgInst("aBubArrows"
              + round(index8 - 4 * floor(index8 / 4) + 1)
              + ".png")
        if index8 >= 4:
            AdjustImgInst("height", this._UIinventory6[31][index8], -100)
        attachImageToActor(this._UIinventory6[31][index8], this.actor, 31
          + 184 * (index8 - 4 * floor(index8 / 4)), 70
          + 82 * floor(index8 / 4), 1)
        if index8 < 4:
            if save.CauldronInfo[index8 - 4 * floor(index8 / 4)][floor(4 + 5 * CauldronInfo_entry)] == 0:
                this._UIinventory6[31][index8].set_alpha(0)
        elif CauldronInfo_entry == 0:
            this._UIinventory6[31][index8].set_alpha(0)
        this._UIinventoryOn6[31][index8] = 1
if "j" in this._TRIGGERtext:
    this._DummyNumber = 32
    if "j0" == this._TRIGGERtext:
        this._DummyText = "O"
        this._DummyRepeatIndex = 0
    elif "j1" == this._TRIGGERtext:
        this._DummyText = "G"
        this._DummyRepeatIndex = 1
    elif "j2" == this._TRIGGERtext:
        this._DummyText = "P"
        this._DummyRepeatIndex = 2
    else:
        this._DummyText = "Y"
        this._DummyRepeatIndex = 3
    this._BubbleDelay = this._DummyRepeatIndex
    for index9 in range(5):
        if this._UIinventoryOn6[32][floor(index9 + 5 * this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory6[32][floor(index9
              + 5 * this._DummyRepeatIndex)])
            this._UIinventoryOn6[32][floor(index9 + 5 * this._DummyRepeatIndex)] = 0
        if this._UIinventoryOn6[74][floor(index9 + 5 * this._DummyRepeatIndex)] == 1:
            removeImage(this._UIinventory6[74][floor(index9
              + 5 * this._DummyRepeatIndex)])
            this._UIinventoryOn6[74][floor(index9 + 5 * this._DummyRepeatIndex)] = 0
        this._DummyList = CustomLists.AlchemyCoords[floor(this._DummyRepeatIndex)][floor(index9
          + 5 * CauldronInfo_entry)]
        this._UIinventory6[32][floor(index9
          + 5 * this._DummyRepeatIndex)] = addImgInst("aUpgrades"
          + this._DummyText + round(index9 + 5 * CauldronInfo_entry)
          + ".png")
        setOriginForImage(
            this._UIinventory6[32][floor(index9 + 5 * this._DummyRepeatIndex)],
            round(this._UIinventory6[32][floor(index9
              + 5 * this._DummyRepeatIndex)].get_width()
              / Engine.SCALE / (2 * Engine.SCALE)),
            round(this._UIinventory6[32][floor(index9
              + 5 * this._DummyRepeatIndex)].get_height()
              / Engine.SCALE / (2 * Engine.SCALE))
        )
        this._UIinventory6[32][floor(index9 + 5 * this._DummyRepeatIndex)].set_alpha(0)
        if save.CauldronInfo[floor(this._DummyRepeatIndex)][floor(index9 + 5 * CauldronInfo_entry)] > 0:
            if CauldronStats("isBubbleSuperr", this._DummyRepeatIndex, round(index9 + 5 * CauldronInfo_entry), 0) == 1:
                this._UIinventory6[74][floor(index9
                  + 5 * this._DummyRepeatIndex)] = addImgInst("aUpgradesGlow"
                  + this._DummyRepeatIndex + ".png")
                setOriginForImage(
                    this._UIinventory6[74][floor(index9 + 5 * this._DummyRepeatIndex)],
                    round(this._UIinventory6[74][floor(index9
                      + 5 * this._DummyRepeatIndex)].get_width()
                      / Engine.SCALE / (2 * Engine.SCALE)),
                    round(this._UIinventory6[74][floor(index9
                      + 5 * this._DummyRepeatIndex)].get_height()
                      / Engine.SCALE / (2 * Engine.SCALE))
                )
                attachImageToActor(this._UIinventory6[74][floor(index9
                  + 5 * this._BubbleDelay)], this.actor, floor(this._DummyList[0]), floor(this._DummyList[1]), 1)
                this._UIinventoryOn6[74][floor(index9 + 5 * this._BubbleDelay)] = 1
                GrowImgInstREAL(this._UIinventory6[74][floor(index9
                  + 5 * this._BubbleDelay)], 1, 1, 1, "RepositionImgInst_Centered")
                AdjustImgInst("width", this._UIinventory6[74][floor(index9
                  + 5 * this._DummyRepeatIndex)], 0)
                AdjustImgInst("height", this._UIinventory6[74][floor(index9
                  + 5 * this._DummyRepeatIndex)], 0)
                GrowImgInstREAL(this._UIinventory6[74][floor(index9
                  + 5 * this._BubbleDelay)], 2, 2, 0.01
                  + 0.04 * index9, "none")
            attachImageToActor(this._UIinventory6[32][floor(index9
              + 5 * this._BubbleDelay)], this.actor, floor(this._DummyList[0]), floor(this._DummyList[1]), 1)
            GrowImgInstREAL(this._UIinventory6[32][floor(index9
              + 5 * this._BubbleDelay)], 1, 1, 1, "RepositionImgInst_Centered")
            AdjustImgInst("width", this._UIinventory6[32][floor(index9
              + 5 * this._DummyRepeatIndex)], 0)
            AdjustImgInst("height", this._UIinventory6[32][floor(index9
              + 5 * this._DummyRepeatIndex)], 0)
            this._GenINFO[55][floor(index9
              + 5 * this._BubbleDelay)] = this._DummyList[1]
            this._UIinventoryOn6[32][floor(index9 + 5 * this._BubbleDelay)] = 1
            GrowImgInstREAL(this._UIinventory6[32][floor(index9
              + 5 * this._BubbleDelay)], 2, 2, 0.01
              + 0.04 * index9, "none")
if "k" in this._TRIGGERtext:
    for index10 in range(18):
        if this._UIinventoryOn6[53][index10] == 1:
            removeImage(this._UIinventory6[53][index10])
            this._UIinventoryOn6[53][index10] = 0
        if floor(index10 / 3) + 6 * this._GenINFO[46] < len(save.GetPlayersUsernames):
            if this._GenINFO[65][floor(floor(index10 / 3) + 6 * this._GenINFO[46])] > index10 - 3 * floor(index10 / 3):
                this._UIinventory6[53][index10] = addImgInst("Bslot_"
                  + save.CauldronBubbles[floor(floor(index10 / 3)
                  + 6 * this._GenINFO[46])][round(index10
                  - 3 * floor(index10 / 3))]
                  + ".png")
            else:
                this._UIinventory6[53][index10] = addImgInst("Bslot_1.png")
            attachImageToActor(this._UIinventory6[53][index10], this.actor, 843
              + 37 * round(index10 - 3 * floor(index10 / 3)), 36
              + 69 * floor(index10 / 3), 1)
            this._UIinventoryOn6[53][index10] = 1
if "l" in this._TRIGGERtext:
    for index11 in range(18):
        if this._UIinventoryOn6[53][index11] == 1:
            removeImage(this._UIinventory6[53][index11])
            this._UIinventoryOn6[53][index11] = 0
if "m" in this._TRIGGERtext:
    this._TRIGGERtext2 = "m"
    this._customEvent_ChangeAlchemy2()
if "n" in this._TRIGGERtext:
    this._TRIGGERtext2 = "no"
    this._customEvent_ChangeAlchemy2()
```

**Uses:** `AdjustImgInst`, `CauldronStats`, `GrowImgInstREAL`, `_customEvent_ChangeAlchemy`, `_customEvent_ChangeAlchemy2`, `addImgInst`, `get_height`, `get_width`, `set_alpha`  
**Reads:** `CauldronBubbles`, `CauldronInfo`, `CustomLists`, `GetPlayersUsernames`  

### _customEvent_ChangeAlchemy2

**Tables:** `AlchemyCoords[*][*]`, `AlchemyCoords[*][*][0]`, `AlchemyCoords[*][*][1]`

```python
if "m" in this._TRIGGERtext2:
    for index in range(13):
        this._DummyNumber = index + 57
        if index > 10:
            this._DummyNumber = index + 40
        for index2 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
            if this._UIinventoryOn6[floor(this._DummyNumber)][index2] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)][index2])
                this._UIinventoryOn6[floor(this._DummyNumber)][index2] = 0
    this._DummyNumber = 68
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._DummyNumber = 69
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._DummyNumber = 70
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._GenINFO[100] = -1
    this._GenINFO[101] = -1
if "n" in this._TRIGGERtext2:
    e = save.PlayerDATABASE
    e = keys(e)
    t = len(e)
    i = 0
    while i < t:
        n = e[i++]
        this._DummyNumber = save.PlayerDATABASE[str(n)].Lv0[5]
        if this._DummyNumber > this._GenINFO[86]:
            this._GenINFO[86] = this._DummyNumber
    if save.Lv0[5] > this._GenINFO[86]:
        this._GenINFO[86] = save.Lv0[5]
    for t in range(3):
        this._DummyNumber = cauldronp2wbonuses("LiquidCauldronLvReq", t + 1, 0, "0")
        if this._GenINFO[86] >= this._DummyNumber
            and save.CauldronP2W[1][2 * (t + 1)] == -1:
            save.CauldronP2W[1][2 * (t + 1)] = 0
            save.CauldronP2W[1][1 + 2 * (t + 1)] = 0
    e = 0
    while e < 5:
        t = e
        e += 1
        if t == 0:
            this._Xdraw = 5
            this._Ydraw = 61
        elif t == 1:
            this._Xdraw = 354
            this._Ydraw = 61
        elif t == 2:
            this._Xdraw = 609
            this._Ydraw = 61
        else:
            this._Xdraw = if t == 3 then 5 else 536
            this._Ydraw = 299
        attachImageToActor(this._UIinventory6[59][t], this.actor, floor(this._Xdraw), floor(this._Ydraw), 1)
        this._UIinventoryOn6[59][t] = 1
    for t in range(4):
        this._UIinventory6[58][t] = if this._GenINFO[72] != -1 and t == 0
            then addImgInst("aJarB" + this._GenINFO[72] + ".png")
            else addImgInst("aJarB" + t + ".png")
        attachImageToActor(this._UIinventory6[58][t], this.actor, 27 + 79 * t, 126, 1)
        this._UIinventoryOn6[58][t] = 1
        if t > 0 and this._GenINFO[72] != -1:
            this._UIinventory6[58][t].set_alpha(0)
        else:
            this._UIinventory6[58][t].set_alpha(1)
    for t in range(4):
        if this._GenINFO[76] != -1 and t == 0:
            this._UIinventory6[57][t] = addImgInst("aJarL" + this._GenINFO[76] + ".png")
        elif t >= this._GenINFO[56]:
            this._UIinventory6[57][t] = addImgInst("aJarLlock.png")
        else:
            this._UIinventory6[57][t] = addImgInst("aJarL" + t + ".png")
        attachImageToActor(this._UIinventory6[57][t], this.actor, 367
          + 54 * t, 129 - 15 * (t - 2 * floor(t / 2)), 1)
        this._UIinventoryOn6[57][t] = 1
        if t > 0 and this._GenINFO[76] != -1:
            this._UIinventory6[57][t].set_alpha(0)
        else:
            this._UIinventory6[57][t].set_alpha(1)
    for t in range(3):
        if this._GenINFO[72] != -1:
            this._UIinventory6[60][t] = if this._GenINFO[74] == t
                then addImgInst("aBuyBtn" + max(this._GenINFO[72], 0) + ".png")
                else addImgInst("aBuyBtn4.png")
            attachImageToActor(this._UIinventory6[60][t], this.actor, 99
              + 79 * t, 136, 1)
            this._UIinventoryOn6[60][t] = 1
    attachImageToActor(this._UIinventory6[61][0], this.actor, 432, 136, 1)
    this._UIinventoryOn6[61][0] = 1
    if this._GenINFO[76] == -1:
        this._UIinventory6[61][0].set_alpha(0)
    else:
        this._UIinventory6[61][0].set_alpha(1)
    attachImageToActor(this._UIinventory6[61][1], this.actor, 513, 136, 1)
    this._UIinventoryOn6[61][1] = 1
    if this._GenINFO[76] == -1:
        this._UIinventory6[61][1].set_alpha(0)
    else:
        this._UIinventory6[61][1].set_alpha(1)
    this._UIinventory6[62][0] = if this._GenINFO[80] == 0
        then addImgInst("aBuyBtn5.png")
        else addImgInst("aBuyBtn6.png")
    attachImageToActor(this._UIinventory6[62][0], this.actor, 619, 136, 1)
    this._UIinventoryOn6[62][0] = 1
    this._UIinventory6[62][1] = if this._GenINFO[80] == 1
        then addImgInst("aBuyBtn5.png")
        else addImgInst("aBuyBtn6.png")
    attachImageToActor(this._UIinventory6[62][1], this.actor, 695, 136, 1)
    this._UIinventoryOn6[62][1] = 1
    attachImageToActor(this._UIinventory6[63][0], this.actor, 609, 333, 1)
    this._UIinventoryOn6[63][0] = 1
    attachImageToActor(this._UIinventory6[63][1], this.actor, 686, 333, 1)
    this._UIinventoryOn6[63][1] = 1
    for t in range(4):
        this._UIinventory6[64][t].set_alpha(1)
        if t == 0:
            this._Xdraw = 248
            if this._GenINFO[72] == -1:
                this._UIinventory6[64][t].set_alpha(0)
        elif t == 1:
            this._Xdraw = 516
            if this._GenINFO[76] == -1:
                this._UIinventory6[64][t].set_alpha(0)
        elif t == 2:
            this._Xdraw = 692
            if this._GenINFO[80] == -1:
                this._UIinventory6[64][t].set_alpha(0)
        else:
            this._Xdraw = 685
            if this._GenINFO[82] == -1:
                this._UIinventory6[64][t].set_alpha(0)
        attachImageToActor(this._UIinventory6[64][t], this.actor, floor(this._Xdraw), 242
          + 160 * floor(t / 3), 1)
        this._UIinventoryOn6[64][t] = 1
    for t in range(24):
        if save.CauldronP2W[4][1 + 2 * t] >= 3
            and ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1:
            this._UIinventory6[65][t] = addImgInst("aSigFill4.png")
        elif save.CauldronP2W[4][1 + 2 * t] >= 2
            and Spelunk("DoWeHaveLoreN1", 6, 0) == 1:
            this._UIinventory6[65][t] = addImgInst("aSigFill3.png")
        elif save.CauldronP2W[4][1 + 2 * t] >= 1 and Ninja("EmporiumBonus", 31, 0) == 1:
            this._UIinventory6[65][t] = addImgInst("aSigFill2.png")
        attachImageToActor(this._UIinventory6[65][t], this.actor, 18
          + 42 * (t - 12 * floor(t / 12)), 371
          + 42 * floor(t / 12), 1)
        this._UIinventoryOn6[65][t] = 1
    for t in range(24):
        if save.CauldronP2W[4][floor(1 + 2 * max(0, t - 1))] != -1:
            this._UIinventory6[66][t] = addImgInst("aSiga" + t + ".png")
        if save.CauldronP2W[4][1 + 2 * t] == 1:
            setFilterForImage(
                this._UIinventory6[66][t],
                createHueFilter(202)
            )
        elif save.CauldronP2W[4][1 + 2 * t] == 2:
            setFilterForImage(
                this._UIinventory6[66][t],
                createHueFilter(150)
            )
        elif save.CauldronP2W[4][1 + 2 * t] == 3:
            setFilterForImage(
                this._UIinventory6[66][t],
                createHueFilter(80)
            )
        elif save.CauldronP2W[4][1 + 2 * t] == 4:
            setFilterForImage(
                this._UIinventory6[66][t],
                createHueFilter(260)
            )
        attachImageToActor(this._UIinventory6[66][t], this.actor, 18
          + 42 * (t - 12 * floor(t / 12)), 334
          + 42 * floor(t / 12), 1)
        this._UIinventoryOn6[66][t] = 1
    for t in range(24):
        if save.CauldronP2W[4][1 + 2 * t] < 0
            and (t == 0 or save.CauldronP2W[4][floor(1 + 2 * max(0, t - 1))] >= 0):
            attachImageToActor(this._UIinventory6[67][t], this.actor, 18
              + 42 * (t - 12 * floor(t / 12)), 334
              + 42 * floor(t / 12), 1)
            this._UIinventory6[67][t].set_alpha(0.8)
            this._UIinventoryOn6[67][t] = 1
if "o" in this._TRIGGERtext2:
    save.CauldronP2W[5][1] = cauldronp2wbonuses("VialAttempts", 0, 0, "0")
    if this._GenINFO[72] != -1:
        this._DummyNumber4 = cauldronp2wbonuses("CauldronCosts", 0, this._GenINFO[72], str(this._GenINFO[74]))
        this._DummyNumber3 = save.CauldronP2W[0][floor(this._GenINFO[74]
          + 3 * this._GenINFO[72])]
        if save.Money >= this._DummyNumber4
            and this._DummyNumber3 < cauldronp2wbonuses("CauldronLvMAX", 0, 0, str(this._GenINFO[74])):
            clearFiltersForImage(this._UIinventory6[64][0])
        else:
            setFilterForImage(
                this._UIinventory6[64][0],
                createSaturationFilter(0)
            )
    if this._GenINFO[76] != -1:
        this._DummyNumber4 = cauldronp2wbonuses("CauldronCosts", 1, this._GenINFO[76], str(this._GenINFO[78]))
        this._DummyNumber3 = save.CauldronP2W[1][floor(this._GenINFO[78]
          + 2 * this._GenINFO[76])]
        if save.Money >= this._DummyNumber4
            and this._DummyNumber3 < cauldronp2wbonuses("CauldronLvMAX", 1, 0, str(this._GenINFO[78])):
            clearFiltersForImage(this._UIinventory6[64][1])
        else:
            setFilterForImage(
                this._UIinventory6[64][1],
                createSaturationFilter(0)
            )
    if this._GenINFO[80] != -1:
        this._DummyNumber4 = cauldronp2wbonuses("CauldronCosts", 2, this._GenINFO[80], "0")
        this._DummyNumber3 = save.CauldronP2W[2][floor(this._GenINFO[80])]
        if save.Money >= this._DummyNumber4
            and this._DummyNumber3 < cauldronp2wbonuses("CauldronLvMAX", 2, this._GenINFO[80], "0"):
            clearFiltersForImage(this._UIinventory6[64][2])
        else:
            setFilterForImage(
                this._UIinventory6[64][2],
                createSaturationFilter(0)
            )
    if this._GenINFO[82] != -1:
        this._DummyNumber4 = cauldronp2wbonuses("CauldronCosts", 3, this._GenINFO[82], "0")
        this._DummyNumber3 = save.CauldronP2W[3][floor(this._GenINFO[82])]
        if save.Money >= this._DummyNumber4
            and this._DummyNumber3 < cauldronp2wbonuses("CauldronLvMAX", 3, 0, "0"):
            clearFiltersForImage(this._UIinventory6[64][3])
        else:
            setFilterForImage(
                this._UIinventory6[64][3],
                createSaturationFilter(0)
            )
if "p" in this._TRIGGERtext2:
    this._DN4 = 51
    for n in range(len(this._UIinventoryOn6[floor(this._DN4)])):
        if this._UIinventoryOn6[floor(this._DN4)][n] == 1:
            removeImage(this._UIinventory6[floor(this._DN4)][n])
            this._UIinventoryOn6[floor(this._DN4)][n] = 0
    this._DN4 = 52
    t = len(this._UIinventoryOn6[floor(this._DN4)])
    for n in range(t):
        if this._UIinventoryOn6[floor(this._DN4)][n] == 1:
            removeImage(this._UIinventory6[floor(this._DN4)][n])
            this._UIinventoryOn6[floor(this._DN4)][n] = 0
    this._DummyNumber = 68
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._DummyNumber = 69
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    this._DummyNumber = 70
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
        removeImage(this._UIinventory6[floor(this._DummyNumber)])
        this._UIinventoryOn6[floor(this._DummyNumber)] = 0
    if this._GenINFO[100] != -1:
        this._DummyNumber3 = 57 - 296
          * floor((this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12)) / 6)
          + 42 * (this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12))
        this._DummyNumber4 = 301 + 23 * floor(this._GenINFO[100] / 12)
        attachImageToActor(this._UIinventory6[68], this.actor, floor(this._DummyNumber3), floor(this._DummyNumber4), 1)
        this._UIinventoryOn6[68] = 1
        this._UIinventory6[69] = addImgInst("aSiga" + this._GenINFO[100] + ".png")
        this._UIinventory6[70] = addImgInst("PetTerritoryBar5.png")
        if save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == -1:
            setFilterForImage(
                this._UIinventory6[69],
                createBrightnessFilter(-50)
            )
            this._UIinventory6[70] = addImgInst("PetTerritoryBar12.png")
        elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 1:
            setFilterForImage(
                this._UIinventory6[69],
                createHueFilter(202)
            )
            if Ninja("EmporiumBonus", 31, 0) == 1:
                this._UIinventory6[70] = addImgInst("PetTerritoryBar17.png")
        elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 2:
            setFilterForImage(
                this._UIinventory6[69],
                createHueFilter(150)
            )
            this._UIinventory6[70] = addImgInst("PetTerritoryBar17.png")
            if Spelunk("DoWeHaveLoreN1", 6, 0) == 1:
                this._UIinventory6[70] = addImgInst("PetTerritoryBar14.png")
        elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 3:
            setFilterForImage(
                this._UIinventory6[69],
                createHueFilter(80)
            )
            this._UIinventory6[70] = addImgInst("PetTerritoryBar14.png")
            if ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1:
                this._UIinventory6[70] = addImgInst("PetTerritoryBar0.png")
        elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 4:
            setFilterForImage(
                this._UIinventory6[69],
                createHueFilter(260)
            )
            this._UIinventory6[70] = addImgInst("PetTerritoryBar0.png")
        attachImageToActor(this._UIinventory6[69], this.actor, floor(this._DummyNumber3
          + 5), floor(this._DummyNumber4
          + 5), 1)
        this._UIinventoryOn6[69] = 1
        attachImageToActor(this._UIinventory6[70], this.actor, floor(this._DummyNumber3
          + 12), floor(this._DummyNumber4
          + 43), 1)
        this._UIinventoryOn6[70] = 1
        for index3 in range(2):
            this._DummyRepeatIndex = round(1 - index3)
            for index4 in range(4):
                this._DN4 = save.CauldronJobs[1].indexOf(round(10
                  * (100 + (this._GenINFO[100] + (index4 + 1) / 10)))
                  / 10)
                if this._DN4 != -1:
                    if this._DummyRepeatIndex == 0:
                        this._UIinventory6[round(51
                          + this._DummyRepeatIndex)][floor(this._DN4)].set_scaleY(2)
                        this._UIinventory6[round(51
                          + this._DummyRepeatIndex)][floor(this._DN4)].set_scaleX(2)
                    this._DummyNumber3 = 57
                      - 296 * floor((this._GenINFO[100]
                      - 12 * floor(this._GenINFO[100] / 12))
                      / 6) + 42 * (this._GenINFO[100]
                      - 12 * floor(this._GenINFO[100]
                      / 12))
                    this._DummyNumber4 = 301 + 23 * floor(this._GenINFO[100] / 12)
                    attachImageToActor(this._UIinventory6[round(51
                      + this._DummyRepeatIndex)][floor(this._DN4)], this.actor, floor(this._DummyNumber3
                      + 3 + (22 * this._DummyRepeatIndex + 61 * index4)), floor(this._DummyNumber4
                      + 78 + 36 * this._DummyRepeatIndex), 1)
                    this._UIinventoryOn6[round(51
                      + this._DummyRepeatIndex)][floor(this._DN4)] = 1
if "q" in this._TRIGGERtext2 and this._GenINFO[17] == 0:
    this._DummyList = []
    this._DummyList.push(max(1, ceil(CauldronStats("NumBubblesUnlocked", 0, 0, 0) / 5)))
    this._DummyList.push(max(1, ceil(CauldronStats("NumBubblesUnlocked", 1, 0, 0) / 5)))
    this._DummyList.push(max(1, ceil(CauldronStats("NumBubblesUnlocked", 2, 0, 0) / 5)))
    this._DummyList.push(max(1, ceil(CauldronStats("NumBubblesUnlocked", 3, 0, 0) / 5)))
    for t in range(40):
        if this._UIinventoryOn6[73][t] == 1:
            removeImage(this._UIinventory6[73][t])
        if save.CauldronInfo[7][floor(t / 10)] == t - 10 * floor(t / 10):
            this._UIinventory6[73][t] = addImgInst("AlchCirc" + floor(t / 10) + ".png")
        else:
            this._UIinventory6[73][t] = addImgInst("AlchCirc4.png")
    for t in range(4):
        this._DummyRepeatIndex = t
        if this._DummyList[floor(this._DummyRepeatIndex)] >= 3:
            for index5 in range(floor(this._DummyList[floor(this._DummyRepeatIndex)])):
                attachImageToActor(this._UIinventory6[73][round(index5
                  + 10 * this._DummyRepeatIndex)], this.actor, round(13
                  + 183 * this._DummyRepeatIndex), round(70
                  + (this._DummyList[floor(this._DummyRepeatIndex)] - (index5 + 1))
                  * (70 / (max(this._DummyList[floor(this._DummyRepeatIndex)], 5) - 1))), 1)
                this._UIinventoryOn6[73][round(index5
                  + 10 * this._DummyRepeatIndex)] = 1
    for t in range(20):
        if save.CauldronInfo[floor(t / 5)][floor(t - 5 * floor(t / 5) + 5 * save.CauldronInfo[7][floor(t / 5)])] >= 1:
            this._DummyList = CustomLists.AlchemyCoords[floor(t
              / 5)][floor(t - 5 * floor(t / 5)
              + 5 * save.CauldronInfo[7][floor(t / 5)])]
            attachImageToActor(this._UIinventory6[73][round(t
              + 40)], this.actor, round(this._DummyList[0]
              + 26), round(this._DummyList[1]
              - 11), 1)
            this._UIinventory6[73][round(t + 40)].set_alpha(0)
            this._UIinventoryOn6[73][round(t + 40)] = 1
    for t in range(8):
        if this._UIinventoryOn6[73][round(60 + t)] == 0:
            this._UIinventory6[73][round(60 + t)] = if t < 4
                then addImgInst("AlchBar.png")
                else addImgInst("AlchBarF" + round(t - 4) + ".png")
            attachImageToActor(this._UIinventory6[73][round(t
              + 60)], this.actor, round(59
              + floor(t / 4) + 184 * (t - 4 * floor(t / 4))), round(448
              + floor(t / 4) + (t - 4 * floor(t / 4)) % 2
              * -12), 1)
            this._UIinventoryOn6[73][round(t + 60)] = 1
```

**Uses:** `CauldronStats`, `Ninja`, `ResearchStuff`, `Spelunk`, `addImgInst`, `cauldronp2wbonuses`, `indexOf`, `push`, `set_alpha`, `set_scaleX`, `set_scaleY`  
**Reads:** `CauldronInfo`, `CauldronJobs`, `CauldronP2W`, `CustomLists`, `Lv0`, `Money`, `PlayerDATABASE`  

### _customEvent_ChangeInfo

**Tables:** `AlchemyDescription[*][*][*]`, `AlchemyDescription[4][*]`, `AlchemyDescription[4][*][*]`, `AlchemyDescription[4][*][10]`, `AlchemyDescription[5][*][*]`, `AlchemyDescription[5][*][10]`, `AlchemyDescription[5][*][15]`

```python
if "a" in this._TRIGGERtext:
    this._UIinventory6[35] = addImgInst("aUpgradeButton.png")
    attachImageToActor(this._UIinventory6[35], this.actor, floor(257
      + this._GenINFO[32][0]), floor(162
      + this._GenINFO[32][1]), 1)
    this._UIinventoryOn6[35] = 1
    this._UIinventory6[37][0] = addImgInst("aDecal"
      + floor(this._GenINFO[20] / 5)
      + ".png")
    attachImageToActor(this._UIinventory6[37][0], this.actor, floor(this._GenINFO[32][0]
      + 55), floor(this._GenINFO[32][1]
      + 115), 1)
    this._UIinventoryOn6[37][0] = 1
    for t in range(4):
        if "Blank" != CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + t]:
            this._UIinventory6[36][t] = addImgInst(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
              + t] + "_x1.png")
            attachImageToActor(this._UIinventory6[36][t], this.actor, floor(this._GenINFO[32][0]
              + 16 + 118 * (t - 2 * floor(t / 2))), floor(this._GenINFO[32][1]
              + 128 + 32 * floor(t / 2)), 1)
            this._UIinventoryOn6[36][t] = 1
    this._DummyNumber3 = 1
    for t in range(4):
        if this._UIinventoryOn6[36][t] == 1:
            i = this._ItemsAndStorageOWNED
            this._DummyNumber = i[str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
              + t])]
            this._DummyNumber2 = CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], t)
            if this._DummyNumber < this._DummyNumber2:
                this._DummyNumber3 = 0
                break
    if this._DummyNumber3 == 0:
        setFilterForImage(
            this._UIinventory6[35],
            createSaturationFilter(0)
        )
if "b" in this._TRIGGERtext:
    this._DN4 = round(this._GenINFO[20] - 20)
    this._UIinventory6[35] = addImgInst("aBrewButton" + this._DN4 + ".png")
    attachImageToActor(this._UIinventory6[35], this.actor, floor(this._GenINFO[32][0]
      + 256), floor(this._GenINFO[32][1]
      + 143), 1)
    if save.CauldronInfo[5][floor(this._DN4)] >= CauldronStats("MaxCauldronQTY", this._DN4, 0, 0)
        and (this._GenINFO[44] == 0 or this._GenINFO[44] == 1 and this._GenINFO[51] != -1):
        clearFiltersForImage(this._UIinventory6[35])
    else:
        setFilterForImage(
            this._UIinventory6[35],
            createSaturationFilter(0)
        )
    this._UIinventoryOn6[35] = 1
    this._UIinventory6[37][0] = addImgInst("aBigBar.png")
    attachImageToActor(this._UIinventory6[37][0], this.actor, floor(this._GenINFO[32][0]
      + 24), floor(this._GenINFO[32][1]
      + 54), 1)
    this._UIinventoryOn6[37][0] = 1
    this._UIinventory6[37][1] = addImgInst("aBrewBar" + this._DN4 + ".png")
    attachImageToActor(this._UIinventory6[37][1], this.actor, floor(this._GenINFO[32][0]
      + 38), floor(this._GenINFO[32][1]
      + 56), 1)
    this._UIinventoryOn6[37][1] = 1
    if floor(save.CauldronInfo[5][floor(this._DN4)] / CauldronStats("MaxCauldronQTY", this._DN4, 0, 0)) < 1:
        this._UIinventory6[37][20] = addImgInst("aBrewBarCircle4.png")
    else:
        this._UIinventory6[37][20] = addImgInst("aBrewBarCircle" + this._DN4 + ".png")
    attachImageToActor(this._UIinventory6[37][20], this.actor, floor(this._GenINFO[32][0]
      + 18), floor(this._GenINFO[32][1]
      + 52), 1)
    this._UIinventoryOn6[37][20] = 1
    this._UIinventory6[37][10] = addImgInst("aBrewOptionA" + this._DN4 + ".png")
    this._UIinventory6[37][11] = addImgInst("aBrewOptionB" + this._DN4 + ".png")
    attachImageToActor(this._UIinventory6[37][10], this.actor, floor(this._GenINFO[32][0]
      + 250), floor(this._GenINFO[32][1]
      + 105), 1)
    this._UIinventoryOn6[37][10] = 1
    attachImageToActor(this._UIinventory6[37][11], this.actor, floor(this._GenINFO[32][0]
      + 297), floor(this._GenINFO[32][1]
      + 105), 1)
    this._UIinventoryOn6[37][11] = 1
    if this._GenINFO[44] == 0:
        setFilterForImage(
            this._UIinventory6[37][11],
            createBrightnessFilter(-40)
        )
        for index in range(8):
            if this._GenINFO[48][floor(this._DN4)] > index:
                this._UIinventory6[37][index + 2] = addImgInst("aBrewBox1.png")
            else:
                this._UIinventory6[37][index + 2] = addImgInst("aBrewBox0.png")
            attachImageToActor(this._UIinventory6[37][index
              + 2], this.actor, floor(this._GenINFO[32][0]
              + (27 + 55 * (index - 4 * floor(index / 4)))), floor(this._GenINFO[32][1]
              + (114 + 43 * floor(index / 4))), 1)
            this._UIinventoryOn6[37][index + 2] = 1
    else:
        setFilterForImage(
            this._UIinventory6[37][10],
            createBrightnessFilter(-40)
        )
        for t in range(4):
            this._UIinventory6[37][t + 12] = if this._GenINFO[51] == t
                then addImgInst("aBrewBoostSel" + round(this._DN4 + 1) + ".png")
                else addImgInst("aBrewBoostSel0.png")
            attachImageToActor(this._UIinventory6[37][t
              + 12], this.actor, floor(this._GenINFO[32][0]
              + (23 + 113 * (t - 2 * floor(t / 2)))), floor(this._GenINFO[32][1]
              + (113 + 43 * floor(t / 2))), 1)
            this._UIinventoryOn6[37][t + 12] = 1
        for t in range(4):
            this._UIinventory6[37][t + 16] = addImgInst("aBrewBoostBar"
              + this._DN4 + ".png")
            attachImageToActor(this._UIinventory6[37][t
              + 16], this.actor, floor(this._GenINFO[32][0]
              + (33 + 113 * (t - 2 * floor(t / 2)))), floor(this._GenINFO[32][1]
              + (145 + 43 * floor(t / 2))), 1)
            this._UIinventoryOn6[37][t + 16] = 1
    this._TRIGGERtext = "X"
    this._DummyNumber = this._DN4
    this._customEvent_ChangeInfo()
if "c" in this._TRIGGERtext:
    this._GenINFO[42] = 0
    this._UIinventory6[35] = addImgInst("aPurchases0.png")
    this._UIinventoryOn6[35] = 1
    this._UIinventory6[37][0] = addImgInst("aDecal"
      + CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
      - 24 + 9 * this._GenINFO[97])][10]
      + ".png")
    attachImageToActor(this._UIinventory6[37][0], this.actor, floor(this._GenINFO[32][0]
      + 55), floor(this._GenINFO[32][1]
      + 115), 1)
    this._UIinventoryOn6[37][0] = 1
    this._UIinventory6[37][1] = addImgInst("aDescA.png")
    attachImageToActor(this._UIinventory6[37][1], this.actor, floor(this._GenINFO[32][0]
      + 206 + 36), floor(this._GenINFO[32][1]
      + 103), 1)
    this._UIinventoryOn6[37][1] = 1
    this._UIinventory6[37][2] = addImgInst("aDescB0.png")
    attachImageToActor(this._UIinventory6[37][2], this.actor, floor(this._GenINFO[32][0]
      + 250), floor(this._GenINFO[32][1]
      + 122), 1)
    this._UIinventoryOn6[37][2] = 1
    this._UIinventory6[37][3] = addImgInst("aDescB1.png")
    attachImageToActor(this._UIinventory6[37][3], this.actor, floor(this._GenINFO[32][0]
      + 250 + 47), floor(this._GenINFO[32][1]
      + 122), 1)
    this._UIinventoryOn6[37][3] = 1
    for t in range(4):
        if "Blank" != CustomLists.AlchemyDescription[5][round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97])][5 + t]:
            this._UIinventory6[36][t] = addImgInst(CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
              - 24 + 9 * this._GenINFO[97])][5
              + t] + "_x1.png")
            attachImageToActor(this._UIinventory6[36][t], this.actor, floor(this._GenINFO[32][0]
              + 16 + 118 * (t - 2 * floor(t / 2))), floor(this._GenINFO[32][1]
              + 128 + 32 * floor(t / 2)), 1)
            this._UIinventoryOn6[36][t] = 1
    this._DummyNumber3 = 1
    for t in range(4):
        if this._UIinventoryOn6[36][t] == 1:
            i = this._ItemsAndStorageOWNED
            this._DummyNumber = i[str(CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
              - 24 + 9 * this._GenINFO[97])][5
              + t])]
            this._DummyNumber2 = CauldronStats("CauldronCosts", 5, round(this._GenINFO[20]
              - 24 + 9 * this._GenINFO[97]), t)
            if this._DummyNumber < this._DummyNumber2:
                this._DummyNumber3 = 0
                break
    if this._DummyNumber3 == 0:
        setFilterForImage(
            this._UIinventory6[35],
            createSaturationFilter(0)
        )
    else:
        if CustomLists.AlchemyDescription[5][round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97])][15] == 1:
            this._DummyNumber3 = 0
            this._GenINFO[42] = 1
            for index2 in range(4):
                save.DummyNumber2 = index2
                for index3 in range(floor(4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)])):
                    if "Blank" == save.ObolInventoryOrder[floor(save.DummyNumber2)][index3]:
                        break
                    if index3 == 4 * save.ObolInventorySlotsOwned[floor(save.DummyNumber2)] - 1:
                        this._GenINFO[42] = 0
                        this._DummyNumber3 = 1
        else:
            this._DummyNumber3 = 1
            this._GenINFO[42] = 0
            if this._GenINFO[41] == 0:
                for index4 in range(floor(save.ChestSlotsOwned)):
                    if "Blank" == save.ChestOrder[index4]:
                        this._GenINFO[42] = 1
                        this._DummyNumber3 = 0
                        break
            else:
                for index5 in range(floor(save.InventorySlotsOwned)):
                    if "Blank" == save.InventoryOrder[index5]:
                        this._GenINFO[42] = 1
                        this._DummyNumber3 = 0
                        break
        if this._DummyNumber3 == 1:
            this._UIinventory6[35] = addImgInst("aPurchases1.png")
    if this._GenINFO[41] == 0:
        setFilterForImage(
            this._UIinventory6[37][3],
            createBrightnessFilter(-30)
        )
    else:
        setFilterForImage(
            this._UIinventory6[37][2],
            createBrightnessFilter(-30)
        )
    attachImageToActor(this._UIinventory6[35], this.actor, floor(254
      + this._GenINFO[32][0]), floor(167
      + this._GenINFO[32][1]), 1)
    if CustomLists.AlchemyDescription[5][round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97])][15] == 1:
        this._UIinventory6[37][9] = addImgInst("adescC.png")
        attachImageToActor(this._UIinventory6[37][9], this.actor, floor(this._GenINFO[32][0]
          + 248), floor(this._GenINFO[32][1]
          + 103), 1)
        this._UIinventoryOn6[37][9] = 1
if "d" in this._TRIGGERtext:
    this._DN4 = round(this._GenINFO[20] - 33)
    this._UIinventory6[35] = addImgInst("aBrewButton" + (this._DN4 + 4) + ".png")
    attachImageToActor(this._UIinventory6[35], this.actor, floor(this._GenINFO[32][0]
      + 256), floor(this._GenINFO[32][1]
      + 143), 1)
    if save.CauldronInfo[6][floor(this._DN4)] >= 1:
        if this._GenINFO[57] == -1:
            setFilterForImage(
                this._UIinventory6[35],
                createSaturationFilter(0)
            )
        else:
            clearFiltersForImage(this._UIinventory6[35])
    else:
        setFilterForImage(
            this._UIinventory6[35],
            createSaturationFilter(0)
        )
    this._UIinventoryOn6[35] = 1
    this._UIinventory6[37][0] = addImgInst("aBigBar.png")
    attachImageToActor(this._UIinventory6[37][0], this.actor, floor(this._GenINFO[32][0]
      + 24), floor(this._GenINFO[32][1]
      + 54), 1)
    this._UIinventoryOn6[37][0] = 1
    this._UIinventory6[37][1] = addImgInst("aBrewBar" + (this._DN4 + 4) + ".png")
    attachImageToActor(this._UIinventory6[37][1], this.actor, floor(this._GenINFO[32][0]
      + 30), floor(this._GenINFO[32][1]
      + 56), 1)
    this._UIinventoryOn6[37][1] = 1
    this._UIinventory6[37][20] = addImgInst("Liquid" + round(this._DN4 + 1) + "_x1.png")
    attachImageToActor(this._UIinventory6[37][20], this.actor, floor(this._GenINFO[32][0]
      + 14), floor(this._GenINFO[32][1]
      + 45), 1)
    this._UIinventoryOn6[37][20] = 1
    for t in range(4):
        if this._GenINFO[48][floor(this._DN4 + 4)] > t:
            this._UIinventory6[37][t + 2] = addImgInst("aBrewBox1.png")
        else:
            this._UIinventory6[37][t + 2] = addImgInst("aBrewBox0.png")
        attachImageToActor(this._UIinventory6[37][t
          + 2], this.actor, floor(this._GenINFO[32][0]
          + (27 + 55 * (t - 4 * floor(t / 4)))), floor(this._GenINFO[32][1]
          + (114 + 43 * floor(t / 4))), 1)
        this._UIinventoryOn6[37][t + 2] = 1
    for t in range(2):
        this._UIinventory6[37][t + 12] = if this._GenINFO[57] == t + 2
            then addImgInst("aBrewBoostSel" + round(this._DN4 + 5) + ".png")
            else addImgInst("aBrewBoostSel0.png")
        attachImageToActor(this._UIinventory6[37][t
          + 12], this.actor, floor(this._GenINFO[32][0]
          + (23 + 113 * t)), floor(this._GenINFO[32][1]
          + 156), 1)
        this._UIinventoryOn6[37][t + 12] = 1
    this._UIinventory6[37][16] = addImgInst("aBrewBoostBar" + (this._DN4 + 4) + ".png")
    attachImageToActor(this._UIinventory6[37][16], this.actor, floor(this._GenINFO[32][0]
      + 33), floor(this._GenINFO[32][1]
      + 188), 1)
    this._UIinventoryOn6[37][16] = 1
    this._UIinventory6[37][17] = addImgInst("aBrewBoostBar" + (this._DN4 + 4) + ".png")
    attachImageToActor(this._UIinventory6[37][17], this.actor, floor(this._GenINFO[32][0]
      + 146), floor(this._GenINFO[32][1]
      + 188), 1)
    this._UIinventoryOn6[37][17] = 1
    this._TRIGGERtext = "X"
    this._DummyNumber = this._DN4 + 4
    this._customEvent_ChangeInfo()
if "e" in this._TRIGGERtext:
    this._DummyList = CustomLists.AlchemyDescription[4][round(this._GenINFO[20]
      - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)])]
    this._UIinventory6[35] = addImgInst("aUpgradeButton.png")
    attachImageToActor(this._UIinventory6[35], this.actor, floor(257
      + this._GenINFO[32][0]), floor(162
      + this._GenINFO[32][1]), 1)
    this._UIinventoryOn6[35] = 1
    this._UIinventory6[37][0] = addImgInst("aDecal" + this._DummyList[10] + ".png")
    attachImageToActor(this._UIinventory6[37][0], this.actor, floor(this._GenINFO[32][0]
      + 55), floor(this._GenINFO[32][1]
      + 115), 1)
    this._UIinventoryOn6[37][0] = 1
    for t in range(4):
        if "Blank" != this._DummyList[5 + t]:
            this._UIinventory6[36][t] = addImgInst(this._DummyList[5 + t] + "_x1.png")
            attachImageToActor(this._UIinventory6[36][t], this.actor, floor(this._GenINFO[32][0]
              + 16 + 118 * (t - 2 * floor(t / 2))), floor(this._GenINFO[32][1]
              + 128 + 32 * floor(t / 2)), 1)
            this._UIinventoryOn6[36][t] = 1
    this._DummyNumber3 = 1
    for t in range(4):
        if this._UIinventoryOn6[36][t] == 1:
            this._DummyNumber = this._ItemsAndStorageOWNED[str(this._DummyList[5 + t])]
            this._DummyNumber2 = CauldronStats("VialCosts", round(this._GenINFO[20]
              - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)]), t, 0)
            if this._DummyNumber < this._DummyNumber2:
                this._DummyNumber3 = 0
                break
    if this._DummyNumber3 == 0:
        setFilterForImage(
            this._UIinventory6[35],
            createSaturationFilter(0)
        )
if "X" == this._TRIGGERtext:
    this._DN4 = 51
    for n in range(len(this._UIinventoryOn6[floor(this._DN4)])):
        if this._UIinventoryOn6[floor(this._DN4)][n] == 1:
            removeImage(this._UIinventory6[floor(this._DN4)][n])
            this._UIinventoryOn6[floor(this._DN4)][n] = 0
    this._DN4 = 52
    for n in range(len(this._UIinventoryOn6[floor(this._DN4)])):
        if this._UIinventoryOn6[floor(this._DN4)][n] == 1:
            removeImage(this._UIinventory6[floor(this._DN4)][n])
            this._UIinventoryOn6[floor(this._DN4)][n] = 0
    if this._GenINFO[17] == 0 and this._GenINFO[44] == 0 or this._GenINFO[17] == 1:
        for index6 in range(2):
            this._DummyRepeatIndex = round(1 - index6)
            for index7 in range(round(8 - 4 * this._GenINFO[17])):
                this._DN4 = save.CauldronJobs[0][floor(this._DummyNumber)][index7]
                if this._DN4 != -1:
                    if this._DummyRepeatIndex == 0:
                        this._UIinventory6[round(51
                          + this._DummyRepeatIndex)][floor(this._DN4)].set_scaleY(2)
                        this._UIinventory6[round(51
                          + this._DummyRepeatIndex)][floor(this._DN4)].set_scaleX(2)
                    attachImageToActor(this._UIinventory6[round(51
                      + this._DummyRepeatIndex)][floor(this._DN4)], this.actor, floor(this._GenINFO[32][0]
                      + 13 + (22 * this._DummyRepeatIndex
                      + 55 * (index7 - 4 * floor(index7 / 4)))), floor(this._GenINFO[32][1]
                      + 90 + 36 * this._DummyRepeatIndex
                      + 43 * floor(index7 / 4)), 1)
                    this._UIinventoryOn6[round(51
                      + this._DummyRepeatIndex)][floor(this._DN4)] = 1
```

**Uses:** `CauldronStats`, `_customEvent_ChangeInfo`, `addImgInst`, `set_scaleX`, `set_scaleY`  
**Reads:** `CauldronInfo`, `CauldronJobs`, `ChestOrder`, `ChestSlotsOwned`, `CustomLists`, `DummyNumber2`, `InventoryOrder`, `InventorySlotsOwned`, `ObolInventoryOrder`, `ObolInventorySlotsOwned`  

### _customEvent_LocalSave

```python
if save.CurrentMap != 72:
    this._DummyMapSAVE = new StringMap()
    e = this._DummyMapSAVE
    e.DummyNumbersStatManager = cache.DNSM
    cache.DNSM = new StringMap()
    e = this._DummyMapSAVE
    e.DNSM = cache.DNSM
    cache.DNSM = new StringMap()
    e = this._DummyMapSAVE
    e.DamagePixels = save.DamagePixels
    save.DamagePixels = []
    e = this._DummyMapSAVE
    e.dummyActor = save.dummyActor
    save.dummyActor = []
    e = this._DummyMapSAVE
    e.OtherPlayers = save.OtherPlayers
    save.OtherPlayers = new StringMap()
    e = this._DummyMapSAVE
    e.OriginPixelActor = save.OriginPixelActor
    save.OriginPixelActor = []
    e = this._DummyMapSAVE
    e.PixelHelperActor = save.PixelHelperActor
    save.PixelHelperActor = []
    e = this._DummyMapSAVE
    e.PlayerImgInst = save.PlayerImgInst
    t = []
    e = Engine.engine
    save.PlayerImgInst = t
    t = 0
    while t < 12:
        if t++ < 7:
            save.PlayerImgInst.push(0)
        else:
            this._dummyList = []
            this._dummyList.push(0)
            this._dummyList.push(0)
            save.PlayerImgInst.push(this._dummyList)
    e = this._DummyMapSAVE
    e.Player = save.Player
    save.Player = []
    e = this._DummyMapSAVE
    e.MapMonstersList = save.MapMonstersList
    save.MapMonstersList = []
    e = this._DummyMapSAVE
    e.ItemGetPixelQueue = save.ItemGetPixelQueue
    save.ItemGetPixelQueue = []
    e = this._DummyMapSAVE
    e.DummyListDMGpixel = save.DummyListDMGpixel
    save.DummyListDMGpixel = []
    e = this._DummyMapSAVE
    e.DummyList = save.DummyList
    save.DummyList = []
    e = this._DummyMapSAVE
    e.DummyList2 = save.DummyList2
    save.DummyList2 = []
    e = this._DummyMapSAVE
    e.DummyList3 = save.DummyList3
    save.DummyList3 = []
    e = this._DummyMapSAVE
    e.ChatBubbleActors = save.ChatBubbleActors
    save.ChatBubbleActors = new StringMap()
    e = this._DummyMapSAVE
    e.CustomLists = CustomLists
    CustomLists = new StringMap()
    e = this._DummyMapSAVE
    e.CustomMaps = CustomMaps
    CustomMaps = new StringMap()
    e = this._DummyMapSAVE
    e.ItemDefinitionsGET = save.ItemDefinitionsGET
    save.ItemDefinitionsGET = new StringMap()
    e = this._DummyMapSAVE
    e.MonsterDefinitionsGET = save.MonsterDefinitionsGET
    save.MonsterDefinitionsGET = new StringMap()
    e = this._DummyMapSAVE
    e.DialogueDefGET = save.DialogueDefGET
    save.DialogueDefGET = new StringMap()
    this._DummyMapSAVE._ = 3
    if "Epic_Gamer" != save.UserInfo[0]:
        save.DummyText2 = str(add_new_player_to_database(str(save.UserInfo[0])))
    save.DummyNumber3 = 713423
    saveGame("mySave"):
        pass
    save.ItemDefinitionsGET = this._DummyMapSAVE.ItemDefinitionsGET
    save.MonsterDefinitionsGET = this._DummyMapSAVE.MonsterDefinitionsGET
    save.DialogueDefGET = this._DummyMapSAVE.DialogueDefGET
    save.ChatBubbleActors = this._DummyMapSAVE.ChatBubbleActors
    CustomLists = this._DummyMapSAVE.CustomLists
    cache.DNSM = this._DummyMapSAVE.DNSM
    CustomMaps = this._DummyMapSAVE.CustomMaps
    performETCaction("MonsterRespawnTimeReset")
    cache.DNSM = this._DummyMapSAVE.DummyNumbersStatManager
    save.DamagePixels = this._DummyMapSAVE.DamagePixels
    save.dummyActor = this._DummyMapSAVE.dummyActor
    save.OtherPlayers = this._DummyMapSAVE.OtherPlayers
    save.OriginPixelActor = this._DummyMapSAVE.OriginPixelActor
    save.PixelHelperActor = this._DummyMapSAVE.PixelHelperActor
    save.Player = this._DummyMapSAVE.Player
    save.MapMonstersList = this._DummyMapSAVE.MapMonstersList
    save.ItemGetPixelQueue = this._DummyMapSAVE.ItemGetPixelQueue
    save.PlayerImgInst = this._DummyMapSAVE.PlayerImgInst
    save.DummyListDMGpixel = this._DummyMapSAVE.DummyListDMGpixel
    save.DummyList = this._DummyMapSAVE.DummyList
    save.DummyList2 = this._DummyMapSAVE.DummyList2
    save.DummyList3 = this._DummyMapSAVE.DummyList3
```

**Uses:** `add_new_player_to_database`, `performETCaction`, `push`  
**Reads:** `ChatBubbleActors`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DamagePixels`, `DialogueDefGET`, `DummyList`, `DummyList2`, `DummyList3`, `DummyListDMGpixel`, `DummyNumber3`, `DummyNumbersStatManager`, `DummyText2`, `ItemDefinitionsGET`, `ItemGetPixelQueue`, `MapMonstersList`, `MonsterDefinitionsGET`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `Player`, `PlayerImgInst`, `UserInfo`, `dummyActor`  

### _customEvent_PostOfficeIMG

**Tables:** `PostOffUpgradeInfo[*][*]`

```python
if "a" in this._TRIGGERtext:
    for index in range(8):
        this._DummyNumber = index + 2
        if this._DummyNumber in (0, 6, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20):
            if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)])
                this._UIinventoryOn6[floor(this._DummyNumber)] = 0
        else:
            for index2 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                if this._UIinventoryOn6[floor(this._DummyNumber)][index2] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)][index2])
                    this._UIinventoryOn6[floor(this._DummyNumber)][index2] = 0
if "b" in this._TRIGGERtext:
    for index3 in range(11):
        this._DummyNumber = index3 + 10
        if this._DummyNumber in (0, 6, 9, 10, 11, 12, 13, 15, 16, 17, 18, 19, 20):
            if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
                removeImage(this._UIinventory6[floor(this._DummyNumber)])
                this._UIinventoryOn6[floor(this._DummyNumber)] = 0
        else:
            for index4 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                if this._UIinventoryOn6[floor(this._DummyNumber)][index4] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)][index4])
                    this._UIinventoryOn6[floor(this._DummyNumber)][index4] = 0
if "c" in this._TRIGGERtext:
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 0:
        attachImageToActor(this._UIinventory6[6], this.actor, floor(198
          + this._GenINFO[0]), floor(424
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[6] = 1
    if this._UIinventoryOn6[floor(this._DummyNumber)] == 0:
        attachImageToActor(this._UIinventory6[9], this.actor, floor(705
          + this._GenINFO[0]), floor(421
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[9] = 1
    for t in range(len(this._UIinventoryOn6[4])):
        if this._UIinventoryOn6[4][t] == 1:
            removeImage(this._UIinventory6[4][t])
            this._UIinventoryOn6[4][t] = 0
    this._DummyList = []
    if this._GenINFO[8] >= this._GenINFO[7][floor(3 * this._GenINFO[1])]:
        this._DummyList.push(addImgInst("UIclipHeader" + 3 * this._GenINFO[1] + ".png"))
    else:
        this._DummyList.push(addImgInst("UIuzz.png"))
    if this._GenINFO[8] >= this._GenINFO[7][floor(1 + 3 * this._GenINFO[1])]:
        this._DummyList.push(addImgInst("UIclipHeader"
          + (1 + 3 * this._GenINFO[1])
          + ".png"))
    else:
        this._DummyList.push(addImgInst("UIuzz.png"))
    if this._GenINFO[8] >= this._GenINFO[7][floor(2 + 3 * this._GenINFO[1])]:
        this._DummyList.push(addImgInst("UIclipHeader"
          + (2 + 3 * this._GenINFO[1])
          + ".png"))
    else:
        this._DummyList.push(addImgInst("UIuzz.png"))
    this._UIinventory6[4] = this._DummyList
    for t in range(3):
        attachImageToActor(this._UIinventory6[2][t], this.actor, floor(197
          + this._GenINFO[0] + 198 * t), floor(89
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[2][t] = 1
        attachImageToActor(this._UIinventory6[3][t], this.actor, floor(207
          + this._GenINFO[0] + 198 * t), floor(135
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[3][t] = 1
        attachImageToActor(this._UIinventory6[4][t], this.actor, floor(203
          + this._GenINFO[0] + 198 * t), floor(109
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[4][t] = 1
        if this._UIinventoryOn6[5][t] == 1:
            removeImage(this._UIinventory6[5][t])
        this._GenINFO[16] = 0
        if save.PostOfficeInfo[0][floor(t + 3 * this._GenINFO[1])][2] == 0:
            this._DummyNumber = t + 3 * this._GenINFO[1]
            this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyNumber)][4])
            this._DummyNumber3 = ceil(
                save.PostOfficeInfo[2][floor(this._DummyNumber)][5]
                / MaxCapacity(str(save.ItemDefinitionsGET[this._DummyText].typeGen))
            )
            this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyNumber)][6])
            if "Blank" != this._DummyText:
                this._DummyNumber3 += ceil(
                    save.PostOfficeInfo[2][floor(this._DummyNumber)][7]
                    / MaxCapacity(str(save.ItemDefinitionsGET[this._DummyText].typeGen))
                )
            if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Blank >= this._DummyNumber3:
                s = this._ItemsAndStorageOWNED
                this._DummyNumber = s[str(save.PostOfficeInfo[0][floor(t
                  + 3 * this._GenINFO[1])][0])]
                this._DummyNumber2 = save.PostOfficeInfo[0][floor(t
                  + 3 * this._GenINFO[1])][1]
                this._UIinventory6[5][t] = if this._DummyNumber >= this._DummyNumber2
                    then addImgInst("UIclipSign1.png")
                    else addImgInst("UIclipSign3.png")
            else:
                this._UIinventory6[5][t] = addImgInst("UIclipSign7.png")
                this._GenINFO[16] = 1
        else:
            this._UIinventory6[5][t] = addImgInst("UIclipSign2.png")
        if this._GenINFO[11] != -1
            and (this._GenINFO[11] != 1 or this._GenINFO[16] != 1 and save.PostOfficeInfo[0][floor(t + 3 * this._GenINFO[1])][2] != 1):
            this._UIinventory6[5][t] = addImgInst("UIclipSign"
              + round(this._GenINFO[11] + 5)
              + ".png")
        attachImageToActor(this._UIinventory6[5][t], this.actor, floor(207
          + this._GenINFO[0] + 198 * t), floor(375
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[5][t] = 1
        if this._UIinventoryOn6[7][t] == 1:
            removeImage(this._UIinventory6[7][t])
        if save.PostOfficeInfo[0][floor(t + 3 * this._GenINFO[1])][2] == -1:
            this._UIinventory6[7][t] = addImgInst("Blank.png")
        else:
            this._UIinventory6[7][t] = addImgInst(save.PostOfficeInfo[0][floor(t
              + 3 * this._GenINFO[1])][0]
              + ".png")
        attachImageToActor(this._UIinventory6[7][t], this.actor, floor(210
          + this._GenINFO[0] + 198 * t), floor(181
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[7][t] = 1
        this._DummyNumber2 = t
        for s in range(2):
            if this._UIinventoryOn6[8][floor(2 * this._DummyNumber2 + s)] == 1:
                removeImage(this._UIinventory6[8][floor(2 * this._DummyNumber2 + s)])
            this._UIinventory6[8][floor(2
              * this._DummyNumber2 + s)] = addImgInst(save.PostOfficeInfo[2][floor(this._DummyNumber2
              + 3 * this._GenINFO[1])][4
              + 2 * s] + "_x1.png")
            attachImageToActor(this._UIinventory6[8][floor(2
              * this._DummyNumber2 + s)], this.actor, floor(272
              + this._GenINFO[0] + (49 * (2 * this._DummyNumber2 + s - 2 * floor((2 * this._DummyNumber2 + s) / 2))
              + 198 * floor((2 * this._DummyNumber2 + s) / 2))), floor(305
              + this._GenINFO[6]), 1)
            this._UIinventoryOn6[8][floor(2 * this._DummyNumber2 + s)] = 1
        if this._GenINFO[8] < this._GenINFO[7][floor(t + 3 * this._GenINFO[1])]
            and this._UIinventoryOn6[4][t] == 1:
            removeImage(this._UIinventory6[4][t])
            attachImageToActor(this._UIinventory6[4][t], this.actor, floor(203
              + this._GenINFO[0] + 198 * t), floor(109
              + this._GenINFO[6]), 1)
if "d" in this._TRIGGERtext:
    attachImageToActor(this._UIinventory6[17], this.actor, floor(602
      + this._GenINFO[0]), floor(89
      + this._GenINFO[6]), 1)
    this._UIinventoryOn6[17] = 1
    if this._UIinventoryOn6[11] == 1:
        removeImage(this._UIinventory6[11])
        this._UIinventoryOn6[11] = 0
    this._UIinventory6[11] = if this._GenINFO[3] == -1
        then addImgInst("UIorderFormB.png")
        else addImgInst("UIorderFormC.png")
    if this._UIinventoryOn6[10] == 1:
        removeImage(this._UIinventory6[10])
        this._UIinventoryOn6[10] = 0
    this._UIinventory6[10] = if this._GenINFO[5] == 1
        then addImgInst("UIpost3.png")
        else addImgInst("UIpost2.png")
    if this._UIinventoryOn6[10] == 0:
        attachImageToActor(this._UIinventory6[10], this.actor, floor(191
          + this._GenINFO[0]), floor(91
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[10] = 1
    if this._UIinventoryOn6[11] == 0:
        attachImageToActor(this._UIinventory6[11], this.actor, floor(608
          + this._GenINFO[0]), floor(134
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[11] = 1
    if this._UIinventoryOn6[12] == 1:
        removeImage(this._UIinventory6[12])
        this._UIinventoryOn6[12] = 0
    this._UIinventory6[12] = addImgInst("UIclipHeader"
      + (this._GenINFO[5] + 100) + ".png")
    attachImageToActor(this._UIinventory6[12], this.actor, floor(608
      + this._GenINFO[0]), floor(109
      + this._GenINFO[6]), 1)
    this._UIinventoryOn6[12] = 1
    for t in range(12):
        attachImageToActor(this._UIinventory6[14][floor(t
          + 12 * this._GenINFO[5])], this.actor, floor(200
          + this._GenINFO[0] + 100 * (t - 4 * floor(t / 4))), floor(105
          + this._GenINFO[6] + 107 * floor(t / 4)), 1)
        this._UIinventoryOn6[14][floor(t + 12 * this._GenINFO[5])] = 1
    this._UIinventory6[16] = addImgInst("UIclipSelect" + this._GenINFO[5] + ".png")
    attachImageToActor(this._UIinventory6[16], this.actor, floor(197
      + this._GenINFO[0]), floor(102
      + this._GenINFO[6]), 1)
    this._DummyNumber3 = 1
    this._UIinventoryOn6[16] = 1
    if this._GenINFO[3] != -1:
        for index5 in range(3):
            if not (save.PostOfficeInfo[3][floor(this._GenINFO[3])][0] > CustomLists.PostOffUpgradeInfo[floor(this._GenINFO[3])][index5 + 13]):
                this._DummyNumber3 = round(index5 + 1)
                break
    this._UIinventory6[19] = addImgInst("UIboxbarBG" + this._DummyNumber3 + ".png")
    attachImageToActor(this._UIinventory6[19], this.actor, floor(621
      + this._GenINFO[0]), floor(170
      + this._GenINFO[6]), 1)
    this._UIinventoryOn6[19] = 1
    this._UIinventory6[20] = addImgInst("UIboxbar" + this._DummyNumber3 + ".png")
    attachImageToActor(this._UIinventory6[20], this.actor, floor(644
      + this._GenINFO[0]), floor(184
      + this._GenINFO[6]), 1)
    AdjustImgInst("width", this._UIinventory6[20], 100
      * round(this._GenINFO[14][0] / this._GenINFO[14][1] * 121))
    this._UIinventoryOn6[20] = 1
    this._DummyNumber = this._GenINFO[3]
    if this._DummyNumber != -1:
        setXForImage(this._UIinventory6[16], round(197
          + this._GenINFO[0] + 100 * (this._DummyNumber
          - 4 * floor(this._DummyNumber / 4))))
        setYForImage(this._UIinventory6[16], round(102
          + this._GenINFO[6] + 107 * round(floor(this._DummyNumber / 4)
          - 3 * floor(this._DummyNumber / 12))))
        this._UIinventory6[16].set_alpha(1)
        this._UIinventory6[19].set_alpha(1)
        this._UIinventory6[20].set_alpha(1)
    else:
        this._UIinventory6[16].set_alpha(0)
        this._UIinventory6[19].set_alpha(0)
        this._UIinventory6[20].set_alpha(0)
    attachImageToActor(this._UIinventory6[18], this.actor, floor(653
      + this._GenINFO[0]), floor(421
      + this._GenINFO[6]), 1)
    this._UIinventoryOn6[18] = 1
    this._TRIGGERtext = "e"
    this._customEvent_PostOfficeIMG()
if "e" in this._TRIGGERtext:
    if this._UIinventoryOn6[15] == 1:
        removeImage(this._UIinventory6[15])
        this._UIinventoryOn6[15] = 0
    if this._GenINFO[3] != -1:
        if this._GenINFO[9] == 1:
            this._DummyNumber2 = 0
            this._DummyNumber = 0
        elif this._GenINFO[9] == 5:
            this._DummyNumber = 79
            this._DummyNumber2 = 0
        elif this._GenINFO[9] == 25:
            this._DummyNumber = 0
            this._DummyNumber2 = 31
        elif this._GenINFO[9] == 100:
            this._DummyNumber = 79
            this._DummyNumber2 = 31
        attachImageToActor(this._UIinventory6[15], this.actor, floor(664
          + this._GenINFO[0] + this._DummyNumber), floor(313
          + this._GenINFO[6] + this._DummyNumber2), 1)
        this._UIinventoryOn6[15] = 1
        if this._UIinventoryOn6[13] == 1:
            removeImage(this._UIinventory6[13])
            this._UIinventoryOn6[13] = 0
        if PostOfficeINFO("AvailablePoints", 0, "a") >= this._GenINFO[9]:
            this._UIinventory6[13] = addImgInst("UIclipSign1.png")
        else:
            this._UIinventory6[13] = addImgInst("UIclipSign4.png")
        attachImageToActor(this._UIinventory6[13], this.actor, floor(612
          + this._GenINFO[0]), floor(375
          + this._GenINFO[6]), 1)
        this._UIinventoryOn6[13] = 1
elif "y" in this._TRIGGERtext:
    this._GenINFO[8] = 0
    for t in range(len(save.PostOfficeInfo[1])):
        this._GenINFO[8] += save.PostOfficeInfo[1][t][0]
    for t in range(floor(this._GenINFO[7])):
        if this._GenINFO[8] < this._GenINFO[7][t]:
            save.PostOfficeInfo[0][t][2] = -1
        elif save.PostOfficeInfo[0][t][2] == -1:
            save.PostOfficeInfo[0][t][2] = 0
            OfficeboxOrders("Change", t)
            this._TRIGGERtext = "ac"
            this._customEvent_PostOfficeIMG()
elif "z" in this._TRIGGERtext:
    save.PixelHelperActor[0].shout("_customEvent_CountInventory")
    this._ItemsAndStorageOWNED = new StringMap()
    this._JustStorageOWNED = new StringMap()
    e = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap
    e = keys(e)
    i = len(e)
    t = 0
    while t < i:
        temp = e[t++]
        s = this._ItemsAndStorageOWNED
        s[str(temp)] = save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap[str(temp)]
    for t in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
        s = this._ItemsAndStorageOWNED
        r = str(save.ChestOrder[t])
        if r in s:
            temp = this._ItemsAndStorageOWNED
            m = str(save.ChestOrder[t])
            s = this._ItemsAndStorageOWNED
            o = str(save.ChestOrder[t])
            temp[m] = s[o] + save.ChestQuantity[t]
            temp = this._JustStorageOWNED
            m = str(save.ChestOrder[t])
            s = this._JustStorageOWNED
            r = s[str(save.ChestOrder[t])] + save.ChestQuantity[t]
            temp[m] = r
        else:
            s = this._ItemsAndStorageOWNED
            o = str(save.ChestOrder[t])
            s[o] = save.ChestQuantity[t]
            s = this._JustStorageOWNED
            o = str(save.ChestOrder[t])
            s[o] = save.ChestQuantity[t]
    for t in range(4):
        s = this._ItemsAndStorageOWNED
        r = "Liquid" + round(t + 1)
        s[r] = save.CauldronInfo[6][t]
        temp = this._JustStorageOWNED
        m = "Liquid" + round(t + 1)
        temp[m] = save.CauldronInfo[6][t]
    for t in range(8):
        s = this._ItemsAndStorageOWNED
        r = str(save.Refinery[1][t])
        temp = this._ItemsAndStorageOWNED
        o = temp[str(save.Refinery[1][t])] + save.Refinery[2][t]
        s[r] = o
        s = this._JustStorageOWNED
        o = str(save.Refinery[1][t])
        temp = this._JustStorageOWNED
        r = temp[str(save.Refinery[1][t])] + save.Refinery[2][t]
        s[o] = r
    for t in range(len(save.Meals[2])):
        s = this._ItemsAndStorageOWNED
        s["Meal" + t] = save.Meals[2][t]
        temp = this._JustStorageOWNED
        temp["Meal" + t] = save.Meals[2][t]
    for t in range(len(save.Meals[3])):
        s = this._ItemsAndStorageOWNED
        s["Spice" + t] = max(0, save.Meals[3][t])
        temp = this._JustStorageOWNED
        temp["Spice" + t] = max(0, save.Meals[3][t])
    s = this._JustStorageOWNED
    s.SailTr1 = max(0, save.Sailing[1][1])
    s = this._ItemsAndStorageOWNED
    s.SailTr1 = max(0, save.Sailing[1][1])
    s = this._JustStorageOWNED
    s.SailTr9 = max(0, save.Sailing[1][9])
    s = this._ItemsAndStorageOWNED
    s.SailTr9 = max(0, save.Sailing[1][9])
    s = this._JustStorageOWNED
    s.SailTr11 = max(0, save.Sailing[1][11])
    s = this._ItemsAndStorageOWNED
    s.SailTr11 = max(0, save.Sailing[1][11])
    s = this._JustStorageOWNED
    s.SailTr13 = max(0, save.Sailing[1][13])
    s = this._ItemsAndStorageOWNED
    s.SailTr13 = max(0, save.Sailing[1][13])
    s = this._JustStorageOWNED
    s.SailTr20 = max(0, save.Sailing[1][20])
    s = this._ItemsAndStorageOWNED
    s.SailTr20 = max(0, save.Sailing[1][20])
    s = this._JustStorageOWNED
    s.SailTr24 = max(0, save.Sailing[1][24])
    s = this._ItemsAndStorageOWNED
    s.SailTr24 = max(0, save.Sailing[1][24])
    s = this._JustStorageOWNED
    s.SailTr28 = max(0, save.Sailing[1][28])
    s = this._ItemsAndStorageOWNED
    s.SailTr28 = max(0, save.Sailing[1][28])
    s = this._JustStorageOWNED
    s.Bits = max(0, save.Gaming[0])
    s = this._ItemsAndStorageOWNED
    s.Bits = max(0, save.Gaming[0])
    s = this._JustStorageOWNED
    s.W6item0 = max(0, save.Ninja[102][1])
    s = this._ItemsAndStorageOWNED
    s.W6item0 = max(0, save.Ninja[102][1])
    s = this._JustStorageOWNED
    s.W6item1 = max(0, save.FarmCrop[4])
    s = this._ItemsAndStorageOWNED
    s.W6item1 = max(0, save.FarmCrop[4])
    s = this._JustStorageOWNED
    s.W6item2 = max(0, save.FarmCrop[30])
    s = this._ItemsAndStorageOWNED
    s.W6item2 = max(0, save.FarmCrop[30])
    s = this._JustStorageOWNED
    s.W6item3 = max(0, save.FarmCrop[46])
    s = this._ItemsAndStorageOWNED
    s.W6item3 = max(0, save.FarmCrop[46])
    s = this._JustStorageOWNED
    s.W6item4 = max(0, save.FarmCrop[72])
    s = this._ItemsAndStorageOWNED
    s.W6item4 = max(0, save.FarmCrop[72])
    s = this._JustStorageOWNED
    s.W6item5 = max(0, save.FarmCrop[99])
    s = this._ItemsAndStorageOWNED
    s.W6item5 = max(0, save.FarmCrop[99])
    for t in range(5):
        s = this._JustStorageOWNED
        r = "W6item" + round(6 + t)
        s[r] = max(0, save.Summon[2][t])
        temp = this._ItemsAndStorageOWNED
        m = "W6item" + round(6 + t)
        temp[m] = max(0, save.Summon[2][t])
    for t in range(len(save.Spelunk[19])):
        s = this._ItemsAndStorageOWNED
        s["W7item" + t] = max(0, save.Spelunk[19][t])
        temp = this._JustStorageOWNED
        temp["W7item" + t] = max(0, save.Spelunk[19][t])
```

**Uses:** `AdjustImgInst`, `MaxCapacity`, `OfficeboxOrders`, `PostOfficeINFO`, `_customEvent_PostOfficeIMG`, `addImgInst`, `push`, `set_alpha`, `shout`  
**Reads:** `CauldronInfo`, `ChestOrder`, `ChestQuantity`, `CustomLists`, `FarmCrop`, `Gaming`, `ItemDefinitionsGET`, `Meals`, `Ninja`, `PixelHelperActor`, `PostOfficeInfo`, `Refinery`, `Sailing`, `Spelunk`, `Summon`  

### _customEvent_decant

**Tables:** `AlchemyCoords[*][*][0]`, `AlchemyCoords[*][*][1]`

```python
if "BUBBLE BOOSTING" == this._TRIGGERtext2:
    this._TRIGGERtext2 = "nonn"
    this._DummyNumber = round(this._GenINFO[20] - 20)
    if save.CauldronInfo[5][floor(this._DummyNumber)] >= CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0):
        if this._GenINFO[44] == 0:
            save.CauldronInfo[5][floor(this._DummyNumber)] -= CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0)
            if CauldronStats("PctChanceNewBubble", this._DummyNumber, 0, 0) > randomFloatBetween(0, 100):
                save.CauldronInfo[floor(this._DummyNumber)][floor(CauldronStats("NumBubblesUnlocked", this._DummyNumber, 0, 0))] = 1
                this._TRIGGERtext = "h"
                this._customEvent_ChangeAlchemy()
                this._DummyNumber = round(this._GenINFO[20] - 20)
                this._TRIGGERtext = "j" + this._DummyNumber
                this._DummyText = if this._DummyNumber == 0 then "O" else if this._DummyNumber == 0 then "G" else if this._DummyNumber == 0 then "P" else "Y"
                this._customEvent_ChangeAlchemy()
                this._DummyList = []
                this._DummyNumber = round(this._GenINFO[20] - 20)
                if CauldronStats("NumBubblesUnlocked", this._DummyNumber, 0, 0) - 1 >= 5 * save.CauldronInfo[7][floor(this._DummyNumber)]
                    and CauldronStats("NumBubblesUnlocked", this._DummyNumber, 0, 0) - 1 < 5 * (1 + save.CauldronInfo[7][floor(this._DummyNumber)]):
                    this._DummyList.push(
                        15
                        + CustomLists.AlchemyCoords[floor(this._DummyNumber)][floor(CauldronStats("NumBubblesUnlocked", this._DummyNumber, 0, 0)
                          - 1)][0]
                    )
                    this._DummyList.push(
                        15
                        + CustomLists.AlchemyCoords[floor(this._DummyNumber)][floor(CauldronStats("NumBubblesUnlocked", this._DummyNumber, 0, 0)
                          - 1)][1]
                    )
                    for index in range(7):
                        if index < 4:
                            save.PopupType = 10
                            save.DummyNumber = 0
                            index *= randomInt(80, 100)
                            save.DummyNumber4 = index
                        else:
                            save.PopupType = 10
                            save.DummyNumber = 1
                            n = Engine.engine
                            index *= randomInt(90, 120)
                            save.DummyNumber4 = index
                        createRecycledActor(
                            getActorType(40), 0, 0, 0
                        )
            else:
                save.PopupType = 11
                save.DummyNumber = 0
                save.DummyText2 = "SF2"
                save.DummyNumber4 = 1
                createRecycledActor(
                    getActorType(40), this._GenINFO[32][0]
                      + 223, this._GenINFO[32][1]
                      + 125, 0
                )
                getLastCreatedActor().moveBy(
                    0, -30, 1.2, Easing.quadOut
                )
            this._GenINFO[90] = 1
        elif this._GenINFO[51] != -1
            and save.CauldronInfo[8][floor(this._DummyNumber)][floor(this._GenINFO[51])][1] < 170:
            save.CauldronInfo[5][floor(this._DummyNumber)] -= CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0)
            save.CauldronInfo[8][floor(this._DummyNumber)][floor(this._GenINFO[51])][0] += CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0)
            this._GenINFO[53][0] = this._DummyNumber
            this._GenINFO[53][1] = this._GenINFO[51]
            e = 0
            while e < 25:
                e += 1
                if save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][0] >= CauldronStats("CauldronLvsBrewREQ", this._GenINFO[53][0], this._GenINFO[51], 0):
                    save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][0] -= CauldronStats("CauldronLvsBrewREQ", this._GenINFO[53][0], this._GenINFO[51], 0)
                    this._GenINFO[61] = CauldronStats("CauldronLvsBrewBonus", this._GenINFO[53][0], 3, 0)
                    if (this._GenINFO[61] - 100 * floor(this._GenINFO[61] / 100)) / 100 > randomFloat():
                        this._GenINFO[60] = floor(this._GenINFO[61] / 100) + 2
                    else:
                        this._GenINFO[60] = floor(this._GenINFO[61] / 100) + 1
                    save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][1] = min(170, this._GenINFO[60]
                      + save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][1])
                    save.PopupType = 5
                    save.DummyNumber = this._GenINFO[60]
                    this._GenINFO[53][2] = this._GenINFO[32][0]
                      + -23 + 113 * (this._GenINFO[53][1]
                      - 2 * floor(this._GenINFO[53][1] / 2))
                    this._GenINFO[53][3] = this._GenINFO[32][1]
                      + 98 + 43 * floor(this._GenINFO[53][1] / 2)
                    createRecycledActor(
                        getActorType(40), randomInt(floor(this._GenINFO[53][2]), floor(this._GenINFO[53][2]
                          + 90)), randomInt(floor(this._GenINFO[53][3]), floor(this._GenINFO[53][3]
                          + 20)), 0
                    )
        this._DummyNumber = round(this._GenINFO[20] - 20)
        if save.CauldronInfo[5][floor(this._DummyNumber)] >= CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0):
            if this._GenINFO[51] == -1:
                setFilterForImage(
                    this._UIinventory6[35],
                    createSaturationFilter(0)
                )
            else:
                clearFiltersForImage(this._UIinventory6[35])
        else:
            setFilterForImage(
                this._UIinventory6[35],
                createSaturationFilter(0)
            )
else:
    this._DummyNumber = round(this._GenINFO[20] - 33)
    if save.CauldronInfo[6][floor(this._DummyNumber)] >= 1:
        if this._GenINFO[57] != -1:
            save.CauldronInfo[6][floor(this._DummyNumber)] -= 1
            save.CauldronInfo[8][floor(this._DummyNumber
              + 4)][floor(this._GenINFO[57])][0] += 1
            this._GenINFO[53][0] = this._DummyNumber + 4
            this._GenINFO[53][1] = this._GenINFO[57]
            e = 0
            while e < 25:
                e += 1
                if save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][0] >= CauldronStats("CauldronLvsBrewREQ", this._GenINFO[53][0], this._GenINFO[57], 0):
                    save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][0] -= CauldronStats("CauldronLvsBrewREQ", this._GenINFO[53][0], this._GenINFO[57], 0)
                    save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][1] = 1
                      + save.CauldronInfo[8][floor(this._GenINFO[53][0])][floor(this._GenINFO[53][1])][1]
                    save.PopupType = 5
                    save.DummyNumber = 1
                    this._GenINFO[53][2] = this._GenINFO[32][0]
                      + -23 + 113 * (this._GenINFO[53][1]
                      - 2 * floor(this._GenINFO[53][1] / 2))
                    this._GenINFO[53][3] = this._GenINFO[32][1]
                      + 98 + 43 * floor(this._GenINFO[53][1] / 2)
                    createRecycledActor(
                        getActorType(40), randomInt(floor(this._GenINFO[53][2]), floor(this._GenINFO[53][2]
                          + 90)), randomInt(floor(this._GenINFO[53][3]), floor(this._GenINFO[53][3]
                          + 20)), 0
                    )
            this._TRIGGERtext = "z"
            this._customEvent_PostOfficeIMG()
        if save.CauldronInfo[6][floor(this._DummyNumber)] >= 1:
            if this._GenINFO[57] == -1:
                setFilterForImage(
                    this._UIinventory6[35],
                    createSaturationFilter(0)
                )
            else:
                clearFiltersForImage(this._UIinventory6[35])
        else:
            setFilterForImage(
                this._UIinventory6[35],
                createSaturationFilter(0)
            )
```

**Uses:** `CauldronStats`, `_customEvent_ChangeAlchemy`, `_customEvent_PostOfficeIMG`, `moveBy`, `push`  
**Reads:** `CauldronInfo`, `CustomLists`, `DummyNumber`, `DummyNumber4`, `DummyText2`, `PopupType`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CoinStrings[*]`, `PostOffUpgradeInfo[*]`, `PostOffUpgradeInfo[*][*]`, `PostOffUpgradeInfo[*][0]`, `PostOffUpgradeInfo[*][12]`, `PostOffUpgradeInfo[*][13]`, `PostOffUpgradeInfo[*][14]`, `PostOffUpgradeInfo[*][4]`, `PostOffUpgradeInfo[*][8]`

```python
PostOfficeInfo_entry2 = save.PostOfficeInfo[3][floor(this._GenINFO[3]
  + 0 * this._GenINFO[5])][0]
PostOfficeInfo_entry = save.PostOfficeInfo[1][floor(this._DummyRepeatIndex
  + 3 * this._GenINFO[1])][1]
if this.wrapper.enabled and save.MenuType2 == 20 and this._UIinventoryOn6[0] == 1:
    if this._GenINFO[1] != 5 and this._GenINFO[1] != 6:
        for i in range(3):
            this._DummyRepeatIndex = i
            if this._GenINFO[8] >= this._GenINFO[7][floor(this._DummyRepeatIndex + 3 * this._GenINFO[1])]:
                graphics.setFont(getFont(33))
                i = save.ItemDefinitionsGET
                this._DummyText = StringTools.replace(str(i[str(save.PostOfficeInfo[0][floor(this._DummyRepeatIndex + 3 * this._GenINFO[1])][0])].displayName), "|", "temp")
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
                graphics.drawString(
                    this._DummyText,
                    round(290 + 198 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[0]), 157
                      + this._GenINFO[6]
                )
                graphics.setFont(getFont(33))
                this._DummyText = str(save.PostOfficeInfo[1][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][0])
                graphics.drawString(
                    this._DummyText,
                    round(327 + 198 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[0]), 198
                      + this._GenINFO[6]
                )
                if PostOfficeInfo_entry % 5 == 0 and PostOfficeInfo_entry != 0:
                    graphics.setFont(getFont(151))
                else:
                    graphics.setFont(getFont(33))
                this._DummyText = str(max(0, PostOfficeInfo_entry))
                graphics.drawString(
                    this._DummyText,
                    round(327 + 198 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[0]), 236
                      + this._GenINFO[6]
                )
                this._DummyNumber2 = round(327
                  + 198 * this._DummyRepeatIndex
                  + graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[0])
                this._DummyNumber = save.PostOfficeInfo[1][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][2]
                if this._DummyNumber > 0:
                    this._DummyText = if this._DummyNumber >= 7 then "c" else if this._DummyNumber >= 3 then "b" else "a"
                    graphics.setFont(getFont(106))
                    graphics.drawString(this._DummyText, round(this._DummyNumber2
                      + 2), 232 + this._GenINFO[6])
                    graphics.setFont(getFont(80))
                    this._DummyText = str(this._DummyNumber)
                    graphics.drawString(this._DummyText, round(this._DummyNumber2
                      + 17), 241 + this._GenINFO[6])
                if PostOfficeInfo_entry < -2:
                    graphics.setFont(getFont(318))
                    graphics.drawString("e", round(this._DummyNumber2 + -46), 219
                      + this._GenINFO[6])
                i = this._ItemsAndStorageOWNED
                this._DummyNumber = i[str(save.PostOfficeInfo[0][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][0])]
                this._DummyNumber2 = save.PostOfficeInfo[0][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][1]
                this._DummyText = NotateNumber(this._DummyNumber, "Big")
                  + "]" + NotateNumber(this._DummyNumber2, str(this._DummyNumber2))
                if this._DummyNumber < this._DummyNumber2:
                    graphics.setFont(getFont(74))
                else:
                    graphics.setFont(getFont(151))
                if save.PostOfficeInfo[0][floor(this._DummyRepeatIndex + 3 * this._GenINFO[1])][2] == 1:
                    graphics.setFont(getFont(33))
                    this._DummyText = "REWARDS_CLAIMED"
                graphics.drawString(
                    this._DummyText,
                    round(289 + 198 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[0]), 273
                      + this._GenINFO[6]
                )
                graphics.setFont(getFont(106))
                graphics.drawString("A", round(216
                  + 198 * this._DummyRepeatIndex
                  + this._GenINFO[0]), 320 + this._GenINFO[6])
                graphics.setFont(getFont(33))
                this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][1])
                graphics.drawString(this._DummyText, round(235
                  + 198 * this._DummyRepeatIndex
                  + this._GenINFO[0]), 330 + this._GenINFO[6])
                if save.PostOfficeInfo[2][floor(this._DummyRepeatIndex + 3 * this._GenINFO[1])][0] > 0:
                    graphics.setFont(getFont(151))
                    graphics.drawString(
                        "+"
                        + round(save.PostOfficeInfo[2][floor(this._DummyRepeatIndex
                          + 3 * this._GenINFO[1])][0]), round(235
                          + 198 * this._DummyRepeatIndex
                          + this._GenINFO[0] + getFont(33).getTextWidth(this._DummyText)
                          / Engine.SCALE), 330 + this._GenINFO[6]
                    )
                graphics.setFont(getFont(33))
                this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][5])
                if this._DummyText != 0:
                    graphics.drawString(
                        this._DummyText,
                        round(this._UIinventory6[8][floor(2
                          * this._DummyRepeatIndex)].get_x()
                          / Engine.SCALE + 26), 330
                          + this._GenINFO[6]
                    )
                this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][7])
                if this._DummyText != 0:
                    graphics.drawString(
                        this._DummyText,
                        round(this._UIinventory6[8][floor(1
                          + 2 * this._DummyRepeatIndex)].get_x()
                          / Engine.SCALE + 26), 330
                          + this._GenINFO[6]
                    )
                i = Engine.engine
                save.DummyNumber = save.PostOfficeInfo[2][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[1])][3]
                save.DummyNumber2 = 0
                for s in range(5):
                    if not (save.DummyNumber >= pow(100, s)):
                        break
                    i = Engine.engine
                    save.DummyNumber2 += 1
                for s in range(floor(save.DummyNumber2)):
                    graphics.drawString(
                        str(CustomLists.CoinStrings[s]), 216
                          + 198 * this._DummyRepeatIndex
                          + this._GenINFO[0]
                        + 30 * (save.DummyNumber2 - (s + 1)), 346 + this._GenINFO[6]
                    )
                    if len(str(save.DummyNumber)) - (2 + 2 * s) >= 0:
                        if "0" != str(save.DummyNumber).charAt(len(str(save.DummyNumber)) - (2 + 2 * s)):
                            save.DummyText = str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (2 + 2 * s)) + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (1 + 2 * s))
                        else:
                            r = Engine.engine
                            save.DummyText = "@@"
                              + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                              - (1 + 2 * s))
                    else:
                        r = Engine.engine
                        save.DummyText = "@@" + str(save.DummyNumber).charAt(len(str(save.DummyNumber))
                          - (1 + 2 * s))
                    graphics.drawString(
                        save.DummyText, 226 + 198
                          * this._DummyRepeatIndex
                          + this._GenINFO[0]
                        + 30 * (save.DummyNumber2 - (s + 1)), 346
                          + this._GenINFO[6] + 12
                    )
            else:
                graphics.setFont(getFont(33))
                this._DummyText = str(min(9999, round(this._GenINFO[7][floor(this._DummyRepeatIndex + 3 * this._GenINFO[1])]
                  - this._GenINFO[8])))
                graphics.drawString(
                    this._DummyText,
                    round(343 + 198 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[0]), 148
                      + this._GenINFO[6]
                )
        graphics.setFont(getFont(33))
        this._DummyText = str(round(save.CurrenciesOwned.SilverPens))
        this._DummyNumber = 42
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 438
        )
        save.CurrenciesOwned.GoldPens
        this._DummyText = "temp"
        this._DummyNumber = 569
        graphics.drawString(
            this._DummyText,
            round(this._DummyNumber - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 438
        )
        graphics.setFont(getFont(6))
        this._DummyText = if this._GenINFO[11] == 0 then "|" else if this._GenINFO[11] == 1 then "\\" else "temp"
        if "temp" != this._DummyText:
            graphics.drawString(this._DummyText, 186, 433)
        if this._GenINFO[11] == 0
            and (save.PostOfficeInfo[1][floor(3 * this._GenINFO[1])][2] > 4 or save.PostOfficeInfo[1][floor(1 + 3 * this._GenINFO[1])][2] > 4 or save.PostOfficeInfo[1][floor(2 + 3 * this._GenINFO[1])][2] > 4):
            graphics.setFont(getFont(74))
            this._DummyText = "!TAP_A_SHIELD_TO_RESET_SHIELDS._NO_IDEA_WHY_YOUD_WANT_TO..."
            graphics.drawString(
                this._DummyText,
                round(312 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 23
            )
    else:
        if this._GenINFO[3] == -1:
            this._DummyList = []
            this._DummyList.push(round(save.CurrenciesOwned.DeliveryBoxComplete))
            this._DummyList.push(round(save.CurrenciesOwned.DeliveryBoxStreak))
            this._DummyList.push(round(save.OptionsListAccount[347]))
            this._DummyList.push(0)
            this._DummyList.push(round(save.CurrenciesOwned.DeliveryBoxMisc))
            this._DummyList.push(round(this._DummyList[0]
              + (this._DummyList[1] + (this._DummyList[2] + (this._DummyList[3] + this._DummyList[4])))))
            graphics.setFont(getFont(169))
            for index in range(6):
                this._DummyText = str(this._DummyList[index])
                graphics.drawString(
                    this._DummyText,
                    round(757 + this._GenINFO[0]
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(266
                      + floor(index / 5) + this._GenINFO[6]
                      + 19 * index)
                )
        else:
            this._DummyList = CustomLists.PostOffUpgradeInfo[floor(this._GenINFO[3]
              + 0 * this._GenINFO[5])]
            t = 0
            while t < 5:
                i = t
                t += 1
                if i == 0:
                    graphics.setFont(getFont(169))
                    this._DummyText = str(this._DummyList[0])
                    this._DummyNumber = 693
                    this._DummyNumber2 = 157
                elif i == 1:
                    graphics.setFont(getFont(80))
                    for index2 in range(3):
                        if not (PostOfficeInfo_entry2 > this._DummyList[index2 + 13]):
                            this._DummyNumber3 = this._DummyList[index2 + 13]
                            break
                    this._DummyText = round(PostOfficeInfo_entry2)
                      + ("/" + round(this._DummyNumber3))
                    this._GenINFO[14][0] = round(PostOfficeInfo_entry2)
                    this._GenINFO[14][1] = round(this._DummyNumber3)
                    if this._GenINFO[14][0] != this._GenINFO[15]:
                        this._GenINFO[15] = this._GenINFO[14][0]
                        AdjustImgInst("width", this._UIinventory6[20], 100
                          * round(this._GenINFO[14][0] / this._GenINFO[14][1] * 121))
                    this._DummyNumber = 693
                    this._DummyNumber2 = 185
                else:
                    graphics.setFont(getFont(169))
                    this._DummyNumber3 = PostOfficeINFO("BonusAmount", this._GenINFO[3]
                      + 0 * this._GenINFO[5], str((i - 2)))
                    if this._DummyNumber3 < 10
                        and "decay" == this._DummyList[3 + 4 * (i - 2)]:
                        this._DummyNumber3 = round(100 * this._DummyNumber3) / 100
                    elif this._DummyNumber3 < 1
                        or "add" == this._DummyList[3 + 4 * (i - 2)]
                        and this._DummyList[2 + 4 * (i - 2)] < 1
                        and this._DummyNumber3 < 100
                        or this._DummyNumber3 < 25
                        and "decay" == this._DummyList[3 + 4 * (i - 2)]:
                        this._DummyNumber3 = round(10 * this._DummyNumber3) / 10
                    else:
                        this._DummyNumber3 = round(this._DummyNumber3)
                    this._DummyNumber = 613
                    this._DummyNumber2 = 218 + 20 * (i - 2)
                if i == 2:
                    this._DummyText = "+" + this._DummyNumber3 + this._DummyList[4]
                elif i == 3:
                    this._DummyNumber4 = 0
                    if PostOfficeInfo_entry2 >= this._DummyList[13]:
                        this._DummyNumber4 = 1
                    else:
                        n = save.PlayerDATABASE
                        n = keys(n)
                        s = len(n)
                        r = 0
                        while r < s:
                            temp = n[r++]
                            if save.PlayerDATABASE[str(temp)].PostOfficeInfo[floor(this._GenINFO[3] + 0 * this._GenINFO[5])][0] >= this._DummyList[13]:
                                this._DummyNumber4 = 1
                                break
                    this._DummyText = if this._DummyNumber4 == 1 then "+"
                      + this._DummyNumber3 + this._DummyList[8] else "+???????temp???temp?????"
                elif i == 4:
                    this._DummyNumber4 = 0
                    if PostOfficeInfo_entry2 >= this._DummyList[14]:
                        this._DummyNumber4 = 1
                    else:
                        n = save.PlayerDATABASE
                        n = keys(n)
                        s = len(n)
                        r = 0
                        while r < s:
                            temp = n[r++]
                            if save.PlayerDATABASE[str(temp)].PostOfficeInfo[floor(this._GenINFO[3] + 0 * this._GenINFO[5])][0] >= this._DummyList[14]:
                                this._DummyNumber4 = 1
                                break
                    this._DummyText = if this._DummyNumber4 == 1 then "+"
                      + this._DummyNumber3 + this._DummyList[12] else "+???????temp???temp?????"
                if i < 2:
                    graphics.drawString(
                        this._DummyText,
                        round(this._DummyNumber
                          + this._GenINFO[0] - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), round(this._DummyNumber2
                          + this._GenINFO[6])
                    )
                else:
                    graphics.drawString(this._DummyText, round(this._DummyNumber
                      + this._GenINFO[0]), round(this._DummyNumber2
                      + this._GenINFO[6]))
        this._DummyNumber = getFont(33).getTextWidth(str(PostOfficeINFO("AvailablePoints", 0, "a")))
          / Engine.SCALE + 26
        graphics.setFont(getFont(106))
        graphics.drawString("A", round(697
          + this._GenINFO[0] - this._DummyNumber
          / 2), 424 + this._GenINFO[6])
        graphics.setFont(getFont(33))
        graphics.drawString(
            str(PostOfficeINFO("AvailablePoints", 0, "a")), round(723
              + this._GenINFO[0] - this._DummyNumber
              / 2), 428 + this._GenINFO[6]
        )
```

**Uses:** `AdjustImgInst`, `LANGUAGEfont`, `Language`, `NotateNumber`, `PostOfficeINFO`, `charAt`, `drawString`, `getTextWidth`, `get_x`, `push`, `setFont`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyNumber2`, `DummyText`, `ItemDefinitionsGET`, `MenuType2`, `OptionsListAccount`, `PlayerDATABASE`, `PostOfficeInfo`  

### _event_2

**Tables:** `AlchemyDescription[5][*][*]`

```python
if this.wrapper.enabled and save.MenuType2 == 21 and this._UIinventoryOn6[21] == 1:
    if this._GenINFO[17] == 1
        and this._GenINFO[20] >= 24
        and this._GenINFO[20] <= 32
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 254, this._GenINFO[32][0] + 334, this._GenINFO[32][1] + 160, this._GenINFO[32][1] + 205) == 1:
        if save.OptionsListAccount[34] == 0:
            if this._GenINFO[42] == 1:
                this._DummyNumber3 = 1
                for t in range(4):
                    if this._UIinventoryOn6[36][t] == 1:
                        this._DummyNumber = this._ItemsAndStorageOWNED[str(CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
                          - 24 + 9 * this._GenINFO[97])][5
                          + t])]
                        this._DummyNumber2 = CauldronStats("CauldronCosts", 5, round(this._GenINFO[20]
                          - 24 + 9 * this._GenINFO[97]), t)
                        if this._DummyNumber < this._DummyNumber2:
                            this._DummyNumber3 = 0
                            break
                if this._DummyNumber3 == 1:
                    for index in range(4):
                        if "Blank" != CustomLists.AlchemyDescription[5][round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97])][5 + index]:
                            removeitems(
                                str(CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
                                  - 24 + 9 * this._GenINFO[97])][5
                                  + index]),
                                CauldronStats("CauldronCosts", 5, round(this._GenINFO[20]
                                  - 24 + 9 * this._GenINFO[97]), index), "InventoryStorage"
                            )
                    this._TRIGGERtext = "z"
                    this._customEvent_PostOfficeIMG()
                    this._TRIGGERtext = str(round(this._GenINFO[20]
                      - 24 + 9 * this._GenINFO[97]))
                    this._customEvent_AlchShopPurchase()
                    this._GenINFO[21] = -1
        else:
            save.PopupType = 143
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX(),
                getMouseY(), 0
            )
    if this._GenINFO[17] == 1
        and this._GenINFO[20] >= 24
        and this._GenINFO[20] <= 32
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 243, this._GenINFO[32][0] + 335, this._GenINFO[32][1] + 115, this._GenINFO[32][1] + 156) == 1:
        if getMouseX() < this._GenINFO[32][0] + 289:
            this._GenINFO[41] = 0
        else:
            this._GenINFO[41] = 1
    if this._GenINFO[17] == 0
        and this._GenINFO[20] >= 20
        and this._GenINFO[20] <= 23
        or this._GenINFO[20] >= 33
        and this._GenINFO[20] <= 36:
        if IsXYmouseWithinBounds(this._GenINFO[32][0] + 243, this._GenINFO[32][0] + 335, this._GenINFO[32][1] + 100, this._GenINFO[32][1] + 146) == 1:
            if this._GenINFO[17] == 0:
                if getMouseX() < this._GenINFO[32][0] + 289:
                    this._GenINFO[44] = 0
                else:
                    this._GenINFO[44] = 1
        elif IsXYmouseWithinBounds(this._GenINFO[32][0] + 17, this._GenINFO[32][0] + 241, this._GenINFO[32][1] + 112, this._GenINFO[32][1] + 194) == 1:
            if this._GenINFO[17] == 0:
                this._GenINFO[51] = round(floor((getMouseX()
                  - (this._GenINFO[32][0] + 17))
                  / 113) + 2 * floor((getMouseY()
                  - (this._GenINFO[32][1] + 112))
                  / 43))
            elif getMouseY() > this._GenINFO[32][1] + 155:
                this._DummyNumber = round(floor((getMouseX()
                  - (this._GenINFO[32][0] + 17))
                  / 113) + 2)
                this._GenINFO[57] = if this._DummyNumber == this._GenINFO[57] then -1 else this._DummyNumber
        elif IsXYmouseWithinBounds(this._GenINFO[32][0] + 257, this._GenINFO[32][0] + 329, this._GenINFO[32][1] + 161, this._GenINFO[32][1] + 202) == 1:
            if save.OptionsListAccount[34] == 0:
                if this._GenINFO[17] == 0:
                    this._TRIGGERtext2 = "BUBBLE BOOSTING"
                this._customEvent_decant()
            else:
                save.PopupType = 143
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40),
                    getMouseX(),
                    getMouseY(), 0
                )
    if this._GenINFO[17] == 1 and this._GenINFO[20] == -1 and this._GenINFO[56] > 2:
        if IsXYmouseWithinBounds(201, 241, 188, 228) == 1 and this._GenINFO[97] == 1:
            this._GenINFO[20] = -1
            this._GenINFO[97] = 0
            this._GenINFO[18] = -1
        if IsXYmouseWithinBounds(541, 581, 188, 228) == 1 and this._GenINFO[97] == 0:
            this._GenINFO[20] = -1
            this._GenINFO[97] = 1
            this._GenINFO[18] = -1
```

**Uses:** `CauldronStats`, `IsXYmouseWithinBounds`, `_customEvent_AlchShopPurchase`, `_customEvent_PostOfficeIMG`, `_customEvent_decant`, `removeitems`  
**Reads:** `CustomLists`, `DummyNumber`, `MenuType2`, `OptionsListAccount`, `PopupType`  

### _event_3

**Tables:** `AlchemyCoords[*][*][0]`, `AlchemyCoords[*][*][1]`, `AlchemyCoords[4][*][0]`, `AlchemyCoords[4][*][1]`, `AlchemyDescription[*][*][10]`

```python
if this.wrapper.enabled and save.MenuType2 == 21 and this._UIinventoryOn6[21] == 1:
    if this._GenINFO[17] == 0
        and IsXYmouseWithinBounds(27, 619, 70, 146) == 1
        and (getMouseX() < 70 or getMouseX() > 211 and getMouseX() < 254 or getMouseX() > 395 and getMouseX() < 438 or getMouseX() > 579):
        this._DN4 = floor((getMouseX() - 27) / 184)
        if getMouseY() < 108:
            if 5 * (save.CauldronInfo[7][floor(this._DN4)] + 1) <= len(save.CauldronInfo[floor(this._DN4)]) - 1
                and save.CauldronInfo[floor(this._DN4)][floor(5 * (save.CauldronInfo[7][floor(this._DN4)] + 1))] > 0
                and save.CauldronInfo[7][floor(this._DN4)] < 6:
                this._GenINFO[20] = -1
                save.CauldronInfo[7][floor(this._DN4)] += 1
                this._TRIGGERtext = "j" + this._DN4
                this._customEvent_ChangeAlchemy()
                this._TRIGGERtext = "h"
                this._customEvent_ChangeAlchemy()
                this._TRIGGERtext2 = "q"
                this._customEvent_ChangeAlchemy2()
        elif save.CauldronInfo[7][floor(this._DN4)] > 0:
            this._GenINFO[20] = -1
            save.CauldronInfo[7][floor(this._DN4)] -= 1
            this._TRIGGERtext = "j" + this._DN4
            this._customEvent_ChangeAlchemy()
            this._TRIGGERtext = "h"
            this._customEvent_ChangeAlchemy()
            this._TRIGGERtext2 = "q"
            this._customEvent_ChangeAlchemy2()
    else:
        if this._GenINFO[20] == -1
            or this._GenINFO[20] != -1
            and IsXYmouseWithinBounds(340, 686, 0, 55) != 1
            and IsXYmouseWithinBounds(this._GenINFO[32][0], this._GenINFO[32][0] + 352, this._GenINFO[32][1], this._GenINFO[32][1] + 224) != 1:
            this._GenINFO[64] = 1
            if getMouseX() < 770:
                this._GenINFO[40] = this._GenINFO[20]
                this._GenINFO[20] = -1
                if IsXYmouseWithinBounds(0, 770, 66, 455) == 1:
                    this._DummyNumber = 100
                    this._DummyNumber2 = -1
                    if this._GenINFO[17] == 0:
                        if getMouseY() < 320:
                            for index in range(20):
                                if save.CauldronInfo[floor(index / 5)][floor(index - 5 * floor(index / 5) + 5 * save.CauldronInfo[7][floor(index / 5)])] != 0:
                                    this._DummyList = []
                                    this._DummyList.push(CustomLists.AlchemyCoords[floor(index
                                      / 5)][floor(index + 5
                                      * save.CauldronInfo[7][floor(index / 5)]
                                      - 5 * floor(index / 5))][0])
                                    this._DummyList.push(CustomLists.AlchemyCoords[floor(index
                                      / 5)][floor(index + 5
                                      * save.CauldronInfo[7][floor(index / 5)]
                                      - 5 * floor(index / 5))][1])
                                    this._DummyList.push(DistanceEqn(this._DummyList[0]
                                      + 17, this._DummyList[1]
                                      + 17, getMouseX(), getMouseY()))
                                    if this._DummyList[2] < this._DummyNumber:
                                        this._DummyNumber = this._DummyList[2]
                                        this._DummyNumber2 = index
                                if index == 19 and this._DummyNumber < 50:
                                    this._GenINFO[20] = this._DummyNumber2
                                    this._GenINFO[39][0] = floor(this._GenINFO[20] / 5)
                                    this._GenINFO[39][1] = round(this._GenINFO[20]
                                      - 5 * floor(this._GenINFO[20]
                                      / 5) + 5 * save.CauldronInfo[7][floor(this._GenINFO[20]
                                      / 5)])
                                    this._DummyNumber2 = if this._DummyNumber2 < 10 then 98
                                      + 184 * floor(this._DummyNumber2 / 5) else 47
                                      + 184 * floor(this._DummyNumber2 / 5)
                                    this._DummyNumber3 = CustomLists.AlchemyCoords[floor(this._GenINFO[20]
                                      / 5)][floor(this._GenINFO[20]
                                      - 5 * floor(this._GenINFO[20] / 5)
                                      + 5 * save.CauldronInfo[7][floor(this._GenINFO[20] / 5)])][1]
                                    this._DN4 = 115
                                    this._TRIGGERtext = "g"
                                    this._customEvent_ChangeAlchemy()
                        elif getMouseX() > 50 and getMouseX() < 744:
                            this._GenINFO[20] = round(20
                              + min(floor((getMouseX() - 50) / 184), 3))
                            this._DummyNumber2 = 192
                              + 184 * min(floor((getMouseX() - 50) / 184), 3)
                            this._DummyNumber3 = 342
                            this._DN4 = 200
                            this._TRIGGERtext = "g"
                            this._customEvent_ChangeAlchemy()
                    elif this._GenINFO[17] == 1:
                        if IsXYmouseWithinBounds(254, 521, 75, 327) == 1:
                            this._GenINFO[20] = round(24
                              + (min(floor((getMouseX() - 254) / 98), 2)
                              + 3 * min(floor((getMouseY() - 75) / 88), 2)))
                            this._DummyNumber2 = 254
                              + 98 * min(floor((getMouseX() - 254) / 98), 2)
                            this._DummyNumber3 = 75
                              + 88 * min(floor((getMouseY() - 75) / 88), 2)
                            this._DN4 = 83
                            this._TRIGGERtext = "g"
                            this._customEvent_ChangeAlchemy()
                        elif IsXYmouseWithinBounds(46, 741, 341, 449) == 1:
                            for index2 in range(4):
                                if this._GenINFO[56] > index2
                                    and getMouseX() > 53 + 186 * index2
                                    and getMouseX() < 188 + 186 * index2:
                                    this._GenINFO[20] = round(33 + index2)
                                    this._DummyNumber2 = 53 + 176 * index2
                                    this._DummyNumber3 = 354
                                    this._DN4 = 150
                                    this._TRIGGERtext = "g"
                                    this._customEvent_ChangeAlchemy()
                                    break
                    elif this._GenINFO[17] == 2 and this._GenINFO[23] == 0:
                        for index3 in range(20):
                            this._DN4 = index3 + 20 * this._GenINFO[25][index3]
                            if save.CauldronInfo[4][floor(this._DN4)] != 0:
                                this._DummyList = []
                                this._DummyList.push(CustomLists.AlchemyCoords[4][floor(this._DN4)][0]
                                  + (this._GenINFO[22] + 52))
                                this._DummyList.push(CustomLists.AlchemyCoords[4][floor(this._DN4)][1]
                                  + 52)
                                this._DummyList.push(DistanceEqn(this._DummyList[0], this._DummyList[1], getMouseX(), getMouseY()))
                                if this._DummyList[2] < this._DummyNumber:
                                    this._DummyNumber = this._DummyList[2]
                                    this._DummyNumber2 = index3
                            if index3 == 19 and this._DummyNumber < 53:
                                this._GenINFO[20] = 37 + this._DummyNumber2
                                this._DN4 = this._DummyNumber2
                                  + 20 * this._GenINFO[25][floor(this._DummyNumber2)]
                                this._DummyNumber2 = CustomLists.AlchemyCoords[4][floor(this._DN4)][0]
                                  + (this._GenINFO[22] + 6)
                                this._DummyNumber3 = CustomLists.AlchemyCoords[4][floor(this._DN4)][1]
                                this._DN4 = 84
                                this._TRIGGERtext = "g"
                                this._customEvent_ChangeAlchemy()
                    if this._GenINFO[20] == this._GenINFO[40]:
                        this._GenINFO[20] = -1
        elif not (IsXYmouseWithinBounds(340, 686, 0, 55) == 1
            and save.Atoms[4] != 0
            or IsXYmouseWithinBounds(this._GenINFO[32][0], this._GenINFO[32][0] + 352, this._GenINFO[32][1], this._GenINFO[32][1] + 224) == 1):
            if IsXYmouseWithinBounds(793, 14, 952, 420) != 1:
                this._GenINFO[20] = -1
        if not (this._GenINFO[29] != 1 and this._GenINFO[29] != 2):
            this._GenINFO[29] = 0
    if this._UIinventoryOn6[34] == 1
        and this._GenINFO[20] < 20
        and CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][10] == 1:
        for index4 in range(6):
            if IsXYmouseWithinBounds(841, 955, 24 + 69 * index4, 82 + 69 * index4) == 1:
                if save.OptionsListAccount[34] == 0:
                    this._DummyNumber = floor((getMouseX() - 841) / 38)
                    if index4 + 6 * this._GenINFO[46] < len(save.GetPlayersUsernames)
                        and this._GenINFO[65][floor(index4 + 6 * this._GenINFO[46])] > this._DummyNumber:
                        if save.Number2Letter[floor(this._GenINFO[39][0])] + str(this._GenINFO[39][1]) in save.CauldronBubbles[floor(index4 + 6 * this._GenINFO[46])]:
                            save.CauldronBubbles[floor(index4
                              + 6 * this._GenINFO[46])][save.CauldronBubbles[floor(index4
                              + 6 * this._GenINFO[46])].indexOf(save.Number2Letter[floor(this._GenINFO[39][0])]
                              + str(this._GenINFO[39][1]))] = 0
                        else:
                            save.CauldronBubbles[floor(index4
                              + 6 * this._GenINFO[46])][floor(this._DummyNumber)] = save.Number2Letter[floor(this._GenINFO[39][0])]
                              + str(this._GenINFO[39][1])
                            this._TRIGGERtext = "k"
                            this._customEvent_ChangeAlchemy()
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
                break
    this._GenINFO[95] = 0
```

**Uses:** `DistanceEqn`, `IsXYmouseWithinBounds`, `_customEvent_ChangeAlchemy`, `_customEvent_ChangeAlchemy2`, `indexOf`, `push`  
**Reads:** `Atoms`, `CauldronBubbles`, `CauldronInfo`, `CustomLists`, `DummyNumber`, `GetPlayersUsernames`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PopupType`  

### _event_4

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AlchemyDescription[*][*]`, `AlchemyDescription[*][*][*]`, `AlchemyDescription[*][*][0]`, `AlchemyDescription[*][*][10]`, `AlchemyDescription[*][*][1]`, `AlchemyDescription[*][*][2]`, `AlchemyDescription[*][*][3]`, `AlchemyDescription[*][*][9]`, `BubbleLANG[*][*][*]`

```python
if this.wrapper.enabled:
    if save.MenuType == 1
        and save.CauldronInfo[4][0] == 0
        and save.CurrentMap == 50
        and Player("actor")[0].getX() > 240
        and Player("actor")[0].getX() < 575
        and (Player("node")[0] == 3 or Player("node")[0] == 10):
        for index in range(16):
            if "Copper" == save.InventoryOrder[round(16 * save.InventorySelected + index)]:
                graphics.setFont(getFont(101))
                graphics.drawString("Q", 635, 3)
                graphics.setFont(getFont(6))
                graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
                graphics.drawString(
                    "逊",
                    round(785 + (74 * (index - 4 * floor(index / 4)) - 143)
                      * (1 - abs(Trigg("sin", 0, 0.8)))),
                    round(31 + (142 + 74 * floor(index / 4))
                      * (1 - abs(Trigg("sin", 0, 0.8))))
                )
                graphics.alpha = 1
                break
    if this._UIinventoryOn6[24] == 1:
        this._GenINFO[107] = 0
        for i in range(6):
            CauldronJobs_entry = save.CauldronJobs[1][floor(i + 6 * this._GenINFO[46])]
            GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(i
              + 6 * this._GenINFO[46])])
            if len(save.GetPlayersUsernames) > i + 6 * this._GenINFO[46]:
                this._DummyText = GetPlayersUsernames_entry
                this._DummyRepeatIndex = i
                graphics.setFont(getFont(472))
                this._DummyNumber = round(875
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)
                graphics.drawString(this._DummyText, this._DummyNumber, 22
                  + 69 * this._DummyRepeatIndex)
                graphics.setFont(getFont(109))
                for index2 in range(8):
                    this._DummyNumber2 = index2
                    if 7 * (index2 + 1) + 810 < this._DummyNumber:
                        graphics.drawString("{", 809
                          + 7 * this._DummyNumber2
                          + 0 * (125 + -14 * this._DummyNumber2), 27
                          + 69 * this._DummyRepeatIndex)
                        graphics.drawString("{", 809
                          + 7 * this._DummyNumber2
                          + (125 + -14 * this._DummyNumber2), 27
                          + 69 * this._DummyRepeatIndex)
                graphics.drawString("<", 805, 27 + 69 * this._DummyRepeatIndex)
                graphics.drawString("<", 943, 27 + 69 * this._DummyRepeatIndex)
                this._DN4 = 0
                if this._UIinventoryOn6[34] == 1
                    and this._GenINFO[20] < 20
                    and CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][10] == 1:
                    this._DN4 = 1
                if this._DN4 == 1:
                    if this._GenINFO[64] == 1:
                        this._GenINFO[64] = 0
                        this._TRIGGERtext = "k"
                        this._customEvent_ChangeAlchemy()
                else:
                    if this._UIinventoryOn6[53][0] == 1:
                        this._TRIGGERtext = "l"
                        this._customEvent_ChangeAlchemy()
                    this._GenINFO[59] = "^"
                    if CauldronJobs_entry == 0:
                        graphics.setFont(getFont(107))
                    elif CauldronJobs_entry == 1:
                        graphics.setFont(getFont(151))
                    elif CauldronJobs_entry == 2:
                        graphics.setFont(getFont(244))
                    elif CauldronJobs_entry == 3:
                        graphics.setFont(getFont(251))
                    elif CauldronJobs_entry == -1:
                        graphics.setFont(getFont(74))
                    else:
                        graphics.setFont(getFont(108))
                        if CauldronJobs_entry == 4:
                            this._GenINFO[59] = "*"
                        elif CauldronJobs_entry == 5:
                            this._GenINFO[59] = "{"
                        elif CauldronJobs_entry == 6:
                            this._GenINFO[59] = "}"
                        else:
                            this._GenINFO[59] = ":"
                    this._DummyText = str(NotateNumber(CauldronStats("ResearchSpeed", i
                      + 6 * this._GenINFO[46], 0, 0), "Big"))
                    if CauldronJobs_entry > 3
                        or CauldronJobs_entry == -1
                        and this._GenINFO[17] == 1:
                        this._DummyText = "+" + this._DummyText + "%]HR"
                    else:
                        this._DummyText += "]HR"
                    if CauldronJobs_entry < 100:
                        graphics.drawString(
                            this._DummyText,
                            round(878 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 41
                              + 69 * this._DummyRepeatIndex
                        )
                        graphics.drawString(
                            str(this._GenINFO[59]),
                            round(graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2 + 5
                              + 878), 38 + 69 * this._DummyRepeatIndex
                        )
                    else:
                        graphics.setFont(getFont(564))
                        this._DummyText = "SIGIL_" + floor(CauldronJobs_entry - 99)
                        if MainframeBonus(12) == 0:
                            graphics.setFont(getFont(74))
                            this._DummyText = "SIGIL_"
                              + floor(CauldronJobs_entry - 99)
                              + "$"
                        graphics.drawString(
                            this._DummyText,
                            round(892 - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 41
                              + 69 * this._DummyRepeatIndex
                        )
                    graphics.setFont(getFont(108))
                    n = save.PlayerDATABASE
                    this._DummyText = "LV." + n[GetPlayersUsernames_entry].Lv0[5]
                    n = save.PlayerDATABASE
                    if n[GetPlayersUsernames_entry].Lv0[5] == 0:
                        n = save.PlayerDATABASE
                        n[GetPlayersUsernames_entry].Lv0[5] = 1
                    graphics.drawString(
                        this._DummyText,
                        round(923 - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE), 60 + 69
                          * this._DummyRepeatIndex
                    )
                    graphics.drawString("&", 927, 56 + 69 * this._DummyRepeatIndex)
        graphics.setFont(getFont(33))
        this._DummyText = "Page_" + round(this._GenINFO[46] + 1)
        graphics.drawString(
            this._DummyText,
            round(875 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 437
        )
        if this._GenINFO[46] > 0:
            this._DummyText = "d"
        else:
            this._DummyText = "f"
        graphics.setFont(getFont(106))
        graphics.drawString(this._DummyText, 800, 429)
        if round(this._GenINFO[46] + 1) < ceil(len(save.GetPlayersUsernames) / 6):
            this._DummyText = "e"
        else:
            this._DummyText = "g"
        graphics.setFont(getFont(106))
        graphics.drawString(this._DummyText, 920, 429)
        if this._GenINFO[17] == 0 and save.OptionsListAccount[383] > 0:
            graphics.setFont(getFont(244))
            graphics.drawString("/", 1, 156)
            graphics.drawString(
                str(round(save.OptionsListAccount[383])), 27, 179
            )
            graphics.drawString("脱", 0, 190)
            graphics.setFont(getFont(352))
            this._DummyText = StringTools.replace(
                NotateNumber(
                    ArcaneType("PrismaBonusMult", 0, 0), "MultiplierInfo"
                ) + "x", "#", ""
            )
            graphics.drawString(
                this._DummyText,
                round(22 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 205
            )
        for i in range(4):
            if this._UIinventoryOn6[73][round(64 + i)] == 1
                and floor(save.CauldronInfo[5][i] / CauldronStats("MaxCauldronQTY", i, 0, 0)) >= 1:
                graphics.setFont(getFont(33))
                this._DummyText = str(floor(save.CauldronInfo[5][i]
                  / CauldronStats("MaxCauldronQTY", i, 0, 0)))
                graphics.drawString(
                    this._DummyText,
                    round(62 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE + 184 * (i - 4 * floor(i / 4))), round(447
                      + (i - 4 * floor(i / 4)) % 2
                      * -12)
                )
        if this._GenINFO[20] == -1 and this._GenINFO[17] == 0:
            graphics.setFont(getFont(496))
            if save.CauldronInfo[0][0] == 0
                and save.CauldronInfo[1][0] == 0
                and save.CauldronInfo[2][0] == 0
                and save.CauldronInfo[3][0] == 0:
                for index3 in range(4):
                    graphics.drawString(
                        "\\", round(105 + 184 * (index3 - 4 * floor(index3 / 4))),
                        round(263 + 8 * Trigg("sin", -0.6 * index3, 1)
                          + (index3 - 4 * floor(index3 / 4)) % 2
                          * -12)
                    )
            elif save.CauldronInfo[0][0] == 1:
                graphics.drawString(
                    "\\", 121,
                    round(193 + 8 * Trigg("sin", -0, 1))
                )
            elif save.CauldronInfo[1][0] == 1:
                graphics.drawString(
                    "\\", 309,
                    round(187 + 8 * Trigg("sin", -0.6, 1))
                )
            elif save.CauldronInfo[2][0] == 1:
                graphics.drawString(
                    "\\", 494,
                    round(191 + 8 * Trigg("sin", -1.2, 1))
                )
            elif save.CauldronInfo[3][0] == 1:
                graphics.drawString(
                    "\\", 616,
                    round(175 + 8 * Trigg("sin", -1.7999999999999998, 1))
                )
        if this._GenINFO[17] == 2 and save.CauldronInfo[4][0] == 0:
            graphics.setFont(getFont(101))
            graphics.drawString("C", 155, 68)
    if this._UIinventoryOn6[34] == 1:
        if this._GenINFO[20] < 20:
            if isMouseDown():
                this._GenINFO[104] += 1
                if this._GenINFO[104] > 50:
                    if IsXYmouseWithinBounds(this._GenINFO[32][0] + 254, this._GenINFO[32][0] + 334, this._GenINFO[32][1] + 160, this._GenINFO[32][1] + 205) == 1:
                        this._TRIGGERtext2 = "bubbleNormal"
                        this._customEvent_BubbleHoldDown()
                    elif IsXYmouseWithinBounds(600, 686, 12, 55) == 1:
                        this._TRIGGERtext2 = "bubbleParticle"
                        this._customEvent_BubbleHoldDown()
                    this._GenINFO[104] = min(47, 26 + this._GenINFO[105])
                    this._GenINFO[105] += 1
            this._DummyNumber = this._GenINFO[39][0]
            this._DummyNumber2 = this._GenINFO[39][1]
            if CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)][10] == 1
                and Companions(4 = Sheepie) == 0:
                graphics.setFont(getFont(6))
                graphics.drawString("党", round(this._GenINFO[32][0]), round(-43
                  + this._GenINFO[32][1]))
                for index4 in range(floor(min(6, max(1, round(len(save.GetPlayersUsernames) - 6 * this._GenINFO[46]))))): # walks save.CauldronBubbles[0..floor(min(6, max(1, round(len(save.GetPlayersUsernames) - 6 * this._GenINFO[46])))) - 1]
                    if 0 in save.CauldronBubbles[index4]
                        and save.Number2Letter[floor(this._GenINFO[39][0])] + str(this._GenINFO[39][1]) not in save.CauldronBubbles[index4]
                        and save.CauldronBubbles[index4].indexOf(0) == 0:
                        graphics.drawString(
                            "児",
                            round(37 * save.CauldronBubbles[index4].indexOf(0)
                              + 5 * Trigg("sin", -0.1 * index4, 1.3)
                              + 790), round(39 + 69
                              * index4)
                        )
            if this._DummyNumber == 0:
                graphics.setFont(getFont(247))
            elif this._DummyNumber == 1:
                graphics.setFont(getFont(248))
            elif this._DummyNumber == 2:
                graphics.setFont(getFont(250))
            else:
                graphics.setFont(getFont(249))
            this._DummyText = "@"
            this._Xdraw = 258
            this._Ydraw = 105
            graphics.drawString(this._DummyText, round(this._GenINFO[32][0]
              + this._Xdraw), round(this._GenINFO[32][1]
              + this._Ydraw))
            this._DummyText = str(round(save.CauldronInfo[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])]))
            this._Xdraw = 292 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2
            this._Ydraw = 132
            graphics.drawString(this._DummyText, round(this._GenINFO[32][0]
              + this._Xdraw), round(this._GenINFO[32][1]
              + this._Ydraw))
            this._DummyText = str(CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)][0])
            if Language() >= 0:
                this._DummyText = str(CustomLists.BubbleLANG[floor(Language())][floor(this._DummyNumber)][floor(2
                  * this._DummyNumber2)])
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
            graphics.drawString(
                this._DummyText,
                round(171 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[32][0]), round(11
                  + this._GenINFO[32][1])
            )
            graphics.setFont(getFont(109))
            this._DummyText = str(CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)][9])
            if Language() >= 0:
                this._DummyText = str(CustomLists.BubbleLANG[floor(Language())][floor(this._DummyNumber)][floor(1
                  + 2 * this._DummyNumber2)])
                if Language() >= 2:
                    graphics.setFont(LANGUAGEfont())
            this._DummyList = CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)]
            r = CauldronStats("BubbleBonus", this._DummyNumber, this._DummyNumber2, 0)
            save.DummyNumber = r
            if save.DummyNumber < 10
                and ("decay" == this._DummyList[3] or "decayMulti" == this._DummyList[3]):
                r = round(100 * save.DummyNumber) / 100
            elif save.DummyNumber < 1
                or "add" == this._DummyList[3]
                and this._DummyList[2] < 1
                and save.DummyNumber < 100
                or save.DummyNumber < 25
                and ("decay" == this._DummyList[3] or "decayMulti" == this._DummyList[3]):
                s = Engine.engine
                r = round(10 * save.DummyNumber) / 10
            else:
                s = Engine.engine
                r = round(save.DummyNumber)
            save.DummyNumber = r
            if this._DummyNumber == 0 and this._DummyNumber2 == 5:
                this._DummyText = StringTools.replace(
                    this._DummyText, "$",
                    str(FormatBonuses(save.DummyNumber
                      * getLOG(max(PlayerHPmax() - 250, 1)), str(this._DummyList[3]), this._DummyList[1], this._DummyList[2]))
                )
            elif this._DummyNumber == 0 and this._DummyNumber2 == 7:
                this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
                this._DummyText = StringTools.replace(this._DummyText, "$", "Pickaxes_and_Fishing_Rods.")
            elif this._DummyNumber == 1 and this._DummyNumber2 == 5:
                this._DummyText = StringTools.replace(
                    this._DummyText, "$",
                    str(FormatBonuses(save.DummyNumber
                      * (Log2(max(PlayerSpeedBonus() - 0.1, 0))
                      / 0.25), str(this._DummyList[3]), this._DummyList[1], this._DummyList[2]))
                )
            elif this._DummyNumber == 1 and this._DummyNumber2 == 6:
                this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
                this._DummyText = StringTools.replace(this._DummyText, "$", "Catching_Nets_and_Traps.")
            elif this._DummyNumber == 2 and this._DummyNumber2 == 5:
                this._DummyText = StringTools.replace(
                    this._DummyText, "$",
                    str(FormatBonuses(save.DummyNumber
                      * getLOG(max(PlayerMPmax() - 150, 1)), str(this._DummyList[3]), this._DummyList[1], this._DummyList[2]))
                )
            elif this._DummyNumber == 2 and this._DummyNumber2 == 6:
                this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
                this._DummyText = StringTools.replace(this._DummyText, "$", "Hatchets_and_Worship_Skulls.")
            elif this._DummyNumber == 3 and this._DummyNumber2 == 7:
                this._DummyText = StringTools.replace(
                    this._DummyText, "$",
                    str(FormatBonuses(save.DummyNumber
                      * max(pow(this._GenINFO[87] / 25, 0.3), 0), str(this._DummyList[3]), this._DummyList[1], this._DummyList[2]))
                )
            else:
                if this._DummyNumber == 3 and this._DummyNumber2 == 25:
                    this._DummyText = StringTools.replace(
                        this._DummyText, "$",
                        NotateNumber(
                            cache.DNSM.AlchBubbles.Y6, "Big"
                        ) + "%"
                    )
                this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
            save.DummyText = this._DummyText
            save.DummyList = []
            s = Engine.engine
            save.DummyList2 = save.DummyText.split("temp")
            if not ("temp" not in save.DummyText and Language() >= 2):
                save.DummyList2.push("")
            save.DummyText2 = ""
            for i in range(round(len(save.DummyList2) - 1)):
                if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyList2[i]) / Engine.SCALE < 303:
                    s = Engine.engine
                    save.DummyText2 = str(save.DummyText2) + save.DummyList2[i] + "temp"
                else:
                    save.DummyList.push(save.DummyText2)
                    s = Engine.engine
                    save.DummyText2 = save.DummyList2[i] + "temp"
                if i == round(len(save.DummyList2) - 2):
                    save.DummyList.push(save.DummyText2)
            if Language() >= 2 and len(save.DummyList2) == 1:
                for index5 in range(len(str(save.DummyList2[0]))):
                    if graphics.font.getTextWidth(save.DummyText2 + str(save.DummyList2[0]).charAt(index5)) / Engine.SCALE < 302:
                        save.DummyText2 += str(save.DummyList2[0]).charAt(index5)
                    else:
                        save.DummyList.push(save.DummyText2)
                        s = Engine.engine
                        save.DummyText2 = str(str(save.DummyList2[0]).charAt(index5))
                    if index5 == round(len(str(save.DummyList2[0])) - 1):
                        save.DummyList.push(save.DummyText2)
            if this._DummyNumber2 == 0 and Language() == -1:
                save.DummyList.push("temp")
                save.DummyList.push("Small_bubbles_like_this_give_their_bonus_forever.")
            n = len(save.DummyList)
            for i in range(n): # walks save.DummyList[0..n - 1]
                graphics.drawString(
                    str(save.DummyList[i]), 22
                      + this._GenINFO[32][0], 54
                      + 14 * i + this._GenINFO[32][1]
                )
            for i in range(4):
                if this._UIinventoryOn6[36][i] == 1:
                    n = this._ItemsAndStorageOWNED
                    this._DummyNumber = n[str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
                      + i])]
                    this._DummyNumber2 = CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], i)
                    this._DummyText = NotateNumber(this._DummyNumber, "Big")
                      + "]" + NotateNumber(this._DummyNumber2, str(this._DummyNumber2))
                    if this._DummyNumber < this._DummyNumber2:
                        graphics.setFont(getFont(74))
                    else:
                        graphics.setFont(getFont(33))
                    graphics.drawString(this._DummyText, this._GenINFO[32][0]
                      + 16 + 118 * (i - 2 * floor(i / 2))
                      + 31, this._GenINFO[32][1]
                      + 128 + 32 * floor(i / 2)
                      + 24)
                if i == 0:
                    this._ParticleAfford = 0
                    if save.Atoms[4] > 0.5
                        and not str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + i]).startswith("W6item")
                        and "Bits" != CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + i]
                        and CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], i) >= 100000000:
                        this._GenINFO[107] = 1
                        graphics.setFont(getFont(6))
                        graphics.drawString("!", 332, 10)
                        graphics.setFont(getFont(109))
                        graphics.drawString(
                            str(round(save.OptionsListAccount[135])), 584, 17
                        )
                        this._DummyNumber = 0
                        this._DN4 = save.Divinity[39]
                        this._DN5 = AtomCollider(
                            "AtomBubbleUpgCost", this._GenINFO[39][1],
                            CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], i)
                        )
                        graphics.setFont(getFont(74))
                        if this._DN4 >= this._DN5:
                            graphics.setFont(getFont(33))
                            this._DummyNumber += 1
                        graphics.drawString(NotateNumber(this._DN4, "Big")
                          + "]" + NotateNumber(this._DN5, "Big"), 408, 36)
                        for index6 in range(4):
                            if str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5 + index6]).startswith("Liquid"):
                                this._DummyText = str(CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][5
                                  + index6])
                                this._DummyNumber3 = StringTools.replace(this._DummyText, "Liquid", "")
                                break
                        graphics.setFont(getFont(6))
                        graphics.drawString(
                            str(save.Number2Letter[round(this._DummyNumber3)]), 503, 28
                        )
                        this._DN4 = this._ItemsAndStorageOWNED[this._DummyText]
                        this._DN5 = CauldronStats("CauldronCosts", this._GenINFO[39][0], this._GenINFO[39][1], 1)
                        graphics.setFont(getFont(74))
                        if this._DN4 >= this._DN5:
                            graphics.setFont(getFont(33))
                            this._DummyNumber += 1
                        graphics.drawString(NotateNumber(this._DN4, "Big")
                          + "]" + NotateNumber(this._DN5, "Big"), 527, 36)
                        graphics.setFont(getFont(6))
                        this._DummyText = "%"
                        if this._DummyNumber == 2 and save.OptionsListAccount[135] > 0:
                            this._DummyText = "^"
                            this._ParticleAfford = 1
                        graphics.drawString(this._DummyText, 598, 10)
            if CauldronStats("isBubbleSuperr", this._GenINFO[39][0], this._GenINFO[39][1], 0) == 0
                and save.OptionsListAccount[383] > 0
                and CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][10] == 0:
                graphics.setFont(getFont(244))
                graphics.drawString("<", round(this._GenINFO[32][0]
                  + 69), round(this._GenINFO[32][1]
                  + 165))
                this._DummyText = round(save.OptionsListAccount[383]) + "]10"
                graphics.drawString(
                    this._DummyText,
                    round(this._GenINFO[32][0]
                      + 125 + -graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), round(this._GenINFO[32][1]
                      + 176)
                )
                if save.OptionsListAccount[383] < 10:
                    graphics.drawString("*", round(this._GenINFO[32][0]
                      + 70 + 86), round(this._GenINFO[32][1]
                      + 166 + 8))
        elif this._GenINFO[20] < 24:
            this._DummyNumber = round(this._GenINFO[20] - 20)
            if this._DummyNumber == 0:
                graphics.setFont(getFont(247))
                this._DummyText = "POWER_CAULDRON"
            elif this._DummyNumber == 1:
                graphics.setFont(getFont(248))
                this._DummyText = "QUICC_CAULDRON"
            elif this._DummyNumber == 2:
                graphics.setFont(getFont(250))
                this._DummyText = "HIGH-IQ_CAULDRON"
            else:
                graphics.setFont(getFont(249))
                this._DummyText = "KAZAM_CAULDRON"
            graphics.drawString(
                this._DummyText,
                round(171 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[32][0]), round(11
                  + this._GenINFO[32][1])
            )
            if CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0) < 10:
                this._DummyText = NotateNumber(save.CauldronInfo[5][floor(this._DummyNumber)], "Small")
                  + ("/" + NotateNumber(CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0), "Small"))
            else:
                this._DummyText = NotateNumber(save.CauldronInfo[5][floor(this._DummyNumber)], "Big")
                  + ("/" + NotateNumber(CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0), "Big"))
            graphics.setFont(getFont(80))
            graphics.drawString(
                this._DummyText,
                round(172 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[32][0]), round(59
                  + this._GenINFO[32][1])
            )
            AdjustImgInst(
                "width", this._UIinventory6[37][1], 100
                * round(
                    277
                    * min(
                        1,
                        save.CauldronInfo[5][floor(this._DummyNumber)]
                        / CauldronStats("MaxCauldronQTY", this._DummyNumber, 0, 0)
                    )
                )
            )
            this._DummyNumber = 0
            for i in range(8):
                this._DummyNumber2 = save.CauldronJobs[0][floor(this._GenINFO[20]
                  - 20)][i]
                if this._DummyNumber2 != -1 and this._DummyNumber2 < 99.9:
                    this._DummyNumber += CauldronStats("ResearchSpeed", this._DummyNumber2, 0, 0)
                        * CauldronStats(
                            "SpecificSpdBonuses",
                            save.CauldronJobs[1][floor(this._DummyNumber2)], 0, 0
                        )
            if this._DummyNumber == 0:
                graphics.setFont(getFont(6))
                graphics.drawString(")", round(this._GenINFO[32][0]), round(-47
                  + this._GenINFO[32][1]))
                if Language() >= 0:
                    graphics.drawString(
                        str(save.Number2Letter[floor(27 + Language())]), round(9
                          + this._GenINFO[32][0]), round(-38
                          + this._GenINFO[32][1])
                    )
                for index7 in range(floor(min(6, max(1, round(len(save.GetPlayersUsernames) - 6 * this._GenINFO[46]))))):
                    graphics.drawString(
                        "`",
                        round(740 + 8 * Trigg("sin", -0.1 * index7, 1)), round(37
                          + 69 * index7)
                    )
            this._DN4 = round(this._GenINFO[20] - 20)
            graphics.setFont(getFont(33))
            this._DummyText = str(floor(save.CauldronInfo[5][floor(this._DN4)]
              / CauldronStats("MaxCauldronQTY", this._DN4, 0, 0)))
            graphics.drawString(
                this._DummyText,
                round(30 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[32][0]), round(58
                  + this._GenINFO[32][1])
            )
            if this._DN4 == 0:
                graphics.setFont(getFont(107))
            elif this._DN4 == 1:
                graphics.setFont(getFont(151))
            elif this._DN4 == 2:
                graphics.setFont(getFont(244))
            else:
                graphics.setFont(getFont(251))
            if this._GenINFO[44] == 0:
                this._DummyText = NotateNumber(this._DummyNumber, "Big") + "]HR"
                graphics.drawString(
                    this._DummyText,
                    round(80 + this._GenINFO[32][0]
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 80
                      + this._GenINFO[32][1]
                )
                graphics.drawString(
                    "^",
                    round(80 + this._GenINFO[32][0]
                      + (graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + 5)), 77
                      + this._GenINFO[32][1]
                )
                this._DummyNumber2 = CauldronStats("PctChanceNewBubble", this._DN4, 0, 0)
                this._DummyText = if this._DummyNumber2 > 10 then round(this._DummyNumber2)
                  + "%" else round(max(1, 100 * this._DummyNumber2))
                  / 100 + "%"
                graphics.drawString(
                    this._DummyText,
                    round(270 + this._GenINFO[32][0]
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 80
                      + this._GenINFO[32][1]
                )
                graphics.drawString(
                    ">",
                    round(243 + this._GenINFO[32][0]
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 75
                      + this._GenINFO[32][1]
                )
            if this._GenINFO[44] == 1:
                for index8 in range(4):
                    this._DummyRepeatIndex = index8
                    for index9 in range(2):
                        this._DummyList = save.CauldronInfo[8][round(this._GenINFO[20]
                          - 20)][floor(this._DummyRepeatIndex)]
                        if index9 == 0:
                            if round(this._GenINFO[20] - 20) == 0:
                                graphics.setFont(getFont(107))
                            elif round(this._GenINFO[20] - 20) == 1:
                                graphics.setFont(getFont(151))
                            elif round(this._GenINFO[20] - 20) == 2:
                                graphics.setFont(getFont(244))
                            else:
                                graphics.setFont(getFont(251))
                            this._DummyText = if this._DummyRepeatIndex == 0 then "\\SPEED~"
                              + this._DummyList[1] else if this._DummyRepeatIndex == 1 then "$LUCK~"
                              + this._DummyList[1] else if this._DummyRepeatIndex == 2 then "#COST~"
                              + this._DummyList[1] else "=EXTRA~"
                              + this._DummyList[1]
                        else:
                            graphics.setFont(getFont(80))
                            if this._DummyList[1] >= 170:
                                this._DummyText = "["
                                AdjustImgInst("width", this._UIinventory6[37][floor(this._DummyRepeatIndex
                                  + 16)], 8200)
                            else:
                                this._DummyText = NotateNumber(floor(this._DummyList[0]), "Big")
                                  + ("/" + NotateNumber(CauldronStats("CauldronLvsBrewREQ", round(this._GenINFO[20] - 20), this._DummyRepeatIndex, 0), "Big"))
                                AdjustImgInst(
                                    "width", this._UIinventory6[37][floor(this._DummyRepeatIndex
                                      + 16)], 100
                                    * round(82 * min(1, this._DummyList[0]
                                      / CauldronStats("CauldronLvsBrewREQ", round(this._GenINFO[20] - 20), this._DummyRepeatIndex, 0)))
                                )
                        graphics.drawString(
                            this._DummyText, round(74
                              + 113 * round(this._DummyRepeatIndex
                              - 2 * floor(this._DummyRepeatIndex / 2))
                              + this._GenINFO[32][0]
                              - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 117
                              + 16 * index9 + 43 * floor(this._DummyRepeatIndex
                              / 2) + this._GenINFO[32][1]
                        )
                graphics.setFont(getFont(75))
                if this._GenINFO[51] == -1:
                    this._DummyText = "Tap_Upgrade_to_see_Info"
                else:
                    if this._GenINFO[51] == 0:
                        this._DummyText = "Speed_(Lv.{)@@-@@Brew_Rate_increased_by_}%"
                    elif this._GenINFO[51] == 1:
                        this._DummyText = "Luck_(Lv.{)@@-@@New_Bubble_chance_is_}x_higher"
                    elif this._GenINFO[51] == 2:
                        this._DummyText = "Cost_(Lv.{)@-@Bubble_Upgr._Costs_reduced_by_}%"
                    elif this._GenINFO[51] == 3:
                        this._DummyText = "Extra_(Lv.{)@-@}%_Chance_for_Brew_Double_Lv"
                    this._DummyNumber = round(save.CauldronInfo[8][round(this._GenINFO[20]
                      - 20)][floor(this._GenINFO[51])][1])
                    this._DummyText = StringTools.replace(this._DummyText, "{", str(this._DummyNumber))
                    this._DummyText = StringTools.replace(this._DummyText, "}", str(CauldronStats("CauldronLvsBrewBonus", round(this._GenINFO[20] - 20), this._GenINFO[51], 0)))
                graphics.drawString(
                    this._DummyText,
                    round(171 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2 + this._GenINFO[32][0]), 83
                      + this._GenINFO[32][1]
                )
    if save.MenuType2 == 21:
        for index10 in range(20):
            if this._UIinventoryOn6[32][index10] == 1
                and round(100 * this._UIinventory6[32][index10].get_scaleX() / Engine.SCALE) == 2:
                if this._UIinventoryOn6[74][index10] == 1:
                    AdjustImgInst("width", this._UIinventory6[74][index10], 5)
                    AdjustImgInst("height", this._UIinventory6[74][index10], 5)
                    this._UIinventory6[74][index10].set_alpha(1)
                    GrowImgInstREAL(this._UIinventory6[74][index10], 100, 100, 1.5, "Bounce Out")
                AdjustImgInst("width", this._UIinventory6[32][index10], 5)
                AdjustImgInst("height", this._UIinventory6[32][index10], 5)
                this._UIinventory6[32][index10].set_alpha(1)
                GrowImgInstREAL(this._UIinventory6[32][index10], 100, 100, 1.5, "Bounce Out")
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `AtomCollider`, `CauldronStats`, `Companions`, `FormatBonuses`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `LANGUAGEfont`, `Language`, `Log2`, `MainframeBonus`, `NotateNumber`, `Player`, `PlayerHPmax`, `PlayerMPmax`, `PlayerSpeedBonus`, `Trigg`, `_customEvent_BubbleHoldDown`, `_customEvent_ChangeAlchemy`, `charAt`, `drawString`, `getLOG`, `getTextWidth`, `getX`, `get_scaleX`, `indexOf`, `push`, `setFont`, `set_alpha`, `split`  
**Reads:** `Atoms`, `CauldronBubbles`, `CauldronInfo`, `CauldronJobs`, `CurrentMap`, `CustomLists`, `DNSM`, `Divinity`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyText`, `DummyText2`, `GetPlayersUsernames`, `InventoryOrder`, `InventorySelected`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PlayerDATABASE`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AlchemyDescription[*][*]`, `AlchemyDescription[*][*][*]`, `AlchemyDescription[*][*][0]`, `AlchemyDescription[*][*][10]`, `AlchemyDescription[*][*][2]`, `AlchemyDescription[*][*][3]`, `AlchemyDescription[*][*][9]`, `AlchemyDescription[5][*][*]`, `AlchemyShopsLANG[*][*]`, `VialsLANG[*][*]`

```python
if this.wrapper.enabled and this._UIinventoryOn6[24] == 1:
    if this._GenINFO[17] == 1:
        graphics.setFont(getFont(360))
        if this._GenINFO[56] > 2:
            this._DummyText3 = if this._GenINFO[97] == 0 then "^" else "&"
            if not (round(this._GenINFO[20] - 24) % 3 != 2 and this._GenINFO[20] != -1):
                graphics.drawString(this._DummyText3, 551, 202)
            this._DummyText3 = if this._GenINFO[97] == 0 then "*" else "$"
            if not (round(this._GenINFO[20] - 24) % 3 == 2 and this._GenINFO[20] != -1):
                graphics.drawString(this._DummyText3, 211, 202)
    if this._GenINFO[20] >= 24 and this._GenINFO[20] <= 32:
        for i in range(4):
            if this._UIinventoryOn6[36][i] == 1:
                n = this._ItemsAndStorageOWNED
                this._DummyNumber = n[str(CustomLists.AlchemyDescription[5][round(this._GenINFO[20]
                  - 24 + 9 * this._GenINFO[97])][5
                  + i])]
                this._DummyNumber2 = CauldronStats("CauldronCosts", 5, round(this._GenINFO[20]
                  - 24 + 9 * this._GenINFO[97]), i)
                this._DummyText = NotateNumber(this._DummyNumber, "Big")
                  + "]" + NotateNumber(this._DummyNumber2, str(this._DummyNumber2))
                if this._DummyNumber < this._DummyNumber2:
                    graphics.setFont(getFont(74))
                else:
                    graphics.setFont(getFont(33))
                graphics.drawString(this._DummyText, this._GenINFO[32][0]
                  + 16 + 118 * (i - 2 * floor(i / 2))
                  + 31, this._GenINFO[32][1]
                  + 128 + 32 * floor(i / 2)
                  + 24)
        this._DummyNumber = 5
        this._DummyNumber2 = round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97])
        this._DummyList = CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)]
        this._DummyNumber3 = this._DummyList[10]
        if this._DummyNumber3 == 0:
            graphics.setFont(getFont(247))
        elif this._DummyNumber3 == 1:
            graphics.setFont(getFont(248))
        elif this._DummyNumber3 == 2:
            graphics.setFont(getFont(250))
        elif this._DummyNumber3 == 3:
            graphics.setFont(getFont(249))
        else:
            graphics.setFont(getFont(253))
        this._DummyText = str(this._DummyList[0])
        if Language() >= 0:
            this._DummyText = str(CustomLists.AlchemyShopsLANG[floor(Language())][floor(2
              * this._DummyNumber2)])
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
        graphics.drawString(
            this._DummyText,
            round(171 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2 + this._GenINFO[32][0]), round(11
              + this._GenINFO[32][1])
        )
        graphics.setFont(getFont(109))
        if round(this._GenINFO[20] - 24 + 9 * this._GenINFO[97]) == 10:
            graphics.drawString(
                "Next_upgrade_is_"
                + min(90, round(1000 * (1 - pow(0.75, save.OptionsListAccount[62])))
                  / 10) + "%_off!", 560, 152
            )
        this._DummyText = str(this._DummyList[9])
        if this._DummyNumber2 == 4 and save.WeeklyBoss.d_8 == -1:
            this._DummyText = StringTools.replace(str(this._DummyList[9]), "100", "200")
        if Language() >= 0:
            this._DummyText = str(CustomLists.AlchemyShopsLANG[floor(Language())][floor(1
              + 2 * this._DummyNumber2)])
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
        r = CauldronStats("VialBonus", this._DummyNumber, this._DummyNumber2, 0)
        save.DummyNumber = r
        if save.DummyNumber < 10 and "decay" == this._DummyList[3]:
            r = round(100 * save.DummyNumber) / 100
        elif save.DummyNumber < 1
            or "add" == this._DummyList[3]
            and this._DummyList[2] < 1
            and save.DummyNumber < 100
            or save.DummyNumber < 25
            and "decay" == this._DummyList[3]:
            s = Engine.engine
            r = round(10 * save.DummyNumber) / 10
        else:
            s = Engine.engine
            r = round(save.DummyNumber)
        save.DummyNumber = r
        this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
        save.DummyText = this._DummyText
        save.DummyList = []
        s = Engine.engine
        r = save.DummyText.split("temp")
        save.DummyList2 = r
        if not ("temp" not in save.DummyText and Language() >= 2):
            save.DummyList2.push("")
        if Language() >= 3:
            r = []
            s = Engine.engine
            save.DummyList2 = r
            save.DummyList2[0] = save.DummyText
        save.DummyText2 = ""
        for i in range(round(len(save.DummyList2) - 1)):
            if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyList2[i]) / Engine.SCALE < 303:
                s = Engine.engine
                save.DummyText2 = str(save.DummyText2) + save.DummyList2[i] + "temp"
            else:
                save.DummyList.push(save.DummyText2)
                s = Engine.engine
                save.DummyText2 = save.DummyList2[i] + "temp"
            if i == round(len(save.DummyList2) - 2):
                save.DummyList.push(save.DummyText2)
        if Language() >= 2 and (len(save.DummyList2) == 1 or Language() >= 3):
            for index in range(len(str(save.DummyList2[0]))):
                if graphics.font.getTextWidth(save.DummyText2 + str(save.DummyList2[0]).charAt(index)) / Engine.SCALE < 303:
                    save.DummyText2 += str(save.DummyList2[0]).charAt(index)
                else:
                    save.DummyList.push(save.DummyText2)
                    s = Engine.engine
                    save.DummyText2 = str(str(save.DummyList2[0]).charAt(index))
                if index == round(len(str(save.DummyList2[0])) - 1):
                    save.DummyList.push(save.DummyText2)
        for i in range(len(save.DummyList)):
            graphics.drawString(
                str(save.DummyList[i]), 22
                  + this._GenINFO[32][0], 54
                  + 14 * i + this._GenINFO[32][1]
            )
    if this._GenINFO[17] == 1:
        for index2 in range(2):
            this._DummyRepeatIndex = index2
            for index3 in range(4):
                if this._GenINFO[56] > index3:
                    if this._DummyRepeatIndex == 0:
                        this._DummyNumber = floor(save.CauldronInfo[6][index3])
                        if this._UIinventoryOn6[42][index3] == 1:
                            AdjustImgInst(
                                "width", this._UIinventory6[42][index3], 100
                                * round(132 * min(1, this._DummyNumber
                                  / CauldronStats("LiquidCap", index3, 0, 0)))
                            )
                    else:
                        this._DummyNumber = CauldronStats("LiquidHRrate", index3, 0, 0)
                    this._DummyText = if this._DummyNumber > 10 then str(round(this._DummyNumber)) else str(round(10
                      * this._DummyNumber) / 10)
                    if this._DummyRepeatIndex == 1:
                        this._DummyText += "]HR"
                    if not (this._DummyRepeatIndex != 0
                        and (this._DummyRepeatIndex != 1 or this._GenINFO[20] - 24 + 1 % 3 == 0)
                        and this._GenINFO[20] >= 24
                        and this._GenINFO[20] <= 32):
                        graphics.setFont(getFont(33))
                        graphics.drawString(
                            this._DummyText,
                            round(54 + 68 * this._DummyRepeatIndex
                              - graphics.font.getTextWidth(this._DummyText)
                              / Engine.SCALE / 2), 79
                              + 39 * index3
                        )
    if this._GenINFO[20] >= 33 and this._GenINFO[20] <= 36:
        graphics.setFont(getFont(253))
        this._DummyNumber2 = round(this._GenINFO[20] - 33)
        this._DummyText = if this._DummyNumber2 == 0 then "WATER_DROPLETS" else if this._DummyNumber2 == 1 then "LIQUID_NITROGEN" else if this._DummyNumber2 == 2 then "TRENCH_SEAWATER" else "TOXIC_MERCURY"
        graphics.drawString(
            this._DummyText,
            round(171 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2 + this._GenINFO[32][0]), round(11
              + this._GenINFO[32][1])
        )
        this._DummyText = NotateNumber(save.CauldronInfo[6][floor(this._DummyNumber2)], "Small")
          + ("/" + ceil(CauldronStats("LiquidCap", this._DummyNumber2, 0, 0)))
        graphics.setFont(getFont(80))
        graphics.drawString(
            this._DummyText,
            round(172 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2 + this._GenINFO[32][0]), round(59
              + this._GenINFO[32][1])
        )
        AdjustImgInst(
            "width", this._UIinventory6[37][1], 100
            * round(
                8 + 277
                * min(
                    1,
                    save.CauldronInfo[6][floor(this._DummyNumber2)]
                    / CauldronStats("LiquidCap", this._DummyNumber2, 0, 0)
                )
            )
        )
        for index4 in range(4):
            this._DummyRepeatIndex = index4
            for index5 in range(2):
                if this._DummyRepeatIndex > 1:
                    this._DummyList = save.CauldronInfo[8][round(this._GenINFO[20] - 33)
                      + 4][floor(this._DummyRepeatIndex)]
                    if index5 == 0:
                        graphics.setFont(getFont(108))
                        if this._DummyRepeatIndex == 2:
                            this._DummyText = "#CAP~" + this._DummyList[1]
                        elif this._DummyRepeatIndex == 3:
                            this._DummyText = "$RATE~" + this._DummyList[1]
                    else:
                        graphics.setFont(getFont(80))
                        this._DummyText = NotateNumber(this._DummyList[0], "Big")
                          + ("/" + NotateNumber(CauldronStats("CauldronLvsBrewREQ", round(this._GenINFO[20] - 33 + 4), this._DummyRepeatIndex, 0), "Big"))
                        AdjustImgInst(
                            "width", this._UIinventory6[37][floor(this._DummyRepeatIndex
                              + 14)], 100
                            * round(82 * min(1, this._DummyList[0]
                              / CauldronStats("CauldronLvsBrewREQ", round(this._GenINFO[20] - 33 + 4), this._DummyRepeatIndex, 0)))
                        )
                    graphics.drawString(
                        this._DummyText, round(74
                          + 113 * round(this._DummyRepeatIndex
                          - 2 * floor(this._DummyRepeatIndex / 2))
                          + this._GenINFO[32][0]
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 117
                          + 16 * index5 + 43 * floor(this._DummyRepeatIndex
                          / 2) + this._GenINFO[32][1]
                    )
        if this._GenINFO[57] == -1:
            graphics.setFont(getFont(108))
            if CauldronStats("LiquidHRrate", round(this._GenINFO[20] - 33), 0, 0) < 10:
                this._DummyText = floor(100
                  * CauldronStats("LiquidHRrate", round(this._GenINFO[20] - 33), 0, 0))
                  / 100 + "]HR"
            else:
                this._DummyText = NotateNumber(CauldronStats("LiquidHRrate", round(this._GenINFO[20]
                  - 33), 0, 0), "Small") + "]HR"
            graphics.drawString(
                this._DummyText,
                round(80 + this._GenINFO[32][0]
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 80 + this._GenINFO[32][1]
            )
            if round(this._GenINFO[20] - 33) == 0:
                this._GenINFO[59] = "*"
            elif round(this._GenINFO[20] - 33) == 1:
                this._GenINFO[59] = "{"
            elif round(this._GenINFO[20] - 33) == 2:
                this._GenINFO[59] = "}"
            else:
                this._GenINFO[59] = ":"
            graphics.drawString(
                str(this._GenINFO[59]),
                round(80 + this._GenINFO[32][0]
                  + (graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + 5)), 77
                  + this._GenINFO[32][1]
            )
        else:
            graphics.setFont(getFont(75))
            if this._GenINFO[57] != 0 and this._GenINFO[57] != 1:
                if this._GenINFO[57] == 2:
                    this._DummyText = "Cap_(Lv.{)@-@Liquid_capacity_increased_by_}"
                elif this._GenINFO[57] == 3:
                    this._DummyText = "Rate_(Lv.{)@-@Liquid_regenerates_}%_faster"
            this._DummyNumber = round(save.CauldronInfo[8][round(this._GenINFO[20]
              - 33 + 4)][floor(this._GenINFO[57])][1])
            this._DummyText = StringTools.replace(this._DummyText, "{", str(this._DummyNumber))
            this._DummyText = StringTools.replace(this._DummyText, "}", str(CauldronStats("CauldronLvsBrewBonus", round(this._GenINFO[20] - 33 + 4), this._GenINFO[57], 0)))
            graphics.drawString(
                this._DummyText,
                round(171 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + this._GenINFO[32][0]), 83
                  + this._GenINFO[32][1]
            )
    elif this._GenINFO[20] > 36:
        this._DummyNumber = 4
        this._DummyNumber2 = round(this._GenINFO[20]
          - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)])
        this._DummyList = CustomLists.AlchemyDescription[floor(this._DummyNumber)][floor(this._DummyNumber2)]
        this._DummyNumber3 = this._DummyList[10]
        if this._DummyNumber3 == 0:
            graphics.setFont(getFont(247))
        elif this._DummyNumber3 == 1:
            graphics.setFont(getFont(248))
        elif this._DummyNumber3 == 2:
            graphics.setFont(getFont(250))
        elif this._DummyNumber3 == 3:
            graphics.setFont(getFont(249))
        else:
            graphics.setFont(getFont(253))
        t = 0
        while t < 2:
            i = t
            t += 1
            if i == 0:
                this._DummyText = "@"
                this._Xdraw = 258
                this._Ydraw = 105
            else:
                this._DummyText = str(round(save.CauldronInfo[4][round(this._GenINFO[20]
                  - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)])]))
                this._Xdraw = 292 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2
                this._Ydraw = 132
            graphics.drawString(this._DummyText, round(this._GenINFO[32][0]
              + this._Xdraw), round(this._GenINFO[32][1]
              + this._Ydraw))
        this._DummyText = str(this._DummyList[0])
        if Language() >= 0:
            this._DummyText = str(CustomLists.VialsLANG[floor(Language())][floor(2
              * this._DummyNumber2)])
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
        graphics.drawString(
            this._DummyText,
            round(171 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2 + this._GenINFO[32][0]), round(11
              + this._GenINFO[32][1])
        )
        graphics.setFont(getFont(109))
        this._DummyText = str(this._DummyList[9])
        if Language() >= 0:
            this._DummyText = str(CustomLists.VialsLANG[floor(Language())][floor(1
              + 2 * this._DummyNumber2)])
            if Language() >= 2:
                graphics.setFont(LANGUAGEfont())
        r = CauldronStats("VialBonus", this._DummyNumber, this._DummyNumber2, 0)
        save.DummyNumber = r
        if save.DummyNumber < 10 and "decay" == this._DummyList[3]:
            s = Engine.engine
            r = round(100 * save.DummyNumber) / 100
        elif save.DummyNumber < 1
            or "add" == this._DummyList[3]
            and this._DummyList[2] < 1
            and save.DummyNumber < 100
            or save.DummyNumber < 25
            and "decay" == this._DummyList[3]:
            s = Engine.engine
            r = round(10 * save.DummyNumber) / 10
        else:
            s = Engine.engine
            r = round(save.DummyNumber)
        save.DummyNumber = r
        this._DummyText = StringTools.replace(this._DummyText, "{", str(save.DummyNumber))
        save.DummyText = this._DummyText
        save.DummyList = []
        s = Engine.engine
        save.DummyList2 = save.DummyText.split("temp")
        if not ("temp" not in save.DummyText and Language() >= 2):
            save.DummyList2.push("")
        save.DummyText2 = ""
        for i in range(round(len(save.DummyList2) - 1)):
            if graphics.font.getTextWidth(str(save.DummyText2) + save.DummyList2[i]) / Engine.SCALE < 303:
                s = Engine.engine
                save.DummyText2 = str(save.DummyText2) + save.DummyList2[i] + "temp"
            else:
                save.DummyList.push(save.DummyText2)
                s = Engine.engine
                save.DummyText2 = save.DummyList2[i] + "temp"
            if i == round(len(save.DummyList2) - 2):
                save.DummyList.push(save.DummyText2)
        if Language() >= 2 and len(save.DummyList2) == 1:
            for index6 in range(len(str(save.DummyList2[0]))):
                if graphics.font.getTextWidth(save.DummyText2 + str(save.DummyList2[0]).charAt(index6)) / Engine.SCALE < 303:
                    save.DummyText2 += str(save.DummyList2[0]).charAt(index6)
                else:
                    save.DummyList.push(save.DummyText2)
                    s = Engine.engine
                    save.DummyText2 = str(str(save.DummyList2[0]).charAt(index6))
                if index6 == round(len(str(save.DummyList2[0])) - 1):
                    save.DummyList.push(save.DummyText2)
        for i in range(len(save.DummyList)):
            graphics.drawString(
                str(save.DummyList[i]), 22
                  + this._GenINFO[32][0], 54
                  + 14 * i + this._GenINFO[32][1]
            )
        for i in range(4):
            if this._UIinventoryOn6[36][i] == 1:
                this._DummyNumber = this._ItemsAndStorageOWNED[str(this._DummyList[5
                  + i])]
                this._DummyNumber2 = CauldronStats("VialCosts", round(this._GenINFO[20]
                  - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)]), i, 0)
                this._DummyText = NotateNumber(this._DummyNumber, "Big")
                  + "]" + NotateNumber(this._DummyNumber2, str(this._DummyNumber2))
                if save.CauldronInfo[4][round(this._GenINFO[20] - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)])] < 13:
                    if this._DummyNumber < this._DummyNumber2:
                        graphics.setFont(getFont(74))
                    else:
                        graphics.setFont(getFont(33))
                    graphics.drawString(this._DummyText, this._GenINFO[32][0]
                      + 16 + 118 * (i - 2 * floor(i / 2))
                      + 31, this._GenINFO[32][1]
                      + 128 + 32 * floor(i / 2)
                      + 24)
                else:
                    graphics.setFont(getFont(324))
                    graphics.drawString("MAX_LV", this._GenINFO[32][0]
                      + 16 + 118 * (i - 2 * floor(i / 2))
                      + 31, this._GenINFO[32][1]
                      + 128 + 32 * floor(i / 2)
                      + 24)
```

**Uses:** `AdjustImgInst`, `CauldronStats`, `LANGUAGEfont`, `Language`, `NotateNumber`, `charAt`, `drawString`, `getTextWidth`, `push`, `setFont`, `split`  
**Reads:** `CauldronInfo`, `CustomLists`, `DummyList`, `DummyList2`, `DummyNumber`, `DummyText`, `DummyText2`, `OptionsListAccount`, `WeeklyBoss`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `AlchemyCoords[4]`, `AlchemyCoords[4][*][0]`, `SigilDesc[*][0]`, `SigilDesc[*][10]`, `SigilDesc[*][11]`, `SigilDesc[*][12]`, `SigilDesc[*][1]`, `SigilDesc[*][2]`, `SigilDesc[*][3]`, `SigilDesc[*][4]`, `SigilDesc[*][6]`, `SigilDesc[*][7]`, `SigilDesc[*][8]`, `SigilDesc[*][9]`

```python
SigilDesc_entry2 = CustomLists.SigilDesc[floor(this._GenINFO[100])][1]
SigilDesc_entry = str(CustomLists.SigilDesc[floor(this._GenINFO[100])][6])
if this.wrapper.enabled and this._UIinventoryOn6[24] == 1:
    if this._GenINFO[17] == 0
        and this._GenINFO[107] == 0
        and ArcaneType("is_NBLB_on", 0, 0) == 1:
        graphics.setFont(getFont(318))
        graphics.drawString("M", 349, 16)
        graphics.setFont(getFont(352))
        graphics.drawString(
            floor(ArcaneType("NBLB_bubbleQTY", 0, 0)) + "_Bubbles", 400, 39
        )
        graphics.setFont(getFont(475))
        graphics.drawString(
            "{"
            + ArcaneType("NBLB_bubbleLVrangeDisp", 0, 0) + "缶"
            + ArcaneType("NBLB_bubbleLVrangeDisp", 99, 0) + "_LVs", 477, 39
        )
    if this._GenINFO[17] == 1:
        if save.OptionsListAccount[70] != 0:
            save.OptionsListAccount
    if not (this._GenINFO[17] != 2 and this._GenINFO[17] != 3):
        graphics.setFont(getFont(106))
        graphics.drawString("8", 423, 14)
    if this._GenINFO[17] == 2:
        graphics.setFont(getFont(484))
        graphics.drawString("@#", 4, 436)
        graphics.drawString(
            "$",
            round(max(min(5 + this._GenINFO[22]
              / (755 - CustomLists.AlchemyCoords[4][round(len(CustomLists.AlchemyCoords[4]) - 1)][0])
              * 750, 756), 5)), 436
        )
        graphics.setFont(getFont(33))
        this._DummyText = "DAILY_ATTEMPTS;"
          + max(0, save.CauldronP2W[5][0])
          + "]" + cauldronp2wbonuses("VialAttempts", 0, 0, "0")
        if save.CauldronP2W[5][0] > 0:
            this._Ydraw = 28
        else:
            this._Ydraw = 22
        graphics.drawString(
            this._DummyText,
            round(546 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), this._Ydraw
        )
        graphics.setFont(getFont(109))
        if max(0, save.CauldronP2W[5][0]) == 0:
            this._DummyText = "Refills_when_the_shops_restock!"
            graphics.drawString(
                this._DummyText,
                round(546 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 36
            )
    if this._GenINFO[17] == 3:
        graphics.setFont(getFont(33))
        graphics.drawString("YOUR_CASH;", 435, 28)
        for i in range(5):
            this._DummyNumber = -1
            if this._GenINFO[72] != -1 and i == 0:
                this._DummyNumber = cauldronp2wbonuses("CauldronCosts", 0, this._GenINFO[72], str(this._GenINFO[74]))
                this._Xdraw = 27
                this._Ydraw = 252
                this._DummyNumber2 = 5
            if this._GenINFO[76] != -1 and i == 1:
                this._DummyNumber = cauldronp2wbonuses("CauldronCosts", 1, this._GenINFO[76], str(this._GenINFO[78]))
                this._Xdraw = 374
                this._Ydraw = 252
                this._DummyNumber2 = 5
            if this._GenINFO[80] != -1 and i == 2:
                this._DummyNumber = cauldronp2wbonuses("CauldronCosts", 2, this._GenINFO[80], "0")
                this._Xdraw = 630
                this._Ydraw = 252
                this._DummyNumber2 = 2
            if this._GenINFO[82] != -1 and i == 3:
                this._DummyNumber = cauldronp2wbonuses("CauldronCosts", 3, this._GenINFO[82], "0")
                this._Xdraw = 557
                this._Ydraw = 412
                this._DummyNumber2 = 4
            if i == 4:
                this._DummyNumber = save.Money
                this._Xdraw = 524
                this._Ydraw = 22
                this._DummyNumber2 = 5
            if this._DummyNumber != -1:
                this._DummyList = organizeCoinTXT(this._DummyNumber)
                for index in range(len(this._DummyList[0])):
                    if index >= len(this._DummyList[0]) - this._DummyNumber2:
                        graphics.drawString(str(this._DummyList[0][index]), this._Xdraw
                          + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                          * (len(this._DummyList[0])
                          - (index + 1)), round(this._Ydraw
                          - 5))
                        graphics.drawString(str(this._DummyList[1][index]), this._Xdraw
                          + 10 + (30 - 4 * floor(len(this._DummyList[0]) / 5))
                          * (len(this._DummyList[0]) - (index + 1)), this._Ydraw
                          + 12)
                if i < 4:
                    if i == 0:
                        this._Xdraw = 27
                        this._Ydraw = 240
                        this._DummyText = "COST;"
                    elif i == 1:
                        this._Xdraw = 374
                        this._Ydraw = 240
                        this._DummyText = "COST;"
                    elif i == 2:
                        this._Xdraw = 629
                        this._Ydraw = 240
                        this._DummyText = "COST;"
                    elif i == 3:
                        this._Xdraw = 557
                        this._Ydraw = 399
                        this._DummyText = "COST;"
                    graphics.drawString(this._DummyText, this._Xdraw, this._Ydraw)
        graphics.setFont(getFont(75))
        if MainframeBonus(12) == 0:
            if save.CauldronP2W[4][1] == -1:
                this._DummyText = "Unlock_sigils_in_World_4_Nebula_using_the_Lab_Mainframe!"
            else:
                this._DummyText = "WARNING!_YOU'RE_DISCONNECT_AT_THE_LAB,_NO_SIGIL_EXP!!"
        elif save.CauldronP2W[4][1] == -1:
            this._DummyText = "Tap_the_sigil_in_the_left_corner_and_assign_players_to_get_sigiling!"
        else:
            if this._GenINFO[100] == -1:
                graphics.setFont(getFont(108))
                if save.OptionsListAccount[409] > 0:
                    graphics.drawString("参", 408, 418)
                    this._DummyText = str(floor(save.OptionsListAccount[409]))
                    graphics.drawString(
                        this._DummyText, 464
                        - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE, 422
                    )
                    graphics.drawString(
                        "去", 464
                        - (graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE + 23), 418
                    )
                    if not (not (save.OptionsListAccount[409] < 1)
                        and save.PixelHelperActor[2].ActorEvents_167._GeneralInfo[19] < 1):
                        graphics.drawString("卸", 473, 419)
            if Spelunk("DoWeHaveLoreN1", 6, 0) == 1:
                graphics.setFont(getFont(244))
                graphics.drawString("脸", 22, 419)
                graphics.drawString(
                    str(Labb("TotalPurpleSigils", "0", 0, 0)), 42, 422
                )
            if ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1:
                graphics.setFont(getFont(151))
                graphics.drawString("脸", 68, 419)
                graphics.drawString(
                    str(Labb("TotalGreenSigils", "0", 0, 0)), 88, 422
                )
            this._DummyText = "Tap_a_sigil_for_more_info!"
        graphics.setFont(getFont(75))
        if this._GenINFO[100] == -1:
            graphics.drawString(
                this._DummyText,
                round(267 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 424
            )
        else:
            this._DummyNumber3 = 57 - 296
              * floor((this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12)) / 6)
              + 42 * (this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12))
            this._DummyNumber4 = 301 + 23 * floor(this._GenINFO[100] / 12)
            if save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == -1:
                graphics.setFont(getFont(319))
                if save.CauldronP2W[4][floor(2 * this._GenINFO[100])] < 10:
                    this._DummyText3 = floor(100
                      * save.CauldronP2W[4][floor(2 * this._GenINFO[100])])
                        / 100 + ("/" + CommaNotation(SigilDesc_entry2))
                else:
                    this._DummyText3 = CommaNotation(save.CauldronP2W[4][floor(2
                      * this._GenINFO[100])])
                      + ("/" + CommaNotation(SigilDesc_entry2))
                AdjustImgInst(
                    "width", this._UIinventory6[70], 100
                    * floor(save.CauldronP2W[4][floor(2 * this._GenINFO[100])]
                      / SigilDesc_entry2 * 231)
                )
            elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 0:
                graphics.setFont(getFont(564))
                this._DummyText3 = CommaNotation(save.CauldronP2W[4][floor(2
                  * this._GenINFO[100])]) + ("/"
                  + CommaNotation(CustomLists.SigilDesc[floor(this._GenINFO[100])][2]))
                AdjustImgInst(
                    "width", this._UIinventory6[70], 100
                    * floor(
                        save.CauldronP2W[4][floor(2 * this._GenINFO[100])]
                        / CustomLists.SigilDesc[floor(this._GenINFO[100])][2] * 231
                    )
                )
            elif Ninja("EmporiumBonus", 31, 0) == 1
                and save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 1:
                graphics.setFont(getFont(324))
                this._DummyText3 = CommaNotation(save.CauldronP2W[4][floor(2
                  * this._GenINFO[100])]) + ("/"
                  + CommaNotation(CustomLists.SigilDesc[floor(this._GenINFO[100])][7]))
                AdjustImgInst(
                    "width", this._UIinventory6[70], 100
                    * floor(
                        save.CauldronP2W[4][floor(2 * this._GenINFO[100])]
                        / CustomLists.SigilDesc[floor(this._GenINFO[100])][7] * 231
                    )
                )
            elif Spelunk("DoWeHaveLoreN1", 6, 0) == 1
                and save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 2:
                graphics.setFont(getFont(74))
                this._DummyText3 = CommaNotation(save.CauldronP2W[4][floor(2
                  * this._GenINFO[100])]) + ("/"
                  + CommaNotation(CustomLists.SigilDesc[floor(this._GenINFO[100])][9]))
                AdjustImgInst(
                    "width", this._UIinventory6[70], 100
                    * floor(
                        save.CauldronP2W[4][floor(2 * this._GenINFO[100])]
                        / CustomLists.SigilDesc[floor(this._GenINFO[100])][9] * 231
                    )
                )
            elif ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1
                and save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 3:
                graphics.setFont(getFont(151))
                this._DummyText3 = CommaNotation(save.CauldronP2W[4][floor(2
                  * this._GenINFO[100])]) + ("/"
                  + CommaNotation(CustomLists.SigilDesc[floor(this._GenINFO[100])][11]))
                AdjustImgInst(
                    "width", this._UIinventory6[70], 100
                    * floor(
                        save.CauldronP2W[4][floor(2 * this._GenINFO[100])]
                        / CustomLists.SigilDesc[floor(this._GenINFO[100])][11] * 231
                    )
                )
            else:
                if ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1:
                    graphics.setFont(getFont(151))
                elif Spelunk("DoWeHaveLoreN1", 6, 0) == 1:
                    graphics.setFont(getFont(244))
                elif Ninja("EmporiumBonus", 31, 0) == 1:
                    graphics.setFont(getFont(74))
                else:
                    graphics.setFont(getFont(324))
                this._DummyText3 = "{"
                AdjustImgInst("width", this._UIinventory6[70], 23100)
            this._DummyText = str(CustomLists.SigilDesc[floor(this._GenINFO[100])][0])
            graphics.drawString(
                this._DummyText,
                round(this._DummyNumber3 + (127
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2)), this._DummyNumber4
                  + 17
            )
            graphics.setFont(getFont(80))
            graphics.drawString(
                this._DummyText3,
                round(this._DummyNumber3 + (127
                  - graphics.font.getTextWidth(this._DummyText3)
                  / Engine.SCALE / 2)), this._DummyNumber4
                  + 39
            )
            graphics.setFont(getFont(109))
            this._dummyList = []
            this._fonty = getFont(109)
            this._dummyList.push(225)
            this._dummyList.push(19)
            this._dummyList.push("temp")
            this._dummyList.push(this._fonty)
            if save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == -1:
                this._DummyList2 = linesofText("?????temp???temp????", this._dummyList)
            elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 0:
                this._DummyList2 = linesofText(
                    StringTools.replace(SigilDesc_entry, "{", str(CustomLists.SigilDesc[floor(this._GenINFO[100])][3])), this._dummyList
                )
            elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 1:
                this._DummyList2 = linesofText(
                    StringTools.replace(SigilDesc_entry, "{", str(CustomLists.SigilDesc[floor(this._GenINFO[100])][4])), this._dummyList
                )
            elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 2:
                this._DummyList2 = linesofText(
                    StringTools.replace(SigilDesc_entry, "{", str(CustomLists.SigilDesc[floor(this._GenINFO[100])][8])), this._dummyList
                )
            elif save.CauldronP2W[4][floor(1 + 2 * this._GenINFO[100])] == 3:
                this._DummyList2 = linesofText(
                    StringTools.replace(SigilDesc_entry, "{", str(CustomLists.SigilDesc[floor(this._GenINFO[100])][10])), this._dummyList
                )
            else:
                this._DummyList2 = linesofText(
                    StringTools.replace(SigilDesc_entry, "{", str(CustomLists.SigilDesc[floor(this._GenINFO[100])][12])), this._dummyList
                )
            for index2 in range(len(this._DummyList2)):
                this._DummyText = str(this._DummyList2[index2])
                graphics.drawString(
                    this._DummyText, round(this._DummyNumber3
                      + (127 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2)), this._DummyNumber4
                      + 59 + 16 * index2
                )
        for i in range(24):
            if save.CauldronP2W[4][1 + 2 * i] == -1:
                if save.CauldronP2W[4][2 * i] >= CustomLists.SigilDesc[i][1]:
                    save.CauldronP2W[4][2 * i] -= CustomLists.SigilDesc[i][1]
                    save.CauldronP2W[4][1 + 2 * i] = 0
                    if i < 23:
                        if this._UIinventoryOn6[66][i + 1] == 1:
                            removeImage(this._UIinventory6[66][i + 1])
                        if this._UIinventoryOn6[67][i + 1] == 1:
                            removeImage(this._UIinventory6[67][i + 1])
                        this._UIinventory6[66][i
                          + 1] = addImgInst("aSiga" + (i + 1) + ".png")
                        attachImageToActor(this._UIinventory6[66][i
                          + 1], this.actor, 18 + 42
                          * (i + 1 - 12 * floor((i + 1) / 12)), 334
                          + 42 * floor((i + 1) / 12), 1)
                        this._UIinventoryOn6[66][i + 1] = 1
                        attachImageToActor(this._UIinventory6[67][i
                          + 1], this.actor, 18 + 42
                          * (i + 1 - 12 * floor((i + 1) / 12)), 334
                          + 42 * floor((i + 1) / 12), 1)
                        this._UIinventory6[67][i + 1].set_alpha(0.8)
                        this._UIinventoryOn6[67][i + 1] = 1
                AdjustImgInst(
                    "height", this._UIinventory6[67][i], 100
                    * max(
                        0,
                        round(
                            37
                            - floor(
                                save.CauldronP2W[4][2 * i]
                                / CustomLists.SigilDesc[i][1] * 37
                            )
                        )
                    )
                )
                AdjustImgInst("height", this._UIinventory6[65][i], 0)
            elif save.CauldronP2W[4][1 + 2 * i] == 0:
                if save.CauldronP2W[4][2 * i] >= CustomLists.SigilDesc[i][2]:
                    save.CauldronP2W[4][1 + 2 * i] = 1
                AdjustImgInst("height", this._UIinventory6[67][i], 0)
                AdjustImgInst(
                    "height", this._UIinventory6[65][i], 100
                    * round(floor(-37 * min(1, save.CauldronP2W[4][2
                      * i] / CustomLists.SigilDesc[i][2])))
                )
            elif save.CauldronP2W[4][1 + 2 * i] == 1
                and Ninja("EmporiumBonus", 31, 0) == 1:
                if save.CauldronP2W[4][2 * i] >= CustomLists.SigilDesc[i][7]:
                    save.CauldronP2W[4][1 + 2 * i] = 2
                AdjustImgInst("height", this._UIinventory6[67][i], 0)
                AdjustImgInst(
                    "height", this._UIinventory6[65][i], 100
                    * round(floor(-37 * min(1, save.CauldronP2W[4][2
                      * i] / CustomLists.SigilDesc[i][7])))
                )
            elif save.CauldronP2W[4][1 + 2 * i] == 2
                and Spelunk("DoWeHaveLoreN1", 6, 0) == 1:
                if save.CauldronP2W[4][2 * i] >= CustomLists.SigilDesc[i][9]:
                    save.CauldronP2W[4][1 + 2 * i] = 3
                    graphics = cache.DNSM
                    if cache.DNSM.SigTotPup is set:
                        graphics = cache.DNSM
                        if cache.DNSM.SigTotPup is set:
                            deletegraphics.SigTotPup
                AdjustImgInst("height", this._UIinventory6[67][i], 0)
                AdjustImgInst(
                    "height", this._UIinventory6[65][i], 100
                    * round(floor(-37 * min(1, save.CauldronP2W[4][2
                      * i] / CustomLists.SigilDesc[i][9])))
                )
            elif save.CauldronP2W[4][1 + 2 * i] == 3
                and ResearchStuff("GreenSigilsUnlocked", 0, 0) == 1:
                if save.CauldronP2W[4][2 * i] >= CustomLists.SigilDesc[i][11]:
                    save.CauldronP2W[4][1 + 2 * i] = 4
                    graphics = cache.DNSM
                    if cache.DNSM.SigTotPup2 is set:
                        graphics = cache.DNSM
                        if cache.DNSM.SigTotPup2 is set:
                            deletegraphics.SigTotPup2
                AdjustImgInst("height", this._UIinventory6[67][i], 0)
                AdjustImgInst(
                    "height", this._UIinventory6[65][i], 100
                    * round(floor(-37 * min(1, save.CauldronP2W[4][2
                      * i] / CustomLists.SigilDesc[i][11])))
                )
            else:
                AdjustImgInst("height", this._UIinventory6[65][i], -3700)
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `CommaNotation`, `Labb`, `MainframeBonus`, `Ninja`, `ResearchStuff`, `Spelunk`, `addImgInst`, `cauldronp2wbonuses`, `drawString`, `getTextWidth`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `set_alpha`  
**Reads:** `CauldronP2W`, `CustomLists`, `DNSM`, `Money`, `OptionsListAccount`, `PixelHelperActor`  

### _event_7

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SkillNames[*]`

```python
if this.wrapper.enabled and this._GenINFO[68] == 1 and this._UIinventoryOn6[54] == 1:
    graphics.setFont(getFont(75))
    if this._GenINFO[69][0] == 0:
        this._DummyText = "Tap_a_Skill_to_enable_conversion."
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 179 + this._GenINFO[70][1]
        )
        this._DummyText = "When_earning_EXP_in_the_skill,_some"
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 199 + this._GenINFO[70][1]
        )
        this._DummyText = "of_it_will_be_turned_into_Class_EXP!"
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 214 + this._GenINFO[70][1]
        )
    else:
        this._DummyText = "Every_100_"
          + CustomLists.SkillNames[floor(this._GenINFO[69][0] - 1)]
          + "_EXP_you_get"
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 179 + this._GenINFO[70][1]
        )
        this._DummyText = "will_be_turned_into:"
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 194 + this._GenINFO[70][1]
        )
        this._DummyText = ceil(1000 * EXPconverter(this._GenINFO[69][0]))
            / 10 + "temp" + CustomLists.SkillNames[floor(this._GenINFO[69][0] - 1)]
              + "_EXP_and_" + ceil(1000 * EXPconverter(0))
              / 10 + "_Class_EXP"
        graphics.drawString(
            this._DummyText,
            round(this._GenINFO[70][0]
              + (338 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2)), 216 + this._GenINFO[70][1]
        )
    graphics.setFont(getFont(33))
    for index in range(24): # walks save.Lv0[1..24]
        if save.Lv0[index + 1] >= 0:
            this._DummyText = "Lv@" + save.Lv0[index + 1]
            graphics.drawString(
                this._DummyText, round(this._GenINFO[70][0]
                  + 38 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2 + 58 * floor(index / 3)), this._GenINFO[70][1]
                  + 65 + 47 * (index - 3 * floor(index / 3))
            )
    graphics.setFont(getFont(74))
    graphics.drawString("'", this._GenINFO[70][0] + 27, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 58, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 116, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 174, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 232, this._GenINFO[70][1] + 43)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 232, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0]
      + 27 + 232, this._GenINFO[70][1]
      + 137)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 290, this._GenINFO[70][1] + 43)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 290, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0]
      + 27 + 290, this._GenINFO[70][1]
      + 137)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 348, this._GenINFO[70][1] + 43)
    graphics.drawString("'", this._GenINFO[70][0] + 27 + 348, this._GenINFO[70][1] + 90)
    graphics.drawString("'", this._GenINFO[70][0]
      + 27 + 348, this._GenINFO[70][1]
      + 137)
```

**Uses:** `EXPconverter`, `drawString`, `getTextWidth`, `setFont`  
**Reads:** `CustomLists`, `Lv0`  

### _event_CAULDRON

**Inputs:** `e`

**Tables:** `AlchemyCoords[4]`, `AlchemyCoords[4][*]`, `AlchemyCoords[4][*][0]`, `AlchemyCoords[4][*][1]`, `AlchemyDescription[*][*][*]`, `AlchemyVialItems`, `AlchemyVialItems[*]`

```python
AlchemyCoords_entry = len(CustomLists.AlchemyCoords[4])
if this.wrapper.enabled:
    if this._GenINFO[96] != save.NONdummies[0]:
        this._customEvent_scroll6()
    if save.MenuType2 == 21 and this._UIinventoryOn6[21] == 0:
        if save.OptionsListAccount[518] == 0 and Companions(88 = Rift Hivemind) == 1:
            save.OptionsListAccount[518] = 1
            save.OptionsListAccount[383] = round(save.OptionsListAccount[383] + 50)
        if save.OptionsListAccount[518] == 1 and CompLV2(88) == 1:
            save.OptionsListAccount[518] = 2
            save.OptionsListAccount[383] = round(save.OptionsListAccount[383] + 20)
        for i in range(4):
            this._DummyRepeatIndex = i
            save.OptionsListAccount[round(371
              + 2 * this._DummyRepeatIndex)] = max(save.OptionsListAccount[round(371
              + 2 * this._DummyRepeatIndex)], save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][2][1])
            save.OptionsListAccount[round(1
              + 2 * this._DummyRepeatIndex
              + 371)] = max(save.OptionsListAccount[round(1
              + 2 * this._DummyRepeatIndex
              + 371)], save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][3][1])
        for i in range(4):
            this._DummyRepeatIndex = i
            save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][2][1] = max(save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][2][1], save.OptionsListAccount[round(371
              + 2 * this._DummyRepeatIndex)])
            save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][3][1] = max(save.CauldronInfo[8][round(this._DummyRepeatIndex)
              + 4][3][1], save.OptionsListAccount[round(1
              + 2 * this._DummyRepeatIndex
              + 371)])
        PlaySound("aBubbles")
        this._TRIGGERtext = "z"
        this._customEvent_PostOfficeIMG()
        attachImageToActor(this._UIinventory6[21], this.actor, 0, 6, 1)
        this._UIinventoryOn6[21] = 1
        for i in range(4):
            attachImageToActor(this._UIinventory6[22][i], this.actor, 2 + 83 * i, 15, 1)
            this._UIinventoryOn6[22][i] = 1
            if this._GenINFO[17] == i:
                clearFiltersForImage(this._UIinventory6[22][i])
            else:
                setFilterForImage(
                    this._UIinventory6[22][i],
                    createBrightnessFilter(-30)
                )
        attachImageToActor(this._UIinventory6[23], this.actor, 704, 15, 1)
        this._UIinventoryOn6[23] = 1
        attachImageToActor(this._UIinventory6[24], this.actor, 785, 6, 1)
        this._UIinventoryOn6[24] = 1
        this._GenINFO[18] = -1
        this._GenINFO[47] = -1
        this._GenINFO[20] = -1
        for i in range(2):
            this._DummyRepeatIndex = i
            r = []
            save.dummyActor = r
            s = save.dummyActor
            temp = save.OtherPlayers
            o = str(save.UserInfo[0])
            s.push(temp[o].ActorEvents_20._HelmetActor)
            save.DummyList = []
            save.DummyList.push(save.dummyActor[0].getAnimation())
            save.DummyList.push(save.dummyActor[0].getCurrentFrame())
            save.dummyActor[0].setAnimation("1")
            for r in range(len(save.GetPlayersUsernames)):
                o = save.PlayerDATABASE
                i = str(save.GetPlayersUsernames[r])
                if "Blank" != o[i].EquipmentOrder[0][8]:
                    o = save.PlayerDATABASE
                    o = "EquipmentHats38" != o[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][8]
                else:
                    o = false
                if o:
                    o = Engine.engine
                    i = save.PlayerDATABASE
                    save.DummyText = str(i[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][8])
                else:
                    o = Engine.engine
                    i = save.PlayerDATABASE
                    save.DummyText = str(i[str(save.GetPlayersUsernames[r])].EquipmentOrder[0][0])
                if "Blank" != save.DummyText:
                    o = save.dummyActor[0]
                    i = save.ItemDefinitionsGET
                    o.setCurrentFrame(floor(i[save.DummyText].ID + 2))
                else:
                    save.dummyActor[0].setCurrentFrame(0)
                this._UIinventory6[floor(49
                  + 2 * this._DummyRepeatIndex)][r] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
                this._UIinventory6[floor(49
                  + 2 * this._DummyRepeatIndex)][r].set_scaleY(2)
                this._UIinventory6[floor(49
                  + 2 * this._DummyRepeatIndex)][r].set_scaleX(2)
            this.actor.setAnimation(str(save.DummyList[0]))
            this.actor.setCurrentFrame(floor(save.DummyList[1]))
        if len(this._UIinventory6[73]) < 5:
            e = 0
            while e < 39:
                e += 1
                this._UIinventory6[73].push(addImgInst("Blank.png"))
                this._UIinventoryOn6[73].push(0)
            e = 0
            while e < 20:
                e += 1
                this._UIinventory6[73].push(addImgInst("AlchUpg.png"))
                this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
            this._UIinventory6[73].push(addImgInst("Blank.png"))
            this._UIinventoryOn6[73].push(0)
        this._TRIGGERtext2 = "q"
        this._customEvent_ChangeAlchemy2()
    if save.MenuType2 == 21 and this._UIinventoryOn6[21] == 1:
        if this._GenINFO[17] == 0:
            for i in range(4):
                if this._UIinventoryOn6[73][round(64 + i)] == 1:
                    AdjustImgInst(
                        "width", this._UIinventory6[73][round(64 + i)], 100
                        * round(
                            121
                            * min(
                                1,
                                save.CauldronInfo[5][i]
                                / CauldronStats("MaxCauldronQTY", i, 0, 0)
                            )
                        )
                    )
            for i in range(20):
                this._DummyRepeatIndex = i
                if this._UIinventoryOn6[73][round(40 + i)] == 1:
                    this._DummyNumber3 = 1
                    for index in range(4):
                        if "Blank" != CustomLists.AlchemyDescription[floor(this._DummyRepeatIndex / 5)][round(this._DummyRepeatIndex - 5 * floor(this._DummyRepeatIndex / 5) + 5 * save.CauldronInfo[7][floor(this._DummyRepeatIndex / 5)])][5 + index]:
                            temp = this._ItemsAndStorageOWNED
                            this._DummyNumber = temp[str(CustomLists.AlchemyDescription[floor(this._DummyRepeatIndex
                              / 5)][round(this._DummyRepeatIndex
                              - 5 * floor(this._DummyRepeatIndex / 5)
                              + 5 * save.CauldronInfo[7][floor(this._DummyRepeatIndex / 5)])][5
                              + index])]
                            this._DummyNumber2 = CauldronStats(
                                "CauldronCosts", floor(this._DummyRepeatIndex / 5),
                                round(this._DummyRepeatIndex
                                  - 5 * floor(this._DummyRepeatIndex
                                  / 5) + 5 * save.CauldronInfo[7][floor(this._DummyRepeatIndex
                                  / 5)]), index
                            )
                            if this._DummyNumber < this._DummyNumber2:
                                this._DummyNumber3 = 0
                                break
                    if save.CauldronInfo[floor(this._DummyRepeatIndex / 5)][round(this._DummyRepeatIndex - 5 * floor(this._DummyRepeatIndex / 5) + 5 * save.CauldronInfo[7][floor(this._DummyRepeatIndex / 5)])] == 0:
                        this._DummyNumber3 = 0
                    if this._DummyNumber3 == 1:
                        this._UIinventory6[73][round(i
                          + 40)].set_alpha(min(100, 100
                          * this._UIinventory6[32][i].get_scaleX())
                          / 100)
                    else:
                        this._UIinventory6[73][round(i + 40)].set_alpha(0)
        if this._GenINFO[17] != this._GenINFO[18]:
            if this._UIinventoryOn6[34] == 1:
                removeImage(this._UIinventory6[34])
                this._UIinventoryOn6[34] = 0
            if this._GenINFO[17] == 0:
                clearFiltersForImage(this._UIinventory6[22][0])
            else:
                setFilterForImage(
                    this._UIinventory6[22][0],
                    createBrightnessFilter(-30)
                )
            if this._GenINFO[17] == 1:
                clearFiltersForImage(this._UIinventory6[22][1])
            else:
                setFilterForImage(
                    this._UIinventory6[22][1],
                    createBrightnessFilter(-30)
                )
            if this._GenINFO[17] == 2:
                clearFiltersForImage(this._UIinventory6[22][2])
            else:
                setFilterForImage(
                    this._UIinventory6[22][2],
                    createBrightnessFilter(-30)
                )
            if this._GenINFO[17] == 3:
                clearFiltersForImage(this._UIinventory6[22][3])
            else:
                setFilterForImage(
                    this._UIinventory6[22][3],
                    createBrightnessFilter(-30)
                )
            if this._UIinventoryOn6[25] == 1:
                removeImage(this._UIinventory6[25])
            this._UIinventory6[25] = addImgInst("aBGUI"
              + min(this._GenINFO[17], 2)
              + ".png")
            attachImageToActor(this._UIinventory6[25], this.actor, 0, 61, 1)
            setOrderForImage(
                this._UIinventory6[25],
                getOrderForImage(this._UIinventory6[24]) - 2
            )
            this._UIinventoryOn6[25] = 1
            this._DummyNumber = 0
            this._TRIGGERtext = ""
            if this._GenINFO[18] == 0:
                this._TRIGGERtext = "a"
            elif this._GenINFO[18] == 1:
                this._TRIGGERtext = "c"
            elif this._GenINFO[18] == 2:
                this._TRIGGERtext = "e"
            elif this._GenINFO[18] == 3:
                this._TRIGGERtext = "m"
            this._customEvent_ChangeAlchemy()
            this._TRIGGERtext = ""
            if this._GenINFO[17] == 0:
                this._TRIGGERtext = "b"
            elif this._GenINFO[17] == 1:
                this._TRIGGERtext = "d"
            elif this._GenINFO[17] == 2:
                this._TRIGGERtext = "f"
            elif this._GenINFO[17] == 3:
                this._TRIGGERtext = "n"
            this._customEvent_ChangeAlchemy()
            this._GenINFO[18] = this._GenINFO[17]
            this._TRIGGERtext2 = "q"
            this._customEvent_ChangeAlchemy2()
        if this._GenINFO[17] == 2
            and abs(getMouseX() - this._GenINFO[27]) > 4
            and this._GenINFO[29] == 1
            and this._GenINFO[20] != -1:
            this._GenINFO[20] = -1
        if this._GenINFO[41] != this._GenINFO[43]:
            this._GenINFO[43] = this._GenINFO[41]
            this._GenINFO[21] = -99
        if not (this._GenINFO[44] == this._GenINFO[45]
            and this._GenINFO[51] == this._GenINFO[52]):
            this._GenINFO[45] = this._GenINFO[44]
            this._GenINFO[52] = this._GenINFO[51]
            this._GenINFO[21] = -99
        if this._GenINFO[57] != this._GenINFO[58]:
            this._DN4 = round(this._GenINFO[20] - 33)
            if save.CauldronInfo[6][floor(this._DN4)] >= 1:
                if this._GenINFO[57] == -1:
                    setFilterForImage(
                        this._UIinventory6[35],
                        createSaturationFilter(0)
                    )
                else:
                    clearFiltersForImage(this._UIinventory6[35])
            else:
                setFilterForImage(
                    this._UIinventory6[35],
                    createSaturationFilter(0)
                )
            this._GenINFO[58] = this._GenINFO[57]
            if this._UIinventoryOn6[37][12] == 1:
                removeImage(this._UIinventory6[37][12])
                this._UIinventoryOn6[37][12] = 0
            if this._UIinventoryOn6[37][16] == 1:
                removeImage(this._UIinventory6[37][16])
                this._UIinventoryOn6[37][16] = 0
            if this._UIinventoryOn6[37][13] == 1:
                removeImage(this._UIinventory6[37][13])
                this._UIinventoryOn6[37][13] = 0
            if this._UIinventoryOn6[37][17] == 1:
                removeImage(this._UIinventory6[37][17])
                this._UIinventoryOn6[37][17] = 0
            for index2 in range(2):
                this._UIinventory6[37][index2 + 12] = if this._GenINFO[57] == index2 + 2
                    then addImgInst("aBrewBoostSel" + round(this._DN4 + 5) + ".png")
                    else addImgInst("aBrewBoostSel0.png")
                attachImageToActor(this._UIinventory6[37][index2
                  + 12], this.actor, floor(this._GenINFO[32][0]
                  + (23 + 113 * index2)), floor(this._GenINFO[32][1]
                  + 156), 1)
                this._UIinventoryOn6[37][index2 + 12] = 1
            this._UIinventory6[37][16] = addImgInst("aBrewBoostBar"
              + (this._DN4 + 4) + ".png")
            attachImageToActor(this._UIinventory6[37][16], this.actor, floor(this._GenINFO[32][0]
              + 33), floor(this._GenINFO[32][1]
              + 188), 1)
            this._UIinventoryOn6[37][16] = 1
            this._UIinventory6[37][17] = addImgInst("aBrewBoostBar"
              + (this._DN4 + 4) + ".png")
            attachImageToActor(this._UIinventory6[37][17], this.actor, floor(this._GenINFO[32][0]
              + 146), floor(this._GenINFO[32][1]
              + 188), 1)
            this._UIinventoryOn6[37][17] = 1
        if this._GenINFO[46] != this._GenINFO[47]:
            for index3 in range(2):
                this._DummyRepeatIndex = 1 - index3
                for index4 in range(6):
                    if this._GenINFO[47] != -1
                        and this._UIinventoryOn6[round(49 + this._DummyRepeatIndex)][floor(index4 + 6 * this._GenINFO[47])] == 1:
                        removeImage(this._UIinventory6[round(49
                          + this._DummyRepeatIndex)][floor(index4
                          + 6 * this._GenINFO[47])])
                        this._UIinventoryOn6[round(49
                          + this._DummyRepeatIndex)][floor(index4
                          + 6 * this._GenINFO[47])] = 0
                    if len(save.GetPlayersUsernames) > index4 + 6 * this._GenINFO[46]:
                        if this._DummyRepeatIndex == 0:
                            this._UIinventory6[round(49
                              + this._DummyRepeatIndex)][floor(index4
                              + 6 * this._GenINFO[46])].set_scaleY(2)
                            this._UIinventory6[round(49
                              + this._DummyRepeatIndex)][floor(index4
                              + 6 * this._GenINFO[46])].set_scaleX(2)
                        attachImageToActor(this._UIinventory6[round(49
                          + this._DummyRepeatIndex)][floor(index4
                          + 6 * this._GenINFO[46])], this.actor, floor(790
                          + 22 * this._DummyRepeatIndex), floor(15
                          + 36 * this._DummyRepeatIndex
                          + 69 * index4), 1)
                        this._UIinventoryOn6[round(49
                          + this._DummyRepeatIndex)][floor(index4
                          + 6 * this._GenINFO[46])] = 1
            this._GenINFO[47] = this._GenINFO[46]
        if this._GenINFO[20] >= 20
            and this._GenINFO[20] <= 23
            and this._GenINFO[62] != floor(save.CauldronInfo[5][round(this._GenINFO[20] - 20)] / CauldronStats("MaxCauldronQTY", round(this._GenINFO[20] - 20), 0, 0)):
            this._GenINFO[62] = floor(save.CauldronInfo[5][round(this._GenINFO[20]
              - 20)] / CauldronStats("MaxCauldronQTY", round(this._GenINFO[20]
              - 20), 0, 0))
            this._GenINFO[21] = -1
        if this._GenINFO[20] != this._GenINFO[21]:
            this._GenINFO[21] = this._GenINFO[20]
            this._DummyNumber = 51
            for r in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                if this._UIinventoryOn6[floor(this._DummyNumber)][r] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)][r])
                    this._UIinventoryOn6[floor(this._DummyNumber)][r] = 0
            this._DummyNumber = 52
            for r in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                if this._UIinventoryOn6[floor(this._DummyNumber)][r] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)][r])
                    this._UIinventoryOn6[floor(this._DummyNumber)][r] = 0
            this._DummyNumber = 37
            for index5 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                if this._UIinventoryOn6[floor(this._DummyNumber)][index5] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)][index5])
                    this._UIinventoryOn6[floor(this._DummyNumber)][index5] = 0
            if this._UIinventoryOn6[36][0] == 1:
                removeImage(this._UIinventory6[36][0])
                this._UIinventoryOn6[36][0] = 0
            if this._UIinventoryOn6[36][1] == 1:
                removeImage(this._UIinventory6[36][1])
                this._UIinventoryOn6[36][1] = 0
            if this._UIinventoryOn6[36][2] == 1:
                removeImage(this._UIinventory6[36][2])
                this._UIinventoryOn6[36][2] = 0
            if this._UIinventoryOn6[36][3] == 1:
                removeImage(this._UIinventory6[36][3])
                this._UIinventoryOn6[36][3] = 0
            if this._UIinventoryOn6[34] == 1:
                removeImage(this._UIinventory6[34])
                this._UIinventoryOn6[34] = 0
            if this._UIinventoryOn6[35] == 1:
                removeImage(this._UIinventory6[35])
                this._UIinventoryOn6[35] = 0
            if this._GenINFO[20] != -1 and this._UIinventoryOn6[34] == 0:
                attachImageToActor(this._UIinventory6[34], this.actor, floor(this._GenINFO[32][0]), floor(this._GenINFO[32][1]), 1)
                this._UIinventoryOn6[34] = 1
                if this._GenINFO[20] < 20:
                    this._TRIGGERtext = "a"
                    this._customEvent_ChangeInfo()
                elif this._GenINFO[20] < 24:
                    this._TRIGGERtext = "b"
                    this._customEvent_ChangeInfo()
                elif this._GenINFO[20] < 33:
                    this._TRIGGERtext = "c"
                    this._customEvent_ChangeInfo()
                elif this._GenINFO[20] < 37:
                    this._TRIGGERtext = "d"
                    this._customEvent_ChangeInfo()
                elif this._GenINFO[20] < 57:
                    this._TRIGGERtext = "e"
                    this._customEvent_ChangeInfo()
        if this._GenINFO[17] == 2:
            if this._GenINFO[29] == 1:
                if abs(getMouseX() - this._GenINFO[27]) > 4:
                    this._GenINFO[22] = this._GenINFO[28]
                      + (getMouseX() - this._GenINFO[27])
            elif this._GenINFO[29] == 2:
                this._GenINFO[22] = 11 - max(0, min((getMouseX() - 6) / 750, 1.05))
                    * (CustomLists.AlchemyCoords[4][round(AlchemyCoords_entry - 1)][0]
                      - 755)
            elif abs(this._GenINFO[23]) > 2:
                this._GenINFO[23] /= 1.08
                this._GenINFO[22] += this._GenINFO[23] / 3
            else:
                this._GenINFO[23] = 0
            this._GenINFO[22] = round(max(755
              - CustomLists.AlchemyCoords[4][round(AlchemyCoords_entry
              - 1)][0], min(0, this._GenINFO[22])))
            if this._GenINFO[17] == 2:
                for i in range(20):
                    this._DN4 = min(i + 20 * this._GenINFO[25][i], round(len(CustomLists.AlchemyVialItems)
                      - 1))
                    this._DummyNumber = round(CustomLists.AlchemyCoords[4][floor(this._DN4)][0]
                      + this._GenINFO[22])
                    this._DummyNumber3 = CustomLists.AlchemyCoords[4][floor(min(i
                      + 20 * (this._GenINFO[25][i] + 1), AlchemyCoords_entry
                      - 1))][0] + this._GenINFO[22]
                    this._DummyNumber4 = CustomLists.AlchemyCoords[4][floor(max(0, min(i
                      + 20 * (this._GenINFO[25][i] + -1), AlchemyCoords_entry
                      - 1)))][0] + this._GenINFO[22]
                    if this._DummyNumber < -220
                        and this._DummyNumber3 < 850
                        and i + 20 * (this._GenINFO[25][i] + 1) <= AlchemyCoords_entry - 1
                        or this._DummyNumber > 860
                        and this._DummyNumber4 > -200
                        and this._GenINFO[25][i] > 0:
                        if this._DummyNumber < -190:
                            if i + 20 * round(this._GenINFO[25][i] + 1) <= AlchemyCoords_entry - 1:
                                this._GenINFO[25][i] = round(this._GenINFO[25][i] + 1)
                        elif this._DummyNumber > 830 and this._GenINFO[25][i] > 0:
                            this._GenINFO[25][i] = round(this._GenINFO[25][i] - 1)
                        this._DN4 = min(i + 20
                          * this._GenINFO[25][i], AlchemyCoords_entry
                          - 1)
                        this._DummyList = CustomLists.AlchemyCoords[4][floor(this._DN4)]
                        if this._UIinventoryOn6[45][i] == 1:
                            removeImage(this._UIinventory6[45][i])
                        this._UIinventory6[45][i] = addImgInst("aVials"
                          + save.CauldronInfo[4][floor(this._DN4)]
                          + ".png")
                        attachImageToActor(this._UIinventory6[45][i], this.actor, round(this._DummyList[0]
                          + this._GenINFO[22]), floor(this._DummyList[1]), 1)
                        setOrderForImage(
                            this._UIinventory6[45][i],
                            getOrderForImage(this._UIinventory6[25]) + 1
                        )
                        this._UIinventoryOn6[45][i] = 1
                        this._GenINFO[30][i] = 1
                        if this._UIinventoryOn6[46][i] == 1:
                            removeImage(this._UIinventory6[46][i])
                        this._UIinventory6[46][i] = addImgInst(CustomLists.AlchemyVialItems[floor(this._DN4)]
                          + ".png")
                        attachImageToActor(this._UIinventory6[46][i], this.actor, round(this._DummyList[0]
                          + this._GenINFO[22]), floor(this._DummyList[1]
                          + 22), 1)
                        setOrderForImage(
                            this._UIinventory6[46][i],
                            getOrderForImage(this._UIinventory6[45][i]) + 1
                        )
                        this._UIinventoryOn6[46][i] = 1
                        if save.CauldronInfo[4][floor(this._DN4)] == 0:
                            this._UIinventory6[46][i].set_alpha(0)
                        if this._UIinventoryOn6[47][i] == 1:
                            removeImage(this._UIinventory6[47][i])
                        this._UIinventory6[47][i] = addImgInst("aVialsOverlay"
                          + save.CauldronInfo[4][floor(this._DN4)]
                          + ".png")
                        attachImageToActor(this._UIinventory6[47][i], this.actor, round(this._DummyList[0]
                          + this._GenINFO[22]), floor(this._DummyList[1]), 1)
                        setOrderForImage(
                            this._UIinventory6[47][i],
                            getOrderForImage(this._UIinventory6[46][i]) + 1
                        )
                        this._UIinventoryOn6[47][i] = 1
                    this._DummyNumber = round(CustomLists.AlchemyCoords[4][floor(this._DN4)][0]
                      + this._GenINFO[22])
                    setXForImage(this._UIinventory6[44][i], this._DummyNumber + 40)
                    setXForImage(this._UIinventory6[45][i], this._DummyNumber)
                    setXForImage(this._UIinventory6[46][i], this._DummyNumber + 12)
                    setXForImage(this._UIinventory6[47][i], this._DummyNumber)
                    this._DummyNumber2 = round(CustomLists.AlchemyCoords[4][floor(this._DN4)][1])
                    this._DummyNumber3 = if this._DummyNumber2 < 133 then 0 else if this._DummyNumber2 < 215 then 1 else if this._DummyNumber2 < 293 then 2 else 3
                    if not (this._DummyNumber3 == this._GenINFO[26][i]
                        and this._GenINFO[30][i] != 1):
                        this._GenINFO[30][i] = 0
                        this._GenINFO[26][i] = this._DummyNumber3
                        if this._UIinventoryOn6[44][i] == 1:
                            removeImage(this._UIinventory6[44][i])
                        this._UIinventory6[44][i] = addImgInst("aRope"
                          + this._DummyNumber3 + ".png")
                        attachImageToActor(this._UIinventory6[44][i], this.actor, floor(this._DummyNumber
                          + 40), 65, 1)
                        this._UIinventoryOn6[44][i] = 1
                        if save.CauldronInfo[4][floor(min(i + 20 * this._GenINFO[25][i], len(CustomLists.AlchemyVialItems) - 1))] == 0:
                            this._UIinventory6[44][i].set_alpha(0)
                        else:
                            this._UIinventory6[44][i].set_alpha(1)
                for i in range(20):
                    setOrderForImage(
                        this._UIinventory6[44][i],
                        getOrderForImage(this._UIinventory6[25]) + 1
                    )
            this._GenINFO[110] = round(this._GenINFO[110] - 1)
            if this._GenINFO[110] == 15 and this._UIinventoryOn6[72] == 1:
                fadeImageTo(this._UIinventory6[72], 0, 0.3, Easing.linear)
            if this._GenINFO[110] < 0:
                this._GenINFO[110] = 265
                this._DN4 = -1
                for index6 in range(len(CustomLists.AlchemyVialItems)):
                    if this._GenINFO[109] + index6 < len(CustomLists.AlchemyVialItems):
                        if save.CauldronInfo[4][floor(this._GenINFO[109] + index6)] == 0
                            and "BallJoePickle" != CustomLists.AlchemyVialItems[floor(this._GenINFO[109] + index6)]:
                            this._DN4 = this._GenINFO[109] + index6
                            break
                    else:
                        this._GenINFO[108] += 99
                if this._DN4 != -1:
                    if this._UIinventoryOn6[72] == 1:
                        removeImage(this._UIinventory6[72])
                    this._UIinventory6[72] = addImgInst(CustomLists.AlchemyVialItems[floor(this._DN4)]
                      + "_x1.png")
                    attachImageToActor(this._UIinventory6[72], this.actor, 380, 14, 1)
                    this._UIinventory6[72].set_alpha(0)
                    fadeImageTo(this._UIinventory6[72], 1, 0.3, Easing.linear)
                    this._UIinventoryOn6[72] = 1
                this._GenINFO[108] += 1
                this._GenINFO[109] = this._DN4 + 1
                if this._GenINFO[108] > 3:
                    this._GenINFO[108] = 0
                    this._GenINFO[109] = 0
    elif save.MenuType2 != 21 and this._UIinventoryOn6[21] == 1:
        save.OptionsListAccount[34] = 0
        r = TalentCalc(-2)
        save.DummyNumber = r
        if save.SkillLevelsMAX[625] > 0:
            save.SkillLevelsMAX[625] = save.CauldronInfo[3][5] + MealBonus("TPpete")
        for index7 in range(34):
            this._DummyNumber = index7 + 21
            if index7 == 32:
                this._DummyNumber = 73
            if index7 == 33:
                this._DummyNumber = 74
            if this._DummyNumber in (21, 23, 24, 25, 34, 35):
                if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
                    removeImage(this._UIinventory6[floor(this._DummyNumber)])
                    this._UIinventoryOn6[floor(this._DummyNumber)] = 0
            else:
                for index8 in range(len(this._UIinventoryOn6[floor(this._DummyNumber)])):
                    if this._UIinventoryOn6[floor(this._DummyNumber)][index8] == 1:
                        removeImage(this._UIinventory6[floor(this._DummyNumber)][index8])
                        this._UIinventoryOn6[floor(this._DummyNumber)][index8] = 0
        this._DummyNumber = 71
        if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
            removeImage(this._UIinventory6[floor(this._DummyNumber)])
            this._UIinventoryOn6[floor(this._DummyNumber)] = 0
        this._DummyNumber = 72
        if this._UIinventoryOn6[floor(this._DummyNumber)] == 1:
            removeImage(this._UIinventory6[floor(this._DummyNumber)])
            this._UIinventoryOn6[floor(this._DummyNumber)] = 0
        this._TRIGGERtext = "lm"
        this._customEvent_ChangeAlchemy()
```

**Uses:** `AdjustImgInst`, `CauldronStats`, `CompLV2`, `Companions`, `MealBonus`, `PlaySound`, `TalentCalc`, `_customEvent_ChangeAlchemy`, `_customEvent_ChangeAlchemy2`, `_customEvent_ChangeInfo`, `_customEvent_PostOfficeIMG`, `_customEvent_scroll6`, `addImgInst`, `getAnimation`, `getCurrentFrame`, `get_scaleX`, `push`, `setAnimation`, `setCurrentFrame`, `set_alpha`, `set_scaleX`, `set_scaleY`  
**Reads:** `CauldronInfo`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyText`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType2`, `NONdummies`, `OptionsListAccount`, `OtherPlayers`, `PlayerDATABASE`, `SkillLevelsMAX`, `UserInfo`, `dummyActor`  

### _event_coinshopP2w

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CauldronP2Wbonuses[0][*]`, `CauldronP2Wbonuses[0][*][0]`, `CauldronP2Wbonuses[0][*][1]`, `CauldronP2Wbonuses[0][*][2]`, `CauldronP2Wbonuses[1][*]`, `CauldronP2Wbonuses[1][*][0]`, `CauldronP2Wbonuses[1][*][1]`, `CauldronP2Wbonuses[1][*][2]`, `CauldronP2Wbonuses[2][*]`, `CauldronP2Wbonuses[2][*][0]`, `CauldronP2Wbonuses[2][*][1]`, `CauldronP2Wbonuses[2][*][2]`, `CauldronP2Wbonuses[3][*]`, `CauldronP2Wbonuses[3][*][0]`, `CauldronP2Wbonuses[3][*][1]`, `CauldronP2Wbonuses[3][*][2]`

```python
if this.wrapper.enabled and this._GenINFO[17] == 3 and this._UIinventoryOn6[24] == 1:
    if this._GenINFO[72] == -1:
        this._DummyText = "CAULDRONS"
        graphics.setFont(getFont(253))
    elif this._GenINFO[72] == 0:
        this._DummyText = "POWER_CAULDRON"
        graphics.setFont(getFont(247))
    elif this._GenINFO[72] == 1:
        this._DummyText = "QUICC_CAULDRON"
        graphics.setFont(getFont(248))
    elif this._GenINFO[72] == 2:
        this._DummyText = "HIGH-IQ_CAULDRON"
        graphics.setFont(getFont(250))
    elif this._GenINFO[72] == 3:
        this._DummyText = "KAZAM_CAULDRON"
        graphics.setFont(getFont(249))
    graphics.drawString(
        this._DummyText,
        round(176 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 95
    )
    graphics.setFont(getFont(75))
    if this._GenINFO[72] != -1:
        for index in range(6):
            this._DummyRepeatIndex = index
            if index < 3:
                this._DummyText = if this._DummyRepeatIndex == 0 then "Speed" else if this._DummyRepeatIndex == 1 then "New_Bubble" else "Boost_Req"
                graphics.setFont(getFont(109))
                graphics.drawString(
                    this._DummyText,
                    round(136 + 79 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 143
                )
                this._DummyText = "LV_" + save.CauldronP2W[0][floor(this._DummyRepeatIndex
                  + 3 * this._GenINFO[72])]
                graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText,
                    round(136 + 79 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 160
                )
            graphics.setFont(getFont(109))
            if not (index != 0 and index != 1 and index != 5):
                this._DummyList = CustomLists.CauldronP2Wbonuses[0][index
                  - 3 * floor(index / 5)]
                this._DummyText = str(FormatBonuses(cauldronp2wbonuses("CauldronBonus", 0, this._GenINFO[72], str((index - 3 * floor(index / 5)))), str(this._DummyList[2]), this._DummyList[0], this._DummyList[1]))
            if index == 0:
                this._DummyText = "+" + this._DummyText + "%_Total"
                this._Xdraw = 78
            elif index == 1:
                this._DummyText += "x_New"
                this._Xdraw = 183
            elif index == 2:
                this._DummyText = "Boost_Reqs"
                this._Xdraw = 279
            elif index == 3:
                this._DummyText = "Cauldron_Speed"
                this._Xdraw = 78
            elif index == 4:
                this._DummyText = "Bubble_odds"
                this._Xdraw = 183
            elif index == 5:
                this._DummyText += "%_lower"
                this._Xdraw = 279
            graphics.drawString(
                this._DummyText,
                round(this._Xdraw - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 206 + 14
                  * floor(this._DummyRepeatIndex
                  / 3)
            )
    else:
        graphics.setFont(getFont(106))
        this._Xdraw = 124
        this._Ydraw = 197
        graphics.drawString("(", this._Xdraw, this._Ydraw)
        this._Xdraw = 218
        this._Ydraw = 197
        graphics.drawString("(", this._Xdraw, this._Ydraw)
        graphics.setFont(getFont(75))
        this._DummyText = "Tap_on_a_cauldron_to_see_its_Upgrades."
        graphics.drawString(
            this._DummyText,
            round(174 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 206
        )
        this._DummyText = "_Max_Upgrade_LVs_are_shown_below:"
        graphics.drawString(
            this._DummyText,
            round(174 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 220
        )
        for index2 in range(3):
            this._DummyRepeatIndex = index2
            for index3 in range(3):
                if index3 == 0:
                    this._DummyText = if this._DummyRepeatIndex == 0 then "Speed" else if this._DummyRepeatIndex == 1 then "New_Bubble" else "Boost_Req"
                    graphics.setFont(getFont(75))
                elif index3 == 1:
                    this._DummyText = ")"
                    graphics.setFont(getFont(106))
                elif index3 == 2:
                    this._DummyText = str(cauldronp2wbonuses("CauldronLvMAX", 0, 0, str(this._DummyRepeatIndex)))
                    graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText,
                    round(61 + 112 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 11
                      * index3 - 6 * floor(index3
                      / 2) + 242
                )
    getFont(253).set_letterSpacing(-2)
    graphics.setFont(getFont(253))
    if this._GenINFO[76] == -1:
        this._DummyText = "LIQUIDS"
    elif this._GenINFO[76] == 0:
        this._DummyText = "WATER_DROPS"
    elif this._GenINFO[76] == 1:
        this._DummyText = "LIQUID_N}"
    elif this._GenINFO[76] == 2:
        this._DummyText = "TRENCH_H}O"
    elif this._GenINFO[76] == 3:
        this._DummyText = "TOXIC_HG"
    graphics.drawString(
        this._DummyText,
        round(478 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 95
    )
    getFont(253).set_letterSpacing(0)
    graphics.setFont(getFont(75))
    if this._GenINFO[76] != -1:
        for index4 in range(4):
            this._DummyRepeatIndex = index4
            if index4 < 2:
                this._DummyText = if this._DummyRepeatIndex == 0 then "Regen" else "Capacity"
                graphics.setFont(getFont(109))
                graphics.drawString(
                    this._DummyText,
                    round(469 + 81 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 143
                )
                this._DummyText = "LV_" + save.CauldronP2W[1][floor(this._DummyRepeatIndex
                  + 2 * this._GenINFO[76])]
                graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText,
                    round(469 + 81 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 160
                )
            graphics.setFont(getFont(109))
            if not (index4 != 0 and index4 != 1):
                this._DummyList = CustomLists.CauldronP2Wbonuses[1][index4]
                this._DummyText = str(FormatBonuses(cauldronp2wbonuses("CauldronBonus", 1, this._GenINFO[76], str(index4)), str(this._DummyList[2]), this._DummyList[0], this._DummyList[1]))
            if index4 == 0:
                this._DummyText = "+" + this._DummyText + "%_Total"
            elif index4 == 1:
                this._DummyText = "+" + this._DummyText + "_Max"
            elif index4 == 2:
                this._DummyText = "Regen_Speed"
            elif index4 == 3:
                this._DummyText = "Liquid_Cap"
            graphics.drawString(
                this._DummyText,
                round(424 + 108 * (this._DummyRepeatIndex
                  - 2 * floor(this._DummyRepeatIndex / 2))
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 206 + 14
                  * floor(this._DummyRepeatIndex
                  / 2)
            )
    else:
        graphics.setFont(getFont(33))
        for index5 in range(3):
            this._DummyNumber = cauldronp2wbonuses("LiquidCauldronLvReq", index5
              + 1, 0, "0")
            if this._DummyNumber > this._GenINFO[86]:
                this._DummyText = str(this._DummyNumber)
                graphics.drawString(
                    this._DummyText,
                    round(402 + 54 * (index5 + 1)
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 168
                      - 15 * (index5 + 1 - 2 * floor((index5 + 1) / 2))
                )
        graphics.setFont(getFont(106))
        graphics.drawString("(", 469, 197)
        graphics.setFont(getFont(75))
        this._DummyText = "Tap_a_liquid_to_see_its_Upgrades."
        graphics.drawString(
            this._DummyText,
            round(478 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 206
        )
        this._DummyText = "Max_Upgrade_LVs_shown_below:"
        graphics.drawString(
            this._DummyText,
            round(478 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 220
        )
        t = 0
        this._DummyRepeatIndex = 0
        while t < 3:
            n = t
            t += 1
            if n == 0:
                this._DummyText = if this._DummyRepeatIndex == 0 then "Regen_Rate" else "Capacity"
                graphics.setFont(getFont(75))
            elif n == 1:
                this._DummyText = ")"
                graphics.setFont(getFont(106))
            elif n == 2:
                this._DummyText = str(cauldronp2wbonuses("CauldronLvMAX", 1, 0, str(this._DummyRepeatIndex)))
                graphics.setFont(getFont(33))
            graphics.drawString(
                this._DummyText,
                round(422 + 112 * this._DummyRepeatIndex
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 11 * n
                  - 6 * floor(n / 2) + 242
            )
        this._DummyRepeatIndex = 1
        t = 0
        while t < 3:
            n = t
            t += 1
            if n == 0:
                this._DummyText = if this._DummyRepeatIndex == 0 then "Regen_Rate" else "Capacity"
                graphics.setFont(getFont(75))
            elif n == 1:
                this._DummyText = ")"
                graphics.setFont(getFont(106))
            elif n == 2:
                this._DummyText = str(cauldronp2wbonuses("CauldronLvMAX", 1, 0, str(this._DummyRepeatIndex)))
                graphics.setFont(getFont(33))
            graphics.drawString(
                this._DummyText,
                round(422 + 112 * this._DummyRepeatIndex
                  - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), 11 * n
                  - 6 * floor(n / 2) + 242
            )
    graphics.setFont(getFont(75))
    for i in range(2):
        this._DummyRepeatIndex = i
        this._DummyText = if this._DummyRepeatIndex == 0 then "Attempts" else "RNG"
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyText,
            round(656 + 76 * this._DummyRepeatIndex
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 143
        )
        this._DummyText = "LV_" + save.CauldronP2W[2][floor(this._DummyRepeatIndex)]
        graphics.setFont(getFont(33))
        graphics.drawString(
            this._DummyText,
            round(656 + 76 * this._DummyRepeatIndex
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 160
        )
        graphics.setFont(getFont(109))
        if not (this._GenINFO[80] != 0 and this._GenINFO[80] != 1):
            this._DummyList = CustomLists.CauldronP2Wbonuses[2][i]
            this._DummyText = str(FormatBonuses(cauldronp2wbonuses("CauldronBonus", 2, this._GenINFO[80], str(i)), str(this._DummyList[2]), this._DummyList[0], this._DummyList[1]))
        if this._GenINFO[80] == -1:
            this._DummyText = if i == 0 then "See_'Alchemy_2'_Hint" else "in_Codex_for_info"
        elif this._GenINFO[80] == 0:
            if i == 0:
                this._DummyText = "+" + this._DummyText + "_Daily_Vial"
            elif i == 1:
                this._DummyText = "Attempts"
        elif i == 0:
            this._DummyText += "%_chance_for_an"
        elif i == 1:
            this._DummyText = "epic_gamer_moment"
        graphics.drawString(
            this._DummyText,
            round(694 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 206 + 14
              * floor(this._DummyRepeatIndex)
        )
        if this._GenINFO[80] == -1:
            i = 0
            this._DummyRepeatIndex = 0
            while i < 3:
                n = i
                i += 1
                if n == 0:
                    this._DummyText = if this._DummyRepeatIndex == 0 then "Attempts" else "RNG"
                    graphics.setFont(getFont(75))
                elif n == 1:
                    this._DummyText = ")"
                    graphics.setFont(getFont(106))
                elif n == 2:
                    this._DummyText = str(cauldronp2wbonuses("CauldronLvMAX", 2, this._DummyRepeatIndex, "0"))
                    graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText,
                    round(656 + 76 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 11
                      * n - 6 * floor(n / 2) + 242
                )
            this._DummyRepeatIndex = 1
            i = 0
            while i < 3:
                n = i
                i += 1
                if n == 0:
                    this._DummyText = if this._DummyRepeatIndex == 0 then "Attempts" else "RNG"
                    graphics.setFont(getFont(75))
                elif n == 1:
                    this._DummyText = ")"
                    graphics.setFont(getFont(106))
                elif n == 2:
                    this._DummyText = str(cauldronp2wbonuses("CauldronLvMAX", 2, this._DummyRepeatIndex, "0"))
                    graphics.setFont(getFont(33))
                graphics.drawString(
                    this._DummyText,
                    round(656 + 76 * this._DummyRepeatIndex
                      - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 11
                      * n - 6 * floor(n / 2) + 242
                )
    for i in range(2):
        this._DummyRepeatIndex = i
        this._DummyText = if this._DummyRepeatIndex == 0 then "Alch_Spd" else "Extra_EXP"
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DummyText,
            round(646 + 77 * this._DummyRepeatIndex
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 338
        )
        this._DummyText = "LV_" + save.CauldronP2W[3][floor(this._DummyRepeatIndex)]
        graphics.setFont(getFont(33))
        graphics.drawString(
            this._DummyText,
            round(646 + 77 * this._DummyRepeatIndex
              - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), 352
        )
        graphics.setFont(getFont(109))
        if i == 0:
            for index6 in range(3):
                if this._GenINFO[82] != -1:
                    this._DummyList = CustomLists.CauldronP2Wbonuses[3][floor(this._GenINFO[82])]
                    this._DummyText = str(FormatBonuses(cauldronp2wbonuses("CauldronBonus", 3, this._GenINFO[82], "0"), str(this._DummyList[2]), this._DummyList[0], this._DummyList[1]))
                this._DummyText = if this._GenINFO[82] == -1 then if index6 == 0 then "These_upgrades_boost_all_players" else if index6 == 1 then "Max_Upgrade_LV_for_both_is:"
                  + this._GenINFO[86] else "(Based_on_your_highest_Alch_Lv)" else if this._GenINFO[82] == 0 then "+"
                  + this._DummyText + "%_Speed_per_Alchemy_Lv" else this._DummyText
                  + "%_extra_EXP_gain."
                if not (index6 != 0 and this._GenINFO[82] != -1):
                    graphics.drawString(
                        this._DummyText, round(657
                          - graphics.font.getTextWidth(this._DummyText)
                          / Engine.SCALE / 2), 383
                          + 14 * index6 + 8 * ceil(index6
                          / 3)
                    )
```

**Uses:** `FormatBonuses`, `cauldronp2wbonuses`, `drawString`, `getTextWidth`, `setFont`, `set_letterSpacing`  
**Reads:** `CauldronP2W`, `CustomLists`  

### _event_postoffice

**Tables:** `PostOffUpgradeInfo[*][15]`

```python
if this.wrapper.enabled and save.MenuType2 == 20 and this._UIinventoryOn6[0] == 1:
    if getMouseX() > 181 + this._GenINFO[0]
        and getMouseX() < 793 + this._GenINFO[0]
        and getMouseY() > 35 + this._GenINFO[6]
        and getMouseY() < 84 + this._GenINFO[6]:
        this._DummyNumber = min(
            floor(
                (
                    getMouseX() - (179 + this._GenINFO[0]) - 26
                    * min(max(floor((getMouseX() - (179 + this._GenINFO[0]))
                      / 415), 0), 1)
                ) / 83
            ), 6
        )
        if this._DummyNumber < 1
            or this._DummyNumber == 1
            or this._DummyNumber == 6
            or this._DummyNumber == 5
            and this._GenINFO[99] == 1:
            this._GenINFO[1] = this._DummyNumber
        if not (this._DummyNumber != 5 and this._DummyNumber != 6):
            this._GenINFO[3] = -1
        this._GenINFO[5] = if this._DummyNumber == 6 and this._GenINFO[99] == 1 then 1 else 0
    if this._GenINFO[1] == 5 or this._GenINFO[1] == 6:
        if this._GenINFO[3] != -1:
            if IsXYmouseWithinBounds(615 + this._GenINFO[0], 773 + this._GenINFO[0], 301 + this._GenINFO[6], 369 + this._GenINFO[6]) == 1:
                this._DummyNumber = round(
                    floor((getMouseX() - (615 + this._GenINFO[0])) / 83) + 2
                    * floor((getMouseY() - (301 + this._GenINFO[6])) / 38)
                )
                this._GenINFO[9] = if this._DummyNumber == 0 then 1 else if this._DummyNumber == 1 then 5 else if this._DummyNumber == 2 then 25 else 100
                this._TRIGGERtext = "e"
                this._customEvent_PostOfficeIMG()
            if IsXYmouseWithinBounds(615 + this._GenINFO[0], 773 + this._GenINFO[0], 379 + this._GenINFO[6], 415 + this._GenINFO[6]) == 1:
                if save.OptionsListAccount[34] == 0:
                    if PostOfficeINFO("AvailablePoints", 0, "a") >= this._GenINFO[9]
                        and save.PostOfficeInfo[3][floor(this._GenINFO[3])][0] + this._GenINFO[9] < CustomLists.PostOffUpgradeInfo[floor(this._GenINFO[3])][15]:
                        this._DummyNumber4 = this._GenINFO[9]
                        if this._GenINFO[9] >= 99:
                            this._DummyNumber4 = 22
                        elif this._GenINFO[9] >= 24:
                            this._DummyNumber4 = 10
                        if this._GenINFO[103] >= 50:
                            this._DummyNumber4 = min(5, this._DummyNumber4)
                        t = 0
                        i = floor(this._DummyNumber4)
                        while t < i:
                            s = [t++]
                            this._DummyNumber2 = 0.1 * floor(s[0] / 10) + 0.05
                            runLater(1000 * this._DummyNumber2, this.actor) with t = s given i:
                                save.PopupType = 7
                                save.DummyNumber = 1.1 + 0.1 * t[0]
                                save.DummyNumber4 = this._GenINFO[3]
                                createRecycledActor(
                                    getActorType(40),
                                    getMouseX() - 54,
                                    getMouseY() - 29, 0
                                )
                                this._GenINFO[103] += 1
                                runLater(3000, this.actor):
                                    this._GenINFO[103] += -1
                        save.PostOfficeInfo[3][floor(this._GenINFO[3])][0] += this._GenINFO[9]
                        save.DummyNumber = TalentCalc(0 = HEALTH BOOSTER)
                        this._TRIGGERtext = "e"
                        this._customEvent_PostOfficeIMG()
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
        if IsXYmouseWithinBounds(194 + this._GenINFO[0], 588 + this._GenINFO[0], 97 + this._GenINFO[6], 407 + this._GenINFO[6]) == 1
            and (this._DummyNumber = round(floor((getMouseX() - (194 + this._GenINFO[0])) / 100) + (4 * floor((getMouseY() - (97 + this._GenINFO[6])) / 105) + 12 * this._GenINFO[5])), this._DummyNumber2 = round(floor((getMouseX() - (194 + this._GenINFO[0])) / 100) + 4 * floor((getMouseY() - (97 + this._GenINFO[6])) / 105)), this._GenINFO[5] != 1 or not (this._DummyNumber == 15 or this._DummyNumber > 18) or this._DummyNumber == 15 and Breeding("PetArenaBonus", "0", 3, 0) == 1 or this._DummyNumber == 19 and Breeding("PetArenaBonus", "0", 6, 0) == 1 or this._DummyNumber == 20 and Breeding("PetArenaBonus", "0", 9, 0) == 1 or this._DummyNumber == 21 and Sailing("ArtifactBonus", 6, 0) >= 1 or this._DummyNumber == 22 and Sailing("ArtifactBonus", 14, 0) >= 1 or this._DummyNumber == 23 and Sailing("ArtifactBonus", 22, 0) >= 1):
            if this._DummyNumber == this._GenINFO[3]:
                this._GenINFO[3] = -1
                this._TRIGGERtext = "bd"
                this._customEvent_PostOfficeIMG()
            else:
                this._GenINFO[3] = this._DummyNumber
            if this._DummyNumber != -1:
                setXForImage(this._UIinventory6[16], round(197
                  + this._GenINFO[0] + 100 * (this._DummyNumber
                  - 4 * floor(this._DummyNumber / 4))))
                setYForImage(this._UIinventory6[16], round(102
                  + this._GenINFO[6] + 107 * (floor(this._DummyNumber / 4)
                  - 3 * floor(this._DummyNumber / 12))))
                this._UIinventory6[16].set_alpha(1)
            else:
                this._UIinventory6[16].set_alpha(0)
    else:
        if IsXYmouseWithinBounds(181 + this._GenINFO[0], 793 + this._GenINFO[0], 376 + this._GenINFO[6], 406 + this._GenINFO[6]) == 1:
            if this._GenINFO[1] != 6:
                this._GenINFO[12] = 0
                if save.OptionsListAccount[34] == 0:
                    this._DummyNumber = min(floor((getMouseX()
                      - (181 + this._GenINFO[0]))
                      / 198), 2) + 3 * this._GenINFO[1]
                    this._DummyNumber2 = min(floor((getMouseX()
                      - (181 + this._GenINFO[0]))
                      / 198), 2)
                    if this._GenINFO[8] >= this._GenINFO[7][floor(this._DummyNumber)]:
                        if this._GenINFO[11] == 0:
                            Reg_ach_add_status(104, 1)
                            if not (AchieveStatus(104 = Ink Blot) == 20
                                and randomFloat() < 0.2):
                                i = save.CurrenciesOwned
                                i.SilverPens = save.CurrenciesOwned.SilverPens - 1
                            save.PostOfficeInfo[1][floor(this._DummyNumber)][2] = 1
                              + save.PostOfficeInfo[1][floor(this._DummyNumber)][2]
                            OfficeboxOrders("Change", this._DummyNumber)
                            this._GenINFO[11] = -1
                            this._TRIGGERtext = "ac"
                            this._customEvent_PostOfficeIMG()
                        elif save.PostOfficeInfo[0][floor(this._DummyNumber)][2] == 0:
                            if this._GenINFO[11] != 1:
                                i = this._ItemsAndStorageOWNED
                                t = save.PostOfficeInfo[0]
                                t = i[str(t[floor(this._DummyNumber)][0])] >= save.PostOfficeInfo[0][floor(this._DummyNumber)][1]
                            else:
                                t = true
                            if t:
                                this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyNumber)][4])
                                this._DummyNumber3 = ceil(
                                    save.PostOfficeInfo[2][floor(this._DummyNumber)][5]
                                    / MaxCapacity(str(save.ItemDefinitionsGET[this._DummyText].typeGen))
                                )
                                this._DummyText = str(save.PostOfficeInfo[2][floor(this._DummyNumber)][6])
                                if "Blank" != this._DummyText:
                                    this._DummyNumber3 += ceil(
                                        save.PostOfficeInfo[2][floor(this._DummyNumber)][7]
                                        / MaxCapacity(str(save.ItemDefinitionsGET[this._DummyText].typeGen))
                                    )
                                if save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Blank >= this._DummyNumber3:
                                    this._GenINFO[12] = 1
                            if this._GenINFO[12] == 1:
                                PlaySound("aSignature")
                                this._GenINFO[12] = 0
                                this._GenINFO[13] = 0
                                if this._GenINFO[11] != 1:
                                    removeitems(
                                        str(save.PostOfficeInfo[0][floor(this._DummyNumber)][0]),
                                        save.PostOfficeInfo[0][floor(this._DummyNumber)][1], "InventoryStorage"
                                    )
                                else:
                                    i = save.CurrenciesOwned
                                    i.GoldPens = save.CurrenciesOwned.GoldPens - 1
                                    this._GenINFO[13] = 1
                                OfficeboxOrders("Complete", this._DummyNumber)
                                TaskProgress(-1, 12, "Guild", 1)
                                save.DummyNumber4 = this._GenINFO[1]
                                save.PopupType = 8
                                createRecycledActor(
                                    getActorType(40), 237
                                      + this._GenINFO[0]
                                      + 198 * this._DummyNumber2, 353
                                      + this._GenINFO[6], 0
                                )
                                save.PopupType = 9
                                save.DummyNumber4 = this._GenINFO[1]
                                createRecycledActor(
                                    getActorType(40), 187
                                      + this._GenINFO[0]
                                      + 198 * this._DummyNumber2, 314
                                      + this._GenINFO[6], 0
                                )
                                this._GenINFO[13] = 0
                                this._GenINFO[11] = -1
                                this._TRIGGERtext = "ac"
                                this._customEvent_PostOfficeIMG()
                                this._TRIGGERtext = "z"
                                this._customEvent_PostOfficeIMG()
                else:
                    save.PopupType = 143
                    save.DummyNumber = 0
                    createRecycledActor(
                        getActorType(40),
                        getMouseX(),
                        getMouseY(), 0
                    )
        elif this._GenINFO[11] != 0
            or IsXYmouseWithinBounds(134, 201, 224, 266) != 1
            and IsXYmouseWithinBounds(332, 399, 230, 266) != 1
            and IsXYmouseWithinBounds(530, 597, 230, 266) != 1:
            if IsXYmouseWithinBounds(106, 203, 230, 266) == 1
                or IsXYmouseWithinBounds(304, 401, 230, 266) == 1
                or IsXYmouseWithinBounds(502, 599, 230, 266) == 1:
                this._DummyNumber = min(floor((getMouseX() - 70) / 198), 2)
                if save.PostOfficeInfo[1][floor(this._DummyNumber + 3 * this._GenINFO[1])][1] < -2:
                    OfficeboxOrders("Change", this._DummyNumber + 3 * this._GenINFO[1])
                    save.PostOfficeInfo[1][floor(this._DummyNumber
                      + 3 * this._GenINFO[1])][1] = 0
                    this._GenINFO[11] = -1
                    this._TRIGGERtext = "ac"
                    this._customEvent_PostOfficeIMG()
            else:
                this._GenINFO[11] = -1
                this._TRIGGERtext = "ac"
                this._customEvent_PostOfficeIMG()
        else:
            this._DummyNumber = min(floor((getMouseX() - 134) / 198), 2)
            if save.PostOfficeInfo[1][floor(this._DummyNumber + 3 * this._GenINFO[1])][2] > 4:
                save.PostOfficeInfo[1][floor(this._DummyNumber
                  + 3 * this._GenINFO[1])][2] = 0
            this._GenINFO[11] = -1
        if IsXYmouseWithinBounds(174 + this._GenINFO[0], 255 + this._GenINFO[0], 418 + this._GenINFO[6], 467 + this._GenINFO[6]) == 1
            and save.CurrenciesOwned.SilverPens >= 1:
            this._GenINFO[11] = if this._GenINFO[11] == 0 then -1 else 0
            this._TRIGGERtext = "ac"
            this._customEvent_PostOfficeIMG()
        if IsXYmouseWithinBounds(682 + this._GenINFO[0], 763 + this._GenINFO[0], 418 + this._GenINFO[6], 467 + this._GenINFO[6]) == 1
            and save.CurrenciesOwned.GoldPens >= 1:
            this._GenINFO[11] = if this._GenINFO[11] == 1 then -1 else 1
            this._TRIGGERtext = "ac"
            this._customEvent_PostOfficeIMG()
        (IsXYmouseWithinBounds(255 + this._GenINFO[0], 292
          + this._GenINFO[0], 418 + this._GenINFO[6], 467
          + this._GenINFO[6]) == 1) = IsXYmouseWithinBounds(763
          + this._GenINFO[0], 800 + this._GenINFO[0], 418
          + this._GenINFO[6], 467 + this._GenINFO[6]) == 1
```

**Uses:** `AchieveStatus`, `Breeding`, `IsXYmouseWithinBounds`, `MaxCapacity`, `OfficeboxOrders`, `PlaySound`, `PostOfficeINFO`, `Reg_ach_add_status`, `Sailing`, `TalentCalc`, `TaskProgress`, `_customEvent_PostOfficeIMG`, `removeitems`, `set_alpha`  
**Reads:** `CurrenciesOwned`, `CustomLists`, `DummyNumber`, `DummyNumber4`, `ItemDefinitionsGET`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `PostOfficeInfo`  

### _event_released

**Tables:** `AlchemyCoords[4][*]`, `AlchemyCoords[4][*][0]`, `AlchemyCoords[4][*][1]`, `AlchemyDescription[*][*][10]`, `AlchemyDescription[4]`, `AlchemyDescription[4][*][*]`, `AlchemyVialItems[*]`

```python
if this.wrapper.enabled and save.MenuType2 == 21 and this._UIinventoryOn6[21] == 1:
    if IsXYmouseWithinBounds(556, 654, 9, 58) == 1 and save.OptionsListAccount[70] < 3:
        if not (this._GenINFO[17] != 0
            or save.OptionsListAccount[70] != 0
            and save.OptionsListAccount[70] != 2):
            if save.OptionsListAccount[70] == 0:
                save.OptionsListAccount[70] = 1
            else:
                save.OptionsListAccount[70] = 3
        if not (this._GenINFO[17] != 1
            or save.OptionsListAccount[70] != 0
            and save.OptionsListAccount[70] != 1):
            if save.OptionsListAccount[70] == 0:
                save.OptionsListAccount[70] = 2
            else:
                save.OptionsListAccount[70] = 3
    if IsXYmouseWithinBounds(2, 329, 11, 56) == 1:
        this._DummyNumber = min(floor((getMouseX() - 2) / 83), 3)
        this._GenINFO[17] = this._DummyNumber
        this._GenINFO[20] = -1
    elif IsXYmouseWithinBounds(700, 777, 10, 52) == 1:
        save.OptionsListAccount[34] = 0
        save.MenuType = 0
        save.MenuType2 = 0
    if IsXYmouseWithinBounds(788, 960, 426, 464) == 1:
        if getMouseX() < 872:
            if this._GenINFO[46] > 0:
                this._GenINFO[46] -= 1
                this._TRIGGERtext = "k"
                this._customEvent_ChangeAlchemy()
        elif this._GenINFO[46] + 1 < ceil(len(save.GetPlayersUsernames) / 6):
            this._GenINFO[46] += 1
            this._TRIGGERtext = "k"
            this._customEvent_ChangeAlchemy()
    if IsXYmouseWithinBounds(793, 952, 14, 420) == 1:
        this._DummyNumber2 = floor((getMouseY() - 14) / 69)
        if this._GenINFO[100] != -1:
            if floor(save.CauldronJobs[1][floor(this._DummyNumber2 + 6 * this._GenINFO[46])]) == floor(100 + this._GenINFO[100]):
                save.CauldronJobs[1][floor(this._DummyNumber2
                  + 6 * this._GenINFO[46])] = -1
                this._TRIGGERtext2 = "p"
                this._customEvent_ChangeAlchemy2()
            else:
                e = 0
                while e < 4:
                    t = e++
                    if round(10 * (100 + (this._GenINFO[100] + (t + 1) / 10))) / 10 not in save.CauldronJobs[1]:
                        for index in range(8):
                            if this._DummyNumber2 + 6 * this._GenINFO[46] in save.CauldronJobs[0][index]:
                                save.CauldronJobs[0][index][save.CauldronJobs[0][index].indexOf(this._DummyNumber2
                                  + 6 * this._GenINFO[46])] = -1
                                break
                        save.CauldronJobs[1][floor(this._DummyNumber2
                          + 6 * this._GenINFO[46])] = round(10
                          * (100 + (this._GenINFO[100] + (t + 1) / 10)))
                          / 10
                        this._TRIGGERtext2 = "p"
                        this._customEvent_ChangeAlchemy2()
                        break
        else:
            this._CauldronType = -1
            if this._GenINFO[20] >= 20
                and this._GenINFO[20] <= 23
                and this._GenINFO[44] == 0:
                this._CauldronType = 0
            elif this._GenINFO[20] >= 33 and this._GenINFO[20] <= 36:
                this._CauldronType = 1
            if this._CauldronType != -1
                and this._DummyNumber2 + 6 * this._GenINFO[46] < len(save.GetPlayersUsernames):
                this._DN4 = if this._CauldronType == 0 then round(this._GenINFO[20]
                  - 20) else round(this._GenINFO[20]
                  - 33 + 4)
                this._DummyNumber3 = save.CauldronJobs[1][floor(this._DummyNumber2
                  + 6 * this._GenINFO[46])]
                this._DN5 = 0
                for t in range(round(8 - 4 * this._CauldronType)):
                    if save.CauldronJobs[0][floor(this._DN4)][t] == -1
                        and this._GenINFO[48][floor(this._DN4)] > t:
                        this._DN5 = 1
                        break
                if this._DN5 == 1 or this._DummyNumber3 == this._DN4:
                    if this._DummyNumber3 != -1:
                        e = 0
                        while e < round(8 - 4 * this._CauldronType):
                            t = e++
                            if not (this._DummyNumber3 < 99.9):
                                for index2 in range(8):
                                    if this._DummyNumber2 + 6 * this._GenINFO[46] in save.CauldronJobs[0][index2]:
                                        save.CauldronJobs[0][index2][save.CauldronJobs[0][index2].indexOf(this._DummyNumber2
                                          + 6 * this._GenINFO[46])] = -1
                                        break
                                save.CauldronJobs[1][floor(this._DummyNumber2
                                  + 6 * this._GenINFO[46])] = -1
                                this._TRIGGERtext = "X"
                                this._DummyNumber = this._DN4
                                this._customEvent_ChangeInfo()
                                break
                            if save.CauldronJobs[0][floor(this._DummyNumber3)][t] == this._DummyNumber2 + 6 * this._GenINFO[46]:
                                save.CauldronJobs[1][floor(this._DummyNumber2
                                  + 6 * this._GenINFO[46])] = -1
                                save.CauldronJobs[0][floor(this._DummyNumber3)][t] = -1
                                this._TRIGGERtext = "X"
                                this._DummyNumber = this._DN4
                                this._customEvent_ChangeInfo()
                                break
                    this._DN4 = if this._CauldronType == 0 then round(this._GenINFO[20]
                      - 20) else round(this._GenINFO[20]
                      - 33 + 4)
                    if this._DummyNumber3 != this._DN4:
                        for index3 in range(round(8 - 4 * this._CauldronType)):
                            if save.CauldronJobs[0][floor(this._DN4)][index3] == -1
                                and this._GenINFO[48][floor(this._DN4)] > index3:
                                save.CauldronJobs[0][floor(this._DN4)][index3] = this._DummyNumber2
                                  + 6 * this._GenINFO[46]
                                save.CauldronJobs[1][floor(this._DummyNumber2
                                  + 6 * this._GenINFO[46])] = this._DN4
                                this._TRIGGERtext = "X"
                                this._DummyNumber = this._DN4
                                this._customEvent_ChangeInfo()
                                break
    if this._GenINFO[17] != 2
        and this._GenINFO[20] != -1
        and (this._GenINFO[44] == 0 and this._GenINFO[20] >= 20 and this._GenINFO[20] <= 23 or this._GenINFO[20] >= 33 and this._GenINFO[20] <= 36)
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 18, this._GenINFO[32][0] + 234, this._GenINFO[32][1] + 111, this._GenINFO[32][1] + 194) == 1:
        this._DummyNumber2 = floor((getMouseX() - (this._GenINFO[32][0] + 18)) / 55) + 4
            * floor((getMouseY() - (this._GenINFO[32][1] + 111)) / 43)
        this._DN4 = if this._GenINFO[17] == 0 then round(this._GenINFO[20]
          - 20) else round(this._GenINFO[20]
          - 33 + 4)
        if (this._GenINFO[17] == 0 or this._DummyNumber2 < 4)
            and save.CauldronJobs[0][floor(this._DN4)][floor(this._DummyNumber2)] != -1:
            save.CauldronJobs[1][floor(save.CauldronJobs[0][floor(this._DN4)][floor(this._DummyNumber2)])] = -1
            save.CauldronJobs[0][floor(this._DN4)][floor(this._DummyNumber2)] = -1
            this._TRIGGERtext = "X"
            this._DummyNumber = this._DN4
            this._customEvent_ChangeInfo()
    if this._GenINFO[17] == 0
        and this._GenINFO[20] >= 0
        and this._GenINFO[20] <= 19
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 254, this._GenINFO[32][0] + 334, this._GenINFO[32][1] + 160, this._GenINFO[32][1] + 205) == 1:
        this._TRIGGERtext2 = "bubbleNormal"
        this._customEvent_BubbleHoldDown()
    elif this._GenINFO[17] == 0
        and this._GenINFO[20] >= 0
        and this._GenINFO[20] <= 19
        and IsXYmouseWithinBounds(600, 686, 12, 55) == 1:
        this._TRIGGERtext2 = "bubbleParticle"
        this._customEvent_BubbleHoldDown()
    elif this._GenINFO[17] == 0
        and this._GenINFO[20] >= 0
        and this._GenINFO[20] <= 19
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 151, this._GenINFO[32][0] + 199, this._GenINFO[32][1] + 169, this._GenINFO[32][1] + 196) == 1
        and CustomLists.AlchemyDescription[floor(this._GenINFO[39][0])][floor(this._GenINFO[39][1])][10] == 0
        and save.OptionsListAccount[383] >= 10
        and CauldronStats("isBubbleSuperr", this._GenINFO[39][0], this._GenINFO[39][1], 0) == 0:
        save.OptionsListAccount[383] = max(0.01, round(save.OptionsListAccount[383]
          - 10))
        save.OptionsListAccount[384] += (save.Number2Letter[floor(this._GenINFO[39][0])]
          + (round(this._GenINFO[39][1]) + ","))
        this._TRIGGERtext = "j" + this._GenINFO[39][0]
        this._customEvent_ChangeAlchemy()
    this._GenINFO[104] = 0
    this._GenINFO[105] = 0
    if this._GenINFO[17] == 2
        and this._GenINFO[20] >= 37
        and IsXYmouseWithinBounds(this._GenINFO[32][0] + 254, this._GenINFO[32][0] + 334, this._GenINFO[32][1] + 160, this._GenINFO[32][1] + 205) == 1:
        if save.OptionsListAccount[34] == 0:
            this._DN4 = round(this._GenINFO[20]
              - 37 + 20 * this._GenINFO[25][floor(this._GenINFO[20] - 37)])
            if save.CauldronInfo[4][floor(this._DN4)] < 13:
                this._DummyNumber3 = 1
                for t in range(4):
                    if this._UIinventoryOn6[36][t] == 1:
                        this._DummyNumber = this._ItemsAndStorageOWNED[str(CustomLists.AlchemyDescription[4][floor(this._DN4)][5
                          + t])]
                        this._DummyNumber2 = CauldronStats("VialCosts", round(this._DN4), t, 0)
                        if this._DummyNumber < this._DummyNumber2:
                            this._DummyNumber3 = 0
                            break
                if this._DummyNumber3 == 1:
                    for t in range(4):
                        if "Blank" != CustomLists.AlchemyDescription[4][floor(this._DN4)][5 + t]:
                            removeitems(
                                str(CustomLists.AlchemyDescription[4][floor(this._DN4)][5
                                  + t]),
                                CauldronStats("VialCosts", this._DN4, t, 0), "InventoryStorage"
                            )
                    save.CauldronInfo[4][floor(this._DN4)] += 1
                    save.DummyNumber = TalentCalc(-2)
                    this._DummyList = CustomLists.AlchemyCoords[4][floor(this._DN4)]
                    for t in range(3):
                        if this._UIinventoryOn6[45 + t][floor(this._GenINFO[20] - 37)] == 1:
                            removeImage(this._UIinventory6[45
                              + t][floor(this._GenINFO[20] - 37)])
                        if t == 0:
                            this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)] = addImgInst("aVials"
                              + save.CauldronInfo[4][floor(this._DN4)]
                              + ".png")
                            attachImageToActor(this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)], this.actor, round(this._DummyList[0]
                              + this._GenINFO[22]), floor(this._DummyList[1]), 1)
                        elif t == 1:
                            this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)] = addImgInst(CustomLists.AlchemyVialItems[floor(this._DN4)]
                              + ".png")
                            attachImageToActor(this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)], this.actor, round(this._DummyList[0]
                              + this._GenINFO[22]), floor(this._DummyList[1]
                              + 22), 1)
                        else:
                            this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)] = addImgInst("aVialsOverlay"
                              + save.CauldronInfo[4][floor(this._DN4)]
                              + ".png")
                            attachImageToActor(this._UIinventory6[45
                              + t][floor(this._GenINFO[20]
                              - 37)], this.actor, round(this._DummyList[0]
                              + this._GenINFO[22]), floor(this._DummyList[1]), 1)
                    setOrderForImage(
                        this._UIinventory6[45][floor(this._GenINFO[20] - 37)],
                        getOrderForImage(this._UIinventory6[25]) + 1
                    )
                    setOrderForImage(
                        this._UIinventory6[46][floor(this._GenINFO[20] - 37)],
                        getOrderForImage(this._UIinventory6[45][floor(this._GenINFO[20]
                          - 37)]) + 1
                    )
                    setOrderForImage(
                        this._UIinventory6[47][floor(this._GenINFO[20] - 37)],
                        getOrderForImage(this._UIinventory6[46][floor(this._GenINFO[20]
                          - 37)]) + 1
                    )
                    this._TRIGGERtext = "z"
                    this._customEvent_PostOfficeIMG()
                    this._DummyNumber3 = 1
                    for t in range(4):
                        if this._UIinventoryOn6[36][t] == 1:
                            this._DummyNumber = this._ItemsAndStorageOWNED[str(CustomLists.AlchemyDescription[4][floor(this._DN4)][5
                              + t])]
                            this._DummyNumber2 = CauldronStats("VialCosts", round(this._DN4), t, 0)
                            if this._DummyNumber < this._DummyNumber2:
                                this._DummyNumber3 = 0
                                break
                    if this._DummyNumber3 == 0
                        or save.CauldronInfo[4][floor(this._DN4)] >= 13:
                        setFilterForImage(
                            this._UIinventory6[35],
                            createSaturationFilter(0)
                        )
        else:
            save.PopupType = 143
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(40),
                getMouseX(),
                getMouseY(), 0
            )
    elif this._GenINFO[17] == 3:
        if this._GenINFO[100] != -1:
            this._DummyNumber3 = 57 - 296
              * floor((this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12)) / 6)
              + 42 * (this._GenINFO[100] - 12 * floor(this._GenINFO[100] / 12))
            this._DummyNumber4 = 301 + 23 * floor(this._GenINFO[100] / 12)
        if this._GenINFO[100] != -1
            and IsXYmouseWithinBounds(this._DummyNumber3 + 16, this._DummyNumber3 + 230, this._DummyNumber4 + 80, this._DummyNumber4 + 151) == 1:
            this._DummyNumber2 = max(0, min(3, floor((getMouseX() - (this._DummyNumber3 + -15))
              / 63)))
            if round(10 * (100 + (this._GenINFO[100] + (this._DummyNumber2 + 1) / 10))) / 10 in save.CauldronJobs[1]:
                save.CauldronJobs[1][save.CauldronJobs[1].indexOf(round(10
                  * (100 + (this._GenINFO[100] + (this._DummyNumber2 + 1) / 10)))
                  / 10)] = -1
                this._TRIGGERtext2 = "p"
                this._customEvent_ChangeAlchemy2()
        elif IsXYmouseWithinBounds(18, 516, 334, 412) == 1:
            this._DummyNumber2 = floor((getMouseX() - 18) / 42) + 12
                * floor((getMouseY() - 334) / 42)
            if this._GenINFO[100] == this._DummyNumber2:
                this._GenINFO[100] = -1
                this._TRIGGERtext2 = "p"
                this._customEvent_ChangeAlchemy2()
            elif this._DummyNumber2 == 0
                or save.CauldronP2W[4][floor(1 + 2 * max(0, this._DummyNumber2 - 1))] >= 0:
                this._GenINFO[100] = this._DummyNumber2
                this._TRIGGERtext2 = "p"
                this._customEvent_ChangeAlchemy2()
        elif IsXYmouseWithinBounds(this._DummyNumber3, this._DummyNumber3 + 255, this._DummyNumber4, this._DummyNumber4 + 148) != 1
            and IsXYmouseWithinBounds(793, 952, 14, 470) != 1:
            this._GenINFO[100] = -1
            this._TRIGGERtext2 = "p"
            this._customEvent_ChangeAlchemy2()
```

**Uses:** `CauldronStats`, `IsXYmouseWithinBounds`, `TalentCalc`, `_customEvent_BubbleHoldDown`, `_customEvent_ChangeAlchemy`, `_customEvent_ChangeAlchemy2`, `_customEvent_ChangeInfo`, `_customEvent_PostOfficeIMG`, `addImgInst`, `indexOf`, `removeitems`  
**Reads:** `CauldronInfo`, `CauldronJobs`, `CauldronP2W`, `CustomLists`, `DummyNumber`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PopupType`  

### init

**Tables:** `AlchemyVialItems[*]`

```python
save.CauldronP2W[5][1] = cauldronp2wbonuses("VialAttempts", 0, 0, "0")
this.actor.anchorToScreen()
save.PixelHelperActor[5] = this.actor
createRecycledActor(
    getActorType(312), 0, 0, 0
)
this._ParticleAfford = 0
this._ItemsAndStorageOWNED = new StringMap()
this._JustStorageOWNED = new StringMap()
this._GenINFO = []
this._GenINFO.push(-174)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(9)
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(65)
this._DummyList.push(140)
this._DummyList.push(325)
this._DummyList.push(999999)
this._DummyList.push(400)
this._DummyList.push(750)
this._DummyList.push(1200)
this._DummyList.push(2000)
this._DummyList.push(4000)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._TRIGGERtext = "y"
this._customEvent_PostOfficeIMG()
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(1)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(save.CauldronInfo[7][0])
this._DummyList.push(save.CauldronInfo[7][1])
this._DummyList.push(save.CauldronInfo[7][2])
this._DummyList.push(save.CauldronInfo[7][3])
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._DummyList.push(-1)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(randomInt(0, 8))
this._DummyList.push(randomInt(0, 8))
this._DummyList.push(randomInt(0, 8))
this._DummyList.push(randomInt(0, 8))
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(round(2 * randomInt(0, 5)))
this._DummyList.push(round(2 * randomInt(0, 5)))
this._DummyList.push(round(2 * randomInt(0, 5)))
this._DummyList.push(round(2 * randomInt(0, 5)))
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
for i in range(8):
    if i < 4:
        if "1" == str(save.OptionsListAccount[32]).charAt(i):
            this._DummyList.push(4)
        else:
            this._DummyList.push(2)
    elif save.GemItemsPurchased[106] > round(i - 4):
        this._DummyList.push(3)
    else:
        this._DummyList.push(2)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._DummyList.push(randomInt(0, 2))
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(1)
this._DummyNumber4 = 0
t = save.PlayerDATABASE
t = keys(t)
i = len(t)
n = 0
while n < i:
    s = t[n++]
    this._DummyNumber = save.PlayerDATABASE[str(s)].Lv0[5]
    if this._DummyNumber > this._DummyNumber4:
        this._DummyNumber4 = this._DummyNumber
if this._DummyNumber4 >= cauldronp2wbonuses("LiquidCauldronLvReq", 1, 0, "0"):
    this._GenINFO[56] = 2
if this._DummyNumber4 >= cauldronp2wbonuses("LiquidCauldronLvReq", 2, 0, "0"):
    this._GenINFO[56] = 3
if this._DummyNumber4 >= cauldronp2wbonuses("LiquidCauldronLvReq", 3, 0, "0"):
    this._GenINFO[56] = 4
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push("a")
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DummyList = []
for i in range(36):
    if GetBribeBonus("15" = Changing the Code) != 0:
        if Breeding("PetArenaBonus", "0", 11, 0) == 1:
            this._DummyList.push(3)
        else:
            this._DummyList.push(2)
    elif Breeding("PetArenaBonus", "0", 11, 0) == 1:
        this._DummyList.push(2)
    else:
        this._DummyList.push(1)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._DummyList.push("Blank")
this._GenINFO.push(this._DummyList)
this._GenINFO.push(0)
if not (save.OptionsList[30] != 2 and save.OptionsList[30] != 5):
    save.OptionsList[30] = 1
this._GenINFO.push(0)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(244)
this._DummyList.push(160)
this._GenINFO.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._GenINFO.push(this._DummyList)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(1)
this._GenINFO.push(1)
this._DummyNumber3 = 0
t = save.PlayerDATABASE
t = keys(t)
i = len(t)
n = 0
while n < i:
    s = t[n++]
    this._DummyNumber3 += save.PlayerDATABASE[str(s)].Lv0[5]
    this._DummyNumber = save.PlayerDATABASE[str(s)].Lv0[5]
    if this._DummyNumber > this._GenINFO[86]:
        this._GenINFO[86] = this._DummyNumber
if save.Lv0[5] > this._GenINFO[86]:
    this._GenINFO[86] = save.Lv0[5]
this._GenINFO[87] = this._DummyNumber3
this._GenINFO.push(new StringMap())
this._GenINFO.push(this.actor)
this._GenINFO.push(0)
this._GenINFO.push("filler")
this._GenINFO.push(save.OptionsListAccount[32])
this._GenINFO.push(0)
this._GenINFO.push(0.35)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
if this._GenINFO[8] >= this._GenINFO[7][5]:
    this._GenINFO[99] = 1
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._TRIGGERtext = "z"
this._customEvent_PostOfficeIMG()
runLater(100, this.actor):
    this._TRIGGERtext = "z"
    this._customEvent_PostOfficeIMG()
this._UIinventory6 = []
this._UIinventoryOn6 = []
this._UIinventory6.push(addImgInst("UIpost.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("UIpostTabs0.png"))
this._DummyList.push(addImgInst("UIpostTabs1.png"))
this._DummyList.push(addImgInst("UIpostTabs2.png"))
this._DummyList.push(addImgInst("UIpostTabs3.png"))
this._DummyList.push(addImgInst("UIpostTabs4.png"))
this._DummyList.push(addImgInst("UIpostTabs5.png"))
this._DummyList.push(addImgInst("UIpostTabs6.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIclipboard.png"))
this._DummyList.push(addImgInst("UIclipboard.png"))
this._DummyList.push(addImgInst("UIclipboard.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIorderForm.png"))
this._DummyList.push(addImgInst("UIorderForm.png"))
this._DummyList.push(addImgInst("UIorderForm.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIclipHeader" + 3 * this._GenINFO[1] + ".png"))
this._DummyList.push(addImgInst("UIclipHeader" + (1 + 3 * this._GenINFO[1]) + ".png"))
this._DummyList.push(addImgInst("UIclipHeader" + (2 + 3 * this._GenINFO[1]) + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("UIclipSign0.png"))
this._DummyList.push(addImgInst("UIclipSign0.png"))
this._DummyList.push(addImgInst("UIclipSign0.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("UIclipRefresh.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("UIpostGPen.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIpost2.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIorderFormB.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIclipHeader" + (this._GenINFO[5] + 100) + ".png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIclipSign0.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
for i in range(24):
    this._DummyList.push(addImgInst("UIboxUpg" + i + ".png"))
if Breeding("PetArenaBonus", "0", 3, 0) != 1:
    this._DummyList[15] = addImgInst("Blank.png")
if Breeding("PetArenaBonus", "0", 6, 0) != 1:
    this._DummyList[19] = addImgInst("Blank.png")
if Breeding("PetArenaBonus", "0", 9, 0) != 1:
    this._DummyList[20] = addImgInst("Blank.png")
if Sailing("ArtifactBonus", 6, 0) < 1:
    this._DummyList[21] = addImgInst("Blank.png")
if Sailing("ArtifactBonus", 14, 0) < 1:
    this._DummyList[22] = addImgInst("Blank.png")
if Sailing("ArtifactBonus", 22, 0) < 1:
    this._DummyList[23] = addImgInst("Blank.png")
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("UIclipfill.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIclipSelect0.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIclipboard.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIboxbg.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIboxbarBG1.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("UIboxbar1.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("aTopUI.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("aTabButtons0.png"))
this._DummyList.push(addImgInst("aTabButtons1.png"))
this._DummyList.push(addImgInst("aTabButtons2.png"))
this._DummyList.push(addImgInst("aTabButtons3.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("aTabExit.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("aSideUI.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("aBGUI0.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
if "1" == str(save.OptionsListAccount[32]).charAt(0):
    this._DummyList.push(addImgInst("aEmptyCauldronB.png"))
else:
    this._DummyList.push(addImgInst("aEmptyCauldron.png"))
if "1" == str(save.OptionsListAccount[32]).charAt(1):
    this._DummyList.push(addImgInst("aEmptyCauldronB.png"))
else:
    this._DummyList.push(addImgInst("aEmptyCauldron.png"))
if "1" == str(save.OptionsListAccount[32]).charAt(2):
    this._DummyList.push(addImgInst("aEmptyCauldronB.png"))
else:
    this._DummyList.push(addImgInst("aEmptyCauldron.png"))
if "1" == str(save.OptionsListAccount[32]).charAt(3):
    this._DummyList.push(addImgInst("aEmptyCauldronB.png"))
else:
    this._DummyList.push(addImgInst("aEmptyCauldron.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aBubbles0" + this._GenINFO[33][0] + ".png"))
this._DummyList.push(addImgInst("aBubbles1" + this._GenINFO[33][1] + ".png"))
this._DummyList.push(addImgInst("aBubbles2" + this._GenINFO[33][2] + ".png"))
this._DummyList.push(addImgInst("aBubbles3" + this._GenINFO[33][3] + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aSteam0" + this._GenINFO[37][0] + ".png"))
this._DummyList.push(addImgInst("aSteam0" + this._GenINFO[37][1] + ".png"))
this._DummyList.push(addImgInst("aSteam0" + this._GenINFO[37][2] + ".png"))
this._DummyList.push(addImgInst("aSteam0" + this._GenINFO[37][3] + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._DummyList.push(addImgInst("aBubArrows0.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(25):
    this._DummyList.push(addImgInst("aUpgradesO0.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("aSelectInfo.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("aUpgradeButton.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(30):
    this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aShopItems0.png"))
this._DummyList.push(addImgInst("aShopItems1.png"))
this._DummyList.push(addImgInst("aShopItems2.png"))
this._DummyList.push(addImgInst("aShopItems3.png"))
this._DummyList.push(addImgInst("aShopItems4.png"))
this._DummyList.push(addImgInst("aShopItems5.png"))
this._DummyList.push(addImgInst("aShopItems6.png"))
this._DummyList.push(addImgInst("aShopItems7.png"))
this._DummyList.push(addImgInst("aShopItems8.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(4):
    if save.OptionsListAccount[123] > i:
        this._DummyList.push(addImgInst("aEmptyCauldronB" + i + "c.png"))
    elif save.GemItemsPurchased[106] > i:
        this._DummyList.push(addImgInst("aEmptyCauldronB" + i + "b.png"))
    else:
        this._DummyList.push(addImgInst("aEmptyCauldronB" + i + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aStirStick00.png"))
this._DummyList.push(addImgInst("aStirStick10.png"))
this._DummyList.push(addImgInst("aStirStick20.png"))
this._DummyList.push(addImgInst("aStirStick30.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aLiquidBG0.png"))
this._DummyList.push(addImgInst("aLiquidBG1.png"))
this._DummyList.push(addImgInst("aLiquidBG2.png"))
this._DummyList.push(addImgInst("aLiquidBG3.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aLiquidBar0.png"))
this._DummyList.push(addImgInst("aLiquidBar1.png"))
this._DummyList.push(addImgInst("aLiquidBar2.png"))
this._DummyList.push(addImgInst("aLiquidBar3.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._DummyList.push(addImgInst("aRope0.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(20):
    this._DummyList.push(addImgInst("aVials" + save.CauldronInfo[4][i] + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(20):
    this._DummyList.push(addImgInst(CustomLists.AlchemyVialItems[i] + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(20):
    this._DummyList.push(addImgInst("aVialsOverlay" + save.CauldronInfo[4][i] + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(42):
    this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(addImgInst("headBIG.png"))
    r = save.PlayerDATABASE
    r = r[str(save.GetPlayersUsernames[i])].CharacterClass
    save.DummyNumber = r
    if save.DummyNumber < 5:
        if save.DummyNumber == 3:
            setFilterForImage(
                this._DummyList[i],
                createHueFilter(215)
            )
        elif save.DummyNumber == 4:
            setFilterForImage(
                this._DummyList[i],
                createSaturationFilter(0)
            )
        else:
            setFilterForImage(
                this._DummyList[i],
                createHueFilter(10)
            )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(90)
        )
this._UIinventory6.push(this._DummyList)
this._DummyList = []
for i in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(42):
    this._DummyList.push(addImgInst("Blank.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
for i in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(addImgInst("headBIG.png"))
    r = save.PlayerDATABASE
    r = r[str(save.GetPlayersUsernames[i])].CharacterClass
    save.DummyNumber = r
    if save.DummyNumber < 5:
        if save.DummyNumber == 3:
            setFilterForImage(
                this._DummyList[i],
                createHueFilter(215)
            )
        elif save.DummyNumber == 4:
            setFilterForImage(
                this._DummyList[i],
                createSaturationFilter(0)
            )
        else:
            setFilterForImage(
                this._DummyList[i],
                createHueFilter(10)
            )
    elif save.DummyNumber < 6:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(136)
        )
    elif save.DummyNumber < 18:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(182)
        )
    elif save.DummyNumber < 30:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(300)
        )
    elif save.DummyNumber < 250:
        setFilterForImage(
            this._DummyList[i],
            createHueFilter(90)
        )
this._UIinventory6.push(this._DummyList)
this._DummyList = []
for i in range(len(save.GetPlayersUsernames)):
    this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._DummyList.push(addImgInst("Bslot_0.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._UIinventory6.push(addImgInst("UIexpconverter.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
for i in range(24): # walks save.Lv0[1..24]
    if save.Lv0[i + 1] > 0:
        this._DummyList.push(addImgInst("ClassIcons" + (42 + i) + ".png"))
    elif save.Lv0[i + 1] == 0:
        this._DummyList.push(addImgInst("ClassIconsNA1.png"))
    else:
        this._DummyList.push(addImgInst("ClassIconsNA2.png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
if this._GenINFO[69][0] == 0:
    this._DummyList.push(addImgInst("Blank.png"))
else:
    this._DummyList.push(addImgInst("ClassIcons"
      + round(41 + this._GenINFO[69][0])
      + ".png"))
this._DummyList.push(addImgInst("ClassIcons" + save.CharacterClass + ".png"))
this._UIinventory6.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(0)
this._UIinventoryOn6.push(this._DummyList)
this._DummyList = []
this._DummyList2 = []
if save.CauldronP2W[1][0] == 0:
    this._DummyList.push(addImgInst("aJarLlock.png"))
else:
    this._DummyList.push(addImgInst("aJarL0.png"))
this._DummyList2.push(0)
if save.CauldronP2W[1][2] == 0:
    this._DummyList.push(addImgInst("aJarLlock.png"))
else:
    this._DummyList.push(addImgInst("aJarL1.png"))
this._DummyList2.push(0)
if save.CauldronP2W[1][4] == 0:
    this._DummyList.push(addImgInst("aJarLlock.png"))
else:
    this._DummyList.push(addImgInst("aJarL2.png"))
this._DummyList2.push(0)
if save.CauldronP2W[1][6] == 0:
    this._DummyList.push(addImgInst("aJarLlock.png"))
else:
    this._DummyList.push(addImgInst("aJarL3.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aJarB0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aJarB1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aJarB2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aJarB3.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aBuyBg0.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBg1.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBg2.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBg3.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBg4.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aBuyBtn4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBtn4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBtn4.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aBuyBtn4.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBtn4.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aBuyBtn6.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBtn6.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aBuyBtn8.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aBuyBtn8.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("aUpgradeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aUpgradeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aUpgradeButton.png"))
this._DummyList2.push(0)
this._DummyList.push(addImgInst("aUpgradeButton.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(24):
    this._DummyList.push(addImgInst("aSigFill1.png"))
    this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(24):
    if save.CauldronP2W[4][floor(1 + 2 * max(0, i - 1))] == -1 and i != 0:
        this._DummyList.push(addImgInst("aSigLOCK.png"))
    else:
        this._DummyList.push(addImgInst("aSiga" + i + ".png"))
    this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(24):
    this._DummyList.push(addImgInst("aSigFill0.png"))
    this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._UIinventory6.push(addImgInst("aSigSelect.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("Blank.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("Blank.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("NewV.png"))
this._UIinventoryOn6.push(0)
this._UIinventory6.push(addImgInst("Blank.png"))
this._UIinventoryOn6.push(0)
this._DummyList = []
this._DummyList2 = []
this._DummyList.push(addImgInst("Blank.png"))
this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this._DummyList = []
this._DummyList2 = []
for i in range(20):
    this._DummyList.push(addImgInst("Blank.png"))
    this._DummyList2.push(0)
this._UIinventory6.push(this._DummyList)
this._UIinventoryOn6.push(this._DummyList2)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Equipment)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_POSTOFFICE)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_postoffice)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CAULDRON)
)
runPeriodically(
    20,
    v(this, this._event_002sec), this.actor
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_pressed)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_released)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_2)
)
runPeriodically(
    20,
    v(this, this._event_liquidboosthold), this.actor
)
runPeriodically(
    2000,
    v(this, this._event_20sec), this.actor
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_3)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_coinshopP2w)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_coinshopP2w2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_coinshopP2w3)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ExpConverter)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_7)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_8)
)
```

**Uses:** `Breeding`, `GetBribeBonus`, `Sailing`, `_customEvent_PostOfficeIMG`, `addImgInst`, `addListener`, `anchorToScreen`, `cauldronp2wbonuses`, `charAt`, `push`, `v`  
**Reads:** `CauldronInfo`, `CauldronP2W`, `CharacterClass`, `CustomLists`, `DummyNumber`, `GemItemsPurchased`, `GetPlayersUsernames`, `Lv0`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`  
