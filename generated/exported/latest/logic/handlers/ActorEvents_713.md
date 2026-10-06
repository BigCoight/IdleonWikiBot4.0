# ActorEvents_713

19 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_Bubbathings](#_customevent_bubbathings)
- [_customEvent_Compass](#_customevent_compass)
- [_customEvent_InsideCavernStuff](#_customevent_insidecavernstuff)
- [_customEvent_SpelunkStuff](#_customevent_spelunkstuff)
- [_customEvent_SpelunkStuff2](#_customevent_spelunkstuff2)
- [_event_](#_event_)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_8](#_event_8)
- [_event_9](#_event_9)
- [_event_CompassTitan](#_event_compasstitan)
- [_event_Reef](#_event_reef)
- [_event_Spelunking](#_event_spelunking)
- [init](#init)

---

### _customEvent_Bubbathings

**Tables:** `BubbaUpg[*][4]`

```python
if this._TRIGGEREDtext.indexOf("Z") == 0:
    this._DN5 = StringTools.replace(this._TRIGGEREDtext, "Z", "")
    if save.Bubba[0][0] >= Bubbastuff("UpgCost", this._DN5, 0)
        and (save.Bubba[1][floor(this._DN5)] < CustomLists.BubbaUpg[floor(this._DN5)][4] or CustomLists.BubbaUpg[floor(this._DN5)][4] == 999):
        save.Bubba[0][0] -= Bubbastuff("UpgCost", this._DN5, 0)
        save.Bubba[1][floor(this._DN5)] = round(save.Bubba[1][floor(this._DN5)] + 1)
        if randomFloat() < Bubbastuff("DoubleLVchancePCT", 0, 0) / 100
            and this._DN5 != 3
            and this._DN5 != 8
            and this._DN5 != 9
            and this._DN5 != 10
            and this._DN5 != 12
            and this._DN5 != 14
            and this._DN5 != 15
            and this._DN5 != 16
            and this._DN5 != 999:
            save.Bubba[2][floor(this._DN5)] = round(save.Bubba[2][floor(this._DN5)] + 1)
        this._GenINFO[161] = 10
        this.abortTweenNumber("_MeatDisp")
        this._MeatDisp = save.Bubba[0][0]
        i = this.attributeTweens._MeatDisp
        if null == i:
            (i = new TweenFloat()).doOnUpdate():
                this._MeatDisp = i.value
            this.attributeTweens._MeatDisp = i
        i.tween(
            this._MeatDisp,
            save.Bubba[0][0]
            + Bubbastuff("MeatsliceRate", 0, 0)
              * this._GenINFO[154], Easing.linear, floor(1000 * this._GenINFO[154])
        )
        save.Bubba[0][1 = Bubba happiness] += Bubbastuff("DailyPet_HappinessFromUpg", 0, 0)
        if randomFloat() < Bubbastuff("SpareCoins_FindChance", 0, 0):
            save.DummyNumber = Bubbastuff("SpareCoins_FoundOne", 0, 0)
        if this._DN5 == 8:
            n = 0
            while n < 28:
                s = n
                n += 1
                if s != 3 and s != 8 and s != 9:
                    save.Bubba[1][s] = 0
                save.Bubba[2][s] = 0
            save.Bubba[0][0] = 1
            this.abortTweenNumber("_MeatDisp")
            this._MeatDisp = 1
            this._GenINFO[150] = 1
            this._GenINFO[151] = -1
            save.Bubba[0][1 = Bubba happiness] = 0
            save.Bubba[0][2 = Equipped gift 1] = 0
            save.Bubba[0][3 = Equipped gift 2] = 0
            save.Bubba[0][4] = 0
            save.Bubba[0][5] = 0
            if Bubbastuff("MegafleshOwned", 7, 0) == 1:
                save.Bubba[0][5] = -50
            save.Bubba[0][6] = 0
            save.Bubba[0][7] = 0
            save.Bubba[0][8] = 0
            save.Bubba[0][9 = Spare coins 1] = 0
            save.Bubba[0][10 = Spare coins 2] = 0
            save.Bubba[0][11 = Spare coins 3] = 0
            save.Bubba[0][12 = Spare coins 4] = 0
            save.Bubba[0][15 = Emulsified charisma] = 0
            save.Bubba[3][0] = 0
            save.Bubba[3][1] = 0
            save.Bubba[3][2] = 0
            save.Bubba[3][3] = 0
            save.Bubba[3][4] = 0
            save.Bubba[3][5] = 0
            save.Bubba[4][0] = 0
            save.Bubba[4][1] = 0
            save.Bubba[4][2] = 0
            save.Bubba[4][3] = 0
            save.Bubba[4][4] = 0
            save.Bubba[4][5] = 0
            save.Bubba[4][6] = 0
            save.Bubba[4][7] = 0
            save.Bubba[5][0] = 0
            save.Bubba[5][1] = 0
            save.Bubba[5][2] = 0
            save.Bubba[5][3] = 0
            save.Bubba[5][4] = 0
            this._DN1 = Bubbastuff("TotalQTYofLVs", 0, 99)
            this._TRIGGEREDtext = "acdeh"
            this._customEvent_Bubbathings()
        elif this._DN5 == 10:
            if not (save.Bubba[0][2 = Equipped gift 1] != 1
                and save.Bubba[0][3 = Equipped gift 2] != 1):
                save.Bubba[0][0] += 1200 * Bubbastuff("MeatsliceRate", 0, 0)
                save.Bubba[0][4] += 1200 * Bubbastuff("MeatsliceRate", 0, 0)
            if not (save.Bubba[0][2 = Equipped gift 1] != 2
                and save.Bubba[0][3 = Equipped gift 2] != 2):
                save.Bubba[0][1 = Bubba happiness] += 200
                this._GenINFO[153].growTo(2.4, 1.68, 0, Easing.linear)
                this._GenINFO[153].growTo(2, 2, 1, Easing.elasticOut)
            if (save.Bubba[0][2 = Equipped gift 1] == 3 or save.Bubba[0][3 = Equipped gift 2] == 3)
                and save.Bubba[0][6] > 0:
                save.Bubba[3][round(save.Bubba[0][6]
                  - 1)] = round(save.Bubba[3][round(save.Bubba[0][6] - 1)]
                  + 1)
            if not (save.Bubba[0][2 = Equipped gift 1] != 4
                and save.Bubba[0][3 = Equipped gift 2] != 4):
                this._TRIGGEREDtext += "g"
            if not (save.Bubba[0][2 = Equipped gift 1] != 5
                and save.Bubba[0][3 = Equipped gift 2] != 5):
                this._TRIGGEREDtext += "i"
            if save.Bubba[0][2 = Equipped gift 1] == 6
                or save.Bubba[0][3 = Equipped gift 2] == 6:
                this._DN5 = randomInt(0, 27)
                while this._DN5 in (3, 8, 9, 10, 12, 14, 15, 16, 999)
                    or save.Bubba[1][floor(this._DN5)] < 0:
                    this._DN5 = randomInt(0, 27)
                save.Bubba[2][floor(this._DN5)] = round(save.Bubba[2][floor(this._DN5)]
                  + 2)
        elif this._DN5 == 12:
            this._TRIGGEREDtext = "g"
            this._customEvent_Bubbathings()
        elif this._DN5 == 15:
            this._TRIGGEREDtext = "i"
            this._customEvent_Bubbathings()
            if randomFloat() < 0.7 and Bubbastuff("MegafleshOwned", 8, 0) == 1:
                save.Bubba[1][floor(this._DN5)] = max(0, round(save.Bubba[1][floor(this._DN5)]
                  + -1))
                save.Bubba[2][floor(this._DN5)] = round(save.Bubba[2][floor(this._DN5)]
                  + 1)
            else:
                save.Bubba[0][14] = 0
        elif this._DN5 == 1:
            if this._UIinventory16On[86] == 1:
                this._UIinventory16[86].set_alpha(1)
            if this._UIinventory16On[87] == 1:
                this._UIinventory16[87].set_alpha(1)
            if this._UIinventory16On[88] == 1:
                this._UIinventory16[88].set_alpha(1)
if "a" in this._TRIGGEREDtext:
    this._DN1 = 86
    if this._UIinventory16On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory16[floor(this._DN1)])
        this._UIinventory16On[floor(this._DN1)] = 0
    this._DN1 = 87
    if this._UIinventory16On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory16[floor(this._DN1)])
        this._UIinventory16On[floor(this._DN1)] = 0
    this._DN1 = 88
    if this._UIinventory16On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory16[floor(this._DN1)])
        this._UIinventory16On[floor(this._DN1)] = 0
    this._UIinventory16[86] = addImgInst("BubbaHappybar"
      + floor(Bubbastuff("HappinessRank", 0, 0))
      + ".png")
    attachImageToActor(this._UIinventory16[86], this.actor, 24, 22, 1)
    this._UIinventory16On[86] = 1
    this._UIinventory16[87] = addImgInst("BubbaHappyIcon"
      + floor(Bubbastuff("HappinessRank", 0, 0))
      + ".png")
    GrowImgInstREAL(this._UIinventory16[87], 0, 0, 0, "OriginCentered")
    if this._GenINFO[157] == 0:
        AdjustImgInst("width", this._UIinventory16[87], 30)
        AdjustImgInst("height", this._UIinventory16[87], 30)
        GrowImgInstREAL(this._UIinventory16[87], 100, 100, 0.9, "Bounce Out")
    attachImageToActor(this._UIinventory16[87], this.actor, 39, 22, 1)
    this._UIinventory16On[87] = 1
    this._UIinventory16[88] = addImgInst("BubbaHappybarFill.png")
    attachImageToActor(this._UIinventory16[88], this.actor, 29, 24, 1)
    this._UIinventory16On[88] = 1
    if Bubbastuff("T_FeatureUnlocked", 0, 0) == 0:
        this._UIinventory16[86].set_alpha(0)
        this._UIinventory16[87].set_alpha(0)
        this._UIinventory16[88].set_alpha(0)
this._TRIGGEREDtext.indexOf("b")
if "c" in this._TRIGGEREDtext:
    if this._UIinventory16On[89][0] == 1:
        removeImage(this._UIinventory16[89][0])
        this._UIinventory16On[89][0] = 0
    if this._UIinventory16On[89][1] == 1:
        removeImage(this._UIinventory16[89][1])
        this._UIinventory16On[89][1] = 0
    for index in range(2):
        if save.Bubba[0][round(2 + index)] >= 1:
            this._UIinventory16[89][index] = addImgInst("BubbaGift"
              + round(save.Bubba[0][round(2 + index)] - 1)
              + ".png")
        else:
            this._UIinventory16[89][index] = addImgInst("Blank.png")
        if save.Bubba[0][3 = Equipped gift 2] == 0:
            GrowImgInstREAL(this._UIinventory16[89][index], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[89][index], this.actor, 251, 24, 1)
        else:
            GrowImgInstREAL(this._UIinventory16[89][index], 0, 0, 0, "OriginCentered")
            AdjustImgInst("width", this._UIinventory16[89][index], 65)
            AdjustImgInst("height", this._UIinventory16[89][index], 65)
            attachImageToActor(this._UIinventory16[89][index], this.actor, round(234
              + 45 * index), round(13 + 21
              * index), 1)
        this._UIinventory16On[89][index] = 1
if "d" in this._TRIGGEREDtext:
    for s in range(8):
        if this._UIinventory16On[90][s] == 1:
            removeImage(this._UIinventory16[90][s])
            this._UIinventory16On[90][s] = 0
    this._DN1 = 0
    if save.Bubba[4][0] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][1] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][2] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][3] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][4] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][5] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][6] >= 1:
        this._DN1 = round(this._DN1 + 1)
    if save.Bubba[4][7] >= 1:
        this._DN1 = round(this._DN1 + 1)
    for s in range(8):
        if save.Bubba[4][s] >= 1:
            this._UIinventory16[90][s] = addImgInst("BubbaDice"
              + round(save.Bubba[4][s]) + ".png")
        else:
            this._UIinventory16[90][s] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory16[90][s], this.actor, round(384
          - 13 * min(3, this._DN1 - 1 - 4 * floor(s / 4))
          + 26 * (s - 4 * floor(s / 4))), round(38
          - 14 * floor(this._DN1 / 5)
          + 28 * floor(s / 4)), 1)
        this._UIinventory16On[90][s] = 1
if "e" in this._TRIGGEREDtext:
    for index2 in range(5):
        if save.Bubba[5][index2] >= 1:
            if this._UIinventory16On[91][index2] == 0:
                this._UIinventory16[91][index2] = addImgInst("BubbaSmokedmeat"
                  + index2 + ".png")
                GrowImgInstREAL(this._UIinventory16[91][index2], 0, 0, 0, "OriginTopCentered")
                attachImageToActor(this._UIinventory16[91][index2], this.actor, round(["449", "469", "490", "511", "532"][index2]), 22, 1)
                if this._GenINFO[157] == 0:
                    AdjustImgInst("width", this._UIinventory16[91][index2], 0)
                    AdjustImgInst("height", this._UIinventory16[91][index2], 0)
                    GrowImgInstREAL(this._UIinventory16[91][index2], 100, 100, 1.1
                      + 0.21 * index2, "Bounce Out")
                this._UIinventory16On[91][index2] = 1
        elif this._UIinventory16On[91][index2] == 1:
            removeImage(this._UIinventory16[91][index2])
            this._UIinventory16On[91][index2] = 0
this._TRIGGEREDtext.indexOf("f")
if "g" in this._TRIGGEREDtext:
    for s in range(8):
        if this._UIinventory16On[90][s] == 1:
            removeImage(this._UIinventory16[90][s])
            this._UIinventory16On[90][s] = 0
    this._GenINFO[152][0] = 0
    this._GenINFO[152][1] = 0
    this._GenINFO[152][2] = 0
    this._GenINFO[152][3] = 0
    this._GenINFO[152][4] = 0
    this._GenINFO[152][5] = 0
    this._GenINFO[152][6] = 0
    this._GenINFO[152][7] = 0
    for s in range(floor(Bubbastuff("Dice_Rolled", 0, 0))):
        this._GenINFO[152][s] = Bubbastuff("Dice_Result", 0, 0)
        this._UIinventory16[90][s] = addImgInst("BubbaDice"
          + round(this._GenINFO[152][s])
          + ".png")
        GrowImgInstREAL(this._UIinventory16[90][s], 0, 0, 0, "OriginCentered")
        this._UIinventory16[90][s].set_alpha(0)
        this._DN5 = randomInt(0, 360)
        attachImageToActor(
            this._UIinventory16[90][s], this.actor,
            floor(396 + (160 + 190 * s) * Math.cos(0.01745329251994278 * this._DN5)),
            floor(50 + (80 + 150 * s) * Math.sin(0.01745329251994278 * this._DN5)), 1
        )
        fadeImageTo(this._UIinventory16[90][s], 1, 1 + 0.6 * s, Easing.expoIn)
        spinImageTo(this._UIinventory16[90][s], randomInt(1080, 1440)
          + (180 + 900 * s), 1.8 + 0.6
          * s, Easing.expoOut)
        moveImageTo(this._UIinventory16[90][s], randomInt(352, 377)
          + s % 2 * 52, randomInt(23, 53), 1.8
          + 0.6 * s, Easing.expoOut)
        this._UIinventory16On[90][s] = 1
    this._DN2 = 0
    this._DN1 = 0
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    this._DN1 = round(Bubbastuff("Dice_Multi", 0, 99))
    this._DN2 = round(Bubbastuff("Dice_Multi", 0, 0))
    if not (this._DN1 < this._DN2 and Bubbastuff("MegafleshOwned", 4, 0) == 1):
        save.Bubba[4][0] = this._GenINFO[152][0]
        save.Bubba[4][1] = this._GenINFO[152][1]
        save.Bubba[4][2] = this._GenINFO[152][2]
        save.Bubba[4][3] = this._GenINFO[152][3]
        save.Bubba[4][4] = this._GenINFO[152][4]
        save.Bubba[4][5] = this._GenINFO[152][5]
        save.Bubba[4][6] = this._GenINFO[152][6]
        save.Bubba[4][7] = this._GenINFO[152][7]
if "h" in this._TRIGGEREDtext:
    for s in range(12):
        if this._UIinventory16On[94][s] == 1:
            removeImage(this._UIinventory16[94][s])
            this._UIinventory16On[94][s] = 0
        if this._UIinventory16On[95][s] == 1:
            removeImage(this._UIinventory16[95][s])
            this._UIinventory16On[95][s] = 0
    for s in range(floor(min(12, save.Bubba[1][8]))):
        if this._UIinventory16On[94][s] == 0:
            this._DN1 = 689 + 65 * (s - 4 * floor(s / 4))
            this._DN2 = 8 + 65 * floor(s / 4)
            attachImageToActor(this._UIinventory16[94][s], this.actor, floor(this._DN1), floor(this._DN2), 1)
            this._UIinventory16On[94][s] = 1
            GrowImgInstREAL(this._UIinventory16[95][s], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[95][s], this.actor, floor(this._DN1), floor(this._DN2), 1)
            this._UIinventory16On[95][s] = 1
if "i" in this._TRIGGEREDtext:
    this._DN4 = min(
        4,
        max(
            0,
            floor(
                5
                * pow(
                    randomFloat(),
                    max(
                        0.1, 9
                        - save.Bubba[0][14]
                        / (7200 + save.Bubba[0][14]) * 10
                    )
                )
            )
        )
    )
    save.Bubba[5][floor(this._DN4)] += Bubbastuff("SmokeMeat_QTYproduced", 0, 0)
    this._TRIGGEREDtext = "e"
    this._customEvent_Bubbathings()
```

**Uses:** `AdjustImgInst`, `Bubbastuff`, `GrowImgInstREAL`, `_customEvent_Bubbathings`, `abortTweenNumber`, `addImgInst`, `doOnUpdate`, `growTo`, `indexOf`, `set_alpha`, `tween`  
**Reads:** `Bubba`, `CustomLists`, `DummyNumber`  

### _customEvent_Compass

**Tables:** `CompassUpg[*]`, `CompassUpg[*][3]`, `CompassUpg[*][4]`, `RANDOlist[105]`, `RANDOlist[105][*]`, `RANDOlist[106]`, `RANDOlist[106][*]`, `RANDOlist[107]`, `RANDOlist[107][*]`, `RANDOlist[108]`, `RANDOlist[108][*]`, `Spelunky[10]`, `Titans`

```python
Spelunky_entry = len(CustomLists.Spelunky[10])
if "Z" == this._TRIGGEREDtext:
    if save.MenuType2 == 76
        and this._GenINFO[1] + (save.NONdummies[0] - this._GenINFO[6]) / 10 > 0.35
        and this._GenINFO[1] + (save.NONdummies[0] - this._GenINFO[6]) / 10 < 1.05:
        this._GenINFO[0] = -1
        this._DN1 = this._GenINFO[1]
        this._GenINFO[1] = max(0.4, min(1, round(10
          * (this._GenINFO[1] + (save.NONdummies[0] - this._GenINFO[6]) / 10))
          / 10))
        this._DN2 = this._GenINFO[1] / this._DN1
        this._GenINFO[4][0] = this._GenINFO[4][0]
          * this._DN2 + (getMouseX() - 28)
          * (1 - this._DN2)
        this._GenINFO[4][1] = this._GenINFO[4][1]
          * this._DN2 + (getMouseY() - 28)
          * (1 - this._DN2)
    if save.MenuType2 == 77:
        this._GenINFO[22] = min(this._GenINFO[24], max(0, round(this._GenINFO[22]
          + (this._GenINFO[6] - save.NONdummies[0]))))
    if save.MenuType2 == 81:
        this._GenINFO[27] = max(0, min(371, this._GenINFO[27]
          + 2 * (this._GenINFO[45] - save.NONdummies[0])
          * (371 / (1 + this._GenINFO[31]))))
        this._GenINFO[28] = floor(min(this._GenINFO[31], this._GenINFO[27]
          / (371 / (1 + this._GenINFO[31]))))
    if save.MenuType2 == 82:
        if this._GenINFO[49] == 2 and IsXYmouseWithinBounds(24, 760, 0, 470) == 1:
            this._GenINFO[61] = min(0, max(-1
              * this._GenINFO[60], this._GenINFO[61]
              + -184 * (this._GenINFO[45] - save.NONdummies[0])))
        if this._GenINFO[49] == 3 and IsXYmouseWithinBounds(24, 760, 112, 323) == 1:
            this._GenINFO[63] = max(0, min(this._GenINFO[65], this._GenINFO[63]
              + (this._GenINFO[45] - save.NONdummies[0])))
        elif this._GenINFO[49] != -1 and IsXYmouseWithinBounds(765, 960, 0, 478) == 1:
            this._DN1 = 0
            if this._GenINFO[54] == 1 and this._GenINFO[45] - save.NONdummies[0] < 0:
                this._GenINFO[54] = 0
                this._DN1 = 1
            elif this._GenINFO[54] == 0 and this._GenINFO[45] - save.NONdummies[0] > 0:
                this._DN1 = 1
                this._GenINFO[54] = 1
            if this._DN1 == 1:
                this._TRIGGEREDtext = "o"
                this._customEvent_SpelunkStuff()
        elif this._GenINFO[49] == -1:
            this._DN1 = this._GenINFO[92]
            if round(this._GenINFO[45] - save.NONdummies[0]) == 1:
                e = 0
                while e < round(Spelunky_entry - 1):
                    e += 1
                    this._DN1 = round(this._DN1 + 1)
                    if this._DN1 >= Spelunky_entry:
                        this._DN1 = 0
                    if Spelunk("ToolUnlocked", this._DN1, 0) == 1:
                        this._GenINFO[92] = this._DN1
                        break
            else:
                e = 0
                while e < round(Spelunky_entry - 1):
                    e += 1
                    this._DN1 = round(this._DN1 - 1)
                    if this._DN1 < 0:
                        this._DN1 = Spelunky_entry - 1
                    if Spelunk("ToolUnlocked", this._DN1, 0) == 1:
                        this._GenINFO[92] = this._DN1
                        break
    this._GenINFO[6] = save.NONdummies[0]
    this._GenINFO[45] = save.NONdummies[0]
elif "a" == this._TRIGGEREDtext:
    this._GenINFO[14] = []
    this._GenINFO[14].push(0)
    if Windwalker("CompassBonus", 0, 0) >= 1:
        this._GenINFO[14].push(1)
        this._GenINFO[14].push(13)
        this._GenINFO[14].push(27)
        this._GenINFO[14].push(40)
        this._GenINFO[14].push(170)
    if Windwalker("CompassBonus", 3, 0) >= 0.01:
        this._GenINFO[14].push(171)
    if Windwalker("CompassBonus", 4, 0) >= 0.01:
        this._GenINFO[14].push(172)
    for i in range(floor(min(round(Windwalker("CompassBonus", 1, 0)), len(CustomLists.RANDOlist[105])))):
        this._GenINFO[14].push(CustomLists.RANDOlist[105][i])
    for i in range(floor(min(round(Windwalker("CompassBonus", 13, 0)), len(CustomLists.RANDOlist[106])))):
        this._GenINFO[14].push(CustomLists.RANDOlist[106][i])
    for i in range(floor(min(round(Windwalker("CompassBonus", 27, 0)), len(CustomLists.RANDOlist[107])))):
        this._GenINFO[14].push(CustomLists.RANDOlist[107][i])
    for i in range(floor(min(round(Windwalker("CompassBonus", 40, 0)), len(CustomLists.RANDOlist[108])))):
        this._GenINFO[14].push(CustomLists.RANDOlist[108][i])
    for i in range(len(CustomLists.Titans)):
        if save.Compass[1][i] == 1:
            this._GenINFO[14].push(round(60 + i))
elif "b" == this._TRIGGEREDtext and this._GenINFO[0] >= 0:
    this._DL1 = CustomLists.CompassUpg[floor(this._GenINFO[0])]
    if save.OptionsListAccount[round(357 + this._DL1[3])] >= Windwalker("CompassUpgCost", round(this._GenINFO[0]), 0)
        and save.Compass[0][floor(this._GenINFO[0])] < this._DL1[4]:
        save.OptionsListAccount[round(357
          + this._DL1[3])] -= Windwalker("CompassUpgCost", round(this._GenINFO[0]), 0)
        save.Compass[0][floor(this._GenINFO[0])] = round(save.Compass[0][floor(this._GenINFO[0])]
          + 1)
        save.OptionsListAccount[480] += 1
        e = cache.DNSM
        if cache.DNSM.CompassTotLV is set:
            deletee.CompassTotLV
        if save.Compass[0][floor(this._GenINFO[0])] >= CustomLists.CompassUpg[floor(this._GenINFO[0])][4]:
            setFilterForImage(
                this._UIinventory16[3][floor(this._GenINFO[0])],
                createHueFilter(160)
            )
        for index in range(len(this._GenINFO[19])):
            this._GenINFO[19][index] = -1
```

**Uses:** `IsXYmouseWithinBounds`, `Spelunk`, `Windwalker`, `_customEvent_SpelunkStuff`, `push`  
**Reads:** `Compass`, `CustomLists`, `DNSM`, `MenuType2`, `NONdummies`, `OptionsListAccount`  

### _customEvent_InsideCavernStuff

**Tables:** `SpelunkRocks[*]`, `Spelunky[10]`, `Spelunky[12][*]`, `Spelunky[3][*]`, `Spelunky[4][*]`, `Spelunky[7][*]`, `Spelunky[8][*]`, `Spelunky[9][*]`

```python
Spelunk_entry = save.Spelunk[7][floor(this._DRI)]
Spelunky_entry3 = CustomLists.Spelunky[9][floor(this._GenINFO[50])]
Spelunky_entry2 = CustomLists.Spelunky[8][floor(this._GenINFO[50])]
Spelunky_entry = str(CustomLists.Spelunky[4][floor(Spelunk_entry)])
if "q" in this._TRIGGEREDtext:
    this._GenINFO[110][1] = 1
    this._GenINFO[110][8] = 1
    for n in range(144):
        if this._GenINFO[46][n] == 1 and randomFloat() < 0.007:
            this._GenINFO[110][5] = 1
    for n in range(144):
        this._GenINFO[46][n] = 0
    for n in range(16):
        this._DRI = round(52 + n + 8 * floor(n / 4))
        this._GenINFO[46][floor(this._DRI)] = 1
    this._DL1 = "4 5 5 6 6 7 7 8 8 9 9 10 10 11 11 11".split(" ")
    this._DN2 = 40
    for n in range(len(this._DL1)):
        this._DRI = n
        for index in range(floor(this._DL1[floor(this._DRI)])):
            this._DL2 = []
            if this._DN2 % 12 != 0:
                this._DL2.push(-1)
            if this._DN2 > 11:
                this._DL2.push(-12)
            if this._DN2 < 132:
                this._DL2.push(12)
            if round(this._DN2 + 1) % 12 != 0:
                this._DL2.push(1)
            if randomFloat() < (0.97 - 0.02 * this._DRI) * ((this._GenINFO[70] + 2) / (this._GenINFO[70] + 6 * (this._GenINFO[50] + (2 + floor(this._GenINFO[50] / 2))))):
                for index2 in range(len(this._DL2)):
                    if this._GenINFO[46][floor(this._DN2 + this._DL2[index2])] == 1:
                        this._GenINFO[46][floor(this._DN2)] = 1
                        break
            this._DN2 = if this._DRI % 4 == 0 then this._DN2
              + 1 else if this._DRI % 4 == 1 then this._DN2
              + 12 else if this._DRI % 4 == 2 then this._DN2
              + -1 else this._DN2 + -12
    i = 0
    while i < 144:
        n = [i++]
        if this._GenINFO[46][n[0]] == 1:
            this._UIinventory16[17][n[0]] = addImgInst("CaveTile"
              + this._GenINFO[50] + ".png")
            attachImageToActor(this._UIinventory16[17][n[0]], this.actor, round(441
              + 36 * (n[0] - 12 * floor(n[0] / 12))
              + -36 * floor(n[0] / 12)), round(20
              + 18 * (n[0] - 12 * floor(n[0] / 12))
              + 18 * floor(n[0] / 12)), 1)
            this._UIinventory16On[17][n[0]] = 1
            this._UIinventory16[17][n[0]].set_alpha(0)
            runLater(4 * n[0], this.actor) with i = n:
                moveImageBy(this._UIinventory16[17][i[0]], 0, -12, 0.3, Easing.quadOut)
                fadeImageTo(this._UIinventory16[17][i[0]], 1, 0.3, Easing.linear)
    this._DN1 = 0
    this._DN4 = -1
    for n in range(23):
        this._DRI = n
        if this._DN4 == -1 and this._DRI > 1:
            for index3 in range(round(this._DRI - max(0, 2 * (this._DRI - 11)) + 1)):
                if (12 * this._DRI - 11 * index3) % 13 != 0
                    and this._GenINFO[46][floor(12 * this._DRI - 11 * index3)] == 1:
                    if (randomFloat() < 0.1 + 0.05 * index3 or this._DN1 == 7)
                        and this._GenINFO[70] > 6
                        and this._GenINFO[70] > this._GenINFO[174]
                        and save.OptionsListAccount[478] >= 15:
                        this._DN4 = 12 * this._DRI - 11 * index3
                    else:
                        this._DN1 = round(this._DN1 + 1)
    this._GenINFO[86] = []
    if this._GenINFO[70] == CustomLists.Spelunky[7 = TunnelBossDepth][floor(this._GenINFO[50])]:
        this._DL1 = []
        for index4 in range(144):
            this._DRI = index4
            if this._GenINFO[46][floor(this._DRI)] == 1
                and this._DRI % 12 < 10
                and this._DRI < 132:
                for index5 in range(6):
                    if this._GenINFO[46][round(this._DRI + index5 + 8 * floor(index5 / 4))] != 1:
                        break
                    if index5 == 5:
                        this._DL1.push(this._DRI)
        this._DN1 = this._DL1[randomInt(0, len(this._DL1) - 1)]
        this._GenINFO[86].push(round(this._DN1))
        this._GenINFO[86].push(round(this._DN1 + 1))
        this._GenINFO[86].push(round(this._DN1 + 2))
        this._GenINFO[86].push(round(this._DN1 + 3 + 9))
        this._GenINFO[86].push(round(this._DN1 + 4 + 9))
        this._GenINFO[86].push(round(this._DN1 + 5 + 9))
    this._GenINFO[47] = []
    for n in range(144):
        if not (this._GenINFO[46][n] != 1 or n in this._GenINFO[86]):
            this._DL2 = []
            if n == this._DN4
                and randomFloat() < Spelunk("EscapeRopeChance", 0, 0)
                and this._GenINFO[70] != 0:
                this._DL2.push(-2)
                this._DL2.push(addImgInst("CaveRope.png"))
                this._DL2.push(addImgInst("Blank.png"))
                this._DL2.push(addImgInst("Blank.png"))
                this._DL2.push(1)
            else:
                this._DL2.push(Spelunk("RockTypeCreated", this._GenINFO[70], this._GenINFO[50]))
                this._DL2.push(addImgInst("CaveRock"
                  + save.Number2Letter[floor(this._GenINFO[50])]
                  + this._DL2[0] + ".png"))
                this._DL2.push(addImgInst("CaveObjHP.png"))
                this._DL2.push(addImgInst("BlackBarZ.png"))
                this._DL2.push(Spelunk("RockHP", this._DL2[0], this._GenINFO[50]))
            this._DL2.push(this._DL2[4])
            this._DL2.push(n)
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(0)
            this._DL2.push(0)
            this._GenINFO[47].push(this._DL2)
            this._DN1 = this._DL2[1].get_width() / Engine.SCALE / 2
            this._DN2 = this._DL2[1].get_height() / Engine.SCALE
            GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginBotCenter")
            attachImageToActor(this._DL2[1], this.actor, round(477
              - this._DN1 + 36 * (n - 12 * floor(n / 12))
              + -36 * floor(n / 12)), round(45
              - this._DN2 + 18 * (n - 12 * floor(n / 12))
              + 18 * floor(n / 12)), 1)
            attachImageToActor(this._DL2[2], this.actor, round(460
              + 36 * (n - 12 * floor(n / 12))
              + -36 * floor(n / 12)), round(45
              - this._DN2 - 8 + 18 * (n - 12 * floor(n / 12))
              + 18 * floor(n / 12)), 1)
            attachImageToActor(this._DL2[3], this.actor, round(493
              + 36 * (n - 12 * floor(n / 12))
              + -36 * floor(n / 12)), round(45
              - this._DN2 - 8 + 18 * (n - 12 * floor(n / 12))
              + 18 * floor(n / 12)), 1)
            this._DL2[1].set_alpha(0)
            this._DL2[2].set_alpha(0)
            this._DL2[3].set_alpha(0)
    if this._GenINFO[70] == CustomLists.Spelunky[7 = TunnelBossDepth][floor(this._GenINFO[50])]:
        this._DL2 = []
        this._DL2.push(round(len(CustomLists.SpelunkRocks[floor(this._GenINFO[50])])
          - 1))
        this._DL2.push(addImgInst("CaveBoss" + this._GenINFO[50] + ".png"))
        if this._GenINFO[50] == 0 and save.QuestComplete.Snootie1 == 0:
            save.QuestStatus.Snootie1[0] = 1
        if this._GenINFO[50] == 6 and save.QuestComplete.Snootie3 == 0:
            save.QuestStatus.Snootie3[0] = 1
        this._DL2.push(addImgInst("CaveObjHPb.png"))
        this._DL2.push(addImgInst("BlackBarZ.png"))
        this._DL2.push(Spelunk("RockHP", this._DL2[0], this._GenINFO[50]))
        this._DL2.push(this._DL2[4])
        this._DL2.push(this._GenINFO[86][0])
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(1)
        this._DL2.push(0)
        this._GenINFO[47].push(this._DL2)
        this._DN1 = this._DL2[1].get_width() / Engine.SCALE / 2
        this._DN2 = this._DL2[1].get_height() / Engine.SCALE
        this._DN3 = this._GenINFO[86][0]
        GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginBotCenter")
        attachImageToActor(this._DL2[1], this.actor, round(477
          - this._DN1 + (20 + Spelunky_entry2)
          + 36 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + -36 * floor(this._DN3 / 12)), round(45
          - this._DN2 + (40 + Spelunky_entry3)
          + 18 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + 18 * floor(this._DN3 / 12)), 1)
        attachImageToActor(this._DL2[2], this.actor, round(354
          + 36 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + (20 + Spelunky_entry2) + -36
          * floor(this._DN3 / 12)), round(21
          - this._DN2 + (40 + Spelunky_entry3)
          + -8 + 18 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + 18 * floor(this._DN3 / 12)), 1)
        attachImageToActor(this._DL2[3], this.actor, round(578
          + 36 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + (20 + Spelunky_entry2) + -36
          * floor(this._DN3 / 12)), round(28
          - this._DN2 + (40 + Spelunky_entry3)
          + -8 + 18 * (this._DN3 - 12 * floor(this._DN3 / 12))
          + 18 * floor(this._DN3 / 12)), 1)
        this._DL2[1].set_alpha(0)
        this._DL2[2].set_alpha(0)
        this._DL2[3].set_alpha(0)
    i = 0
    while i < len(this._GenINFO[47]):
        n = [i++]
        runLater(4 * this._GenINFO[47][n[0]][6], this.actor) with i = n:
            if len(this._GenINFO[47]) > i[0]:
                moveImageBy(this._GenINFO[47][i[0]][1], 0, -12, 0.3, Easing.quadOut)
                moveImageBy(this._GenINFO[47][i[0]][2], 0, -12, 0.3, Easing.quadOut)
                moveImageBy(this._GenINFO[47][i[0]][3], 0, -12, 0.3, Easing.quadOut)
                fadeImageTo(this._GenINFO[47][i[0]][1], 1, 0.3, Easing.linear)
    for n in range(floor(Spelunk("HolesToNextFloor", 0, 0))):
        this._DN1 = randomInt(0, round(len(this._GenINFO[47]) - 1))
        while this._GenINFO[47][floor(this._DN1)][8] == 1
            or this._GenINFO[47][floor(this._DN1)][10] == 1
            or this._GenINFO[47][floor(this._DN1)][0] < 0:
            this._DN1 = randomInt(0, round(len(this._GenINFO[47]) - 1))
        this._GenINFO[47][floor(this._DN1)][8] = 1
    if (this._GenINFO[70] + 1) % 5 == 0
        and Spelunk("ShopUpgBonus", 36, 0) >= 1
        and Spelunk("ElixirEquippedStatus", 0, 0) == 1:
        this._DN1 = randomInt(0, round(len(this._GenINFO[47]) - 1))
        while this._GenINFO[47][floor(this._DN1)][8] == 1
            or this._GenINFO[47][floor(this._DN1)][10] == 1
            or this._GenINFO[47][floor(this._DN1)][0] < 0:
            this._DN1 = randomInt(0, round(len(this._GenINFO[47]) - 1))
        this._GenINFO[47][floor(this._DN1)][9] = 1
    if this._GenINFO[96] == 1:
        this._GenINFO[92] = round(len(CustomLists.Spelunky[10]) - 1)
        while this._GenINFO[92] > 0
            and (Spelunk("ToolUnlocked", this._GenINFO[92], 0) == 0 or Spelunk("CanWeOveruseStamina", 0, 0) == 0 and save.Spelunk[3][floor(this._GenINFO[71])] < CustomLists.Spelunky[12][floor(this._GenINFO[92])]):
            this._GenINFO[92] = max(0, round(this._GenINFO[92] - 1))
if "r" in this._TRIGGEREDtext:
    for n in range(24):
        if this._UIinventory16On[19][n] == 1:
            removeImage(this._UIinventory16[19][n])
            this._UIinventory16On[19][n] = 0
    for n in range(14):
        if this._UIinventory16On[20][n] == 1:
            removeImage(this._UIinventory16[20][n])
            this._UIinventory16On[20][n] = 0
    if this._GenINFO[48] == 0:
        this._DN4 = -1
        for n in range(len(this._GenINFO[52])):
            if this._GenINFO[52][n] != -1:
                this._DN4 = round(this._DN4 + 1)
        for n in range(floor(max(0, this._DN4))):
            this._UIinventory16[20][3 + n] = addImgInst("CaveStamC.png")
            attachImageToActor(this._UIinventory16[20][3
              + n], this.actor, round(23 + 18 * n), round(399 + n % 2 * -9), 1)
            this._UIinventory16On[20][3 + n] = 1
        this._DN4 = 0
        this._DL1 = []
        for n in range(len(this._GenINFO[52])):
            if this._GenINFO[52][n] != -1:
                this._DL1.push(this._GenINFO[52][n])
        for n in range(len(this._DL1)):
            this._DRI = this._DL1[n]
            if save.Spelunk[3][floor(this._DRI)] > 0.1:
                if this._DN4 == 0:
                    AdjustImgInst("width", this._UIinventory16[19][round(2
                      * this._DRI)], 100)
                    AdjustImgInst("height", this._UIinventory16[19][round(2
                      * this._DRI)], 100)
                    AdjustImgInst("width", this._UIinventory16[19][round(2
                      * this._DRI + 1)], 200)
                    AdjustImgInst("height", this._UIinventory16[19][round(2
                      * this._DRI + 1)], 200)
                    this._DN1 = 43
                    this._DN2 = 448
                    this._DN3 = 0
                    this._GenINFO[71] = this._DRI
                    this._GenINFO[72] = this._DRI
                else:
                    AdjustImgInst("width", this._UIinventory16[19][round(2
                      * this._DRI)], 50)
                    AdjustImgInst("height", this._UIinventory16[19][round(2
                      * this._DRI)], 50)
                    AdjustImgInst("width", this._UIinventory16[19][round(2
                      * this._DRI + 1)], 100)
                    AdjustImgInst("height", this._UIinventory16[19][round(2
                      * this._DRI + 1)], 100)
                    this._DN1 = 28 + 18 * (this._DN4 - 1)
                    this._DN2 = 404 + round(this._DN4 - 1) % 2 * -9
                    this._DN3 = 1
                attachImageToActor(this._UIinventory16[19][round(2
                  * this._DRI)], this.actor, round(this._DN1), round(this._DN2), 1)
                this._UIinventory16On[19][round(2 * this._DRI)] = 1
                attachImageToActor(this._UIinventory16[19][round(2
                  * this._DRI + 1)], this.actor, round(this._DN1
                  + -22 + 11 * this._DN3), round(this._DN2
                  + -36 + 18 * this._DN3), 1)
                this._UIinventory16On[19][round(2 * this._DRI + 1)] = 1
                this._DN4 = round(this._DN4 + 1)
        this._DN1 = Spelunk(
            "StaminaBarWidth",
            Spelunk("StaminaMax", this._GenINFO[71], 0), 0
        )
        this._UIinventory16[20][0] = new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("CaveStambar.png"), 0, 0, floor(this._DN1), 32)))
        attachImageToActor(this._UIinventory16[20][0], this.actor, 81, 435, 1)
        this._UIinventory16On[20][0] = 1
        this._UIinventory16[20][1] = addImgInst("CaveStamblk.png")
        attachImageToActor(this._UIinventory16[20][1], this.actor, round(81
          + this._DN1), 441, 1)
        this._UIinventory16On[20][1] = 1
        AdjustImgInst(
            "width", this._UIinventory16[20][1], -100
            * (
                Spelunk(
                    "StaminaBarWidth",
                    Spelunk("StaminaMax", this._GenINFO[71], 0), 0
                ) - 5
            )
        )
        GrowImgInstREAL(this._UIinventory16[20][1], 0, 100, 0.8, "Strong Out")
        this._UIinventory16[20][2] = addImgInst("CaveStamend.png")
        attachImageToActor(this._UIinventory16[20][2], this.actor, round(81
          + this._DN1), 435, 1)
        this._UIinventory16On[20][2] = 1
if "t" in this._TRIGGEREDtext
    and Spelunk("ElixirsUnlocked", 0, 0) == 1
    and this._UIinventory16On[21][0] == 0:
    for n in range(5):
        if save.Spelunk[7][n] >= 0:
            this._GenINFO[80][n] = CustomLists.Spelunky[3][floor(save.Spelunk[7][n])]
        else:
            this._GenINFO[80][n] = 0
        this._GenINFO[81][n] = 0
    this._UIinventory16[21][0] = addImgInst("CavePotRack.png")
    attachImageToActor(this._UIinventory16[21][0], this.actor, 684, 442, 1)
    this._UIinventory16On[21][0] = 1
    for n in range(5):
        this._DRI = round(n + 1)
        if save.Spelunk[7][n] >= 0:
            this._UIinventory16[21][floor(this._DRI)] = addImgInst("CaveElix"
              + save.Spelunk[7][n] + ".png")
        else:
            this._UIinventory16[21][floor(this._DRI)] = addImgInst("Blank.png")
        GrowImgInstREAL(this._UIinventory16[21][floor(this._DRI)], 0, 0, 0.1, "OriginCentered")
        attachImageToActor(this._UIinventory16[21][floor(this._DRI)], this.actor, round(693
          + 46 * n), 428, 1)
        this._UIinventory16On[21][floor(this._DRI)] = 1
if "a" in this._TRIGGEREDtext and Spelunk("ToolkitUnlocked", 0, 0) == 1:
    this._UIinventory16[22][0] = addImgInst("CaveToolBG.png")
    attachImageToActor(this._UIinventory16[22][0], this.actor, 21, 285, 1)
    this._UIinventory16On[22][0] = 1
    for index6 in range(6):
        this._UIinventory16[22][round(index6
          + 1)] = addImgInst("CaveTool"
          + index6 + ".png")
        attachImageToActor(this._UIinventory16[22][round(index6
          + 1)], this.actor, round(28
          + 31 * index6), 348, 1)
        this._UIinventory16On[22][round(index6 + 1)] = 1
        if Spelunk("ToolUnlocked", index6, 0) == 0:
            this._UIinventory16[22][round(index6 + 1)].set_alpha(0)
        elif index6 > 0:
            this._UIinventory16[22][round(index6 + 1)].set_alpha(0.4)
    this._UIinventory16[22][7] = addImgInst("CaveTool0.png")
    GrowImgInstREAL(this._UIinventory16[22][7], 1, 1, 1, "OriginCentered")
    attachImageToActor(this._UIinventory16[22][7], this.actor, 42, 304, 1)
    GrowImgInstREAL(this._UIinventory16[22][7], 200, 200, 0.3, "Back Out")
    this._UIinventory16On[22][7] = 1
if "b" in this._TRIGGEREDtext:
    this._DRI = StringTools.replace(this._TRIGGEREDtext, "b", "")
    if this._GenINFO[80][floor(this._DRI)] > 0
        and this._GenINFO[81][floor(this._DRI)] < 1.99
        and Spelunk("CanWeUseElixir", Spelunk_entry, 0) == 1:
        if randomFloat() >= Spelunk("ElixirNotUsed", 0, 0):
            this._GenINFO[80][floor(this._DRI)] = round(this._GenINFO[80][floor(this._DRI)]
              - 1)
        if randomFloat() < Spelunk("ShopUpgBonus", 39, 0) / 100:
            this._TRIGGEREDtext = "c"
            this._customEvent_SpelunkStuff2()
            this._GenINFO[174] = round(this._GenINFO[174] + 4)
        if Spelunk_entry == 0:
            this._GenINFO[107][0] = 1
        if Spelunk_entry == 1:
            for index7 in range(len(this._GenINFO[47])):
                if this._GenINFO[47][index7][8] == 1:
                    this._DL2 = []
                    this._DL2.push(7)
                    this._DL2.push(addImgInst("CaveRadar.png"))
                    this._DL2.push(340)
                    this._DL2.push(randomInt(0, 359))
                    this._DL2.push(randomInt(0, 150))
                    this._GenINFO[76].push(this._DL2)
                    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                    AdjustImgInst("width", this._DL2[1], 0)
                    AdjustImgInst("height", this._DL2[1], 0)
                    attachImageToActor(
                        this._DL2[1], this.actor,
                        floor(
                            -121
                            + Spelunk("GridCoord", 0, this._GenINFO[47][index7][6])
                            + Math.cos(0.01745329251994278 * this._DL2[3])
                              * this._DL2[4]
                        ),
                        floor(
                            -62
                            + Spelunk("GridCoord", 1, this._GenINFO[47][index7][6])
                            + Math.sin(0.01745329251994278 * this._DL2[3])
                              * this._DL2[4] / 2
                        ), 1
                    )
                    GrowImgInstREAL(this._DL2[1], 100, 100, 0.8, "Normal Out")
                    break
        if Spelunk_entry == 2:
            this._GenINFO[107][2] = 1
        if Spelunk_entry == 3:
            this._GenINFO[107][3] = round(this._GenINFO[107][3] + this._GenINFO[108])
        if Spelunk_entry == 4:
            this._GenINFO[107][4] = 1
        if Spelunk_entry == 5:
            this._GenINFO[107][5] = round(this._GenINFO[107][5] + 2)
        if Spelunk_entry == 6:
            this._GenINFO[107][6] = round(this._GenINFO[107][6] + 1)
        if Spelunk_entry == 7:
            this._GenINFO[107][7] = round(this._GenINFO[107][7] + 1)
        if Spelunk_entry == 8:
            this._TRIGGEREDtext = "c"
            this._customEvent_SpelunkStuff2()
            this._GenINFO[174] = round(this._GenINFO[174] + 4)
        if Spelunk_entry == 9:
            this._GenINFO[107][9] = 1
        if Spelunk_entry == 10:
            this._GenINFO[107][10] = round(this._GenINFO[107][10] + 1)
        this._UIinventory16[21][round(this._DRI + 1)].set_rotation(26)
        spinImageTo(this._UIinventory16[21][round(this._DRI
          + 1)], 0, 0.75, Easing.elasticOut)
        if this._GenINFO[80][floor(this._DRI)] <= 0:
            this._GenINFO[81][floor(this._DRI)] = 2
            moveImageTo(this._UIinventory16[21][round(this._DRI
              + 1)], round(693 + 46 * this._DRI), 402, 0.8, Easing.quadOut)
            GrowImgInstREAL(this._UIinventory16[21][round(this._DRI
              + 1)], 0, 0, 0.8, "Normal In")
        for n in range(randomInt(4, 5)):
            this._DL2 = []
            this._DL2.push(0)
            this._DL2.push(getExternalImage("WhiteC.png").clone())
            r = this._DL2[1]
            u = 255
            o = 255
            temp = 255
            if null == o:
                o = 0
            if null == temp:
                temp = 0
            g = floor(Spelunky_entry.split(",")[0])
            l = floor(Spelunky_entry.split(",")[1])
            d = floor(Spelunky_entry.split(",")[2])
            if null == d:
                d = 0
            if null == l:
                l = 0
            if null == g:
                g = 0
            imageSwapColor(r, temp << 16 | o << 8 | u, g << 16 | l << 8 | d)
            this._DL2[1] = new BitmapWrapper(new Bitmap(this._DL2[1]))
            this._DL2.push(200)
            this._DL2.push(0)
            this._GenINFO[76].push(this._DL2)
            GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._DL2[1], this.actor, floor(round(704
              + 46 * this._DRI) + (2.5 * n
              + randomInt(-3, 3) + -10)), 435
              + randomInt(-12, -7), 1)
            moveImageBy(this._DL2[1], 0, randomInt(-25, -50), randomFloatBetween(0.8, 0.9), Easing.quadOut)
            this._DL2[1].set_alpha(randomInt(40, 100) / 100)
            this._DN5 = randomInt(1, 5)
            AdjustImgInst("width", this._DL2[1], 7 * this._DN5)
            AdjustImgInst("height", this._DL2[1], 7 * this._DN5)
            GrowImgInstREAL(this._DL2[1], 0, 0, randomFloatBetween(0.65, 0.8), "Strong In")
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Spelunk`, `_customEvent_SpelunkStuff2`, `addImgInst`, `clone`, `get_height`, `get_width`, `push`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `Number2Letter`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Spelunk`  

### _customEvent_SpelunkStuff

**Tables:** `SpelunkRocks[*]`, `SpelunkRocks[*][*][0]`, `SpelunkRocks[*][0][0]`, `Spelunky[5][*]`, `Spelunky[6][*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if "a" in this._TRIGGEREDtext:
    ActionBlock("CompleteSpelunkTut", "no", 8, 0)
    this._UIinventory16[24][0] = addImgInst("CaveSideBG.png")
    attachImageToActor(this._UIinventory16[24][0], this.actor, 15, 0, 1)
    this._UIinventory16On[24][0] = 1
    this._UIinventory16[24][1] = addImgInst("CaveSideBG.png")
    AdjustImgInst("width", this._UIinventory16[24][1], -100)
    attachImageToActor(this._UIinventory16[24][1], this.actor, 945, 0, 1)
    this._UIinventory16On[24][1] = 1
if "b" in this._TRIGGEREDtext:
    for index in range(24):
        if this._UIinventory16On[24][index + 2] == 1:
            removeImage(this._UIinventory16[24][index + 2])
        this._UIinventory16[24][index
          + 2] = addImgInst("CaveMainBG" + max(0, this._GenINFO[50]) + ".png")
        attachImageToActor(this._UIinventory16[24][index
          + 2], this.actor, round(21 + 153
          * (index - 6 * floor(index / 6))), round(119
          * floor(index / 6)), 1)
        setOrderForImage(
            this._UIinventory16[24][index + 2],
            getOrderForImage(this._UIinventory16[24][0])
        )
        this._UIinventory16On[24][index + 2] = 1
if "c" in this._TRIGGEREDtext:
    this._DL1 = "19 27 28 33 34 35 36 47".split(" ")
    for index2 in range(len(this._DL1)):
        this._DN1 = this._DL1[index2]
        if this._DN1 == 27 or this._DN1 == 34 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index3 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index3] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index3])
                    this._UIinventory16On[floor(this._DN1)][index3] = 0
if "d" in this._TRIGGEREDtext:
    this._UIinventory16[27] = addImgInst("CaveFloorBG.png")
    attachImageToActor(this._UIinventory16[27], this.actor, 21, 374, 1)
    this._UIinventory16On[27] = 1
    for s in range(floor(max(8, Spelunk("CavesUnlocked", 0, 0)))):
        if round(s + 8 * this._GenINFO[53]) < Spelunk("CavesUnlocked", 0, 0):
            this._UIinventory16[28][s] = addImgInst("CaveDoor"
              + round(s + 8 * this._GenINFO[53])
              + ".png")
        else:
            this._UIinventory16[28][s] = addImgInst("Blank.png")
        GrowImgInstREAL(this._UIinventory16[28][s], 1, 1, 1, "OriginBotCenter")
        if Spelunk("CavesUnlocked", 0, 0) >= 8:
            attachImageToActor(
                this._UIinventory16[28][s], this.actor,
                round(24 + s * (658 / (Spelunk("CavesUnlocked", 0, 0) - 1))), 318, 1
            )
        else:
            attachImageToActor(this._UIinventory16[28][s], this.actor, round(34
              + 90 * s), 318, 1)
        this._UIinventory16On[28][s] = 1
    for s in range(5):
        this._UIinventory16[33][s] = addImgInst("CaveSign"
          + round(s + 1 - 5 * floor(s / 4))
          + ".png")
        this._DN1 = round(31 + 124 * s)
        if s == 4:
            this._DN1 = 648
        GrowImgInstREAL(this._UIinventory16[33][s], 1, 1, 1, "OriginTopCentered2")
        attachImageToActor(this._UIinventory16[33][s], this.actor, floor(this._DN1), -8, 1)
        this._UIinventory16On[33][s] = 1
        if Spelunk("ElixirsUnlocked", 0, 0) == 0 and s == 2:
            this._UIinventory16[33][s].set_alpha(0)
        if Spelunk("4thtabUnlocked", 0, 0) == 0 and s == 3:
            this._UIinventory16[33][s].set_alpha(0)
    this._UIinventory16[34] = addImgInst("CavePlayerBG.png")
    attachImageToActor(this._UIinventory16[34], this.actor, 764, 0, 1)
    this._UIinventory16On[34] = 1
    this._TRIGGEREDtext += "o"
    this._GenINFO[87] = -1
    this._GenINFO[177] = -1
    this._UIinventory16[47][0] = addImgInst("CaveOverstim.png")
    attachImageToActor(this._UIinventory16[47][0], this.actor, 595, 443, 1)
    this._UIinventory16[47][1] = addImgInst("BlackBarZ.png")
    attachImageToActor(this._UIinventory16[47][1], this.actor, 739, 456, 1)
    AdjustImgInst("height", this._UIinventory16[47][1], 350)
    AdjustImgInst("width", this._UIinventory16[47][1], -13400)
    this._UIinventory16[47][2] = addImgInst("BlackAngle.png")
    attachImageToActor(this._UIinventory16[47][2], this.actor, 731, 456, 1)
    this._UIinventory16[47][3] = addImgInst("CaveOverstim2.png")
    attachImageToActor(this._UIinventory16[47][3], this.actor, 27, 443, 1)
    this._UIinventory16[47][4] = addImgInst("BlackBarZ.png")
    attachImageToActor(this._UIinventory16[47][4], this.actor, 171, 456, 1)
    AdjustImgInst("height", this._UIinventory16[47][4], 350)
    AdjustImgInst("width", this._UIinventory16[47][4], -13400)
    this._UIinventory16[47][5] = addImgInst("BlackAngle.png")
    attachImageToActor(this._UIinventory16[47][5], this.actor, 163, 456, 1)
    this._UIinventory16On[47][0] = 1
    this._UIinventory16On[47][1] = 1
    this._UIinventory16On[47][2] = 1
    this._UIinventory16On[47][3] = 1
    this._UIinventory16On[47][4] = 1
    this._UIinventory16On[47][5] = 1
    if Spelunk("OverstimUnlocked", 0, 0) == 0:
        this._UIinventory16[47][0].set_alpha(0)
        this._UIinventory16[47][1].set_alpha(0)
        this._UIinventory16[47][2].set_alpha(0)
    if Spelunk("TrackometerUnlocked", 0, 0) == 0:
        this._UIinventory16[47][3].set_alpha(0)
        this._UIinventory16[47][4].set_alpha(0)
        this._UIinventory16[47][5].set_alpha(0)
if "e" in this._TRIGGEREDtext:
    this._DL1 = "25 26 29 30 31 32 35".split(" ")
    for index4 in range(len(this._DL1)):
        this._DN1 = this._DL1[index4]
        if this._DN1 in (25, 29, 31, 32, 999, 999):
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index5 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index5] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index5])
                    this._UIinventory16On[floor(this._DN1)][index5] = 0
if "f" in this._TRIGGEREDtext and this._GenINFO[50] >= 0:
    this._GenINFO[51] = 0.35
    this._GenINFO[55] = floor(this._GenINFO[51])
    this._UIinventory16[25] = addImgInst("CaveSelect.png")
    attachImageToActor(this._UIinventory16[25], this.actor, 27, 123, 1)
    this._UIinventory16On[25] = 1
    for s in range(floor(Spelunk("PlayerSelectSlots", this._GenINFO[50], 0))):
        this._UIinventory16[26][s] = addImgInst("CaveSelectPlayer.png")
        this._DN1 = round(50 * s - 25
          * min(Spelunk("PlayerSelectSlots", this._GenINFO[50], 0) - 1, 7)
          + 524)
        if s >= 8:
            this._DN1 = round(50 * round(s - 8) + 200 * floor((s - 8) / 2) + 349)
        attachImageToActor(this._UIinventory16[26][s], this.actor, floor(this._DN1), round(148
          + 50 * floor(s / 8)), 1)
        this._UIinventory16On[26][s] = 1
    for s in range(12):
        attachImageToActor(this._UIinventory16[35][round(2 * s)], this.actor, 0, 0, 1)
        this._UIinventory16On[35][round(2 * s)] = 1
        AdjustImgInst("width", this._UIinventory16[35][round(2 * s + 1)], 200)
        AdjustImgInst("height", this._UIinventory16[35][round(2 * s + 1)], 200)
        attachImageToActor(this._UIinventory16[35][round(2
          * s + 1)], this.actor, 0, 0, 1)
        this._UIinventory16On[35][round(2 * s + 1)] = 1
        this._UIinventory16[35][round(2 * s)].set_alpha(0)
        this._UIinventory16[35][round(2 * s + 1)].set_alpha(0)
    for s in range(13):
        this._DN1 = randomInt(0, round(len(CustomLists.SpelunkRocks[floor(this._GenINFO[50])])
          - 2))
        this._DT1 = "CaveRock" + save.Number2Letter[floor(this._GenINFO[50])]
          + this._DN1 + ".png"
        this._UIinventory16[30][s] = new BitmapWrapper(new Bitmap(getSubImage(getExternalImage(this._DT1), 0, 0, floor(addImgInst(this._DT1).get_width() / Engine.SCALE), floor(min(27, addImgInst(this._DT1).get_height() / Engine.SCALE - 5)))))
        if CustomLists.SpelunkRocks[floor(this._GenINFO[50])][floor(this._DN1)][0] not in save.Spelunk[6]:
            this._UIinventory16[30][s] = addImgInst("Blank.png")
        this._DN1 = 50 + 42.1 * s + randomInt(-8, 8)
        if s > 9:
            this._DN1 = 630 + 40.5 * (s - 10) + randomInt(-8, 8)
        GrowImgInstREAL(this._UIinventory16[30][s], 1, 1, 1, "OriginCentered")
        AdjustImgInst("width", this._UIinventory16[30][s], 100
          * pow(-1, randomInt(1, 2)))
        attachImageToActor(
            this._UIinventory16[30][s], this.actor, round(this._DN1),
            round(
                309
                - min(
                    27,
                    addImgInst(this._DT1).get_height() / Engine.SCALE - 5
                )
            ), 1
        )
        this._UIinventory16On[30][s] = 1
    this._UIinventory16[29] = addImgInst("CaveDoor" + round(this._GenINFO[50]) + ".png")
    AdjustImgInst("width", this._UIinventory16[29], 200)
    AdjustImgInst("height", this._UIinventory16[29], 200)
    attachImageToActor(this._UIinventory16[29], this.actor, 467, 170, 1)
    this._UIinventory16On[29] = 1
    this._UIinventory16[32] = addImgInst("CaveRock"
      + save.Number2Letter[floor(this._GenINFO[50])]
      + "0.png")
    if CustomLists.SpelunkRocks[floor(this._GenINFO[50])][0][0] not in save.Spelunk[6]:
        setFilterForImage(
            this._UIinventory16[32],
            createBrightnessFilter(-100)
        )
    attachImageToActor(
        this._UIinventory16[32], this.actor,
        round(117 - this._UIinventory16[32].get_width() / Engine.SCALE / 2),
        round(269 - this._UIinventory16[32].get_height() / Engine.SCALE / 2), 1
    )
    this._UIinventory16On[32] = 1
    this._UIinventory16[31] = addImgInst("CaveEnter.png")
    attachImageToActor(this._UIinventory16[31], this.actor, 508, 258, 1)
    this._UIinventory16On[31] = 1
    GrowImgInstREAL(this._UIinventory16[31], 1, 1, 1, "OriginCentered")
if "g" in this._TRIGGEREDtext:
    this._DL1 = ["37", "38", "39", "40", "41"]
    for index6 in range(len(this._DL1)):
        this._DN1 = this._DL1[index6]
        if this._DN1 == 41 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index7 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index7] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index7])
                    this._UIinventory16On[floor(this._DN1)][index7] = 0
    if this._UIinventory16On[33][1] > 0:
        this._GenINFO[68][0] = 0
        this._UIinventory16[33][1].set_rotation(0)
    if this._UIinventory16On[33][2] > 0:
        this._GenINFO[68][1] = 0
        this._UIinventory16[33][2].set_rotation(0)
    if this._UIinventory16On[33][3] > 0:
        this._GenINFO[68][2] = 0
        this._UIinventory16[33][3].set_rotation(0)
if "h" in this._TRIGGEREDtext:
    this._GenINFO[144] = 0
    this._GenINFO[145] = 35
    this._DN1 = Spelunk("ShopUpgBonus", -1, 0)
    for s in range(15):
        this._UIinventory16[37][s] = addImgInst("CaveShopBG.png")
        attachImageToActor(this._UIinventory16[37][s], this.actor, round(21
          + 252 * (s - 3 * floor(s / 3))), round(96
          * floor(s / 3)), 1)
        this._UIinventory16On[37][s] = 1
    this._GenINFO[57] = []
    for s in range(40):
        this._DL1 = []
        this._DL1.push(-1)
        this._DL1.push(-1)
        this._DL1.push(-1)
        this._DL1.push(-1)
        this._DL1.push(-1)
        this._DL1.push(-1)
        this._GenINFO[57].push(this._DL1)
    for s in range(3):
        this._DRI = s
        for index8 in range(40):
            this._UIinventory16[round(38
              + this._DRI)][index8] = addImgInst(str(["CaveShopSq0.png", "CaveShopSq3.png", "CaveShopUpg0.png"][floor(this._DRI)]))
            GrowImgInstREAL(this._UIinventory16[round(38
              + this._DRI)][index8], 1, 1, 1, "OriginCentered")
            if round(38 + this._DRI) == 40:
                AdjustImgInst("width", this._UIinventory16[40][index8], 200)
                AdjustImgInst("height", this._UIinventory16[40][index8], 200)
            attachImageToActor(this._UIinventory16[round(38
              + this._DRI)][index8], this.actor, 0, 0, 1)
            this._UIinventory16[round(38 + this._DRI)][index8].set_alpha(0)
            this._UIinventory16On[round(38 + this._DRI)][index8] = 1
    this._UIinventory16[41] = addImgInst("CaveShopBox.png")
    attachImageToActor(this._UIinventory16[41], this.actor, 26, 365, 1)
    this._UIinventory16On[41] = 1
    setOrderForImage(
        this._UIinventory16[34],
        getOrderForImage(this._UIinventory16[37][14]) + 1
    )
    this._DRI = 19
    for o in range(len(this._UIinventory16[floor(this._DRI)])):
        if this._UIinventory16On[floor(this._DRI)][o] == 1:
            setOrderForImage(
                this._UIinventory16[floor(this._DRI)][o], getOrderForImage(this._UIinventory16[34])
                  + 1 + o
            )
    this._DRI = 36
    for o in range(len(this._UIinventory16[floor(this._DRI)])):
        if this._UIinventory16On[floor(this._DRI)][o] == 1:
            setOrderForImage(
                this._UIinventory16[floor(this._DRI)][o], getOrderForImage(this._UIinventory16[34])
                  + 1 + o
            )
if "i" in this._TRIGGEREDtext:
    if this._UIinventory16On[42] == 1:
        removeImage(this._UIinventory16[42])
        this._UIinventory16On[42] = 0
    for index9 in range(len(this._UIinventory16[43])):
        if this._UIinventory16On[43][index9] == 1:
            removeImage(this._UIinventory16[43][index9])
            this._UIinventory16On[43][index9] = 0
if "j" in this._TRIGGEREDtext:
    if this._UIinventory16On[42] == 0:
        this._UIinventory16[42] = addImgInst("CaveLoreBG.png")
        attachImageToActor(this._UIinventory16[42], this.actor, 28, 104, 1)
        this._UIinventory16On[42] = 1
    for s in range(len(this._UIinventory16[43])):
        if this._UIinventory16On[43][s] == 1:
            removeImage(this._UIinventory16[43][s])
    for s in range(4):
        if save.Spelunk[0][round(s + round(this._GenINFO[63]))] >= 1:
            this._UIinventory16[43][s] = addImgInst("CaveBoss"
              + round(s + round(this._GenINFO[63]))
              + ".png")
        else:
            this._UIinventory16[43][s] = addImgInst("Blank.png")
        GrowImgInstREAL(this._UIinventory16[43][s], 1, 1, 1, "OriginBotCenter")
        attachImageToActor(
            this._UIinventory16[43][s], this.actor,
            round(123 + 179 * s - this._UIinventory16[43][s].get_width()
              / Engine.SCALE / 2),
            round(212 - this._UIinventory16[43][s].get_height() / Engine.SCALE), 1
        )
        this._UIinventory16On[43][s] = 1
if "k" in this._TRIGGEREDtext:
    this._DL1 = ["44", "45", "46"]
    for index10 in range(len(this._DL1)):
        this._DN1 = this._DL1[index10]
        if this._DN1 == 44 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index11 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index11] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index11])
                    this._UIinventory16On[floor(this._DN1)][index11] = 0
if "l" in this._TRIGGEREDtext:
    this._UIinventory16[44] = addImgInst("CaveElixBG.png")
    attachImageToActor(this._UIinventory16[44], this.actor, 29, 107, 1)
    this._UIinventory16On[44] = 1
    for s in range(len(this._UIinventory16[45])):
        if this._UIinventory16On[45][s] == 1:
            removeImage(this._UIinventory16[45][s])
    for s in range(12):
        this._UIinventory16[45][s] = addImgInst("CaveElix" + s + ".png")
        if s >= Spelunk("ElixirsOwned", 0, 0):
            setFilterForImage(
                this._UIinventory16[45][s],
                createBrightnessFilter(-100)
            )
        attachImageToActor(this._UIinventory16[45][s], this.actor, round(46
          + 48 * (s - 4 * floor(s / 4))), round(144
          + 49 * floor(s / 4)), 1)
        this._UIinventory16On[45][s] = 1
    for s in range(floor(Spelunk("ElixirSlotsOwned", 0, 0))):
        this._UIinventory16[46][s] = addImgInst("CaveElixSq.png")
        attachImageToActor(this._UIinventory16[46][s], this.actor, round(253
          + 92 * s), 142, 1)
        this._UIinventory16On[46][s] = 1
    for s in range(5):
        this._GenINFO[67][s] = save.Spelunk[7][s]
        this._DRI = round(12 + s)
        if save.Spelunk[7][s] != -1:
            this._UIinventory16[45][floor(this._DRI)] = addImgInst("CaveElix"
              + save.Spelunk[7][s] + ".png")
            GrowImgInstREAL(this._UIinventory16[45][floor(this._DRI)], 1, 1, 1, "OriginBotMidCenter")
            AdjustImgInst("width", this._UIinventory16[45][floor(this._DRI)], 200)
            AdjustImgInst("height", this._UIinventory16[45][floor(this._DRI)], 200)
            attachImageToActor(this._UIinventory16[45][floor(this._DRI)], this.actor, round(275
              + 92 * s), 179, 1)
            this._UIinventory16[45][floor(this._DRI)].set_rotation(9)
            spinImageTo(this._UIinventory16[45][floor(this._DRI)], 0, 0.85
              + 0.3 * s, Easing.elasticOut)
            this._UIinventory16On[45][floor(this._DRI)] = 1
s = "n" in this._TRIGGEREDtext
if "o" in this._TRIGGEREDtext:
    for s in range(24):
        if this._UIinventory16On[19][s] == 1:
            removeImage(this._UIinventory16[19][s])
            this._UIinventory16On[19][s] = 0
    for s in range(6):
        AdjustImgInst("width", this._UIinventory16[19][round(2
          * s + 12 * this._GenINFO[54])], 100)
        AdjustImgInst("height", this._UIinventory16[19][round(2
          * s + 12 * this._GenINFO[54])], 100)
        attachImageToActor(this._UIinventory16[19][round(2
          * s + 12 * this._GenINFO[54])], this.actor, 780, round(45
          + 72 * s), 1)
        this._UIinventory16On[19][round(2 * s + 12 * this._GenINFO[54])] = 1
        AdjustImgInst("width", this._UIinventory16[19][round(2
          * s + (1 + 12 * this._GenINFO[54]))], 200)
        AdjustImgInst("height", this._UIinventory16[19][round(2
          * s + (1 + 12 * this._GenINFO[54]))], 200)
        attachImageToActor(this._UIinventory16[19][round(2
          * s + (1 + 12 * this._GenINFO[54]))], this.actor, 758, round(9
          + 72 * s), 1)
        this._UIinventory16On[19][round(2 * s + (1 + 12 * this._GenINFO[54]))] = 1
    this._GenINFO[56][0] = -1
    this._GenINFO[56][1] = -1
    this._GenINFO[56][2] = -1
    this._GenINFO[56][3] = -1
    this._GenINFO[56][4] = -1
    this._GenINFO[56][5] = -1
    for s in range(12):
        if this._UIinventory16On[36][s] == 1:
            removeImage(this._UIinventory16[36][s])
            this._UIinventory16On[36][s] = 0
    for s in range(6):
        this._UIinventory16[36][round(2 * s)] = addImgInst("CaveStamsmall.png")
        attachImageToActor(this._UIinventory16[36][round(2
          * s)], this.actor, 814, round(49
          + 72 * s), 1)
        this._UIinventory16On[36][round(2 * s)] = 1
        this._UIinventory16[36][round(2 * s + 1)] = addImgInst("BlackBarZ.png")
        attachImageToActor(this._UIinventory16[36][round(2
          * s + 1)], this.actor, 911, round(50
          + 72 * s), 1)
        this._UIinventory16On[36][round(2 * s + 1)] = 1
        AdjustImgInst("width", this._UIinventory16[36][round(2 * s + 1)], -9600)
        if s + 6 * this._GenINFO[54] >= len(save.GetPlayersUsernames):
            this._UIinventory16[36][round(2 * s)].set_alpha(0)
            this._UIinventory16[36][round(2 * s + 1)].set_alpha(0)
if "s" in this._TRIGGEREDtext:
    if save.Spelunk[4][10] == 1:
        if this._GenINFO[70] > save.Spelunk[47][floor(this._GenINFO[50])]:
            save.Spelunk[47][floor(this._GenINFO[50])] = round(this._GenINFO[70])
    elif this._GenINFO[70] > save.Spelunk[1][floor(this._GenINFO[50])]:
        save.Spelunk[1][floor(this._GenINFO[50])] = round(this._GenINFO[70])
    this._DL1 = ["17", "20", "21", "22", "23"]
    for s in range(len(this._DL1)):
        this._DN1 = this._DL1[s]
        if this._DN1 == 999 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index12 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index12] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index12])
                    this._UIinventory16On[floor(this._DN1)][index12] = 0
    this._DN1 = len(this._GenINFO[47])
    for s in range(floor(this._DN1)):
        this._DRI = this._DN1 - (s + 1)
        removeImage(this._GenINFO[47][floor(this._DRI)][1])
        removeImage(this._GenINFO[47][floor(this._DRI)][2])
        removeImage(this._GenINFO[47][floor(this._DRI)][3])
        this._GenINFO[47].splice(floor(this._DRI), 1)
    this._DN1 = len(this._GenINFO[76])
    for s in range(floor(this._DN1)):
        this._DRI = this._DN1 - (s + 1)
        removeImage(this._GenINFO[76][floor(this._DRI)][1])
        this._GenINFO[76].splice(floor(this._DRI), 1)
    this._GenINFO[82] = []
    if this._GenINFO[85] == 1:
        this._GenINFO[84] = 0
        for index13 in range(round(len(this._GenINFO[78]) / 2)):
            this._GenINFO[78][round(2 * index13 + 1)] *= Spelunk("TollExitTax", 0, 0)
            if "temp" != this._GenINFO[78][round(2 * index13)]:
                if randomFloat() < this._GenINFO[78][round(2 * index13 + 1)] - floor(this._GenINFO[78][round(2 * index13 + 1)]):
                    this._GenINFO[78][round(2
                      * index13 + 1)] = ceil(this._GenINFO[78][round(2 * index13 + 1)])
                else:
                    this._GenINFO[78][round(2
                      * index13 + 1)] = floor(this._GenINFO[78][round(2 * index13 + 1)])
    else:
        for index14 in range(round(len(this._GenINFO[78]) / 2)):
            if "temp" == this._GenINFO[78][round(2 * index14)]:
                this._GenINFO[78][round(2
                  * index14 + 1)] *= (1 + Spelunk("ShopUpgBonus", 22, 0)
                  / 100)
    for s in range(round(len(this._GenINFO[78]) / 2)):
        this._DN1 = this._GenINFO[78][round(2 * s + 1)]
        this._DT1 = if this._DN1 < 1000000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        this._DT1 = "*" + this._DT1
          + "temp" + CustomLists.Spelunky[5][save.Number2Letter.indexOf(this._GenINFO[78][round(2
          * s)])]
        if this._GenINFO[85] == 1:
            this._DT1 += "`"
        this._GenINFO[82].push(this._DT1)
    i = 0
    while i < round(len(this._GenINFO[78]) / 2):
        s = i++
        if "temp" == this._GenINFO[78][round(2 * s)]:
            save.Spelunk[4][0] += this._GenINFO[78][round(2 * s + 1)]
            if this._GenINFO[78][round(2 * s + 1)] > save.Spelunk[2][floor(this._GenINFO[50])]:
                save.Spelunk[2][floor(this._GenINFO[50])] = this._GenINFO[78][round(2
                  * s + 1)]
        if round(this._GenINFO[78][round(2 * s + 1)]) >= 1:
            if "a" == this._GenINFO[78][round(2 * s)]:
                save.Spelunk[4][4] += round(this._GenINFO[78][round(2 * s + 1)])
                save.OptionsListAccount[383] = round(save.OptionsListAccount[383]
                  + round(this._GenINFO[78][round(2 * s + 1)]))
            if "b" == this._GenINFO[78][round(2 * s)]:
                save.Spelunk[4][3] += round(this._GenINFO[78][round(2 * s + 1)])
            elif "c" == this._GenINFO[78][round(2 * s)]:
                save.Gaming[13] = round(save.Gaming[13]
                  + round(this._GenINFO[78][round(2 * s + 1)]))
            elif "d" == this._GenINFO[78][round(2 * s)]:
                s = round(this._GenINFO[78][round(2 * s + 1)])
                temp = randomInt(0, 3)
                o = save.OtherPlayers
                o = o[UserInfo_entry].ActorEvents_20._PlayerNode
                u = save.OtherPlayers
                u = u[UserInfo_entry].getXCenter()
                g = save.OtherPlayers
                DropSomething("Quest90", s, 0, temp, 4, o, 1, u, g[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif "e" == this._GenINFO[78][round(2 * s)]:
                save.OptionsListAccount[409] = round(save.OptionsListAccount[409]
                  + round(this._GenINFO[78][round(2 * s + 1)]))
            elif "f" == this._GenINFO[78][round(2 * s)]:
                s = round(this._GenINFO[78][round(2 * s + 1)])
                temp = randomInt(0, 3)
                o = save.OtherPlayers
                o = o[UserInfo_entry].ActorEvents_20._PlayerNode
                u = save.OtherPlayers
                u = u[UserInfo_entry].getXCenter()
                g = save.OtherPlayers
                DropSomething("Quest102", s, 0, temp, 4, o, 1, u, g[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif "g" == this._GenINFO[78][round(2 * s)]:
                s = round(this._GenINFO[78][round(2 * s + 1)])
                temp = randomInt(0, 3)
                o = save.OtherPlayers
                o = o[UserInfo_entry].ActorEvents_20._PlayerNode
                u = save.OtherPlayers
                u = u[UserInfo_entry].getXCenter()
                g = save.OtherPlayers
                DropSomething("CaveGoldPiece", s, 0, temp, 4, o, 1, u, g[UserInfo_entry].ActorEvents_20._PlayerNode)
            elif not ("h" != this._GenINFO[78][round(2 * s)]
                and "i" != this._GenINFO[78][round(2 * s)]
                and "j" != this._GenINFO[78][round(2 * s)]
                and "k" != this._GenINFO[78][round(2 * s)]):
                save.Spelunk[19][round(save.Number2Letter.indexOf(this._GenINFO[78][round(2
                  * s)]) - 8)] += this._GenINFO[78][round(2
                  * s + 1)]
    i = this._GenINFO[82]
    i.splice(
        0, 0,
        (CustomLists.Spelunky[6 = TunnelNames][floor(this._GenINFO[50])]
          + "@@-@@Depth_" + round(this._GenINFO[70] + 1))
    )
    if this._GenINFO[85] == 1:
        this._GenINFO[82].push("`You_lost_"
          + round(100 * (1 - Spelunk("TollExitTax", 0, 0)))
          + "%_of_your_loot_paying_the_toll")
    this._GenINFO[88] = 0
    this._GenINFO[89] = 0
    this._GenINFO[90] = 0
    save.Spelunk[4][1] = 0
    this._GenINFO[107][0] = 0
    this._GenINFO[107][1] = 0
    this._GenINFO[107][2] = 0
    this._GenINFO[107][3] = 0
    this._GenINFO[107][4] = 0
    this._GenINFO[107][5] = 0
    this._GenINFO[107][6] = 0
    this._GenINFO[107][7] = 0
    this._GenINFO[107][8] = 0
    this._GenINFO[107][9] = 0
    this._GenINFO[107][10] = 0
    this._GenINFO[107][11] = 0
    this._GenINFO[107][12] = 0
if "p" in this._TRIGGEREDtext:
    i = 0
    while i < 144:
        s = [i++]
        runLater(4 * s[0], this.actor) with i = s:
            if this._UIinventory16On[17][i[0]] == 1:
                moveImageBy(this._UIinventory16[17][i[0]], 0, -16, 0.3, Easing.quadOut)
                fadeImageTo(this._UIinventory16[17][i[0]], 0, 0.3, Easing.linear)
    i = 0
    while i < len(this._GenINFO[47]):
        s = [i++]
        runLater(4 * this._GenINFO[47][s[0]][6], this.actor) with i = s:
            moveImageBy(this._GenINFO[47][i[0]][1], 0, -16, 0.3, Easing.quadOut)
            moveImageBy(this._GenINFO[47][i[0]][2], 0, -16, 0.3, Easing.quadOut)
            moveImageBy(this._GenINFO[47][i[0]][3], 0, -16, 0.3, Easing.quadOut)
            fadeImageTo(this._GenINFO[47][i[0]][1], 0, 0.3, Easing.linear)
            fadeImageTo(this._GenINFO[47][i[0]][2], 0, 0.3, Easing.linear)
            fadeImageTo(this._GenINFO[47][i[0]][3], 0, 0.3, Easing.linear)
    runLater(876.0000000000001, this.actor) given t:
        this._DN1 = len(this._GenINFO[47])
        for index15 in range(floor(this._DN1)):
            this._DRI = this._DN1 - (index15 + 1)
            removeImage(this._GenINFO[47][floor(this._DRI)][1])
            removeImage(this._GenINFO[47][floor(this._DRI)][2])
            removeImage(this._GenINFO[47][floor(this._DRI)][3])
            this._GenINFO[47].splice(floor(this._DRI), 1)
    for s in range(len(this._GenINFO[76])):
        fadeImageTo(this._GenINFO[76][s][1], 0, 0.3, Easing.linear)
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `CommaNotation`, `DropSomething`, `GrowImgInstREAL`, `NotateNumber`, `Spelunk`, `addImgInst`, `getXCenter`, `get_height`, `get_width`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `CustomLists`, `Gaming`, `GetPlayersUsernames`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `Spelunk`, `UserInfo`  

### _customEvent_SpelunkStuff2

**Tables:** `Spelunky[10][*]`, `Spelunky[11][*]`, `Spelunky[12][*]`

```python
Spelunky_entry = CustomLists.Spelunky[12][floor(this._GenINFO[92])]
if "a" in this._TRIGGEREDtext:
    this._DRI = StringTools.replace(this._TRIGGEREDtext, "a", "")
    if this._DRI < len(this._GenINFO[47])
        and this._GenINFO[75] == 0
        and this._GenINFO[49] == -1
        and this._GenINFO[47][floor(this._DRI)][0] >= 0:
        if this._GenINFO[77] == 1:
            for index in range(len(this._GenINFO[47])):
                if this._GenINFO[47][index][0] == -2:
                    this._GenINFO[77] = 0
                    this._GenINFO[97] = this._GenINFO[47][index][6]
                    this._GenINFO[47][index][0] = -3
                    this._GenINFO[47][index][1].set_alpha(0)
                    for index2 in range(15):
                        this._DL2 = []
                        this._DL2.push(0)
                        this._DL2.push(addImgInst("CavePopup1.png"))
                        this._DL2.push(200)
                        this._DL2.push(0)
                        this._GenINFO[76].push(this._DL2)
                        GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                        attachImageToActor(this._DL2[1], this.actor, round(470
                          + 36 * (this._GenINFO[97]
                          - 12 * floor(this._GenINFO[97] / 12))
                          + -36 * floor(this._GenINFO[97]
                          / 12)), round(10 + -12
                          * index2 + 18 * (this._GenINFO[97]
                          - 12 * floor(this._GenINFO[97] / 12))
                          + 18 * floor(this._GenINFO[97]
                          / 12)), 1)
                        moveImageBy(this._DL2[1], randomInt(-10, 10), randomInt(-10, 10), randomFloatBetween(0.6, 0.8), Easing.quadOut)
                        fadeImageTo(this._DL2[1], 0, randomFloatBetween(0.6, 0.8), Easing.quadIn)
                        spinImageBy(this._DL2[1], 180
                          * randomInt(3, 6) * pow(-1, randomInt(1, 2)), 1.2, Easing.linear)
        this._GenINFO[93] = 1
        if randomFloat() > pow(Spelunk("POW", 0, 0) / Spelunk("RockPOWreq", this._GenINFO[47][floor(this._DRI)][0], this._GenINFO[50]), 0.6):
            this._GenINFO[110][4] = 1
            this._DL2 = []
            this._DL2.push(0)
            this._DL2.push(addImgInst("CavePopup0.png"))
            this._DL2.push(200)
            this._DL2.push(0)
            this._GenINFO[76].push(this._DL2)
            attachImageToActor(
                this._DL2[1], this.actor,
                round(
                    this._GenINFO[47][floor(this._DRI)][1].get_x() / Engine.SCALE
                    + (-4 - this._GenINFO[47][floor(this._DRI)][1].get_width()
                      / Engine.SCALE / 2)
                ),
                round(
                    this._GenINFO[47][floor(this._DRI)][1].get_y() / Engine.SCALE
                    + -this._GenINFO[47][floor(this._DRI)][1].get_height()
                      / Engine.SCALE
                ), 1
            )
            moveImageBy(this._DL2[1], 0, -15, 0.5, Easing.quadOut)
            fadeImageTo(this._DL2[1], 0, 0.9, Easing.quadIn)
        else:
            AdjustImgInst("width", this._GenINFO[47][floor(this._DRI)][1], 132)
            AdjustImgInst("height", this._GenINFO[47][floor(this._DRI)][1], 82)
            GrowImgInstREAL(this._GenINFO[47][floor(this._DRI)][1], 100, 100, 0.8, "Bounce Out")
            if Spelunk("ShopUpgBonus", 34, 0) >= 1:
                this._GenINFO[94] *= (1 + max(0, floor(getLOG(Spelunk("POW", 0, 0) / Spelunk("RockPOWreq", this._GenINFO[47][floor(this._DRI)][0], this._GenINFO[50])))
                  - 1))
            this._GenINFO[47][floor(this._DRI)][5] -= this._GenINFO[94]
              * Spelunk("BonusDMG", 0, 0)
            if this._GenINFO[47][floor(this._DRI)][7] <= 0
                and this._GenINFO[47][floor(this._DRI)][5] > 0:
                setFilterForImage(
                    this._GenINFO[47][floor(this._DRI)][1],
                    createBrightnessFilter(20)
                )
                this._GenINFO[47][floor(this._DRI)][7] = 5
if "b" in this._TRIGGEREDtext:
    this._DL2 = []
    this._DL2.push(randomInt(0, 4))
    for index3 in range(50):
        if save.Spelunk[7][floor(this._DL2[0])] != -1:
            break
        this._DL2[0] = randomInt(0, 4)
    if save.Spelunk[7][floor(this._DL2[0])] != -1:
        this._GenINFO[80][floor(this._DL2[0])] = round(this._GenINFO[80][floor(this._DL2[0])]
          + 1)
        this._DL2.push(addImgInst("CaveElix"
          + round(save.Spelunk[7][floor(this._DL2[0])])
          + ".png"))
        this._DL2.push(500)
        this._DL2.push(0)
        this._DL2[0] = 0
        this._GenINFO[76].push(this._DL2)
        GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
        attachImageToActor(
            this._DL2[1], this.actor,
            floor(-12 + Spelunk("GridCoord", 0, this._GenINFO[47][floor(this._DRI)][6])),
            floor(-16 + Spelunk("GridCoord", 1, this._GenINFO[47][floor(this._DRI)][6])), 1
        )
        moveImageBy(this._DL2[1], randomInt(12, 16)
          * pow(-1, randomInt(1, 2)), randomInt(8, 12)
          * pow(-1, randomInt(1, 2)), randomFloatBetween(0.6, 0.8), Easing.quadOut)
        fadeImageTo(this._DL2[1], 0, randomFloatBetween(2.5, 2.8), Easing.quadIn)
        AdjustImgInst("width", this._DL2[1], 0)
        AdjustImgInst("height", this._DL2[1], 0)
        GrowImgInstREAL(this._DL2[1], 100, 100, 0.75, "Back Out")
if "c" in this._TRIGGEREDtext:
    this._DL2 = []
    this._DL2.push(5)
    this._DL2.push(addImgInst("CaveNova.png"))
    this._DL2.push(600)
    this._DL2.push(this._GenINFO[70])
    if Spelunk("ShopUpgBonus", 40, 0) >= 1:
        this._DL2.push(CustomLists.Spelunky[11][floor(Spelunk("BestToolUnlocked", 0, 0))])
    else:
        this._DL2.push(CustomLists.Spelunky[11][floor(this._GenINFO[92])])
    this._DL2.push([])
    this._DL2.push("filler")
    this._GenINFO[76].push(this._DL2)
    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginBotLeft")
    AdjustImgInst("width", this._DL2[1], 10)
    AdjustImgInst("height", this._DL2[1], 10)
    this._DL2[1].set_alpha(0)
    attachImageToActor(this._DL2[1], this.actor, 21, 160, 1)
    fadeImageTo(this._DL2[1], 1, 0.3, Easing.linear)
    GrowImgInstREAL(this._DL2[1], 200, 200, 1.35, "Normal Out")
if "d" in this._TRIGGEREDtext:
    if save.Spelunk[3][floor(this._GenINFO[71])] == 0
        or Spelunk("CanWeOveruseStamina", 0, 0) == 0
        and this._GenINFO[92] != 0
        and ceil(save.Spelunk[3][floor(this._GenINFO[71])]) < Spelunky_entry * Spelunk("StaminaCostMulti", 0, 0):
        this._DL2 = []
        this._DL2.push(0)
        this._DL2.push(addImgInst("CavePopup2.png"))
        this._DL2.push(200)
        this._DL2.push(0)
        this._GenINFO[76].push(this._DL2)
        attachImageToActor(this._DL2[1], this.actor, floor(this._GenINFO[98]
          - 40), floor(this._GenINFO[99]
          - 20), 1)
        moveImageBy(this._DL2[1], 0, -15, 0.5, Easing.quadOut)
        fadeImageTo(this._DL2[1], 0, 0.9, Easing.quadIn)
        if this._GenINFO[96] == 1:
            while this._GenINFO[92] > 0
                and (Spelunk("ToolUnlocked", this._GenINFO[92], 0) == 0 or save.Spelunk[3][floor(this._GenINFO[71])] < Spelunky_entry):
                this._GenINFO[92] = max(0, round(this._GenINFO[92] - 1))
    else:
        this._GenINFO[93] = 0
        for s in range(len(this._GenINFO[47])):
            this._DRI = s
            if DistanceEqn(this._GenINFO[47][floor(this._DRI)][1].get_x() / Engine.SCALE, this._GenINFO[47][floor(this._DRI)][1].get_y() / Engine.SCALE - this._GenINFO[47][floor(this._DRI)][1].get_height() / Engine.SCALE / 2, this._GenINFO[98], this._GenINFO[99]) <= CustomLists.Spelunky[10][floor(this._GenINFO[92])]:
                this._GenINFO[94] = CustomLists.Spelunky[11][floor(this._GenINFO[92])]
                this._TRIGGEREDtext = "a" + this._DRI
                this._customEvent_SpelunkStuff2()
        if this._GenINFO[93] == 1:
            if round(this._GenINFO[107][0]) > 0:
                save.Spelunk[3][floor(this._GenINFO[71])] = max(0, save.Spelunk[3][floor(this._GenINFO[71])]
                  + Spelunky_entry * Spelunk("StaminaCostMulti", 0, 0)
                  * (Spelunk("ElixirEffectQTY", 2, 0) / 100))
            save.Spelunk[3][floor(this._GenINFO[71])] = max(0, save.Spelunk[3][floor(this._GenINFO[71])]
              - Spelunky_entry * Spelunk("StaminaCostMulti", 0, 0))
            if not (save.OptionsListAccount[478] != 3
                and (save.Spelunk[0][0] != 0 or save.OptionsListAccount[478] != 11 and save.OptionsListAccount[478] != 12)):
                save.Spelunk[3][floor(this._GenINFO[71])] = max(Spelunk("StaminaMax", this._GenINFO[71], 0), save.Spelunk[3][floor(this._GenINFO[71])])
            if save.OptionsListAccount[478] == 4:
                save.Spelunk[3][floor(this._GenINFO[71])] = max(0, save.Spelunk[3][floor(this._GenINFO[71])]
                  - 3)
            this._GenINFO[108] += Spelunky_entry * Spelunk("StaminaCostMulti", 0, 0)
            if this._GenINFO[108] > save.Tasks[0][6][0]:
                TaskProgress(6, 0, "total", this._GenINFO[108])
            if Spelunk("TrackometerUnlocked", 0, 0) == 1:
                save.Spelunk[4][9] += Spelunky_entry * Spelunk("StaminaCostMulti", 0, 0)
            if randomFloat() < Spelunk("ShadowStrikeChance", 0, 0):
                for index4 in range(floor(Spelunk("ShadowStrikeQTY", 0, 0))):
                    if len(this._GenINFO[47]) > index4:
                        this._DRI = randomInt(0, round(len(this._GenINFO[47]) - 1))
                        if this._GenINFO[47][floor(this._DRI)][5] > 0
                            and this._GenINFO[47][floor(this._DRI)][0] >= 0:
                            this._DL2 = []
                            this._DL2.push(this._GenINFO[92])
                            this._DL2.push(addImgInst("CaveTool"
                              + this._DL2[0] + ".png"))
                            this._DL2.push(202 + 5 * index4)
                            this._DL2.push(this._GenINFO[70])
                            this._DL2.push(min(1, floor(randomFloat())))
                            this._DL2.push(this._DL2[0])
                            this._DL2.push(CustomLists.Spelunky[10][floor(this._DL2[0])])
                            this._DL2.push(CustomLists.Spelunky[11][floor(this._DL2[0])])
                            this._DL2.push(randomInt(0, 1))
                            this._DL2[0] = 4
                            this._GenINFO[76].push(this._DL2)
                            GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginLeftCenterBotCenter")
                            AdjustImgInst("width", this._DL2[1], round(100
                              * (1 + this._DL2[4]))
                              * pow(-1, round(this._DL2[8])))
                            AdjustImgInst("height", this._DL2[1], round(100
                              * (1 + this._DL2[4])))
                            this._DL2[1].set_alpha(0)
                            attachImageToActor(
                                this._DL2[1], this.actor,
                                round(
                                    this._GenINFO[47][floor(this._DRI)][1].get_x()
                                      / Engine.SCALE + 20
                                      * this._GenINFO[47][floor(this._DRI)][10]
                                      + 25 * this._DL2[8]
                                      - 4
                                    + -12 * this._DL2[4]
                                      * pow(-1, this._DL2[8])
                                      - this._GenINFO[47][floor(this._DRI)][1].get_width()
                                      / Engine.SCALE / 2
                                ),
                                round(
                                    this._GenINFO[47][floor(this._DRI)][1].get_y()
                                      / Engine.SCALE + 40
                                      * this._GenINFO[47][floor(this._DRI)][10]
                                    + (-10 * this._DL2[4]
                                      - 20 - this._GenINFO[47][floor(this._DRI)][1].get_height()
                                      / Engine.SCALE)
                                ), 1
                            )
if "e" in this._TRIGGEREDtext:
    this._DN1 = 1
    for index5 in range(len(this._GenINFO[47])):
        if this._GenINFO[47][index5][0] >= 0:
            this._DN1 = 0
    if this._DN1 == 1:
        this._GenINFO[90] = round(this._GenINFO[90] + 1)
    this._GenINFO[107][5] = max(0, round(this._GenINFO[107][5] + -1))
    if this._GenINFO[107][4] > 0:
        this._GenINFO[107][4] = round(this._GenINFO[107][4] + 1)
    this._GenINFO[73] = 0
    this._GenINFO[75] = 1
    this._GenINFO[77] = 1
    this._TRIGGEREDtext = "p"
    this._customEvent_SpelunkStuff()
    this._DummyYoff = 100
    temp = this.attributeTweens._DummyYoff
    if null == temp:
        (temp = new TweenFloat()).doOnUpdate():
            this._DummyYoff = temp.value
        this.attributeTweens._DummyYoff = temp
    temp.tween(this._DummyYoff, 0, Easing.quadInOut, 1800)
    runLater(930, this.actor) given t:
        this._GenINFO[70] += 1
        this._TRIGGEREDtext = "q"
        this._customEvent_InsideCavernStuff()
        runLater(930, this.actor):
            this._GenINFO[75] = 0
if "f" in this._TRIGGEREDtext and this._GenINFO[101] > 0:
    if this._GenINFO[49] != -1:
        for index6 in range(len(save.GetPlayersUsernames)):
            save.Spelunk[3][index6] += Spelunk("StaminaRegenRate", index6, 0)
              * (this._GenINFO[101] / 3600)
            if save.Spelunk[3][index6] > Spelunk("StaminaMax", index6, 0):
                if Spelunk("ShopUpgBonus", 6, 0) >= 1:
                    save.Spelunk[4][2] += (1 + Spelunk("OverstimFillRate", 0, 0) / 100)
                        * (
                            save.Spelunk[3][index6]
                            - Spelunk("StaminaMax", index6, 0)
                        )
                save.Spelunk[3][index6] = Spelunk("StaminaMax", index6, 0)
    this._GenINFO[101] = 0
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GrowImgInstREAL`, `Spelunk`, `TaskProgress`, `_customEvent_InsideCavernStuff`, `_customEvent_SpelunkStuff`, `_customEvent_SpelunkStuff2`, `addImgInst`, `doOnUpdate`, `getLOG`, `get_height`, `get_width`, `get_x`, `get_y`, `push`, `set_alpha`, `tween`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `OptionsListAccount`, `Spelunk`, `Tasks`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CompassUpg[*]`, `CompassUpg[*][0]`, `CompassUpg[*][11]`, `CompassUpg[*][3]`, `CompassUpg[*][4]`, `CompassUpg[*][5]`, `EmperorBon[0][*]`, `EmperorBon[1][*]`, `EmperorBon[2][*]`, `RANDOlist[112][*]`, `RANDOlist[113]`, `RANDOlist[113][*]`, `Titans[*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 80:
        this._DT1 = "T"
        t = 0
        while t < 48:
            t += 1
            this._DT1 += "T"
        graphics.setFont(getFont(558))
        graphics.drawString(this._DT1, 280, 44)
        graphics.drawString("U", 672, 376)
        graphics.drawString("V", 387, 48)
        graphics.setFont(getFont(472))
        this._DT1 = "Become_a_Windwalker,_and_defeat_the_36_Abominations"
        graphics.drawString(
            this._DT1,
            round(530 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 80
        )
        this._DT1 = "across_the_6_worlds_of_IdleOn."
        graphics.drawString(
            this._DT1,
            round(530 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 98
        )
        this._DT1 = "Create_other_characters_to_make_normal_progress"
        graphics.drawString(
            this._DT1,
            round(530 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 132
        )
        this._DT1 = "at_the_same_time."
        graphics.drawString(
            this._DT1,
            round(530 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 150
        )
        graphics.setFont(getFont(109))
        this._DT1 = "____________________________________________RULES___________________________________@temp*You_will_immediately_become_a_Windwalker_class._@temp*You_will_be_given_the_necessary_Talent_Levels_needed_to_play._You_will_NOT_be_able_to_reset_these._@temp*Tempest_Form_will_be_put_in_your_ATTACKS_bar._Use_this_to_leave_and_enter_Tempest_mode._@temp*Golden_Compass_will_be_put_in_your_ATTACKS_bar._Use_this_to_upgrade_your_Windwalker._@temp*You_need_to_defeat_abominations_to_reach_the_next_world._@temp*You_ALSO_need_to_defeat_the_World_Boss_on_a_different_character_to_reach_the_next_world,_since_this_is_how_you_play_IdleOn_normally._@temp*Good_luck..."
        this._DL1 = []
        this._DL1.push(480)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL3 = linesofText(this._DT1, this._DL1)
        for index in range(len(this._DL3)):
            graphics.drawString(str(this._DL3[index]), 286, round(195 + 16 * index))
    if save.MenuType2 == 79:
        if GetSetBonus("N", "PermaUnlock", 0, 0) == 1:
            this._DN3 = 0
            this._DN2 = 0
            this._DN1 = 0
            for index2 in range(len(CustomLists.RANDOlist[113])):
                this._DT2 = str(CustomLists.RANDOlist[113][index2])
                if GetSetBonus(this._DT2, "Bonus", 0, 99) >= 0.5:
                    graphics.setFont(getFont(475))
                    graphics.alpha = 1
                    this._DT1 = this._DT2 + ":" + StringTools.replace(
                        StringTools.replace(
                            StringTools.replace(
                                str(CustomMaps.EquipmentSets[this._DT2][3][4]), "{",
                                str(CustomMaps.EquipmentSets[this._DT2][3][2])
                            ), "|", "temp"
                        ), "+", "{"
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + CustomMaps.EquipmentSets[this._DT2][3][2]
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    this._DN2 += 1
                else:
                    graphics.setFont(getFont(109))
                    graphics.alpha = 0.7
                    this._DT1 = this._DT2 + ":_Uncompleted..."
                graphics.drawString(
                    this._DT1, 266,
                    round(87 + index2 * (347
                      / max(2, len(CustomLists.RANDOlist[113]) - 1)))
                )
                graphics.alpha = 1
                this._DN3 += 1
            graphics.setFont(getFont(651))
            this._DT1 = "COMPLETED_SETS;@" + round(this._DN2) + "]" + round(this._DN3)
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 63
            )
        else:
            graphics.setFont(getFont(108))
            graphics.drawString("\\", 269, 73)
            graphics.alpha = 0.3
            if GetSetBonus("N", "PermaUnlockAfford", 0, 0) == 1:
                graphics.alpha = 1
            graphics.drawString("<", 426, 288)
            graphics.alpha = 1
            graphics.setFont(getFont(109))
            this._DT2 = "guy"
            n = save.PlayerDATABASE
            if n[str(save.GetPlayersUsernames[floor(save.UserInfo[0])])].PersonalValuesMap.Gender == 0:
                this._DT2 = "guy"
            else:
                n = save.PlayerDATABASE
                this._DT2 = if n[str(save.GetPlayersUsernames[floor(save.UserInfo[0])])].PersonalValuesMap.Gender == 1 then "gal" else "gamer"
            this._DT1 = "Hey_there,_you_look_like_a_"
              + this._DT2 + "_who_has_completed|quite_a_few_Armor_Sets!|temp|If_you_hire_me,_I'll_make_all_your_completed_sets|give_their_bonus_to_you_permanently,_that_way|you_never_have_to_swap_between_sets!|temp|My_services_are_in_high_demand,_so_you'll_have_to_wait|"
              + round(30 - save.OptionsListAccount[381])
              + "_days_before_I_can_work_for_you.|temp|However,_if_you_are_a_supporter_who_has_bought_at_least|2000_gems,_I'll_work_for_you_right_away!"
            t = 0
            while t < len(this._DT1.split("|")):
                i = t
                t += 1
                if i > 9:
                    graphics.setFont(getFont(475))
                graphics.drawString(
                    str(this._DT1.split("|")[i]),
                    round(515 - 33 * floor(i / 7)
                      - graphics.font.getTextWidth(str(this._DT1.split("|")[i]))
                      / Engine.SCALE / 2), round(84
                      + 17 * i)
                )
            graphics.drawString("Armor_Sets!", 518, 101)
            graphics.drawString("permanently,", 521, 152)
    if save.MenuType2 == 78:
        this._DT1 = "蛮"
        this._DN1 = round(save.OptionsListAccount[369 = Emperor kills] + 1)
        this._DL1 = "500 400 100 90 50 40 10 9 5 4 1".split(" ")
        this._DL2 = "蚀 蚊蚀 蚊 蛤蚊 蛎 蛤蛎 蛤 蛞蛤 蛛 蛞蛛 蛞".split(" ")
        for i in range(11):
            while this._DN1 >= this._DL1[i]:
                this._DN1 = round(this._DN1 - this._DL1[i])
                this._DT1 += str(this._DL2[i])
        graphics.setFont(getFont(486))
        graphics.drawString(
            this._DT1,
            round(223 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 64
        )
        if Thingies("Boss6HP", 0, 0) > 100000000000000000000:
            graphics.setFont(getFont(108))
            this._DT1 = "Emperor_HP;" + NotateNumber(
                Thingies("Boss6HP", 0, 0) / 1000000000000000000, "Big"
            )
            graphics.drawString(
                this._DT1,
                round(223 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 23)
                  / 2), 91
            )
            graphics.drawString(
                "염",
                round(
                    226
                    - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 23) / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                ), 89
            )
            graphics.setFont(getFont(486))
        else:
            this._DT1 = "Emperor_HP;" + NotateNumber(
                Thingies("Boss6HP", 0, 0), "Big"
            ) + "@蓬"
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 94
            )
        this._DT1 = str(CustomLists.EmperorBon[0][floor(CustomLists.EmperorBon[2][floor(save.OptionsListAccount[369 = Emperor kills]
          - 48 * floor(save.OptionsListAccount[369 = Emperor kills] / 48))])])
        this._DT1 = StringTools.replace(
            StringTools.replace(this._DT1, "$", "{"), "{",
            str(CommaNotation(CustomLists.EmperorBon[1][floor(CustomLists.EmperorBon[2][floor(save.OptionsListAccount[369 = Emperor kills] - 48 * floor(save.OptionsListAccount[369 = Emperor kills] / 48))])]))
        )
        this._DT1 = StringTools.replace(
            this._DT1, "}",
            StringTools.replace(
                str(NotateNumber(1 + CustomLists.EmperorBon[1][floor(CustomLists.EmperorBon[2][floor(save.OptionsListAccount[369 = Emperor kills] - 48 * floor(save.OptionsListAccount[369 = Emperor kills] / 48))])]
                  / 100, "MultiplierInfo")), "#", ""
            )
        )
        graphics.drawString(
            "蒙",
            round(223 - graphics.font.getTextWidth("蒙" + this._DT1)
              / Engine.SCALE / 2), 122
        )
        graphics.drawString(
            this._DT1,
            round(
                223
                - graphics.font.getTextWidth("蒙" + this._DT1) / Engine.SCALE / 2
                + graphics.font.getTextWidth("蒙") / Engine.SCALE
            ), 126
        )
        this._DN1 = 0
        for i in range(12):
            if Thingies("EmperorBon", i, 0) > 0:
                this._DT1 = str(CustomLists.EmperorBon[0][i])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(Thingies("EmperorBon", i, 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Thingies("EmperorBon", i, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(
                        floor(
                            (Thingies("EmperorBon", i, 0) + 4)
                            / (Thingies("EmperorBon", i, 0) + 100) * 1000
                        ) / 10
                    )
                )
                graphics.drawString(
                    this._DT1,
                    round(223 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(182
                      + 17.5 * this._DN1)
                )
                this._DN1 += 1
        if save.OptionsListAccount[369 = Emperor kills] > 0:
            graphics.drawString("替", 33, 430)
        if this._GenINFO[25] == 1:
            this._DT1 = "Click_again_to_lower_current_Showdown_by_one"
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 405
            )
            this._DT1 = "Do_this_if_necessary_for_grinding_boss_drops"
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 458
            )
        elif save.OptionsListAccount[370] == 1:
            this._DT1 = "The_Emperor_is_not_accepting_new_challengers_until_tomorrow"
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 405
            )
            this._DT1 = "Come_back_in;" + TimerDisplay(save.TimeAway.ShopRestock)
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 458
            )
        else:
            this._DT1 = "Attempts_Left:"
              + round(-1 * (save.OptionsListAccount[370] - 1))
              + "/" + round(Thingies("MaxEmperorAttemptStack", 0, 0) + 1)
            graphics.drawString(
                this._DT1,
                round(223 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 405
            )
    if save.MenuType2 == 77:
        this._DN1 = 12
        t = 0
        while t < 60:
            i = t
            t += 1
            if i + 60 * this._GenINFO[22] < len(this._UIinventory16[8]):
                this._DRI = i
                graphics.setFont(getFont(109))
                n = save.MonsterDefinitionsGET
                s = str(CustomLists.RANDOlist[112][round(i + 60 * this._GenINFO[22])])
                this._DT1 = str(n[s].Name)
                if not ("w7" not in str(CustomLists.RANDOlist[112][round(i + 60 * this._GenINFO[22])])
                    or CustomLists.RANDOlist[112][round(i + 60 * this._GenINFO[22])] in save.Compass[3]):
                    this._DT1 = "W7_Monster"
                if "Glunko_The_Massive" == this._DT1:
                    this._DT1 = "Glunko"
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE < 64
                    or "temp" not in this._DT1:
                    graphics.drawString(
                        this._DT1,
                        round(91 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 777
                          / (this._DN1 - 1) * (i
                          - this._DN1 * floor(i / this._DN1))), round(119
                          + 78 * floor(i / this._DN1))
                    )
                else:
                    for index3 in range(len(this._DT1.split("temp"))):
                        graphics.drawString(
                            str(this._DT1.split("temp")[index3]),
                            round(91 - graphics.font.getTextWidth(str(this._DT1.split("temp")[index3]))
                              / Engine.SCALE / 2 + 777
                              / (this._DN1 - 1) * (this._DRI
                              - this._DN1 * floor(this._DRI / this._DN1))), round(116
                              + 15 * index3 + 78 * floor(this._DRI
                              / this._DN1))
                        )
        graphics.setFont(getFont(472))
        this._DT1 = len(save.Compass[3]) + ("/" + this._GenINFO[21])
        graphics.drawString(
            this._DT1,
            round(202 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 37
        )
        graphics.setFont(getFont(6))
        if this._GenINFO[22] > 0:
            graphics.drawString("件", 37, 21)
        if this._GenINFO[22] < this._GenINFO[24]:
            graphics.drawString("任", 84, 21)
    if save.MenuType2 == 76:
        this._DL1 = ["`", "/", "|", "{", "}"]
        this._DN1 = 225
        for i in range(5): # walks save.OptionsListAccount[357..361]
            if save.OptionsListAccount[round(357 + i)] >= 0.0001:
                graphics.setFont(getFont(555))
                graphics.drawString(str(this._DL1[i]), round(this._DN1), 8)
                this._DT2 = str(NotateNumber(save.OptionsListAccount[round(357
                  + i)], "Big"))
                if save.OptionsListAccount[round(357 + i)] < 100000:
                    this._DT2 = str(CommaNotation(floor(save.OptionsListAccount[round(357 + i)])))
                graphics.drawString(this._DT2, round(this._DN1 + 32), 18)
            this._DN1 += 104
            if i >= 2 and save.OptionsListAccount[361] >= 0.0001:
                this._DN1 += -15
            if i == 1:
                this._DN1 += 210
                if save.OptionsListAccount[361] >= 0.0001:
                    this._DN1 += -36
        if this._GenINFO[0] >= 0:
            this._DL2 = CustomLists.CompassUpg[floor(this._GenINFO[0])]
            graphics.setFont(getFont(555))
            this._DN1 = this._UIinventory16[3][floor(this._GenINFO[0])].get_x()
              / Engine.SCALE + (31 * this._GenINFO[1] - -5)
            if this._DN1 > 573:
                this._DN1 = this._UIinventory16[3][floor(this._GenINFO[0])].get_x()
                  / Engine.SCALE + (31 * (1 - this._GenINFO[1]) - 355)
            this._DN2 = min(300, max(43, this._UIinventory16[3][floor(this._GenINFO[0])].get_y()
              / Engine.SCALE - 82))
            this._DN3 = save.OptionsListAccount[round(357 + this._DL2[3])]
            this._DN4 = Windwalker("CompassUpgCost", round(this._GenINFO[0]), 0)
            graphics.drawString('"', round(this._DN1), round(this._DN2))
            if Windwalker("CompassBonus", 171, 0) >= 0.01
                and (this._GenINFO[0] == 3 or this._GenINFO[0] == 12 or this._GenINFO[0] == 4):
                graphics.setFont(getFont(101))
                if save.OptionsListAccount[round(398 + ["3", "12", "4"].indexOf(str(this._GenINFO[0])))] == 0:
                    this._DT1 = "M"
                else:
                    this._DT1 = "N"
                graphics.drawString(this._DT1, round(this._DN1
                  + 225), round(this._DN2 + 9))
            graphics.setFont(getFont(472))
            this._DT1 = str(this._DL2[0])
            graphics.drawString(
                this._DT1,
                round(this._DN1 + (160 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), round(this._DN2
                  + 12)
            )
            graphics.setFont(getFont(109))
            this._DT1 = str(this._DL2[11])
            if this._DL2[5] < 0.9:
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(NotateNumber(Windwalker("CompassBonus", this._GenINFO[0], 0), "Small"))
                )
            else:
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(Windwalker("CompassBonus", this._GenINFO[0], 0)))
                )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + Windwalker("CompassBonus", this._GenINFO[0], 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            if this._GenINFO[0] == 2:
                if Windwalker("CurrentEffect", 0, 0) == -1:
                    this._DT1 = StringTools.replace(this._DT1, "$", "None")
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", ["Fire", "Wind", "Grass", "Ice"][floor(Windwalker("CurrentEffect", 0, 0))]
                          + ",_with_"
                        + StringTools.replace(
                            str(NotateNumber(1 + Windwalker("EffectAmount", Windwalker("CurrentEffect", 0, 0), 0)
                              / 100, "MultiplierInfo")), "#", "x"
                        ) + "_bonus_dmg"
                    )
            elif this._GenINFO[0] == 3:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / max(0.0000001, Windwalker("TempestWepDropChance", 0, 0))))
                )
            elif this._GenINFO[0] == 4:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / max(0.0000001, Windwalker("TempestStoneDropChance", 0, 0))))
                )
            elif this._GenINFO[0] == 12:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / max(0.0000001, Windwalker("TempestRingDropChance", 0, 0))))
                )
            elif this._GenINFO[0] == 5:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / max(0.0000001, Windwalker("TempestMedallionDropChance", 0, 0))))
                )
            elif this._GenINFO[0] == 7:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(Windwalker("CompassBonus", 7, 0)
                      * max(0, TotalStats("Drop_Rarity") - 1)))
                )
            elif this._GenINFO[0] == 121:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    StringTools.replace(
                        str(NotateNumber(pow(1.05, cache.DNSM.WWzWepAtk), "MultiplierInfo")), "#", "x"
                    )
                )
            elif this._GenINFO[0] == 22:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(Windwalker("CompassBonus", 22, 0)
                      * getLOG(save.OptionsListAccount[357 = Compass stardust])))
                )
            elif this._GenINFO[0] == 23:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(Windwalker("CompassBonus", 23, 0)
                      * getLOG(save.OptionsListAccount[360 = Compass cooldust])))
                )
            elif this._GenINFO[0] == 26:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    StringTools.replace(
                        str(NotateNumber(pow(1
                          + Windwalker("CompassBonus", 26, 0)
                          / 100, save.OptionsListAccount[232]), "MultiplierInfo")), "#", "x"
                    )
                )
            elif this._GenINFO[0] == 30:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(Windwalker("CompassBonus", 30, 0)
                      * getLOG(save.OptionsListAccount[358 = Compass moondust])))
                )
            elif this._GenINFO[0] == 34:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(Windwalker("CompassBonus", 34, 0)
                      * getLOG(save.OptionsListAccount[359])))
                )
            elif this._GenINFO[0] == 36:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(NotateNumber(100 * (1
                      - 1 / (1 + Windwalker("CompassBonus", 36, 0) / 100)), "Small"))
                )
            this._DL1 = []
            this._DL1.push(280)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            for index4 in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[index4]),
                    round(this._DN1 + 160 - round(graphics.font.getTextWidth(str(this._DL3[index4]))
                      / Engine.SCALE / 2)), round(this._DN2
                      + (58 - 9 * (len(this._DL3) - 1)
                      + 6 * max(0, len(this._DL3) - 3)
                      + (20 - 1.5 * len(this._DL3))
                      * index4))
                )
            graphics.setFont(getFont(472))
            this._DN5 = save.Compass[0][floor(this._GenINFO[0])]
            if this._DL2[4] < 999:
                if this._DN5 >= this._DL2[4]:
                    graphics.setFont(getFont(324))
                    this._DT1 = "MAX_LV"
                else:
                    this._DT1 = "Lv@" + this._DN5 + "/" + this._DL2[4]
            else:
                this._DT1 = "Lv@" + this._DN5
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 256 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 99)
            )
            if this._DN5 >= this._DL2[4]:
                graphics.setFont(getFont(223))
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (91 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(this._DN2
                      + 130)
                )
            else:
                graphics.setFont(getFont(109))
                if this._DN3 < this._DN4:
                    graphics.setFont(getFont(315))
                this._DT1 = NotateNumber(this._DN3, "Big")
                  + ("/" + NotateNumber(this._DN4, "Big"))
                this._DN5 = 91 - (graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE + 32) / 2
                graphics.drawString(this._DT1, round(this._DN1
                  + (this._DN5 + 32)), round(this._DN2
                  + 130))
                graphics.setFont(getFont(555))
                this._DL1 = ["`", "/", "|", "{", "}"]
                graphics.drawString(str(this._DL1[floor(this._DL2[3])]), round(this._DN1
                  + (this._DN5 + -2)), round(this._DN2
                  + 119))
            if not (isMouseDown()
                and IsXYmouseWithinBounds(this._DN1 + 200, this._DN1 + 312, this._DN2 + 110, this._DN2 + 160) == 1
                or this._DN3 < this._DN4
                or not (save.Compass[0][floor(this._GenINFO[0])] < this._DL2[4])):
                graphics.drawString("₣", round(this._DN1 + 206), round(this._DN2 + 115))
        graphics.setFont(getFont(33))
        this._DL1 = "73 72 113 99 101 84 76 100 94".split(" ")
        t = 0
        while t < 9:
            i = t
            t += 1
            if i == 0:
                this._DT1 = str(NotateNumber(Windwalker("Compass_HP", 0, 0), "Big"))
            elif i == 1:
                if Windwalker("Compass_DMG", 0, 0) < 100000000:
                    this._DT1 = str(CommaNotation(Windwalker("Compass_DMG", 0, 0)))
                else:
                    this._DT1 = str(NotateNumber(Windwalker("Compass_DMG", 0, 0), "Big"))
                if Windwalker("Compass_DMG", 0, 0) > save.OptionsListAccount[445]:
                    save.OptionsListAccount[445] = Windwalker("Compass_DMG", 0, 0)
            elif i == 2:
                this._DT1 = floor(100 + Windwalker("Compass_AttackSpdPCT", 0, 0)) + "%"
            elif i == 3:
                this._DT1 = floor(10 * Windwalker("Compass_CRITPCT", 0, 0)) / 10 + "%"
            elif i == 4:
                this._DT1 = str(NotateNumber(Windwalker("Compass_CRITDMG", 0, 0), "MultiplierInfo"))
            elif i == 5:
                this._DT1 = str(NotateNumber(Windwalker("Compass_ACC", 0, 0), "Big"))
            elif i == 6:
                this._DT1 = str(NotateNumber(Windwalker("Compass_DEF", 0, 0), "Big"))
            elif i == 7:
                this._DT1 = floor(100 + Windwalker("Compass_MoveSpeed", 0, 0)) + "%"
            elif i == 8:
                this._DT1 = str(NotateNumber(Windwalker("ExtraDust", 0, 0), "MultiplierInfo"))
            graphics.drawString(this._DT1, round(this._DL1[i]), round(32 + 17 * i))
    if this._GenINFO[10][0] >= 1
        and (save.MenuType2 == 0 or save.MenuType2 == 5 or save.MenuType2 == 2 or save.MenuType2 >= 8 and save.MenuType2 <= 13)
        and save.MenuType != 4:
        graphics.alpha = 100 * this._GenINFO[10][7].get_alpha() / 100
        if save.CurrentMap < 50:
            graphics.setFont(getFont(151))
        elif save.CurrentMap < 100:
            graphics.setFont(getFont(251))
        elif save.CurrentMap < 150:
            graphics.setFont(getFont(108))
        elif save.CurrentMap < 200:
            graphics.setFont(getFont(244))
        elif save.CurrentMap < 250:
            graphics.setFont(getFont(74))
        else:
            save.CurrentMap
            graphics.setFont(getFont(33))
        graphics.drawString(
            str(CustomLists.Titans[floor(this._GenINFO[10][1])][0]), 154, 8
        )
        this._DT3 = ""
        if this._GenINFO[10][12] == 0:
            graphics.setFont(getFont(107))
            this._DT3 = "WEAK_TO_FIRE"
        elif this._GenINFO[10][12] == 1:
            graphics.setFont(getFont(33))
            this._DT3 = "WEAK_TO_WIND"
        elif this._GenINFO[10][12] == 2:
            graphics.setFont(getFont(151))
            this._DT3 = "WEAK_TO_GRASS"
        elif this._GenINFO[10][12] == 3:
            graphics.setFont(getFont(108))
            this._DT3 = "WEAK_TO_ICE"
        if Windwalker("CompassBonus", 2, 0) > 0:
            graphics.drawString(
                this._DT3,
                round(
                    839 + -48
                    * max(0, len(save.BuffsActive) - 2)
                    - graphics.font.getTextWidth(this._DT3) / Engine.SCALE
                ), 8
            )
        graphics.setFont(getFont(80))
        if this._GenINFO[10][6] < 10000000:
            this._DT1 = str(CommaNotation(max(0, this._GenINFO[10][5])))
            this._DT2 = str(CommaNotation(this._GenINFO[10][6]))
        else:
            this._DT1 = str(NotateNumber(max(0, this._GenINFO[10][5]), "Big"))
            this._DT2 = str(NotateNumber(this._GenINFO[10][6], "Big"))
        this._DT3 = this._DT1 + "/" + this._DT2
        if save.MenuType != 1:
            graphics.drawString(
                this._DT3,
                round(496 - graphics.font.getTextWidth(this._DT3)
                  / Engine.SCALE / 2), 33
            )
        graphics.alpha = 1
```

**Uses:** `CommaNotation`, `GetSetBonus`, `IsXYmouseWithinBounds`, `NotateNumber`, `Thingies`, `TimerDisplay`, `TotalStats`, `Windwalker`, `drawString`, `getLOG`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `split`  
**Reads:** `BuffsActive`, `Compass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PlayerDATABASE`, `TimeAway`, `UserInfo`  

### _event_10

**Tables:** `CoralReef[*][10]`, `CoralReef[*][11]`, `CoralReef[*][12]`, `CoralReef[*][1]`, `CoralReef[*][7]`, `CoralReef[*][8]`, `CoralReef[*][9]`, `LegendTalents[*][0]`, `OrbletMarket`, `OrbletMarket[*][3]`, `Spelunky[26][*]`, `ZenithMarket`, `ZenithMarket[*][3]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 92:
        if IsXYmouseWithinBounds(910, 960, 0, 37) == 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        if IsXYmouseWithinBounds(737, 900, 12, 43) == 1
            and save.OptionsListAccount[464] > 0:
            this._GenINFO[135] = if this._GenINFO[135] == 0 then 1 else 0
        if IsXYmouseWithinBounds(27, 181, 80, 115) == 1
            and save.OptionsListAccount[454] >= Thingies("Clam_Cost", 9, 0):
            save.OptionsListAccount[454] -= Thingies("Clam_Cost", 9, 0)
            if randomFloat() < Thingies("ClamPromochance", 0, 0):
                save.OptionsListAccount[464] = round(save.OptionsListAccount[464] + 1)
                save.OptionsListAccount[454] = 0
                save.OptionsListAccount[455] = 0
                save.OptionsListAccount[456] = 0
                save.OptionsListAccount[457] = 0
                save.OptionsListAccount[458] = 0
                save.OptionsListAccount[459] = 0
                save.OptionsListAccount[460] = 0
                save.OptionsListAccount[461] = 0
                save.OptionsListAccount[462] = 0
                save.OptionsListAccount[463] = 0
                save.OptionsListAccount[465] = 0
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                save.DummyText = str(DialogueETC("Mr._Musselini", "Ok_ok,_fine..._but_I_expect_TEN_TIMES_the_output_from_you!", getScreenX()
                  + 195, getScreenY() + 233))
                r = 0
                s = 0
                save.MenuType2 = 0
                temp = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                i = createFadeOut(6, s << 16 | r << 8 | temp)
                temp = 0
                r = 0
                s = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                reloadCurrentScene(
                    i,
                    createFadeIn(0.5, s << 16 | r << 8 | temp)
                )
                runLater(3000, this.actor):
                    save.OptionsListAccount[454] = 0
            else:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 1
                save.DummyText = str(DialogueETC("Mr._Musselini", str("Uhh..._no..? Absolutely_NOT! No. Not_happening... Not_now,_go_away... Not_today. Not_now,_not_later,_not_ever. Ehhh,_nah.".split(" ")[randomInt(0, 6)]), getScreenX()
                  + 3, getScreenY() + 191))
        if not (this._GenINFO[136] == 1 and this._GenINFO[138] < 49):
            for index in range(9):
                this._DRI = index
                if IsXYmouseWithinBounds(226 + 239 * (this._DRI - 3 * floor(this._DRI / 3)), 456 + 239 * (this._DRI - 3 * floor(this._DRI / 3)), 47 + 99 * floor(this._DRI / 3), 140 + 99 * floor(this._DRI / 3)) == 1
                    and save.OptionsListAccount[465] >= this._DRI
                    and save.OptionsListAccount[454] >= Thingies("Clam_Cost", this._DRI, 0):
                    save.OptionsListAccount[454] -= Thingies("Clam_Cost", this._DRI, 0)
                    save.OptionsListAccount[round(455
                      + this._DRI)] = round(save.OptionsListAccount[round(455
                      + this._DRI)] + 1)
        this._GenINFO[136] = 0
        this._GenINFO[137] = 0
        this._GenINFO[138] = 50
    if save.MenuType2 == 91:
        if IsXYmouseWithinBounds(44, 617, 46, 353) == 1:
            this._DN1 = min(
                49,
                round(
                    floor((getMouseX() - 42) / 58) + 10
                    * floor((getMouseY() - 44) / 63)
                )
            )
            if "filler" != CustomLists.LegendTalents[floor(CustomLists.Spelunky[26 = LegendTalentOrder][floor(this._DN1)])][0]:
                if CustomLists.Spelunky[26 = LegendTalentOrder][floor(this._DN1)] == this._GenINFO[133]:
                    this._GenINFO[133] = -1
                else:
                    this._GenINFO[133] = CustomLists.Spelunky[26 = LegendTalentOrder][floor(this._DN1)]
                    this._UIinventory16[80][floor(this._DN1)].set_rotation(15)
                    spinImageTo(this._UIinventory16[80][floor(this._DN1)], 0, 0.85, Easing.elasticOut)
                    if this._UIinventory16On[80][50] == 1:
                        removeImage(this._UIinventory16[80][50])
                    this._UIinventory16[80][50] = addImgInst("LegendTalentIcon"
                      + this._DN1 + ".png")
                    attachImageToActor(this._UIinventory16[80][50], this.actor, 51, 377, 1)
                    GrowImgInstREAL(this._UIinventory16[80][50], 0, 0, 0, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory16[80][50], 50)
                    AdjustImgInst("height", this._UIinventory16[80][50], 50)
                    GrowImgInstREAL(this._UIinventory16[80][50], 100, 100, 0.2, "Back Out")
                    this._UIinventory16On[80][50] = 1
                for index2 in range(50):
                    if this._DN1 == index2 and this._GenINFO[133] != -1:
                        setFilterForImage(
                            this._UIinventory16[80][index2],
                            createBrightnessFilter(26)
                        )
                    else:
                        clearFiltersForImage(this._UIinventory16[80][index2])
        if IsXYmouseWithinBounds(549, 629, 369, 435) == 1
            and this._GenINFO[133] >= 0
            and Thingies("LegendPTS_owned", 0, 0) - Thingies("LegendPTS_spent", 0, 0) > 0
            and save.Spelunk[18][floor(this._GenINFO[133])] < Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0):
            AdjustImgInst("width", this._UIinventory16[81], 125)
            AdjustImgInst("height", this._UIinventory16[81], 75)
            GrowImgInstREAL(this._UIinventory16[81], 100, 100, 0.9, "Bounce Out")
            save.Spelunk[18][floor(this._GenINFO[133])] = round(save.Spelunk[18][floor(this._GenINFO[133])]
              + 1)
        if IsXYmouseWithinBounds(650, 950, 2, 465) == 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        if this._UIinventory16On[81] == 1 and this._GenINFO[133] >= 0:
            if this._GenINFO[146] != 1
                and Thingies("LegendPTS_owned", 0, 0) - Thingies("LegendPTS_spent", 0, 0) > 0
                and save.Spelunk[18][floor(this._GenINFO[133])] < Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0):
                this._GenINFO[146] = 1
                clearFiltersForImage(this._UIinventory16[81])
            elif not (this._GenINFO[146] == 0
                or Thingies("LegendPTS_owned", 0, 0) - Thingies("LegendPTS_spent", 0, 0) > 0
                and save.Spelunk[18][floor(this._GenINFO[133])] < Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0)):
                this._GenINFO[146] = 0
                setFilterForImage(
                    this._UIinventory16[81],
                    createBrightnessFilter(-30)
                )
    if save.MenuType2 == 89:
        if IsXYmouseWithinBounds(0, 538, 0, 68) == 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        else:
            GrowImgInstREAL(this._UIinventory16[67][0], 100, 100, 0.13, "none")
            GrowImgInstREAL(this._UIinventory16[67][1], 100, 100, 0.13, "none")
            this._GenINFO[127] = -1
            if this._GenINFO[123] != -1:
                this._DN1 = -1
                for r in range(48):
                    if IsXYmouseWithinBounds(round(15 + 42 * (r - 12 * floor(r / 12))), round(57 + 42 * (r - 12 * floor(r / 12))), round(186 + 42 * floor(r / 12)), round(228 + 42 * floor(r / 12))) == 1:
                        this._DN1 = r
                if this._DN1 == -1:
                    for index3 in range(floor(Gallery("PodiumsOwned", 0, 0))):
                        if IsXYmouseWithinBounds(Gallery("PodiumX_inGallery", index3, 0), Gallery("PodiumX_inGallery", index3, 0) + 42, Gallery("PodiumY_inGallery", index3, 0), Gallery("PodiumY_inGallery", index3, 0) + 42) == 1:
                            this._DN1 = round(48 + index3)
                if this._DN1 != -1:
                    this._DN2 = save.Spelunk[16][floor(this._GenINFO[123])]
                    save.Spelunk[16][floor(this._GenINFO[123])] = save.Spelunk[16][floor(this._DN1)]
                    save.Spelunk[16][floor(this._DN1)] = this._DN2
                    this._GenINFO[123] = -1
                    this._TRIGGEREDtext = "bc"
                    this._customEvent_W7stuffo()
                    this._DN1 = Gallery("InitializeTrophyBonuses", -1, 0)
                    save.DummyNumber3 = TotalStats("calcEtcBonuses")
                else:
                    this._GenINFO[123] = -1
            else:
                if IsXYmouseWithinBounds(14, 173, 357, 397) == 1:
                    if this._GenINFO[124] == 1 or this._GenINFO[124] == 2:
                        this._GenINFO[124] = 0
                    else:
                        this._GenINFO[124] = 1
                        this._GenINFO[126] = 1
                    this._GenINFO[129].set_alpha(0)
                    this._UIinventory16[73].set_alpha(0)
                if IsXYmouseWithinBounds(351, 510, 357, 396) == 1:
                    if this._GenINFO[131] == 1:
                        this._GenINFO[131] = 0
                        this._TRIGGEREDtext = "e"
                        this._customEvent_W7stuffo()
                        this._TRIGGEREDtext = "d"
                        this._customEvent_W7stuffo()
                    else:
                        if this._GenINFO[124] == 3 or this._GenINFO[124] == 4:
                            this._GenINFO[124] = 0
                        else:
                            this._GenINFO[124] = 3
                            this._GenINFO[126] = 3
                        this._GenINFO[129].set_alpha(0)
                        this._UIinventory16[73].set_alpha(0)
                if this._GenINFO[124] > 0
                    and IsXYmouseWithinBounds(536, 628, 12, 45) == 1:
                    if this._GenINFO[124] == 1:
                        this._GenINFO[124] = 2
                    elif this._GenINFO[124] == 2:
                        this._GenINFO[124] = 1
                    elif this._GenINFO[124] == 3:
                        this._GenINFO[124] = 4
                    elif this._GenINFO[124] == 4:
                        this._GenINFO[124] = 3
                    if this._GenINFO[124] == 2 or this._GenINFO[124] == 4:
                        this._GenINFO[129].set_alpha(1)
                        this._GenINFO[129].setAngle(-0.17453292519942779)
                        this._GenINFO[129].spinTo(0, 0.75, Easing.backOut)
                        this._UIinventory16[73].set_alpha(1)
                    else:
                        this._GenINFO[129].set_alpha(0)
                        this._UIinventory16[73].set_alpha(0)
                    this._GenINFO[126] = this._GenINFO[124]
                    this._UIinventory16[70].set_rotation(21)
                    spinImageTo(this._UIinventory16[70], 0, 3.1, Easing.elasticOut)
    if save.MenuType2 == 86:
        if save.OptionsListAccount[426] == 0:
            if IsXYmouseWithinBounds(round(this._UIinventory16[58].get_x() / Engine.SCALE + 58), round(this._UIinventory16[58].get_x() / Engine.SCALE + 144), this._UIinventory16[58].get_y() / Engine.SCALE + 21, this._UIinventory16[58].get_y() / Engine.SCALE + 106) == 1:
                if save.Divinity[24] >= 20000000:
                    save.Divinity[24] -= 20000000
                    if randomFloat() < 0.1:
                        save.OptionsListAccount[426] = 1
                        save.MenuType2 = 0
                        startShakingScreen(0.004, 3)
                        runLater(3000, this.actor):
                            startShakingScreen(0.0025, 3)
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 5
                        save.DummyText = str(DialogueETC("Coral_Kid", "Finally!_Someone_treats_me_like_the_Divinity_I_really_am!!!temp@_I'M_A_GOD!!!!!!!", 80, 687))
                        i = 0
                        s = getActorsOfType(getActorType(672))
                        while i < len(s):
                            r = [s[i]]
                            i += 1
                            if not (null == r[0]
                                or r[0].dead
                                or r[0].recycled
                                or "CoralBoi" != r[0].getAnimation()):
                                r[0].growTo(7, 7, 6, Easing.quadOut)
                                runLater(6000, this.actor) with e = r given i:
                                    e[0].growTo(2, 2, 1.5, Easing.elasticOut)
                                    save.DummyText3 = "KillDialogueEarly"
                                    save.DummyNumber = 6
                                    save.DummyText = str(DialogueETC("Coral_Kid", "*cough_cough*temp@_Ummmm,_anyway_can_I_have_more_Divinity_PTS_please?", 80, 687))
                    else:
                        save.PopupType = 113
                        save.DummyNumber = 0
                        save.DummyText2 = "SF2"
                        save.DummyNumber4 = 1
                        createRecycledActor(
                            getActorType(40), 590, 43, 0
                        )
                        getLastCreatedActor().moveBy(
                            0, -30, 1.2, Easing.quadOut
                        )
            else:
                runLater(40, this.actor):
                    save.MenuType2 = 0
        elif IsXYmouseWithinBounds(round(this._UIinventory16[58].get_x() / Engine.SCALE), round(this._UIinventory16[58].get_x() / Engine.SCALE + 600), this._UIinventory16[58].get_y() / Engine.SCALE, this._UIinventory16[58].get_y() / Engine.SCALE + 400) == 1:
            for index4 in range(6):
                if IsXYmouseWithinBounds(round(this._UIinventory16[58].get_x() / Engine.SCALE + 527), round(this._UIinventory16[58].get_x() / Engine.SCALE + 582), this._UIinventory16[58].get_y() / Engine.SCALE + (109 + 42 * index4), this._UIinventory16[58].get_y() / Engine.SCALE + (152 + 42 * index4)) == 1
                    and this._GenINFO[119] >= str(this._GenINFO[118]).split(",")[index4]:
                    if save.Divinity[24] >= Thingies("CoralKidUpgCost", index4, 0):
                        save.Divinity[24] -= Thingies("CoralKidUpgCost", index4, 0)
                        save.OptionsListAccount[round(427
                          + index4)] = round(save.OptionsListAccount[round(427
                          + index4)] + 1)
                        AdjustImgInst("width", this._UIinventory16[59][index4], 70)
                        AdjustImgInst("height", this._UIinventory16[59][index4], 70)
                        GrowImgInstREAL(this._UIinventory16[59][index4], 100, 100, 1.3, "Bounce Out")
                    break
        else:
            runLater(40, this.actor):
                save.MenuType2 = 0
    if save.MenuType2 == 85:
        if IsXYmouseWithinBounds(round(this._UIinventory16[57][0].get_x() / Engine.SCALE + 310), round(this._UIinventory16[57][0].get_x() / Engine.SCALE + 380), 41 + 47 * save.Spelunk[4][6], 81 + 47 * save.Spelunk[4][6]) == 1:
            if save.Spelunk[4][6] == 0
                and save.Spelunk[4][5] >= ceil(Thingies("DancingCoralCOST", save.Spelunk[4][6], 0)):
                save.Spelunk[4][5] -= ceil(Thingies("DancingCoralCOST", save.Spelunk[4][6], 0))
                save.Spelunk[4][6] = round(save.Spelunk[4][6] + 1)
            else:
                if save.Spelunk[4][6] > 0:
                    i = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED
                    i = i[("Coral" + save.Spelunk[4][6])] >= ceil(Thingies("DancingCoralCOST", save.Spelunk[4][6], 0))
                else:
                    i = false
                if i:
                    removeitems(
                        "Coral"
                        + save.Spelunk[4][6],
                        ceil(Thingies("DancingCoralCOST", save.Spelunk[4][6], 0)), "InventoryStorage"
                    )
                    save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                    save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                    save.Spelunk[4][6] = round(save.Spelunk[4][6] + 1)
        elif IsXYmouseWithinBounds(round(this._UIinventory16[57][0].get_x() / Engine.SCALE - 20), round(this._UIinventory16[57][0].get_x() / Engine.SCALE + 70), 0, 50) == 1:
            this._GenINFO[115] = if this._GenINFO[115] == 1 then 0 else 1
        elif IsXYmouseWithinBounds(round(this._UIinventory16[57][0].get_x() / Engine.SCALE), round(this._UIinventory16[57][0].get_x() / Engine.SCALE + 390), 40, 466) == 0:
            runLater(40, this.actor):
                save.MenuType2 = 0
    if save.MenuType2 == 84:
        this._DN1 = save.OptionsListAccount[419]
          + (save.OptionsListAccount[420]
          + (save.OptionsListAccount[421] + save.OptionsListAccount[422]))
        for r in range(4):
            if IsXYmouseWithinBounds(this._UIinventory16[56][0].get_x() / Engine.SCALE + (15 + 83 * r), this._UIinventory16[56][0].get_x() / Engine.SCALE + (90 + 83 * r), this._UIinventory16[56][0].get_y() / Engine.SCALE + 15, this._UIinventory16[56][0].get_y() / Engine.SCALE + 93) == 1:
                if this._DN1 < str(this._GenINFO[112]).split(",")[r]
                    or this._GenINFO[113] == r:
                    this._GenINFO[113] = -1
                else:
                    this._GenINFO[113] = r
                    setFilterForImage(
                        this._UIinventory16[56][round(this._GenINFO[113] + 1)],
                        createBrightnessFilter(25)
                    )
                    this._UIinventory16[56][round(this._GenINFO[113]
                      + 1)].set_rotation(8)
                    spinImageTo(this._UIinventory16[56][round(this._GenINFO[113]
                      + 1)], 0, 0.9, Easing.elasticOut)
                    PlaySound("aTabSel")
        if this._GenINFO[113] != 0:
            clearFiltersForImage(this._UIinventory16[56][1])
        if this._GenINFO[113] != 1:
            clearFiltersForImage(this._UIinventory16[56][2])
        if this._GenINFO[113] != 2:
            clearFiltersForImage(this._UIinventory16[56][3])
        if this._GenINFO[113] != 3:
            clearFiltersForImage(this._UIinventory16[56][4])
        if this._GenINFO[113] >= 0
            and floor(save.OptionsListAccount[418]) >= Thingies("HoopsUpgCost", this._GenINFO[113], 0)
            and IsXYmouseWithinBounds(this._UIinventory16[56][0].get_x() / Engine.SCALE + 276, this._UIinventory16[56][0].get_x() / Engine.SCALE + 340, this._UIinventory16[56][0].get_y() / Engine.SCALE + 107, this._UIinventory16[56][0].get_y() / Engine.SCALE + 145) == 1:
            PlaySound("aDing3")
            save.OptionsListAccount[418] = round(save.OptionsListAccount[418]
              - Thingies("HoopsUpgCost", this._GenINFO[113], 0))
            save.OptionsListAccount[round(419
              + this._GenINFO[113])] = round(save.OptionsListAccount[floor(419
              + this._GenINFO[113])] + 1)
            AdjustImgInst("width", this._UIinventory16[56][round(this._GenINFO[113]
              + 1)], 70)
            AdjustImgInst("height", this._UIinventory16[56][round(this._GenINFO[113]
              + 1)], 70)
            GrowImgInstREAL(this._UIinventory16[56][round(this._GenINFO[113]
              + 1)], 100, 100, 0.8, "Bounce Out")
            for r in range(10):
                this._DL2 = []
                this._DL2.push(getExternalImage("ParticleW.png").clone())
                temp = 255
                r = 255
                s = 255
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                o = 255
                u = 197
                g = 110
                if null == g:
                    g = 0
                if null == u:
                    u = 0
                if null == o:
                    o = 0
                imageSwapColor(this._DL2[0], s << 16 | r << 8 | temp, o << 16 | u << 8 | g)
                this._DL2[0] = new BitmapWrapper(new Bitmap(this._DL2[0]))
                GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
                attachImageToActor(
                    this._DL2[0], this.actor,
                    floor(this._UIinventory16[56][round(this._GenINFO[113] + 1)].get_x()
                      / Engine.SCALE + randomInt(0, -20)),
                    floor(this._UIinventory16[56][round(this._GenINFO[113] + 1)].get_y()
                      / Engine.SCALE + randomInt(-20, 0)), 1
                )
                moveImageBy(this._DL2[0], randomInt(25, 60)
                  * pow(-1, randomInt(1, 2)), randomInt(25, 60)
                  * pow(-1, randomInt(1, 2)), randomFloatBetween(1, 1.5), Easing.quadOut)
                this._DL2[0].set_alpha(randomInt(60, 100) / 100)
                this._DN5 = randomInt(4, 12)
                AdjustImgInst("width", this._DL2[0], 7 * this._DN5)
                AdjustImgInst("height", this._DL2[0], 7 * this._DN5)
                GrowImgInstREAL(this._DL2[0], 0, 0, randomFloatBetween(0.65, 0.8), "Strong In")
                this._GenINFO[114].push(this._DL2[0])
                runLater(2000, this.actor):
                    removeImage(this._GenINFO[114][0])
                    this._GenINFO[114].splice(0, 1)
    if save.MenuType2 == 88:
        this._DN1 = save.OptionsListAccount[435]
          + (save.OptionsListAccount[436]
          + (save.OptionsListAccount[437] + save.OptionsListAccount[438]))
        for r in range(4):
            if IsXYmouseWithinBounds(this._UIinventory16[61][0].get_x() / Engine.SCALE + (15 + 83 * r), this._UIinventory16[61][0].get_x() / Engine.SCALE + (90 + 83 * r), this._UIinventory16[61][0].get_y() / Engine.SCALE + 15, this._UIinventory16[61][0].get_y() / Engine.SCALE + 93) == 1:
                if this._DN1 < str(this._GenINFO[120]).split(",")[r]
                    or this._GenINFO[121] == r:
                    this._GenINFO[121] = -1
                else:
                    this._GenINFO[121] = r
                    setFilterForImage(
                        this._UIinventory16[61][round(this._GenINFO[121] + 1)],
                        createBrightnessFilter(25)
                    )
                    this._UIinventory16[61][round(this._GenINFO[121]
                      + 1)].set_rotation(8)
                    spinImageTo(this._UIinventory16[61][round(this._GenINFO[121]
                      + 1)], 0, 0.9, Easing.elasticOut)
                    PlaySound("aTabSel")
        if this._GenINFO[121] != 0:
            clearFiltersForImage(this._UIinventory16[61][1])
        if this._GenINFO[121] != 1:
            clearFiltersForImage(this._UIinventory16[61][2])
        if this._GenINFO[121] != 2:
            clearFiltersForImage(this._UIinventory16[61][3])
        if this._GenINFO[121] != 3:
            clearFiltersForImage(this._UIinventory16[61][4])
        if this._GenINFO[121] >= 0
            and floor(save.OptionsListAccount[434]) >= Thingies("DartsUpgCost", this._GenINFO[121], 0)
            and IsXYmouseWithinBounds(this._UIinventory16[61][0].get_x() / Engine.SCALE + 276, this._UIinventory16[61][0].get_x() / Engine.SCALE + 340, this._UIinventory16[61][0].get_y() / Engine.SCALE + 107, this._UIinventory16[61][0].get_y() / Engine.SCALE + 145) == 1:
            PlaySound("aDing3")
            save.OptionsListAccount[434] = round(save.OptionsListAccount[434]
              - Thingies("DartsUpgCost", this._GenINFO[121], 0))
            save.OptionsListAccount[round(435
              + this._GenINFO[121])] = round(save.OptionsListAccount[floor(435
              + this._GenINFO[121])] + 1)
            AdjustImgInst("width", this._UIinventory16[61][round(this._GenINFO[121]
              + 1)], 70)
            AdjustImgInst("height", this._UIinventory16[61][round(this._GenINFO[121]
              + 1)], 70)
            GrowImgInstREAL(this._UIinventory16[61][round(this._GenINFO[121]
              + 1)], 100, 100, 0.8, "Bounce Out")
            for r in range(10):
                this._DL2 = []
                this._DL2.push(getExternalImage("ParticleW.png").clone())
                temp = 255
                r = 255
                s = 255
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                g = 175
                u = 245
                imageSwapColor(this._DL2[0], s << 16 | r << 8 | temp, 255 << 16 | u << 8 | g)
                this._DL2[0] = new BitmapWrapper(new Bitmap(this._DL2[0]))
                GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
                attachImageToActor(
                    this._DL2[0], this.actor,
                    floor(this._UIinventory16[61][round(this._GenINFO[121] + 1)].get_x()
                      / Engine.SCALE + randomInt(0, -20)),
                    floor(this._UIinventory16[61][round(this._GenINFO[121] + 1)].get_y()
                      / Engine.SCALE + randomInt(-20, 0)), 1
                )
                moveImageBy(this._DL2[0], randomInt(25, 60)
                  * pow(-1, randomInt(1, 2)), randomInt(25, 60)
                  * pow(-1, randomInt(1, 2)), randomFloatBetween(1, 1.5), Easing.quadOut)
                this._DL2[0].set_alpha(randomInt(60, 100) / 100)
                this._DN5 = randomInt(4, 12)
                AdjustImgInst("width", this._DL2[0], 7 * this._DN5)
                AdjustImgInst("height", this._DL2[0], 7 * this._DN5)
                GrowImgInstREAL(this._DL2[0], 0, 0, randomFloatBetween(0.65, 0.8), "Strong In")
                this._GenINFO[122].push(this._DL2[0])
                runLater(2000, this.actor):
                    removeImage(this._GenINFO[122][0])
                    this._GenINFO[122].splice(0, 1)
    if save.MenuType2 == 83:
        if IsXYmouseWithinBounds(895, 960, 0, 35) == 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        for index5 in range(6):
            if save.Spelunk[12][index5] == 1
                and IsXYmouseWithinBounds(9 + CustomLists.CoralReef[index5][11], 122 + CustomLists.CoralReef[index5][11], 44 + CustomLists.CoralReef[index5][12], 79 + CustomLists.CoralReef[index5][12]) == 1
                and round(save.Spelunk[13][index5]) < CustomLists.CoralReef[index5][1]:
                if save.Spelunk[4][5] >= Thingies("ReefCost", index5, 0):
                    save.Spelunk[4][5] -= Thingies("ReefCost", index5, 0)
                    if this._UIinventory16On[round(50 + index5)][round(save.Spelunk[13][index5])] == 1:
                        removeImage(this._UIinventory16[round(50
                          + index5)][round(save.Spelunk[13][index5])])
                    this._UIinventory16[round(50
                      + index5)][round(save.Spelunk[13][index5])] = addImgInst("Reef"
                      + save.Number2Letter[round(index5 + 26)]
                      + "1.png")
                    GrowImgInstREAL(
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], 0, 0, 0, "OriginCentered"
                    )
                    attachImageToActor(
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], this.actor,
                        round(
                            CustomLists.CoralReef[index5][7]
                            + CustomLists.CoralReef[index5][9]
                            * round(save.Spelunk[13][index5])
                        ),
                        round(
                            CustomLists.CoralReef[index5][8]
                            + CustomLists.CoralReef[index5][10]
                            * (round(save.Spelunk[13][index5]) % 2)
                        ), 1
                    )
                    AdjustImgInst(
                        "width",
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], 0
                    )
                    AdjustImgInst(
                        "height",
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], 0
                    )
                    this._UIinventory16[round(index5
                      + 50)][round(save.Spelunk[13][index5])].set_rotation(-15)
                    GrowImgInstREAL(
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], 100, 100, 1.2, "Bounce Out"
                    )
                    spinImageTo(
                        this._UIinventory16[round(index5
                          + 50)][round(save.Spelunk[13][index5])], 0, 1.5, Easing.elasticOut
                    )
                    this._UIinventory16On[round(index5
                      + 50)][round(save.Spelunk[13][index5])] = 1
                    save.Spelunk[13][index5] = round(save.Spelunk[13][index5] + 1)
                break
    if save.MenuType2 == 107:
        if IsXYmouseWithinBounds(860, 927, 16, 83) == 1
            or IsXYmouseWithinBounds(21, 908, 33, 460) == 0
            and getMouseY() < 473:
            runLater(40, this.actor):
                save.MenuType2 = 0
        else:
            for index6 in range(len(CustomLists.OrbletMarket)):
                this._DRI = index6
                if IsXYmouseWithinBounds(140 + 172 * (this._DRI - 5 * floor(this._DRI / 5)), 213 + 172 * (this._DRI - 5 * floor(this._DRI / 5)), 170 + 124 * floor(this._DRI / 5), 207 + 124 * floor(this._DRI / 5)) == 1:
                    if this._DRI == 4:
                        if RoyalG("HasOutpost", save.CurrentMap, 0) == 1
                            and len(save.RoyalMaps[floor(save.CurrentMap)]) > 2
                            and save.RoyalMaps[floor(save.CurrentMap)][12] == 0
                            and save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Orblet >= Thingies("OrbletMarketCost", this._DRI, 0):
                            save.RoyalG[23][floor(this._DRI)] = 1
                            removeitems(
                                "Orblet",
                                Thingies("OrbletMarketCost", this._DRI, 0), "InventoryStorage"
                            )
                            if randomFloat() < 0.1:
                                save.RoyalMaps[floor(save.CurrentMap)][12] = 1
                            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
                    elif (index6 == 0 or save.RoyalG[23][floor(max(0, this._DRI - 1))] >= 1)
                        and save.RoyalG[23][floor(this._DRI)] < CustomLists.OrbletMarket[floor(this._DRI)][3]
                        and save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Orblet >= Thingies("OrbletMarketCost", this._DRI, 0):
                        removeitems(
                            "Orblet",
                            Thingies("OrbletMarketCost", this._DRI, 0), "InventoryStorage"
                        )
                        save.RoyalG[23][floor(this._DRI)] = round(save.RoyalG[23][floor(this._DRI)]
                          + 1)
                        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
                        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
    if save.MenuType2 == 93:
        if IsXYmouseWithinBounds(672, 710, 20, 60) == 1
            or IsXYmouseWithinBounds(18, 705, 30, 449) == 0:
            if this._GenINFO[147] == 0:
                runLater(40, this.actor):
                    save.MenuType2 = 0
        elif IsXYmouseWithinBounds(569, 651, 44, 70) == 1:
            if save.OptionsListAccount[487] == 1:
                save.OptionsListAccount[487] = 0
                if this._GenINFO[148] == 0:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 2
                    save.DummyText = str(DialogueETC("Zenelith", "Cluster_Farming_is_now_OFF...", getScreenX()
                      + 770, getScreenY() + 75))
                this._GenINFO[148] = 1
                runLater(3000, this.actor):
                    this._GenINFO[148] = 0
            else:
                save.OptionsListAccount[487] = 1
                save.OptionsListAccount[488] = 1
                if this._GenINFO[149] == 0:
                    save.DummyText3 = "KillDialogueEarly"
                    save.DummyNumber = 10
                    save.DummyText = str(DialogueETC("Zenelith", "Cluster_Farming_is_now_ON._@_When_fighting_monsters,_every_1_million_Statues_in_your_Inventory_will_be_converted_into_1_Zenith_Cluster,_dropped_at_your_feet.", getScreenX()
                      + 770, getScreenY() + 200))
                this._GenINFO[149] = 1
                runLater(11000, this.actor):
                    this._GenINFO[149] = 0
        else:
            for index7 in range(len(CustomLists.ZenithMarket)):
                this._DRI = index7
                if IsXYmouseWithinBounds(648, 699, 83 + 30 * this._DRI, 109 + 30 * this._DRI) == 1
                    and (index7 == 0 or save.Spelunk[45][floor(max(0, this._DRI - 1))] >= 1)
                    and save.Spelunk[45][floor(this._DRI)] < CustomLists.ZenithMarket[floor(this._DRI)][3]
                    and save.OptionsListAccount[486] >= Thingies("ZenithMarketCost", this._DRI, 0):
                    save.OptionsListAccount[486] -= Thingies("ZenithMarketCost", this._DRI, 0)
                    save.Spelunk[45][floor(this._DRI)] = round(save.Spelunk[45][floor(this._DRI)]
                      + 1)
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `Gallery`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `PlaySound`, `RoyalG`, `Thingies`, `TotalStats`, `_customEvent_W7stuffo`, `addImgInst`, `clone`, `getAnimation`, `get_x`, `get_y`, `growTo`, `moveBy`, `push`, `removeitems`, `setAngle`, `set_alpha`, `set_rotation`, `shout`, `spinTo`, `splice`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `Divinity`, `DummyNumber`, `DummyNumber3`, `DummyNumber4`, `DummyText`, `DummyText2`, `DummyText3`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `PopupType`, `RoyalG`, `RoyalMaps`, `Spelunk`  

### _event_11

**Inputs:** `graphics`, `t`, `i`

**Tables:** `BubbaUpg[*][0]`, `BubbaUpg[*][7]`, `Spelunky[32][*]`, `Spelunky[35][*]`, `Spelunky[36][*]`, `Spelunky[38][*]`, `Spelunky[39][*]`, `Spelunky[40][*]`, `Spelunky[42][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 95:
        this._DN1 = min(this._GenINFO[162], len(save.Spelunk[46]))
        this._DN2 = this._GenINFO[162]
        this._Fonto = if this._DN1 >= this._DN2 then getFont(652) else if this._DN1 >= 2
            * this._DN2 then getFont(651) else if this._DN1 >= 0
            * this._DN2
            then getFont(650)
            else getFont(95)
        graphics.setFont(this._Fonto)
        this._Fonto.set_letterSpacing(-1)
        this._DT1 = "Premium_Hats_Collected;temp"
          + round(this._DN1) + "]" + round(this._DN2)
        graphics.drawString(
            this._DT1,
            round(632 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 69
        )
        this._Fonto.set_letterSpacing(0)
        if this._GenINFO[169] == 0:
            this._DL1 = []
            this._DT1 = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
            for n in range(len(this._DT1.split(","))):
                if cache.DNSM.PremHatBonTOT[str(this._DT1.split(",")[n])] > 0:
                    this._DL1.push(
                        "+"
                        + CommaNotation(ceil(cache.DNSM.PremHatBonTOT[str(this._DT1.split(",")[n])]))
                          + "temp" + this._DT1.split(",")[n]
                    )
            t = 0
            while t < len(CustomMaps.IDforETCbonus):
                n = t
                t += 1
                if not (n >= 31 and n <= 42):
                    s = cache.DNSM.PremHatBonTOT
                    if cache.DNSM.PremHatBonTOT[str(CustomMaps.IDforETCbonus[str(round(n + 1))])] is set:
                        s = this._DL1
                        s.push(
                            "+"
                            + CommaNotation(ceil(cache.DNSM.PremHatBonTOT[str(CustomMaps.IDforETCbonus[str(round(n + 1))])]))
                            + CustomMaps.IDforETCbonus[str(round(n + 1))]
                        )
            this._DN4 = 312
            this._DN5 = 51
            for n in range(len(this._DL1)):
                graphics.setFont(getFont(726))
                graphics.drawString("@", round(15
                  + this._DN4 + 205 * (n - 3 * floor(n / 3))), round(44
                  + this._DN5 + 24 * floor(n / 3)))
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL1[n])
                graphics.drawString(this._DT1, round(26
                  + this._DN4 + 205 * (n - 3 * floor(n / 3))), round(49
                  + this._DN5 + 24 * floor(n / 3)))
        else:
            this._DT1 = "Ohoho!_You_have_questions_for_me?_Ask_away!temp@___@_What_are_premium_hats,_you_say?_Weeeell_they're_special_hats_that_come_from_Events,_Rare_Drops_from_monsters,_Anvil_crafting,_and_limited_gemshop_offers!temp@___@_My_hat_rack?_Well,_if_you_give_me_a_premium_hat,_I'll_store_it_here_forever!_Click_on_it_any_time_to_reclaim_it,_and_you_can_do_it_as_often_as_you_want!temp@___@_The_bonuses?_You_now_get_ALL_the_bonuses_from_ALL_your_Premium_hats_you_deposit_here,_forever!_Premium_Hats_no_longer_give_their_bonuses_by_being_equipped,_they're_just_for_style!temp@___@_Hat_Rack_Bonus_Multi?_That_multiplies_all_bonuses_from_all_hats,_and_increases_by_+1%_every_time_you_deposit_a_new_hat!"
            this._DL1 = []
            this._DL1.push(390)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[index]),
                    round(
                        this._UIinventory16[109].get_x() / Engine.SCALE
                        + (231 - graphics.font.getTextWidth(str(this._DL3[index]))
                          / Engine.SCALE / 2)
                    ),
                    round(this._UIinventory16[109].get_y()
                      / Engine.SCALE + 9 + 16.6
                      * index)
                )
        if this._GenINFO[167] != -1:
            this._DT1 = str(save.Spelunk[46][floor(this._GenINFO[167])])
            s = save.ItemDefinitionsGET
            if this._DT1 in save.ItemDefinitionsGET:
                graphics.setFont(getFont(33))
                this._DT2 = StringTools.replace(str(save.ItemDefinitionsGET[this._DT1].displayName), "|", "temp")
                graphics.drawString(
                    this._DT2,
                    round(505 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 389
                )
                for index2 in range(2):
                    if "0" != save.ItemDefinitionsGET[this._DT1]["UQ" + round(index2 + 1) + "txt"]:
                        graphics.setFont(getFont(726))
                        graphics.drawString(
                            "薪",
                            round(505 - graphics.font.getTextWidth("薪")
                              / Engine.SCALE / 2), round(405
                              + 23 * index2)
                        )
                        graphics.setFont(getFont(109))
                        this._DT2 = save.ItemDefinitionsGET[this._DT1]["UQ"
                          + round(index2 + 1) + "val"]
                          + str(save.ItemDefinitionsGET[this._DT1]["UQ"
                          + round(index2 + 1) + "txt"])
                        graphics.drawString(
                            this._DT2,
                            round(505 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), round(410
                              + 23 * index2)
                        )
                    elif index2 == 0:
                        graphics.setFont(getFont(726))
                        graphics.drawString(
                            "薪",
                            round(505 - graphics.font.getTextWidth("薪")
                              / Engine.SCALE / 2), round(405
                              + 23 * index2)
                        )
                        graphics.setFont(getFont(109))
                        this._DT2 = "No_Bonuses..."
                        graphics.drawString(
                            this._DT2,
                            round(505 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), round(410
                              + 23 * index2)
                        )
            if this._GenINFO[163] == this._GenINFO[167]:
                if "Blank" in save.InventoryOrder
                    and save.Spelunk[46][floor(this._GenINFO[163])] != str(this._GenINFO[172]):
                    graphics.alpha = 1
                else:
                    graphics.alpha = 0.7
                graphics.setFont(getFont(726))
                graphics.drawString("著", 617, 391)
                if "Blank" in save.InventoryOrder:
                    if save.Spelunk[46][floor(this._GenINFO[163])] != str(this._GenINFO[172]):
                        graphics.setFont(getFont(109))
                        this._DT1 = "Hat_will_be_added"
                        this._DT2 = "to_your_inventory"
                    else:
                        graphics.setFont(getFont(223))
                        this._DT1 = "Hat_reclaimed!"
                        this._DT2 = "Check_inventory"
                        graphics.alpha = 0.7
                else:
                    graphics.setFont(getFont(315))
                    this._DT1 = "FULL_INVENTORY"
                    this._DT2 = "Go_make_room!"
                graphics.drawString(
                    this._DT1,
                    round(665 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 428
                )
                graphics.drawString(
                    this._DT2,
                    round(665 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), 443
                )
                graphics.alpha = 1
        else:
            graphics.setFont(getFont(650))
            this._DT2 = "Click_a_hat_on_the_left_for_info!"
            graphics.drawString(
                this._DT2,
                round(528 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), 389
            )
            graphics.setFont(getFont(259))
            this._DT1 = "蒂"
            graphics.drawString(
                this._DT1,
                round(528 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 419
            )
            graphics.alpha = (85 + 10 * Trigg("sin", 0, 1.9)) / 100
            this._DT1 = StringTools.replace(
                str(NotateNumber(Gallery("HatrackBonusMulti", 0, 0), "MultiplierInfo")), "#", "~"
            )
            graphics.drawString(
                this._DT1,
                round(528 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 433
            )
        if this._GenINFO[165] >= 1:
            graphics.setFont(getFont(223))
            graphics.alpha = min(100, 80 + 23 * abs(Trigg("sin", 1, 2))) / 100
        else:
            graphics.setFont(getFont(109))
            graphics.alpha = 0.6
        this._DT1 = "You_have_" + round(this._GenINFO[165]) + "_Premium"
        graphics.drawString(
            this._DT1,
            round(838 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 428
        )
        this._DT1 = "Hats_in_your_Inventory"
        graphics.drawString(
            this._DT1,
            round(838 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 443
        )
        if this._GenINFO[165] > 0
            and IsXYmouseWithinBounds(769, 902, 385, 421) == 1
            and 100 * this._UIinventory16[101].get_scaleX() == 100:
            AdjustImgInst("width", this._UIinventory16[101], 99)
            GrowImgInstREAL(this._UIinventory16[101], 80, 80, 0.3, "none")
        elif 100 * this._UIinventory16[101].get_scaleX() < 81:
            AdjustImgInst("width", this._UIinventory16[101], 81)
            GrowImgInstREAL(this._UIinventory16[101], 100, 100, 0.4, "none")
    if save.MenuType2 == 94:
        if save.CurrentMap != 73:
            graphics.setFont(getFont(726))
            graphics.drawString(
                "/", 690,
                round(361 + 4 * Trigg("sin", 1, 1.6))
            )
        graphics.setFont(getFont(726))
        if save.Bubba[1][8] > 0:
            if save.Bubba[1][8] > 8 and this._GenINFO[155] == -1:
                graphics.drawString("Z", 926, 204)
            else:
                graphics.drawString(
                    "Z", 926,
                    round(145 + 65 * floor((min(12, save.Bubba[1][8]) - 1) / 4))
                )
        else:
            graphics.drawString("Z", 926, 2)
        graphics.setFont(getFont(336))
        this._DN1 = this._MeatDisp
        this._DT1 = if this._DN1 < 9999999
            then str(CommaNotation(ceil(this._DN1)))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString("蒂", round(774 + 13 * len(this._DT1) / 2), 280)
        graphics.drawString(this._DT1, round(772 - 13 * len(this._DT1) / 2), 293)
        if Bubbastuff("TotalUpgTypesAvailable", 0, 0) >= 28:
            graphics.setFont(getFont(80))
            this._DT3 = "]"
        else:
            this._DN1 = save.Bubba[0][4]
            this._DN2 = Bubbastuff(
                "MeatProdREQ",
                Bubbastuff("TotalUpgTypesAvailable", 0, 0), 0
            )
            this._DT1 = if this._DN1 < 100000000
                then str(CommaNotation(this._DN1))
                else str(NotateNumber(this._DN1, "Big"))
            this._DT2 = if this._DN2 < 100000000
                then str(CommaNotation(this._DN2))
                else str(NotateNumber(this._DN2, "Big"))
            graphics.setFont(getFont(80))
            this._DT3 = this._DT1 + "/" + this._DT2
        graphics.drawString(
            this._DT3,
            round(345 - graphics.font.getTextWidth(this._DT3) / Engine.SCALE / 2), 399
        )
        if Bubbastuff("DoWeNeedToSelectGift", 0, 0) == 1:
            for index3 in range(floor(Bubbastuff("GiftSelectionOptions", 0, 0))):
                this._UIinventory16[99][index3].set_alpha(1)
                setXForImage(
                    this._UIinventory16[99][index3], 307 - 55.5
                    * (Bubbastuff("GiftSelectionOptions", 0, 0) - 1) + 111 * index3
                )
                setYForImage(this._UIinventory16[99][index3], 121)
                this._DRI = index3
                this._DN1 = 290 - 55.5 * (Bubbastuff("GiftSelectionOptions", 0, 0) - 1)
                  + 111 * this._DRI
                graphics.setFont(getFont(739))
                graphics.drawString("U", round(this._DN1), 195)
                if save.Bubba[0][2 = Equipped gift 1] == round(this._DRI + 1):
                    graphics.alpha = 0.5
                    this._UIinventory16[99][floor(this._DRI)].set_alpha(0.5)
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.Spelunky[39][floor(this._DRI)])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (54.5
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), 204
                )
                this._DT1 = str(CustomLists.Spelunky[40][floor(this._DRI)])
                this._DT1 = StringTools.replace(this._DT1, "{", str(floor(Bubbastuff("GiftPassiveBonus", this._DRI, 0))))
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Bubbastuff("GiftPassiveBonus", this._DRI, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                this._DL1 = []
                this._DL1.push(91)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index4 in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[index4]),
                        round(this._DN1 + 56.5
                          - graphics.font.getTextWidth(str(this._DL3[index4]))
                          / Engine.SCALE / 2), round(233
                          + 17 * index4)
                    )
                graphics.alpha = 1
        else:
            for index5 in range(floor(Bubbastuff("TotalUpgTypesAvailable", 0, 0))): # walks save.Number2Letter[0..floor(Bubbastuff("TotalUpgTypesAvailable", 0, 0)) - 1]
                this._DN1 = Bubbastuff("Xupg", index5, 0)
                this._DN2 = Bubbastuff("Yupg", index5, 0)
                graphics.setFont(getFont(739))
                graphics.drawString("|", round(this._DN1), round(this._DN2))
                if this._GenINFO[151] == index5:
                    graphics.drawString("?", round(this._DN1
                      + -1), round(this._DN2 + -1))
                if save.Bubba[0][0] < Bubbastuff("UpgCost", index5, 0):
                    graphics.drawString("J", round(this._DN1), round(this._DN2))
                graphics.drawString(
                    str(save.Number2Letter[index5]), round(this._DN1
                      + 5), round(this._DN2 + 19)
                )
                this._DN3 = Bubbastuff("RealLV", index5, 0)
                graphics.setFont(fontorealz("BubbaBonus", this._DN3))
                this._DT1 = str(CustomLists.BubbaUpg[index5][0])
                fontorealz("BubbaBonus", this._DN3).set_letterSpacing(-1)
                if len(this._DT1) >= 11:
                    fontorealz("BubbaBonus", this._DN3).set_letterSpacing(-1)
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (46 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(this._DN2
                      + 2)
                )
                fontorealz("BubbaBonus", this._DN3).set_letterSpacing(0)
                this._DT1 = "誠" + this._DN3
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (88 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE)), round(this._DN2
                      + 29)
                )
                this._DN3 = Bubbastuff("UpgCost", index5, 0)
                this._DT1 = if this._DN3 < 1000000
                    then str(CommaNotation(this._DN3))
                    else str(NotateNumber(this._DN3, "Big"))
                if save.Bubba[0][0] < this._DN3:
                    graphics.setFont(getFont(473))
                else:
                    graphics.setFont(getFont(591))
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (46 - (23
                      + graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE) / 2)), round(this._DN2
                      + 49)
                )
                graphics.drawString(
                    "蒂",
                    round(this._DN1 + (46 - (23
                      + graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE) / 2 + (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 3))), round(this._DN2
                      + 46)
                )
        if Bubbastuff("T_FeatureUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(109))
            this._DN1 = Bubbastuff("HappinessBonus", 0, 0)
            this._DT1 = if this._DN1 < 10 then "Multi:"
              + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
              + "x" else if this._DN1 < 100 then "Multi:"
              + floor(10 * this._DN1)
                / 10 + "x" else "Multi:" + NotateNumber(this._DN1, "Big") + "x"
            graphics.drawString(
                this._DT1,
                round(76 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                  / 2), 85
            )
            graphics.drawString(
                "蒂",
                round(
                    76 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE) / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 2
                ), 81
            )
        if Bubbastuff("T_FeatureUnlocked", 1, 0) == 1:
            graphics.setFont(getFont(739))
            this._DT1 = if this._GenINFO[151] == 100 then "I" else "H"
            graphics.drawString(this._DT1, 221, 22)
            graphics.drawString("!", 131, 22)
            for n in range(6): # walks save.Number2Letter[28..33]
                if save.Bubba[0][15 = Emulsified charisma] == round(n + 1):
                    graphics.drawString(
                        str(save.Number2Letter[round(28
                          + n)]), "149 212 226 212 146 131".split(" ")[n], "22 22 56 90 90 56".split(" ")[n]
                    )
            graphics.alpha = 0.5
            n = 255
            i = 189
            t = 59
            t = t << 16 | i << 8 | n
            graphics.fillColor = if t < 0 then t + 16777216 else t
            graphics.beginFillPolygon()
            for n in range(6):
                graphics.addPointToPolygon(
                    183
                    + 41 * Math.cos(0.01745329251994278
                      * (55 * n + 15 * ceil(n / 3) + 235))
                      * min(1, max(2, save.Bubba[3][n])
                      / 120), 59
                    + 41 * Math.sin(0.01745329251994278
                      * (55 * n + 15 * ceil(n / 3) + 235))
                      * min(1, max(2, save.Bubba[3][n])
                      / 120)
                )
            graphics.endDrawingPolygon()
            graphics.alpha = 1
            n = 255
            i = 248
            graphics.strokeColor = 148 << 16 | i << 8 | n
            graphics.strokeSize = 1
            graphics.beginDrawPolygon()
            for n in range(6):
                graphics.addPointToPolygon(
                    183
                    + 41 * Math.cos(0.01745329251994278
                      * (55 * n + 15 * ceil(n / 3) + 235))
                      * min(1, max(2, save.Bubba[3][n])
                      / 120), 59
                    + 41 * Math.sin(0.01745329251994278
                      * (55 * n + 15 * ceil(n / 3) + 235))
                      * min(1, max(2, save.Bubba[3][n])
                      / 120)
                )
            graphics.endDrawingPolygon()
            graphics.alpha = 1
        if Bubbastuff("T_FeatureUnlocked", 2, 0) == 1
            and save.Bubba[0][2 = Equipped gift 1] != 0:
            graphics.setFont(getFont(739))
            this._DT1 = if this._GenINFO[151] == 200 then "I" else "H"
            graphics.drawString(this._DT1, 319, 22)
        if Bubbastuff("T_FeatureUnlocked", 3, 0) == 1:
            graphics.setFont(getFont(109))
            this._DN1 = Bubbastuff("Dice_Multi", 0, 0)
            this._DT1 = if this._DN1 < 10 then "Multi:"
              + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
              + "x" else if this._DN1 < 100 then "Multi:"
              + floor(10 * this._DN1)
                / 10 + "x" else "Multi:" + NotateNumber(this._DN1, "Big") + "x"
            graphics.drawString(
                this._DT1,
                round(397 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                  / 2), 85
            )
            graphics.drawString(
                "蒂",
                round(
                    397 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                      / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 2
                ), 81
            )
        if Bubbastuff("T_FeatureUnlocked", 4, 0) == 1:
            for index6 in range(5):
                if save.Bubba[5][index6] > 0:
                    graphics.setFont(getFont(80))
                    this._DT1 = str(save.Bubba[5][index6])
                    graphics.drawString(
                        this._DT1,
                        round(461 + 21 * index6
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(61
                          + index6 % 2 * 10)
                    )
            graphics.setFont(getFont(109))
            this._DN1 = Bubbastuff("SmokeMeat_Multi", 0, 0)
            this._DT1 = if this._DN1 < 10 then "Multi:"
              + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
              + "x" else if this._DN1 < 100 then "Multi:"
              + floor(10 * this._DN1)
                / 10 + "x" else "Multi:" + NotateNumber(this._DN1, "Big") + "x"
            graphics.drawString(
                this._DT1,
                round(504 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                  / 2), 85
            )
            graphics.drawString(
                "蒂",
                round(
                    504 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                      / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 2
                ), 81
            )
        if Bubbastuff("T_FeatureUnlocked", 5, 0) == 1:
            for index7 in range(4):
                this._DN1 = save.Bubba[0][round(9 + index7)]
                if index7 == 0:
                    graphics.setFont(getFont(322))
                    this._DT1 = if this._DN1 > 9999
                        then "PENNY;" + CommaNotation(this._DN1)
                        else "PENNIES;" + CommaNotation(this._DN1)
                elif index7 == 1:
                    graphics.setFont(getFont(319))
                    this._DT1 = if this._DN1 > 9999
                        then "NIKEL;" + CommaNotation(this._DN1)
                        else "NICKELS;" + CommaNotation(this._DN1)
                elif index7 == 2:
                    graphics.setFont(getFont(323))
                    this._DT1 = if this._DN1 > 999
                        then "QUARTER;" + CommaNotation(this._DN1)
                        else "QUARTERS;" + CommaNotation(this._DN1)
                else:
                    graphics.setFont(getFont(324))
                    this._DT1 = "DOLLARS;" + CommaNotation(this._DN1)
                graphics.drawString(this._DT1, 561, round(24 + 14 * index7))
            graphics.setFont(getFont(109))
            this._DN1 = Bubbastuff("SpareCoins_Multi", 0, 0)
            this._DT1 = if this._DN1 < 10 then "Multi:"
              + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
              + "x" else if this._DN1 < 100 then "Multi:"
              + floor(10 * this._DN1)
                / 10 + "x" else "Multi:" + NotateNumber(this._DN1, "Big") + "x"
            graphics.drawString(
                this._DT1,
                round(611 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                  / 2), 85
            )
            graphics.drawString(
                "蒂",
                round(
                    611 - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                      / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 2
                ), 81
            )
        for n in range(8):
            this._DN1 = 0
            this._DN2 = round(33 + 160 * floor(n / 2))
            this._DN3 = round(413 + 24 * (n - 2 * floor(n / 2)))
            this._DT1 = str(CustomLists.Spelunky[32][n])
            if n > 0:
                this._DN1 = Bubbastuff("BubbaRoG_Bonuses", n, 0)
            if n == 0:
                this._DN1 = 60 * Bubbastuff("MeatsliceRate", 0, 0)
                this._DT1 = if this._DN1 < 1000000
                    then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN1)))
                    else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Big")))
            this._DT1 = if this._DN1 >= 100 then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN1))) else StringTools.replace(this._DT1, "{", str(round(10
              * this._DN1) / 10))
            if this._DN1 > 0:
                graphics.setFont(getFont(109))
                graphics.drawString(this._DT1, round(this._DN2
                  + 26), round(this._DN3 + 8))
            else:
                graphics.setFont(getFont(739))
                graphics.drawString("@", this._DN2, this._DN3)
        if this._GenINFO[151] != -1:
            graphics.setFont(getFont(739))
            graphics.drawString("]]]]]", 28, 413)
            if this._GenINFO[151] == 100:
                graphics.drawString("KLLLLLLLLLM", 58, 363)
                if save.Bubba[0][6] >= 1:
                    if save.Bubba[0][15 = Emulsified charisma] == save.Bubba[0][6]:
                        graphics.drawString(
                            "=",
                            round(28 + 106 * (save.Bubba[0][6] - 1)), 414
                        )
                    else:
                        graphics.drawString(
                            "N",
                            round(28 + 106 * (save.Bubba[0][6] - 1)), 414
                        )
                    graphics.setFont(getFont(472))
                    if save.Bubba[3][round(save.Bubba[0][6] - 1)] >= 120:
                        this._DT1 = "Your_selected_Attribute_("
                          + CustomLists.Spelunky[36][round(save.Bubba[0][6] - 1)]
                          + ")_is_MAX_LEVEL!"
                    else:
                        this._DT1 = "Your_selected_Attribute_("
                          + CustomLists.Spelunky[36][round(save.Bubba[0][6]
                          - 1)] + ")_will_level_up_in_"
                          + TimerDisplay(max(0, (Bubbastuff("CharismaTraitREQ", 0, 0)
                          - save.Bubba[0][8]) / Bubbastuff("CharismaTraitSPD", 0, 0)))
                    graphics.drawString(
                        this._DT1,
                        round(344 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 372
                    )
                else:
                    graphics.setFont(getFont(472))
                    this._DT1 = "Select_an_Attribute_below_to_start_leveling_up!"
                    graphics.drawString(
                        this._DT1,
                        round(344 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 372
                    )
                    graphics.drawString(
                        "脚", 71,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                    graphics.drawString(
                        "脚", 177,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                    graphics.drawString(
                        "脚", 283,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                    graphics.drawString(
                        "脚", 389,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                    graphics.drawString(
                        "脚", 495,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                    graphics.drawString(
                        "脚", 601,
                        round(388 + 4 * Trigg("sin", 0, 2))
                    )
                for index8 in range(6): # walks save.Number2Letter[41..46]
                    graphics.setFont(getFont(739))
                    this._DT1 = str(save.Number2Letter[round(41 + index8)])
                    if save.Bubba[0][15 = Emulsified charisma] == round(index8 + 1):
                        this._DT1 = str('}"></$'.split("")[index8])
                    graphics.drawString(
                        this._DT1,
                        round(49 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 106
                          * index8), 418
                    )
                    this._DN3 = save.Bubba[3][index8]
                    graphics.setFont(fontorealz("BubbaTraits", this._DN3))
                    this._DT1 = str(CustomLists.Spelunky[36][index8])
                    graphics.drawString(
                        this._DT1,
                        round(106 * index8 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 96), 415
                    )
                    graphics.setFont(getFont(80))
                    this._DT1 = "|temp" + round(this._DN3)
                    graphics.drawString(
                        this._DT1,
                        round(106 * index8 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 96), 432
                    )
                    graphics.setFont(getFont(109))
                    this._DT1 = str(CustomLists.Spelunky[35][index8])
                    this._DN1 = Bubbastuff("CharismaBonus", index8, 0)
                    this._DT1 = StringTools.replace(this._DT1, "{", str(round(this._DN1)))
                    this._DT1 = StringTools.replace(this._DT1, "}", StringTools.replace(str(NotateNumber(1 + this._DN1 / 100, "MultiplierInfo")), "#", ""))
                    this._DT1 = StringTools.replace(this._DT1, "$", str(floor(1000
                      * (1 - 1 / (1 + this._DN1 / 100)))
                      / 10))
                    graphics.drawString(
                        this._DT1,
                        round(106 * index8 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 83), 448
                    )
                    if index8 == 0:
                        graphics.drawString(
                            "蒂",
                            round(
                                106 * index8 - graphics.font.getTextWidth(StringTools.replace(this._DT1, "___", ""))
                                  / Engine.SCALE / 2
                                + graphics.font.getTextWidth(StringTools.replace(this._DT1, "___", ""))
                                  / Engine.SCALE + 72
                            ), 445
                        )
            elif this._GenINFO[151] == 200:
                if save.Bubba[0][3 = Equipped gift 2] != 0:
                    if Trigg("sin", 0, 0.5) > 0:
                        this._DN1 = 0
                    else:
                        this._DN1 = 1
                    graphics.alpha = min(100, 400 * abs(Trigg("sin", 0, 0.5))) / 100
                else:
                    this._DN1 = 0
                if save.Bubba[0][round(2 + this._DN1)] >= 1:
                    this._DN5 = round(save.Bubba[0][round(2 + this._DN1)] - 1)
                    this._DT2 = StringTools.replace(str(CustomLists.Spelunky[40][floor(this._DN5)]), "temp@_貴貯_@temp", ";")
                    this._DT2 = StringTools.replace(this._DT2, "{", str(floor(Bubbastuff("GiftPassiveBonus", this._DN5, 0))))
                    this._DT2 = StringTools.replace(
                        this._DT2, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Bubbastuff("GiftPassiveBonus", this._DN5, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    this._DT1 = str(CustomLists.Spelunky[39][floor(this._DN5)])
                    graphics.setFont(getFont(472))
                    graphics.drawString(
                        this._DT1,
                        round(345 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 416
                    )
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        str(this._DT2.split(";")[0]),
                        round(345 - graphics.font.getTextWidth(str(this._DT2.split(";")[0]))
                          / Engine.SCALE / 2), 433
                    )
                    graphics.drawString(
                        str(this._DT2.split(";")[1]),
                        round(345 - graphics.font.getTextWidth(str(this._DT2.split(";")[1]))
                          / Engine.SCALE / 2), 449
                    )
                graphics.alpha = 1
            else:
                graphics.drawString(
                    str(save.Number2Letter[floor(this._GenINFO[151])]), 64, 433
                )
                this._DN3 = Bubbastuff("RealLV", this._GenINFO[151], 0)
                graphics.setFont(fontorealz("BubbaBonus", this._DN3))
                fontorealz("BubbaBonus", this._DN3).set_letterSpacing(-1)
                this._DT1 = CustomLists.BubbaUpg[floor(this._GenINFO[151])][0]
                  + "temp(誠" + this._DN3 + ")"
                graphics.drawString(
                    this._DT1,
                    round(5 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 87), 415
                )
                fontorealz("BubbaBonus", this._DN3).set_letterSpacing(0)
                graphics.setFont(getFont(109))
                this._DT1 = str(CustomLists.BubbaUpg[floor(this._GenINFO[151])][7])
                if Bubbastuff("TotUpgBonus", this._GenINFO[151], 0) < 1000000:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(CommaNotation(Bubbastuff("TotUpgBonus", this._GenINFO[151], 0)))
                    )
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Bubbastuff("TotUpgBonus", this._GenINFO[151], 0), "Big"))
                    )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Bubbastuff("TotUpgBonus", this._GenINFO[151], 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                if this._GenINFO[151] == 4
                    or this._GenINFO[151] == 18
                    or this._GenINFO[151] == 26:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(floor(10000
                      * (1 - 1 / (1 + Bubbastuff("TotUpgBonus", this._GenINFO[151], 0) / 100)))
                      / 100))
                elif this._GenINFO[151] == 1:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(Bubbastuff("DailyPetting", 0, 0)))
                elif this._GenINFO[151] == 5:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * Bubbastuff("DailyPet_HappinessFromUpg", 0, 0))
                      / 100))
                if not (this._GenINFO[151] != 1 and this._GenINFO[151] != 12):
                    this._DT1 = StringTools.replace(
                        this._DT1, "~",
                        str(TimerDisplay(max(0, 3600 - save.Bubba[0][13])))
                    )
                if this._GenINFO[151] == 15:
                    this._DT1 = StringTools.replace(
                        this._DT1, "~",
                        str(TimerDisplay(save.Bubba[0][14]))
                    )
                this._DL1 = []
                this._DL1.push(485)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index9 in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[index9]),
                        round(413 - graphics.font.getTextWidth(str(this._DL3[index9]))
                          / Engine.SCALE / 2), round(432
                          + 16 * index9 - 8 * (len(this._DL3) - 1))
                    )
        if this._GenINFO[155] >= 0:
            this._UIinventory16[98].set_alpha(1)
            setYForImage(
                this._UIinventory16[98],
                round(9 + 65 * ceil(min(11, save.Bubba[1][8]) / 4))
            )
            if this._GenINFO[155] in (0, 1, 2, 4, 8):
                graphics.setFont(getFont(107))
            elif this._GenINFO[155] == 7 or this._GenINFO[155] == 10:
                graphics.setFont(getFont(74))
            elif this._GenINFO[155] == 5:
                graphics.setFont(getFont(108))
            elif this._GenINFO[155] == 3 or this._GenINFO[155] == 9:
                graphics.setFont(getFont(360))
            else:
                graphics.setFont(getFont(251))
            this._DT1 = str(CustomLists.Spelunky[42][floor(this._GenINFO[155])])
            graphics.drawString(
                this._DT1,
                round(818 + -graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2),
                round(16 + 65 * ceil(min(11, save.Bubba[1][8]) / 4))
            )
            this._DT1 = str(CustomLists.Spelunky[38][floor(this._GenINFO[155])])
            if this._GenINFO[155] == 0:
                this._DN1 = 1 + Bubbastuff("MegafleshOwned", 0, 0)
                    * Bubbastuff("TotalQTYofLVs", 0, 0) / 100
                this._DT1 = if this._DN1 < 100
                    then StringTools.replace(this._DT1, "$", StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", ""))
                    else StringTools.replace(this._DT1, "$", str(CommaNotation(this._DN1)))
            elif this._GenINFO[155] == 11:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    StringTools.replace(
                        str(NotateNumber(2 + (save.Bubba[1][8] - 12)
                          / 5, "MultiplierInfo")), "#", ""
                    )
                )
            this._DL1 = []
            this._DL1.push(240)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            graphics.setFont(this._Fonto)
            for index10 in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[index10]),
                    round(818 - graphics.font.getTextWidth(str(this._DL3[index10]))
                      / Engine.SCALE / 2),
                    round(round(48 + 65 * ceil(min(11, save.Bubba[1][8]) / 4))
                      + 15 * index10 - 8 * (len(this._DL3) - 1))
                )
        else:
            this._UIinventory16[98].set_alpha(0)
```

**Uses:** `AdjustImgInst`, `Bubbastuff`, `CommaNotation`, `Gallery`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `NotateNumber`, `TimerDisplay`, `Trigg`, `addPointToPolygon`, `beginDrawPolygon`, `beginFillPolygon`, `drawString`, `endDrawingPolygon`, `fontorealz`, `getTextWidth`, `get_scaleX`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `Bubba`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `InventoryOrder`, `ItemDefinitionsGET`, `MenuType2`, `Number2Letter`, `Spelunk`  

### _event_2

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ArcaneUpg[*]`, `ArcaneUpg[*][0]`, `ArcaneUpg[*][3]`, `ArcaneUpg[*][4]`, `ArcaneUpg[*][6]`, `ArcaneUpg[*][9]`, `MapAFKtarget[*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[42][0] >= 1
        and (save.MenuType2 == 0 or save.MenuType2 == 5 or save.MenuType2 == 2 or save.MenuType2 >= 8 and save.MenuType2 <= 13)
        and save.MenuType != 4:
        graphics.setFont(getFont(101))
        graphics.alpha = 1
        this._DN1 = 829 - 709 * (1 - this._GenINFO[42][5]
          / max(1, this._GenINFO[42][6]))
        if this._DN1 < 139:
            graphics.alpha = max(0, min(100, 10 * (10 - (139 - this._DN1)))) / 100
        elif this._DN1 > 799:
            graphics.alpha = max(0, min(100, 10 * (10 - (this._DN1 - 799)))) / 100
        if this._GenINFO[42][30] == 0:
            graphics.drawString("K", round(this._DN1), 24)
        graphics.alpha = 100 * this._GenINFO[42][7].get_alpha() / 100
        graphics.setFont(getFont(75))
        this._DN1 = this._GenINFO[42][3]
        if this._DN1 >= 10:
            this._DT1 = "Time_Left:" + floor(this._DN1)
        elif this._DN1 >= 3:
            this._DT1 = "Time_Left:" + floor(10 * this._DN1) / 10
            if "." not in this._DT1:
                this._DT1 += ".0"
        else:
            this._DT1 = "Time_Left:" + ceil(100 * this._DN1) / 100
            if "." not in this._DT1:
                this._DT1 += ".0"
            while len(this._DT1) < 14:
                this._DT1 += "0"
        graphics.drawString(
            this._DT1,
            round(813 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 4
        )
        graphics.setFont(getFont(352))
        this._DN1 = this._GenINFO[42][5]
        n = save.MonsterDefinitionsGET
        this._DT1 = "Arcane_" + n[str(CustomLists.MapAFKtarget[floor(save.CurrentMap)])].Name
          + "_Kills_needed:" + max(0, floor(this._DN1))
        graphics.drawString(this._DT1, 133, 4)
        graphics.alpha = 1
    if save.MenuType2 == 81:
        this._DL1 = "募勝務攻棄敗".split("")
        this._DL2 = "101 185 269 595 679 763".split(" ")
        this._DL3 = "-1 0 -1 -1 0 0".split(" ")
        for i in range(6): # walks save.OptionsListAccount[388..393]
            if save.OptionsListAccount[round(388 + i)] >= 0.0001:
                graphics.setFont(getFont(244))
                getFont(244).set_letterSpacing(-1)
                this._DT1 = str(NotateNumber(save.OptionsListAccount[round(388
                  + i)], "Big"))
                if save.OptionsListAccount[round(388 + i)] < 100000:
                    this._DT1 = str(CommaNotation(floor(save.OptionsListAccount[round(388 + i)])))
                this._DN1 = this._DL2[i] - (graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE + 22) / 2
                graphics.drawString(this._DT1, round(84
                  * i + 242 * floor((97 + i) / 100)
                  + 226), 25)
                getFont(244).set_letterSpacing(0)
                graphics.setFont(getFont(650))
                graphics.drawString(str(this._DL1[i]), round(round(84
                  * i + 242 * floor((97 + i) / 100)
                  + 197)), round(18 + this._DL3[i]))
        graphics.setFont(getFont(650))
        graphics.drawString("敵", 918, round(max(50, this._GenINFO[27] - -48)))
        if ArcaneType("ArcaneUpgUNLOCKED", 0, 0) != this._GenINFO[36]:
            this._GenINFO[29] = -1
        this._GenINFO[36] = ArcaneType("ArcaneUpgUNLOCKED", 0, 0)
        t = 0
        while t < 8:
            i = t
            t += 1
            if i + this._GenINFO[28] < this._GenINFO[36]:
                ArcaneUpg_entry = CustomLists.ArcaneUpg[round(i + this._GenINFO[28])][3]
                if save.Arcane[39] >= 1
                    and ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 999) == 69.42:
                    graphics.setFont(getFont(101))
                    graphics.drawString("L", 209, round(53 + 51 * i))
                this._DL2 = CustomLists.ArcaneUpg[round(i + this._GenINFO[28])]
                graphics.setFont(getFont(472))
                this._DT1 = str(this._DL2[0])
                graphics.drawString(this._DT1, 261, round(60 + 51 * i))
                if not (round(i + this._GenINFO[28]) != 5
                    and round(i + this._GenINFO[28]) != 23):
                    graphics.setFont(getFont(101))
                    if save.OptionsListAccount[round(598 + ["5", "23"].indexOf(str(round(i + this._GenINFO[28]))))] == 0:
                        this._DT1 = "M"
                    else:
                        this._DT1 = "N"
                    graphics.drawString(this._DT1, 373, round(51 * i + 56))
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL2[9])
                if ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0) < 1000000000:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(CommaNotation(ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0)))
                    )
                    if ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0) < 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            StringTools.replace(
                                str(NotateNumber(1 + ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0)
                                  / 100, "MultiplierInfo")), "#", ""
                            )
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            str(CommaNotation(floor(1
                              + ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0)
                              / 100)))
                        )
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0), "Big"))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(NotateNumber(1 + ArcaneType("ArcaneUpgBonus", round(i + this._GenINFO[28]), 0)
                          / 100, "Big"))
                    )
                if round(i + this._GenINFO[28]) == 3:
                    if ArcaneType("PrismaBubDropChance", 0, 0) > 0:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(1 / ArcaneType("PrismaBubDropChance", 0, 0), "Big"))
                        )
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(NotateNumber(10000, "Big")))
                if round(i + this._GenINFO[28]) == 7:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(ArcaneType("TenteyeclePCT", 0, 0))))
                if round(i + this._GenINFO[28]) == 13:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(ArcaneType("CrystalChargeReq", 0, 0))))
                if round(i + this._GenINFO[28]) == 40:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (1.1 + ArcaneType("ArcaneUpgBonus", 40, 0) / 100))
                      / 100))
                if round(i + this._GenINFO[28]) == 45:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * (2 + ArcaneType("ArcaneUpgBonus", 45, 0) / 100))
                      / 100))
                if round(i + this._GenINFO[28]) == 58:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * ArcaneType("ArcaneUpgBonus", 58, 0))
                      / 100))
                graphics.drawString(this._DT1, 261, round(82 + 51 * i))
                this._DN3 = 0
                graphics.setFont(getFont(472))
                this._DN1 = save.Arcane[round(i + this._GenINFO[28])]
                if this._DL2[4] < 999:
                    if this._DN1 >= this._DL2[4]:
                        graphics.setFont(getFont(324))
                        this._DT1 = "MAX_LV"
                        this._DN3 = 11
                    else:
                        this._DT1 = "Lv@" + this._DN1 + "/" + this._DL2[4]
                else:
                    this._DT1 = "LV@" + this._DN1
                graphics.drawString(
                    this._DT1,
                    round(751 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(58
                      + this._DN3 + 51 * i)
                )
                if this._DN3 == 0:
                    this._DN1 = save.OptionsListAccount[round(388 + ArcaneUpg_entry)]
                    this._DN2 = ArcaneType("ArcaneUpgCost", round(i
                      + this._GenINFO[28]), 0)
                    graphics.setFont(getFont(109))
                    if this._DN1 < this._DN2:
                        graphics.setFont(getFont(315))
                    this._DT1 = NotateNumber(this._DN1, "Big")
                      + ("/" + NotateNumber(this._DN2, "Big"))
                    this._DN3 = 746 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 22) / 2
                    graphics.drawString(this._DT1, round(this._DN3
                      + 22), round(81 + 51 * i))
                    graphics.setFont(getFont(650))
                    graphics.drawString(str(this._DL1[floor(this._DL2[3])]), round(this._DN3
                      - 8), round(71 + 51 * i))
                    graphics.setFont(getFont(650))
                    if this._DN1 < this._DN2
                        or isMouseDown()
                        and IsXYmouseWithinBounds(800, 900, round(56 + 51 * i), round(93 + 51 * i)) == 1:
                        this._DT1 = "構"
                        if isMouseDown()
                            and IsXYmouseWithinBounds(800, 900, round(56 + 51 * i), round(93 + 51 * i)) == 1:
                            this._GenINFO[33] -= 1
                        if this._DN1 >= this._DN2
                            and this._GenINFO[33] < 0
                            and save.Arcane[round(i + this._GenINFO[28])] < CustomLists.ArcaneUpg[round(i + this._GenINFO[28])][4]:
                            save.OptionsListAccount[floor(388
                              + ArcaneUpg_entry)] = save.OptionsListAccount[round(388
                              + ArcaneUpg_entry)] - ArcaneType("ArcaneUpgCost", round(i
                              + this._GenINFO[28]), 0)
                            save.Arcane[round(i + this._GenINFO[28])] = round(save.Arcane[round(i
                              + this._GenINFO[28])]
                              + 1)
                            if save.OptionsListAccount[floor(388 + ArcaneUpg_entry)] < 0.1:
                                save.OptionsListAccount[floor(388
                                  + ArcaneUpg_entry)] = 0.1
                            n = cache.DNSM
                            if cache.DNSM.ArcaneTotLV is set:
                                n = cache.DNSM
                                if cache.DNSM.ArcaneTotLV is set:
                                    deleten.ArcaneTotLV
                            this._GenINFO[32] = round(max(3, this._GenINFO[32] / 1.16))
                            this._GenINFO[33] = this._GenINFO[32]
                    else:
                        this._DT1 = "槌"
                    if save.Arcane[round(i + this._GenINFO[28])] >= CustomLists.ArcaneUpg[round(i + this._GenINFO[28])][4]:
                        this._DT1 = "構"
                    graphics.drawString(this._DT1, 806, round(56 + 51 * i))
            else:
                graphics.setFont(getFont(472))
                this._DN1 = CustomLists.ArcaneUpg[round(i + this._GenINFO[28])][6]
                  - ArcaneType("ArcaneUpgTotal", 0, 0)
                this._DT1 = "Just_" + this._DN1 + "_more_upgrade_needed..."
                graphics.drawString(
                    this._DT1,
                    round(596 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(69
                      + 51 * i)
                )
        graphics.setFont(getFont(33))
        this._DL2 = "66 107 93 95 78 70 108".split(" ")
        t = 0
        while t < 7:
            i = t
            t += 1
            if i == 0:
                this._DT1 = str(NotateNumber(ArcaneType("Arcane_DMG", 0, 0), "Big"))
                if ArcaneType("Arcane_DMG", 0, 0) > save.OptionsListAccount[446]:
                    save.OptionsListAccount[446] = ArcaneType("Arcane_DMG", 0, 0)
            elif i == 1:
                this._DT1 = floor(100 + ArcaneType("Arcane_AttackSpdPCT", 0, 0)) + "%"
            elif i == 2:
                this._DT1 = floor(10 * ArcaneType("Arcane_CRITPCT", 0, 0)) / 10 + "%"
            elif i == 3:
                this._DT1 = str(NotateNumber(ArcaneType("Arcane_CRITDMG", 0, 0), "MultiplierInfo"))
            elif i == 4:
                this._DT1 = str(NotateNumber(ArcaneType("Arcane_ACC", 0, 0), "Big"))
            elif i == 5:
                this._DT1 = str(NotateNumber(ArcaneType("Arcane_DEF", 0, 0), "Big"))
            elif i == 6:
                this._DT1 = str(NotateNumber(ArcaneType("ExtraTachyon", 0, 0), "MultiplierInfo"))
            graphics.drawString(this._DT1, round(6 + this._DL2[i]), round(39 + 17 * i))
        this._DT1 = "none"
        graphics.setFont(getFont(109))
        if this._GenINFO[34] == 0:
            this._DT1 = "Enter_Arcanist_Form_to_collect_Tachyons_from_monsters!_Defeat_Arcane_Monsters_spawned_by_your_Crystal_Talent_within_the_timer_to_unlock_the_next_map._If_you_run_out_of_time,_arcane_mobs_will_despawn_and_your_crystal_will_lose_its_charge."
        elif this._GenINFO[34] == 3:
            this._DT1 = "This_chance_goes_down_with_each_Prisma_Bubble_you_get._Also,_drop_chance_increases_based_on_your_current_World._@___@_You_have_found_"
              + round(save.OptionsListAccount[395 = Prisma bubbles found] + this._GenINFO[43])
              + "_Prisma_bubbles_so_far!temp@___@_Your_Prisma_Bubbles_currently_give_"
              + StringTools.replace(str(NotateNumber(max(1, ArcaneType("PrismaBonusMult", 0, 0)), "MultiplierInfo")), "#", "")
              + "x_higher_Bonuses!"
        elif this._GenINFO[34] == 5:
            this._DT1 = "Quality_is_a_rough_idea_of_how_powerful_a_weapon_is._Only_the_stats_themselves_matter._@_Every_Weapon_Power_gives_a_1.04x_DMG_multi_stack._@_Mobs_will_only_drop_up_to_100_Arcanist_weapons_a_day._@_Only_"
              + round(100 - save.OptionsListAccount[396])
              + "_more_Weapon_drops_today!"
        elif this._GenINFO[34] == 10:
            this._DT1 = "You_have_to_be_in_Arcanist_Form,_duh..."
        elif this._GenINFO[34] == 18:
            this._DT1 = "2x_Quantity_just_means_that_if_a_monster_drops_3_statues,_you'll_get_6_instead!_This_also_affects_Statues_dropped_from_AFK_gains."
        elif this._GenINFO[34] == 23:
            this._DT1 = "Quality_is_a_rough_idea_of_how_powerful_a_ring_is._Only_the_stats_themselves_matter._@_Mobs_will_only_drop_up_to_100_Arcanist_rings_a_day._@_Only_"
              + round(100 - save.OptionsListAccount[397])
              + "_more_Ring_drops_today!"
        elif this._GenINFO[34] == 30:
            this._DT1 = "2x_Quantity_just_means_that_if_a_monster_drops_17_golden_food,_you'll_get_34_instead!_This_also_affects_Gold_Food_dropped_from_AFK_gains."
        elif this._GenINFO[34] == 49:
            this._DT1 = "'Upgrades'_here_means_Tesseract_Upgrades,_as_you_might_have_assumed..."
        elif this._GenINFO[34] == 51:
            this._DT1 = "For_example,_if_your_normal_Drop_Rate_is_20x,_and_this_upgrade_is_25%,_it_would_give_you_5x_Prisma_drop_chance!"
        elif this._GenINFO[34] == 54:
            this._DT1 = "Endless_mode_is_accessed_in_the_Top_Right_of_the_Summoner's_Table"
        elif this._GenINFO[34] == 58:
            this._DT1 = "Higher_than_what,_you_ask?_Well,_higher_than_the_amount_shown_in_the_Overwhelming_Energy_talent."
        if "none" != this._DT1:
            this._DL1 = []
            this._DL1.push(140)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            for index in range(len(this._DL3)):
                graphics.drawString(str(this._DL3[index]), 14, round(197 + 16 * index))
```

**Uses:** `ArcaneType`, `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `drawString`, `getTextWidth`, `get_alpha`, `indexOf`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `split`  
**Reads:** `Arcane`, `CurrentMap`, `CustomLists`, `DNSM`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _event_3

**Tables:** `ArcaneUpg[*][0]`, `ArcaneUpg[*][3]`, `ArcaneUpg[*][4]`, `TalentOrder[*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 81:
        if IsXYmouseWithinBounds(0, 173, 0, 540) == 1 and this._GenINFO[30] != 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        else:
            for index in range(8):
                ArcaneUpg_entry = CustomLists.ArcaneUpg[round(index
                  + this._GenINFO[28])][3]
                if index + this._GenINFO[28] < ArcaneType("ArcaneUpgUNLOCKED", 0, 0)
                    and save.OptionsListAccount[round(388 + ArcaneUpg_entry)] >= ArcaneType("ArcaneUpgCost", round(index + this._GenINFO[28]), 0)
                    and save.Arcane[round(index + this._GenINFO[28])] < CustomLists.ArcaneUpg[round(index + this._GenINFO[28])][4]
                    and IsXYmouseWithinBounds(800, 900, round(56 + 51 * index), round(93 + 51 * index)) == 1:
                    save.OptionsListAccount[floor(388
                      + ArcaneUpg_entry)] = save.OptionsListAccount[round(388
                      + ArcaneUpg_entry)] - ArcaneType("ArcaneUpgCost", round(index
                      + this._GenINFO[28]), 0)
                    save.Arcane[round(index
                      + this._GenINFO[28])] = round(save.Arcane[round(index
                      + this._GenINFO[28])] + 1)
                    save.OptionsListAccount[480] += 1
                    if save.OptionsListAccount[floor(388 + ArcaneUpg_entry)] < 0.1:
                        save.OptionsListAccount[floor(388 + ArcaneUpg_entry)] = 0.1
                    s = cache.DNSM
                    if cache.DNSM.ArcaneTotLV is set:
                        s = cache.DNSM
                        if cache.DNSM.ArcaneTotLV is set:
                            deletes.ArcaneTotLV
                elif index + this._GenINFO[28] < ArcaneType("ArcaneUpgUNLOCKED", 0, 0)
                    and IsXYmouseWithinBounds(212, 720, round(53 + 51 * index), round(78 + 51 * index)) == 1:
                    if "製" in str(CustomLists.ArcaneUpg[round(index + this._GenINFO[28])][0]):
                        if this._GenINFO[34] == round(index + this._GenINFO[28]):
                            this._GenINFO[34] = -1
                        else:
                            this._GenINFO[34] = round(index + this._GenINFO[28])
                    else:
                        this._GenINFO[34] = -1
                if not (index + this._GenINFO[28] != 5
                    and index + this._GenINFO[28] != 23
                    or IsXYmouseWithinBounds(365, 470, round(50 + 51 * index), round(85 + 51 * index)) != 1):
                    if save.OptionsListAccount[round(598 + ["5", "23"].indexOf(str(round(index + this._GenINFO[28]))))] == 0:
                        save.OptionsListAccount[round(598
                          + ["5", "23"].indexOf(str(round(index + this._GenINFO[28]))))] = 1
                    else:
                        save.OptionsListAccount[round(598
                          + ["5", "23"].indexOf(str(round(index + this._GenINFO[28]))))] = 0
            this._GenINFO[30] = 0
            this._GenINFO[32] = 33
            this._GenINFO[33] = 33
    if save.MenuType2 == 80:
        if IsXYmouseWithinBounds(270, 790, 42, 430) == 0:
            runLater(40, this.actor):
                save.MenuType2 = 0
        elif IsXYmouseWithinBounds(672, 772, 376, 416) == 1:
            if this._GenINFO[26] == 0:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 10
                save.DummyText = str(DialogueETC("Lava_Flame2", "I_literally_just_watched_you_NOT_read_the_rules._They're_REALLY_important!_Read_them,_then_press_Accept.", getScreenX()
                  + 20, getScreenY() + 90))
            else:
                save.MenuType2 = 0
                save.OptionsListAccount[387] = 1
                save.CharacterClass = 19
                for i in range(15):
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (ReturnClasses(save.CharacterClass)[0]
                      - 1))])] = max(save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (ReturnClasses(save.CharacterClass)[0] - 1))])], 100)
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                save.CharacterClass = 21
                for i in range(15):
                    save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(10, save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                save.CharacterClass = 25
                for i in range(15):
                    save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(50, save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                save.CharacterClass = 29
                for i in range(15):
                    save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(50, save.SkillLevels[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                    save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass
                      - 1))])] = max(100, save.SkillLevelsMAX[floor(CustomLists.TalentOrder[floor(i
                      + 15 * (save.CharacterClass - 1))])])
                save.AttackLoadout[0][0] = 420
                save.AttackLoadout[0][1] = 421
                save.AttackLoadout[0][2] = 270
                save.AttackLoadout[0][3] = 315
                save.AttackLoadout[0][4] = 423
                save.AttackLoadout[0][5] = 273
                save.TalPresetATTACKS[0][0] = save.AttackLoadout[0][0]
                save.TalPresetATTACKS[0][1] = save.AttackLoadout[0][1]
                save.TalPresetATTACKS[0][2] = save.AttackLoadout[0][2]
                save.TalPresetATTACKS[0][3] = save.AttackLoadout[0][3]
                save.TalPresetATTACKS[0][4] = save.AttackLoadout[0][4]
                save.TalPresetATTACKS[0][5] = save.AttackLoadout[0][5]
                save.OptionsListAccount[129] = 1
                save.OptionsListAccount[130] = 1
                this._DT1 = str(CastAttackofID1(420))
    if save.MenuType2 == 79:
        if IsXYmouseWithinBounds(250, 715, 0, 540) == 0:
            runLater(40, this.actor):
                save.MenuType2 = 0
        elif IsXYmouseWithinBounds(420, 531, 287, 326) == 1
            and save.OptionsListAccount[380] == 0
            and GetSetBonus("N", "PermaUnlockAfford", 0, 0) == 1:
            save.OptionsListAccount[380] = 1
    if save.MenuType2 == 78 and isTransitioning() != 1:
        if IsXYmouseWithinBounds(20, 75, 420, 471) == 1
            and save.OptionsListAccount[369 = Emperor kills] > 0:
            if this._GenINFO[25] == 1
                and save.OptionsListAccount[369 = Emperor kills] > 0:
                save.OptionsListAccount[369 = Emperor kills] = round(save.OptionsListAccount[369 = Emperor kills]
                  - 1)
                this._GenINFO[25] = 0
                this._DN1 = Thingies("EmperorBon", -1, 0)
            else:
                this._GenINFO[25] = 1
        else:
            this._GenINFO[25] = 0
            if IsXYmouseWithinBounds(123, 322, 414, 462) == 1
                and save.OptionsListAccount[370] < 1
                and Windwalker("CompassTempest", 0, 0) == 0:
                e = GameModel.get().scenes[136].getID()
                r = 0
                s = 0
                i = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                temp = createFadeOut(1.5, i << 16 | s << 8 | r)
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                switchScene(
                    e, temp,
                    createFadeIn(0.7, i << 16 | s << 8 | r)
                )
                save.OptionsListAccount[370] = round(save.OptionsListAccount[370] + 1)
            if IsXYmouseWithinBounds(440, 960, 0, 540) == 1:
                runLater(40, this.actor):
                    save.MenuType2 = 0
    if save.MenuType2 == 77:
        if IsXYmouseWithinBounds(31, 71, 13, 57) == 1:
            this._GenINFO[22] = min(this._GenINFO[24], max(0, round(this._GenINFO[22]
              + -1)))
        elif IsXYmouseWithinBounds(73, 114, 13, 57) == 1:
            this._GenINFO[22] = min(this._GenINFO[24], max(0, round(this._GenINFO[22]
              + 1)))
        if IsXYmouseWithinBounds(865, 960, 0, 70) == 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
    if save.MenuType2 == 76:
        this._GenINFO[4][0] += this._GenINFO[5][0]
        this._GenINFO[4][1] += this._GenINFO[5][1]
        if this._GenINFO[4][0] < -3000:
            this._GenINFO[4][0] = -3000
        if this._GenINFO[4][1] < -1380:
            this._GenINFO[4][1] = -1380
        if this._GenINFO[4][0] > 900:
            this._GenINFO[4][0] = 900
        if this._GenINFO[4][1] > 490:
            this._GenINFO[4][1] = 490
        this._GenINFO[5][0] = 0
        this._GenINFO[5][1] = 0
        if IsXYmouseWithinBounds(175, 905, 0, 540) == 0:
            if this._GenINFO[3] == 0:
                runLater(40, this.actor):
                    save.MenuType2 = 0
        else:
            this._DN4 = 0
            if this._GenINFO[0] >= 0:
                this._DN1 = this._UIinventory16[3][floor(this._GenINFO[0])].get_x()
                  / Engine.SCALE + (31 * this._GenINFO[1] - -5)
                if this._DN1 > 573:
                    this._DN1 = this._UIinventory16[3][floor(this._GenINFO[0])].get_x()
                      / Engine.SCALE + (31 * (1 - this._GenINFO[1]) - 355)
                this._DN2 = min(300, max(43, this._UIinventory16[3][floor(this._GenINFO[0])].get_y()
                  / Engine.SCALE - 82))
                if IsXYmouseWithinBounds(this._DN1, this._DN1 + 319, this._DN2, this._DN2 + 164) == 1:
                    this._DN4 = 1
            if this._DN4 == 1:
                if IsXYmouseWithinBounds(this._DN1 + 200, this._DN1 + 312, this._DN2 + 110, this._DN2 + 160) == 1:
                    this._TRIGGEREDtext = "b"
                    this._customEvent_Compass()
                    this._TRIGGEREDtext = "a"
                    this._customEvent_Compass()
                if Windwalker("CompassBonus", 171, 0) >= 0.01
                    and IsXYmouseWithinBounds(this._DN1 + 220, this._DN1 + 310, this._DN2, this._DN2 + 40) == 1
                    and (this._GenINFO[0] == 3 or this._GenINFO[0] == 12 or this._GenINFO[0] == 4):
                    if save.OptionsListAccount[round(398 + ["3", "12", "4"].indexOf(str(this._GenINFO[0])))] == 0:
                        save.OptionsListAccount[round(398
                          + ["3", "12", "4"].indexOf(str(this._GenINFO[0])))] = 1
                    else:
                        save.OptionsListAccount[round(398
                          + ["3", "12", "4"].indexOf(str(this._GenINFO[0])))] = 0
            elif this._GenINFO[3] == 1:
                if IsXYmouseWithinBounds(864, 902, 0, 32) == 1:
                    runLater(40, this.actor):
                        save.MenuType2 = 0
                else:
                    this._DN5 = this._GenINFO[0]
                    this._GenINFO[0] = -1
                    for index2 in range(len(this._UIinventory16[3])):
                        this._DN1 = 28 + max(185
                          + -28 * (1 - this._GenINFO[1]), min(835
                          + 28 * (1 - this._GenINFO[1]), Windwalker("CompassUpgXY", index2, 0)))
                        this._DN2 = 28 + max(44
                          + -28 * (1 - this._GenINFO[1]), min(407
                          + 28 * (1 - this._GenINFO[1]), Windwalker("CompassUpgXY", index2, 1)))
                        if IsXYmouseWithinBounds(this._DN1 + -33 * this._GenINFO[1], this._DN1 + 33 * this._GenINFO[1], this._DN2 + -33 * this._GenINFO[1], this._DN2 + 33 * this._GenINFO[1]) == 1
                            and this._UIinventory16[3][index2].get_alpha() > 0.1:
                            this._GenINFO[0] = if index2 == this._DN5 then -1 else index2
                            break
        this._GenINFO[3] = 0
    if Windwalker("CompassTempest", 0, 0) == 1:
        if MovementBlocker() == 1 and this._GenINFO[13] == 1:
            e = 0
            s = getActorsOfType(getActorType(47))
            while e < len(s):
                r = s[e]
                e += 1
                if null != r
                    and not r.dead
                    and not r.recycled
                    and r.ActorEvents_47._isEtcPortal == 0
                    and r.ActorEvents_47._PortalID >= 0
                    and Windwalker("CanWeEnterPortal", save.CurrentMap, r.ActorEvents_47._PortalID) == 0
                    and IsXYmouseWithinBounds(r.getX() - getScreenX(), r.getX() + (50 - getScreenX()), r.getY() - getScreenY(), r.getY() + (75 - getScreenY())) == 1
                    and save.OptionsListAccount[round(357 + Windwalker("PortalCostType", save.CurrentMap, r.ActorEvents_47._PortalID))] >= Windwalker("PortalCostQTY", save.CurrentMap, r.ActorEvents_47._PortalID)
                    and save.CurrentMap + ("temp" + r.ActorEvents_47._PortalID) not in save.Compass[2]:
                    save.BlockMovement = 2
                    save.OptionsListAccount[round(357
                      + Windwalker("PortalCostType", save.CurrentMap, r.ActorEvents_47._PortalID))] -= Windwalker("PortalCostQTY", save.CurrentMap, r.ActorEvents_47._PortalID)
                    save.Compass[2].push(save.CurrentMap
                      + ("temp" + r.ActorEvents_47._PortalID))
                    r.growTo(0, 0, 0, Easing.linear)
                    if r.ActorEvents_47._FlipPortal == 1:
                        r.growTo(-1, 1, 2, Easing.elasticOut)
                    else:
                        r.growTo(1, 1, 2, Easing.elasticOut)
                    for index3 in range(len(this._GenINFO[11])):
                        removeImage(this._GenINFO[11][index3])
                    this._GenINFO[11] = []
                    for temp in range(30):
                        this._GenINFO[11].push(addImgInst("TempestSpark"
                          + floor(save.CurrentMap / 50)
                          + ".png"))
                        this._DN1 = randomInt(0, 359)
                        this._DN2 = 20 * randomInt(1, 5)
                        this._DN3 = randomInt(20, 140)
                        attachImageToActor(
                            this._GenINFO[11][temp],
                            save.OriginPixelActor[6],
                            floor(r.getXCenter() - 10),
                            floor(r.getYCenter()), 1
                        )
                        GrowImgInstREAL(this._GenINFO[11][temp], this._DN2, this._DN2, 0.01, "none")
                        moveImageBy(
                            this._GenINFO[11][temp], this._DN3
                            * Math.cos(0.01745329251994278 * this._DN1), this._DN3
                            * Math.sin(0.01745329251994278
                              * this._DN1), 1.5, Easing.quadOut
                        )
                        fadeImageTo(this._GenINFO[11][temp], 0, randomFloatBetween(1, 2), Easing.quadIn)
        this._GenINFO[13] = 0
        this._GenINFO[12] = -1
```

**Uses:** `ArcaneType`, `CastAttackofID1`, `DialogueETC`, `GetSetBonus`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `MovementBlocker`, `ReturnClasses`, `Thingies`, `Windwalker`, `_customEvent_Compass`, `addImgInst`, `getID`, `getX`, `getXCenter`, `getY`, `getYCenter`, `get_alpha`, `get_x`, `get_y`, `growTo`, `indexOf`, `push`  
**Reads:** `Arcane`, `AttackLoadout`, `BlockMovement`, `CharacterClass`, `Compass`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyText`, `DummyText3`, `MenuType2`, `OptionsListAccount`, `OriginPixelActor`, `SkillLevels`, `SkillLevelsMAX`, `TalPresetATTACKS`  

### _event_4

**Inputs:** `e`

**Tables:** `SpelunkRocks[*]`, `SpelunkRocks[*][*][0]`, `Spelunky[10][*]`, `Spelunky[11][0]`, `Spelunky[12][*]`

```python
if this.wrapper.enabled and save.MenuType2 == 82 and this._GenINFO[49] == -1:
    if this._GenINFO[75] == 0:
        e = 0
        this._DN1 = 0
        n = len(this._GenINFO[47])
        while e < n:
            s = e++
            this._DRI = round(s - this._DN1)
            if this._GenINFO[47][floor(this._DRI)][5] <= 0:
                this._DN2 = getOrderForImage(this._GenINFO[47][floor(this._DRI)][1])
                for temp in range(2):
                    this._DL2 = []
                    this._DL2.push(0)
                    this._DL2.push(addImgInst("WhiteC.png"))
                    this._DL2.push(150)
                    this._DL2.push(0)
                    this._GenINFO[76].push(this._DL2)
                    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                    this._DN5 = randomInt(720, 1799)
                    attachImageToActor(
                        this._DL2[1], this.actor,
                        floor(
                            Math.cos(0.01745329251994278 * this._DN5)
                              * randomInt(4, 6) - 12
                            + Spelunk("GridCoord", 0, this._GenINFO[47][floor(this._DRI)][6])
                        ),
                        floor(
                            -12 - this._GenINFO[47][floor(this._DRI)][1].get_height()
                              / Engine.SCALE / 5
                            + Math.sin(0.01745329251994278 * this._DN5)
                              * randomInt(4, 6)
                            + Spelunk("GridCoord", 1, this._GenINFO[47][floor(this._DRI)][6])
                        ), 1
                    )
                    moveImageBy(
                        this._DL2[1], 4
                        * Math.cos(0.01745329251994278 * this._DN5)
                          * ceil(this._DN5 / 360), 4
                        * Math.sin(0.01745329251994278
                          * this._DN5) * ceil(this._DN5
                          / 360), randomFloatBetween(0.4, 0.5), Easing.linear
                    )
                    setOrderForImage(this._DL2[1], floor(this._DN2))
                    this._DN5 = randomInt(1, 5)
                    AdjustImgInst("width", this._DL2[1], 8 * this._DN5)
                    AdjustImgInst("height", this._DL2[1], 8 * this._DN5)
                    GrowImgInstREAL(this._DL2[1], 0, 0, 0.4, "Normal In")
                this._DL1 = []
                if randomFloat() < Spelunk("AmberDropChance", 0, 0):
                    this._DL1.push("temp")
                    this._DL1.push(
                        Spelunk("AmberGain", 0, 0)
                        * Spelunk("RockAmber", this._GenINFO[47][floor(this._DRI)][0], this._GenINFO[50])
                    )
                    for temp in range(floor(randomFloat() + Spelunk("AmberDropChance2nd", 0, 0))):
                        this._DL1.push("temp")
                        this._DL1.push(
                            Spelunk("AmberGain", 0, 0)
                            * Spelunk("RockAmber", this._GenINFO[47][floor(this._DRI)][0], this._GenINFO[50])
                        )
                if randomFloat() < Spelunk("PrismaDropChance", 0, 0)
                    and Spelunk("ShopUpgBonus", 28, 0) > 0:
                    this._DL1.push("a")
                    this._DL1.push(1)
                    this._GenINFO[89] = round(this._GenINFO[88] + 1)
                if randomFloat() < Spelunk("ExaltDropChance", 0, 0)
                    and Spelunk("ShopUpgBonus", 27, 0) > 0:
                    this._DL1.push("b")
                    this._DL1.push(1)
                    this._GenINFO[88] = round(this._GenINFO[88] + 1)
                if randomFloat() < Spelunk("MiscDropChance", 0, 0)
                    and Spelunk("ShopUpgBonus", 29, 0) > 0:
                    if randomFloat() < 0.6:
                        this._DL1.push(save.Number2Letter[3])
                    elif randomFloat() < 0.04:
                        this._DL1.push(save.Number2Letter[4])
                    elif randomFloat() < 999:
                        this._DL1.push(save.Number2Letter[5])
                    else:
                        this._DL1.push(save.Number2Letter[6])
                    this._DL1.push(1)
                if randomFloat() < Spelunk("GoldPieceDropChance", 0, 0)
                    and Spelunk("ShopUpgBonus", 30, 0) > 0:
                    this._DL1.push("g")
                    this._DL1.push(1)
                if randomFloat() < Spelunk("w7itemDropChance", this._GenINFO[70], 0)
                    and (this._GenINFO[50] in (0, 2, 4, 6)):
                    if this._GenINFO[50] == 0:
                        this._DL1.push("h")
                    elif this._GenINFO[50] == 2:
                        this._DL1.push("i")
                    elif this._GenINFO[50] == 4:
                        this._DL1.push("j")
                    else:
                        this._DL1.push("k")
                    this._DL1.push(min(1000000, max(1, pow(max(0, this._GenINFO[70] - 10), 2)
                      + (2 * this._GenINFO[70] + 1))))
                if randomFloat() < Spelunk("blingbagDropChance", this._GenINFO[70], 0):
                    this._GenINFO[107][12] = round(this._GenINFO[107][12] + 1)
                    this._DL2 = []
                    this._DL2.push(1)
                    this._DL2.push(addImgInst("Blingbag.png"))
                    this._DL2.push(500)
                    this._DL2.push(this._DL1[round(2 * s)])
                    this._DL2.push(this._DL1[round(2 * s + 1)])
                    this._GenINFO[76].push(this._DL2)
                    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                    attachImageToActor(
                        this._DL2[1], this.actor,
                        floor(-12 + Spelunk("GridCoord", 0, this._GenINFO[47][floor(this._DRI)][6])),
                        floor(-16 + Spelunk("GridCoord", 1, this._GenINFO[47][floor(this._DRI)][6])), 1
                    )
                    moveImageBy(this._DL2[1], randomInt(12, 16)
                      * pow(-1, randomInt(1, 2)), randomInt(8, 12)
                      * pow(-1, randomInt(1, 2)), randomFloatBetween(0.6, 0.8), Easing.quadOut)
                    fadeImageTo(this._DL2[1], 0, randomFloatBetween(2.5, 2.8), Easing.quadIn)
                    AdjustImgInst("width", this._DL2[1], 0)
                    AdjustImgInst("height", this._DL2[1], 0)
                    GrowImgInstREAL(this._DL2[1], 100, 100, 0.75, "Back Out")
                o = round(len(this._DL1) / 2)
                for r in range(o):
                    if this._DL1[round(2 * r)] in this._GenINFO[78]:
                        this._GenINFO[78][round(this._GenINFO[78].indexOf(this._DL1[round(2
                          * r)]) + 1)] += this._DL1[round(2
                          * r + 1)]
                    else:
                        this._GenINFO[78].push(this._DL1[round(2 * r)])
                        this._GenINFO[78].push(this._DL1[round(2 * r + 1)])
                    this._DL2 = []
                    this._DL2.push(1)
                    if "temp" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("CaveAmber"
                          + Spelunk("AmberIndex", 0, 0)
                          + ".png"))
                        if Spelunk("AmberIndex", 0, 0) >= 1
                            and save.QuestComplete.Snootie2 == 0:
                            save.QuestStatus.Snootie2[0] = 1
                    elif "a" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("Quest99_x1.png"))
                    elif "b" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("ExaltFrag.png"))
                    elif "c" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("SnailMail.png"))
                    elif "d" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("Quest90_x1.png"))
                    elif "e" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("SigilSyrup.png"))
                    elif "f" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("Quest102_x1.png"))
                    elif "g" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("CaveGoldPiece_x1.png"))
                    elif "h" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("W7item0_x1.png"))
                    elif "i" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("W7item1_x1.png"))
                    elif "j" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("W7item2_x1.png"))
                    elif "k" == this._DL1[round(2 * r)]:
                        this._DL2.push(addImgInst("W7item3_x1.png"))
                    this._DL2.push(500)
                    this._DL2.push(this._DL1[round(2 * r)])
                    this._DL2.push(this._DL1[round(2 * r + 1)])
                    this._GenINFO[76].push(this._DL2)
                    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                    attachImageToActor(
                        this._DL2[1], this.actor,
                        floor(-12 + Spelunk("GridCoord", 0, this._GenINFO[47][floor(this._DRI)][6])),
                        floor(-16 + Spelunk("GridCoord", 1, this._GenINFO[47][floor(this._DRI)][6])), 1
                    )
                    moveImageBy(this._DL2[1], randomInt(12, 16)
                      * pow(-1, randomInt(1, 2)), randomInt(8, 12)
                      * pow(-1, randomInt(1, 2)), randomFloatBetween(0.6, 0.8), Easing.quadOut)
                    fadeImageTo(this._DL2[1], 0, randomFloatBetween(2.5, 2.8), Easing.quadIn)
                    AdjustImgInst("width", this._DL2[1], 0)
                    AdjustImgInst("height", this._DL2[1], 0)
                    GrowImgInstREAL(this._DL2[1], 100, 100, 0.75, "Back Out")
                if this._GenINFO[47][floor(this._DRI)][9] == 1:
                    this._TRIGGEREDtext = "b"
                    this._customEvent_SpelunkStuff2()
                if this._GenINFO[47][floor(this._DRI)][10] == 1
                    and this._GenINFO[132] == 0:
                    s = 0
                    while s < floor(Spelunk("ShopUpgBonus", 37, 0)):
                        s += 1
                        this._TRIGGEREDtext = "b"
                        this._customEvent_SpelunkStuff2()
                    this._GenINFO[132] = 1
                removeImage(this._GenINFO[47][floor(this._DRI)][1])
                removeImage(this._GenINFO[47][floor(this._DRI)][2])
                removeImage(this._GenINFO[47][floor(this._DRI)][3])
                if this._GenINFO[47][floor(this._DRI)][0] >= 0:
                    if this._GenINFO[47][floor(this._DRI)][10] == 1:
                        if this._GenINFO[50] == 0
                            and save.QuestComplete.Toobus_Goobus1 == 0:
                            save.QuestStatus.Toobus_Goobus1[0] = 1
                            save.QuestStatus.Toobus_Goobus1[1] = 1
                        if save.Spelunk[0][floor(this._GenINFO[50])] == 0:
                            save.Spelunk[0][floor(this._GenINFO[50])] = 1
                            this._DL2 = []
                            this._DL2.push(3)
                            this._DL2.push(addImgInst("CaveBoss"
                              + this._GenINFO[50] + ".png"))
                            this._DL2.push(750)
                            this._DL2.push(floor(this._GenINFO[47][floor(this._DRI)][0]))
                            this._DL2.push(this._GenINFO[50])
                            this._GenINFO[76].push(this._DL2)
                            GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                            this._DL2[1].set_alpha(0)
                            attachImageToActor(
                                this._DL2[1], this.actor,
                                round(555 - this._DL2[1].get_width()
                                  / Engine.SCALE / 2),
                                round(67 - this._DL2[1].get_height() / Engine.SCALE), 1
                            )
                            fadeImageTo(this._DL2[1], 1, 0.4, Easing.linear)
                            AdjustImgInst("width", this._DL2[1], 0)
                            AdjustImgInst("width", this._DL2[1], 0)
                            GrowImgInstREAL(this._DL2[1], 65, 65, 1.5, "Bounce Out")
                            for index in range(7):
                                runLater(300 * index, this.actor) given e:
                                    if save.MenuType2 == 82 and this._GenINFO[49] == -1:
                                        for index2 in range(30):
                                            runLater(10 * index2, this.actor):
                                                if save.MenuType2 == 82
                                                    and this._GenINFO[49] == -1:
                                                    this._DL2 = []
                                                    this._DL2.push(0)
                                                    this._DL2.push(addImgInst("WhiteC.png"))
                                                    this._DL2.push(150)
                                                    this._DL2.push(0)
                                                    this._GenINFO[76].push(this._DL2)
                                                    GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                                                    this._DN5 = randomInt(720, 1799)
                                                    attachImageToActor(this._DL2[1], this.actor, randomInt(74, 866), randomInt(40, 404), 1)
                                                    moveImageBy(
                                                        this._DL2[1], 4
                                                        * Math.cos(0.01745329251994278
                                                          * this._DN5)
                                                          * ceil(this._DN5
                                                          / 360), 4
                                                        * Math.sin(0.01745329251994278
                                                          * this._DN5)
                                                          * ceil(this._DN5
                                                          / 360), randomFloatBetween(0.4, 0.5), Easing.linear
                                                    )
                                                    fadeImageTo(this._DL2[1], 0, 0.4, Easing.expoIn)
                                                    this._DN5 = randomInt(1, 5)
                                                    AdjustImgInst("width", this._DL2[1], 0)
                                                    AdjustImgInst("height", this._DL2[1], 0)
                                                    GrowImgInstREAL(this._DL2[1], 8
                                                      * this._DN5, 8
                                                      * this._DN5, 0.4, "Normal Out")
                    else:
                        this._DT1 = str(CustomLists.SpelunkRocks[floor(this._GenINFO[50])][floor(this._GenINFO[47][floor(this._DRI)][0])][0])
                        if this._DT1 in save.Spelunk[6]:
                            if floor(this._GenINFO[47][floor(this._DRI)][0]) == round(len(CustomLists.SpelunkRocks[floor(this._GenINFO[50])]) - 2)
                                and Spelunk("ShopUpgBonus", 43, 0) >= 1
                                and save.Spelunk[44][floor(this._GenINFO[50])] < 10
                                and randomFloat() < Spelunk("GrandDiscoveries_FindChance", this._GenINFO[50], 0):
                                save.Spelunk[44][floor(this._GenINFO[50])] = min(10, round(save.Spelunk[44][floor(this._GenINFO[50])]
                                  + 1))
                                this._DL2 = []
                                this._DL2.push(9)
                                this._DL2.push(addImgInst("CaveRock"
                                  + save.Number2Letter[floor(this._GenINFO[50])]
                                  + floor(this._GenINFO[47][floor(this._DRI)][0])
                                  + ".png"))
                                this._DL2.push(12000)
                                this._DL2.push(floor(this._GenINFO[47][floor(this._DRI)][0]))
                                this._DL2.push(this._GenINFO[50])
                                this._GenINFO[76].push(this._DL2)
                                attachImageToActor(
                                    this._DL2[1], this.actor,
                                    round(447 - this._DL2[1].get_width()
                                      / Engine.SCALE / 2),
                                    round(-25 - this._DL2[1].get_height()
                                      / Engine.SCALE), 1
                                )
                                moveImageBy(this._DL2[1], 0, 65, 1, Easing.quadOut)
                        else:
                            save.Spelunk[6].push(this._DT1)
                            this._DL2 = []
                            this._DL2.push(2)
                            this._DL2.push(addImgInst("CaveRock"
                              + save.Number2Letter[floor(this._GenINFO[50])]
                              + floor(this._GenINFO[47][floor(this._DRI)][0])
                              + ".png"))
                            this._DL2.push(600)
                            this._DL2.push(floor(this._GenINFO[47][floor(this._DRI)][0]))
                            this._DL2.push(this._GenINFO[50])
                            this._GenINFO[76].push(this._DL2)
                            attachImageToActor(
                                this._DL2[1], this.actor,
                                round(447 - this._DL2[1].get_width()
                                  / Engine.SCALE / 2),
                                round(-25 - this._DL2[1].get_height() / Engine.SCALE), 1
                            )
                            moveImageBy(this._DL2[1], 0, 65, 1, Easing.quadOut)
                if this._GenINFO[107][5] > 0:
                    this._GenINFO[109] = []
                    if this._GenINFO[47][floor(this._DRI)][6] % 12 != 0:
                        this._GenINFO[109].push(-1)
                    if this._GenINFO[47][floor(this._DRI)][6] > 11:
                        this._GenINFO[109].push(-12)
                    if this._GenINFO[47][floor(this._DRI)][6] < 132:
                        this._GenINFO[109].push(12)
                    if round(this._GenINFO[47][floor(this._DRI)][6] + 1) % 12 != 0:
                        this._GenINFO[109].push(1)
                    for index3 in range(len(this._GenINFO[109])):
                        if randomFloat() < Spelunk("ElixirEffectQTY", 5, 0) / 100:
                            this._DL2 = []
                            this._DL2.push(8)
                            this._DL2.push(addImgInst("Blank.png"))
                            this._DL2.push(202 + 5 * index3)
                            this._DL2.push(this._GenINFO[70])
                            this._DL2.push(round(this._GenINFO[109][index3]
                              + this._GenINFO[47][floor(this._DRI)][6]))
                            this._DL2.push(0)
                            this._DL2.push("filler")
                            this._DL2.push(CustomLists.Spelunky[11][0])
                            this._DL2.push(0)
                            this._GenINFO[76].push(this._DL2)
                            GrowImgInstREAL(this._DL2[1], 1, 1, 1, "OriginCentered")
                            AdjustImgInst("width", this._DL2[1], 0)
                            AdjustImgInst("height", this._DL2[1], 0)
                            attachImageToActor(
                                this._DL2[1], this.actor,
                                round(Spelunk("GridCoord", 0, this._DL2[4])),
                                round(Spelunk("GridCoord", 1, this._DL2[4])), 1
                            )
                if this._GenINFO[47][floor(this._DRI)][8] == 1
                    and this._GenINFO[73] == 0:
                    this._GenINFO[47][floor(this._DRI)][2] = addImgInst("Blank.png")
                    attachImageToActor(this._GenINFO[47][floor(this._DRI)][2], this.actor, 0, 0, 1)
                    this._GenINFO[47][floor(this._DRI)][3] = addImgInst("Blank.png")
                    attachImageToActor(this._GenINFO[47][floor(this._DRI)][3], this.actor, 0, 0, 1)
                    this._GenINFO[47][floor(this._DRI)][1] = addImgInst("CaveRockExit"
                      + this._GenINFO[50] + ".png")
                    this._GenINFO[47][floor(this._DRI)][0] = -1
                    this._GenINFO[47][floor(this._DRI)][5] = 1
                    GrowImgInstREAL(this._GenINFO[47][floor(this._DRI)][1], 1, 1, 1, "OriginBotCenter")
                    attachImageToActor(
                        this._GenINFO[47][floor(this._DRI)][1], this.actor,
                        round(477 - this._GenINFO[47][floor(this._DRI)][1].get_width()
                          / Engine.SCALE / 2 + 36
                          * (this._GenINFO[47][floor(this._DRI)][6]
                          - 12 * floor(this._GenINFO[47][floor(this._DRI)][6] / 12))
                          + -36 * floor(this._GenINFO[47][floor(this._DRI)][6]
                          / 12)),
                        round(36 - this._GenINFO[47][floor(this._DRI)][1].get_height()
                          / Engine.SCALE + 18 * (this._GenINFO[47][floor(this._DRI)][6]
                          - 12 * floor(this._GenINFO[47][floor(this._DRI)][6] / 12))
                          + 18 * floor(this._GenINFO[47][floor(this._DRI)][6]
                          / 12)), 1
                    )
                    setOrderForImage(this._GenINFO[47][floor(this._DRI)][1], floor(this._DN2))
                    this._GenINFO[73] = 1
                    this._GenINFO[74] = 12
                    if this._GenINFO[96] == 1:
                        this._GenINFO[100] = 130
                else:
                    this._GenINFO[47].splice(floor(this._DRI), 1)
                    this._DN1 = round(this._DN1 + 1)
            else:
                if this._GenINFO[47][floor(this._DRI)][5] < this._GenINFO[47][floor(this._DRI)][4]
                    and this._GenINFO[75] == 0:
                    this._GenINFO[47][floor(this._DRI)][2].set_alpha(1)
                    this._GenINFO[47][floor(this._DRI)][3].set_alpha(1)
                    if this._GenINFO[47][floor(this._DRI)][10] == 1:
                        AdjustImgInst("width", this._GenINFO[47][floor(this._DRI)][3], -100
                          * floor(198 * min(1, max(0, 1 - this._GenINFO[47][floor(this._DRI)][5] / this._GenINFO[47][floor(this._DRI)][4]))))
                        AdjustImgInst("height", this._GenINFO[47][floor(this._DRI)][3], 325)
                    else:
                        AdjustImgInst("width", this._GenINFO[47][floor(this._DRI)][3], -100
                          * floor(32 * min(1, max(0, 1 - this._GenINFO[47][floor(this._DRI)][5] / this._GenINFO[47][floor(this._DRI)][4]))))
                if this._GenINFO[47][floor(this._DRI)][7] > 0:
                    this._GenINFO[47][floor(this._DRI)][7] -= 1
                    if this._GenINFO[47][floor(this._DRI)][7] <= 0:
                        clearFiltersForImage(this._GenINFO[47][floor(this._DRI)][1])
    this._DN1 = 0
    for s in range(len(this._GenINFO[76])):
        this._DN5 = round(s - this._DN1)
        this._GenINFO[76][floor(this._DN5)][2] = round(this._GenINFO[76][floor(this._DN5)][2]
          - 1)
        if not (this._GenINFO[76][floor(this._DN5)][2] != 300
            or this._GenINFO[76][floor(this._DN5)][0] != 2
            and this._GenINFO[76][floor(this._DN5)][0] != 3
            and this._GenINFO[76][floor(this._DN5)][0] != 9):
            fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 0, 2.3, Easing.linear)
        if this._GenINFO[76][floor(this._DN5)][2] == 300
            and this._GenINFO[76][floor(this._DN5)][0] == 7:
            fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 0, 1, Easing.linear)
        if this._GenINFO[76][floor(this._DN5)][0] == 4:
            if this._GenINFO[76][floor(this._DN5)][2] == 200:
                fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 1, 0.17, Easing.linear)
                spinImageTo(this._GenINFO[76][floor(this._DN5)][1], -20
                  * pow(-1, round(this._GenINFO[76][floor(this._DN5)][8])), 0.35, Easing.quadOut)
            if this._GenINFO[76][floor(this._DN5)][2] == 162:
                spinImageTo(this._GenINFO[76][floor(this._DN5)][1], 40
                  * pow(-1, round(this._GenINFO[76][floor(this._DN5)][8])), 0.3, Easing.expoIn)
                fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 0, 0.55, Easing.expoIn)
            if this._GenINFO[76][floor(this._DN5)][2] == 134
                and this._GenINFO[70] == this._GenINFO[76][floor(this._DN5)][3]
                and this._GenINFO[75] == 0
                and this._GenINFO[49] == -1:
                for index4 in range(len(this._GenINFO[47])):
                    this._DRI = index4
                    if DistanceEqn(this._GenINFO[47][floor(this._DRI)][1].get_x() / Engine.SCALE, this._GenINFO[47][floor(this._DRI)][1].get_y() / Engine.SCALE - this._GenINFO[47][floor(this._DRI)][1].get_height() / Engine.SCALE / 2, this._GenINFO[76][floor(this._DN5)][1].get_x() / Engine.SCALE + 14 * pow(-1, this._GenINFO[76][floor(this._DN5)][8]), this._GenINFO[76][floor(this._DN5)][1].get_y() / Engine.SCALE + 7 * (1 + this._GenINFO[76][floor(this._DN5)][4])) <= CustomLists.Spelunky[10][floor(this._GenINFO[76][floor(this._DN5)][5])]:
                        this._GenINFO[94] = this._GenINFO[76][floor(this._DN5)][7]
                        this._TRIGGEREDtext = "a" + this._DRI
                        this._customEvent_SpelunkStuff2()
        if this._GenINFO[76][floor(this._DN5)][0] == 5:
            if this._GenINFO[76][floor(this._DN5)][2] == 515:
                fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 0, 0.4, Easing.quadIn)
            if this._GenINFO[76][floor(this._DN5)][2] > 450
                and this._GenINFO[76][floor(this._DN5)][2] % 5 == 0
                and this._GenINFO[75] == 0
                and this._GenINFO[49] == -1:
                for index5 in range(len(this._GenINFO[47])):
                    this._DRI = index5
                    if this._GenINFO[47][index5][6] not in this._GenINFO[76][floor(this._DN5)][5]:
                        this._DN4 = 100 * this._GenINFO[76][floor(this._DN5)][1].get_scaleX()
                        if DistanceEqn(65 + this._DN4 / 50 * 49, 520 + this._DN4 / 50 * 49, Spelunk("GridCoord", 0, this._GenINFO[47][index5][6]), Spelunk("GridCoord", 1, this._GenINFO[47][index5][6])) < this._DN4 / 50 * 193 + 30:
                            this._GenINFO[76][floor(this._DN5)][5].push(this._GenINFO[47][index5][6])
                            if randomFloat() < Spelunk("NovaBlastHitChance", 0, 0):
                                this._GenINFO[94] = this._GenINFO[76][floor(this._DN5)][4]
                                this._TRIGGEREDtext = "a" + this._DRI
                                this._customEvent_SpelunkStuff2()
        if this._GenINFO[76][floor(this._DN5)][0] == 8:
            if this._GenINFO[76][floor(this._DN5)][2] == 185
                and this._GenINFO[70] == this._GenINFO[76][floor(this._DN5)][3]
                and this._GenINFO[75] == 0
                and this._GenINFO[49] == -1:
                for index6 in range(len(this._GenINFO[47])):
                    this._DRI = index6
                    if this._GenINFO[76][floor(this._DN5)][4] == this._GenINFO[47][index6][6]:
                        GrowImgInstREAL(this._GenINFO[76][floor(this._DN5)][1], 100, 100, 0.4, "Normal Out")
                        this._GenINFO[94] = this._GenINFO[76][floor(this._DN5)][7]
                        this._TRIGGEREDtext = "a" + this._DRI
                        this._customEvent_SpelunkStuff2()
            if this._GenINFO[76][floor(this._DN5)][2] == 162:
                fadeImageTo(this._GenINFO[76][floor(this._DN5)][1], 0, 0.4, Easing.expoIn)
        if this._GenINFO[76][floor(this._DN5)][2] < 0:
            removeImage(this._GenINFO[76][floor(this._DN5)][1])
            this._GenINFO[76].splice(floor(this._DN5), 1)
            this._DN1 = round(this._DN1 + 1)
    if save.Spelunk[3][floor(this._GenINFO[71])] <= 0:
        if this._GenINFO[48] < 1
            and round(this._GenINFO[107][2]) > 0
            and randomFloat() < 0.5:
            this._GenINFO[107][2] = 0
            save.Spelunk[3][floor(this._GenINFO[71])] = Spelunk("StaminaMax", this._GenINFO[71], 0)
                * min(0.5, Spelunk("ElixirEffectQTY", 2, 0) / 100)
        else:
            if round(this._GenINFO[107][0]) > 0:
                this._GenINFO[107][0] = 0
            if round(this._GenINFO[107][2]) > 0:
                this._GenINFO[107][2] = 0
            for index7 in range(len(this._GenINFO[52])):
                if this._GenINFO[52][index7] >= 0
                    and save.Spelunk[3][floor(this._GenINFO[52][index7])] > 0:
                    this._GenINFO[71] = this._GenINFO[52][index7]
                    if Spelunk("ShopUpgBonus", 38, 1) >= 1:
                        this._TRIGGEREDtext = "c"
                        this._customEvent_SpelunkStuff2()
                    break
                if index7 == round(len(this._GenINFO[52]) - 1)
                    and this._GenINFO[48] < 1:
                    this._GenINFO[48] = 1
                    this._TRIGGEREDtext = "r"
                    this._customEvent_InsideCavernStuff()
    else:
        this._DN1 = save.Spelunk[3][floor(this._GenINFO[71])]
        this._DN2 = Spelunk("StaminaMax", this._GenINFO[71], 0)
        if this._UIinventory16On[20][1] == 1:
            AdjustImgInst(
                "width", this._UIinventory16[20][1], -100
                * floor(
                    min(1, max(0, 1 - this._DN1 / this._DN2))
                    * (
                        Spelunk(
                            "StaminaBarWidth",
                            Spelunk("StaminaMax", this._GenINFO[71], 0), 0
                        ) - 5
                    )
                )
            )
        if this._GenINFO[71] != this._GenINFO[72]:
            this._TRIGGEREDtext = "r"
            this._customEvent_InsideCavernStuff()
            this._GenINFO[72] = this._GenINFO[71]
    if this._GenINFO[96] == 1 and this._GenINFO[75] == 0 and this._GenINFO[48] != 1:
        this._GenINFO[100] = round(this._GenINFO[100]
          - (1 + (this._GenINFO[143] + floor(this._GenINFO[143] / 4))))
        if this._GenINFO[100] < -35:
            this._DN1 = 0
            this._GenINFO[100] = 0
            for s in range(5):
                if this._GenINFO[80][s] > 0
                    and this._GenINFO[81][s] < 1.99
                    and save.Spelunk[7][s] != -1:
                    if save.Spelunk[7][s] == 0 and this._GenINFO[107][0] == 0:
                        this._DN1 = 1
                    if save.Spelunk[7][s] == 1 and this._GenINFO[110][1] == 1:
                        this._GenINFO[110][1] = 0
                        this._DN1 = 1
                    if save.Spelunk[7][s] == 2 and this._GenINFO[107][2] == 0:
                        this._DN1 = 1
                    if save.Spelunk[7][s] == 3:
                        this._DN2 = 0
                        for index8 in range(len(this._GenINFO[52])):
                            if this._GenINFO[52][index8] >= 0:
                                this._DN2 += Spelunk("StaminaMax", index8, 0)
                        if this._GenINFO[108] > 0.6 * this._DN2:
                            this._DN1 = 1
                    if save.Spelunk[7][s] == 4
                        and this._GenINFO[110][4] == 1
                        and (5 / pow(1 + Spelunk("ElixirEffectQTY", 4, 0) / 100, this._GenINFO[107][4] - 1) < 1 or this._GenINFO[107][4] == 0):
                        this._DN1 = 1
                    if save.Spelunk[7][s] == 5 and this._GenINFO[110][5] == 1:
                        this._GenINFO[110][5] = 0
                        this._DN1 = 1
                    if not (save.Spelunk[7][s] != 6 and save.Spelunk[7][s] != 7):
                        this._DN1 = 1
                    if save.Spelunk[7][s] == 8
                        and this._GenINFO[110][8] == 1
                        and this._GenINFO[107][5] == 0:
                        this._GenINFO[110][8] = 0
                        this._DN1 = 1
                    if this._DN1 == 1:
                        this._TRIGGEREDtext = "b" + s
                        this._customEvent_InsideCavernStuff()
                        this._GenINFO[100] = -15
                        break
            if this._DN1 == 0:
                if this._GenINFO[73] == 0
                    or Spelunk("AutoFullClearNECESSARY", 0, 0) == 1:
                    this._DL1 = []
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    for index9 in range(25):
                        this._DL1[0] = randomInt(0, 143)
                        this._DL1[1] = Spelunk("GridCoord", 0, this._DL1[0])
                          + randomInt(-20, 20)
                        this._DL1[2] = Spelunk("GridCoord", 1, this._DL1[0])
                          + randomInt(-20, 20)
                        this._DL1[3] = 0
                        for index10 in range(len(this._GenINFO[47])):
                            this._DRI = index10
                            if this._GenINFO[47][floor(this._DRI)][0] >= 0
                                and DistanceEqn(this._GenINFO[47][floor(this._DRI)][1].get_x() / Engine.SCALE, this._GenINFO[47][floor(this._DRI)][1].get_y() / Engine.SCALE - this._GenINFO[47][floor(this._DRI)][1].get_height() / Engine.SCALE / 2, this._DL1[1], this._DL1[2]) <= CustomLists.Spelunky[10][floor(this._GenINFO[92])]:
                                this._DL1[3] += 1
                        if this._DL1[3] > this._DL1[4]:
                            this._GenINFO[98] = this._DL1[1]
                            this._GenINFO[99] = this._DL1[2]
                            this._DL1[4] = this._DL1[3]
                    if this._DL1[4] > 0:
                        this._TRIGGEREDtext = "d"
                        this._customEvent_SpelunkStuff2()
                    if this._DL1[4] < CustomLists.Spelunky[12][floor(this._GenINFO[92])]
                        and this._GenINFO[92] > 0:
                        this._GenINFO[92] = max(0, round(this._GenINFO[92] - 1))
                        while Spelunk("ToolUnlocked", this._GenINFO[92], 0) == 0:
                            this._GenINFO[92] = max(0, round(this._GenINFO[92] - 1))
                if this._GenINFO[73] == 1:
                    this._DN5 = 1
                    for s in range(len(this._GenINFO[76])):
                        if this._GenINFO[76][s][0] == 9:
                            this._DN5 = 0
                    if this._DN5 == 1:
                        if Spelunk("AutoFullClearNECESSARY", 0, 0) == 0:
                            this._TRIGGEREDtext = "e"
                            this._customEvent_SpelunkStuff2()
                        else:
                            e = 0
                            while e < len(this._GenINFO[47])
                                and (this._DRI = s = e++, not (this._GenINFO[47][floor(this._DRI)][0] >= 0)):
                                if round(s + 1) == len(this._GenINFO[47]):
                                    this._TRIGGEREDtext = "e"
                                    this._customEvent_SpelunkStuff2()
    if this._GenINFO[92] != this._GenINFO[95] and Spelunk("ToolkitUnlocked", 0, 0) == 1:
        this._GenINFO[95] = this._GenINFO[92]
        if this._UIinventory16On[22][7] == 1:
            removeImage(this._UIinventory16[22][7])
        this._UIinventory16[22][7] = addImgInst("CaveTool" + this._GenINFO[92] + ".png")
        GrowImgInstREAL(this._UIinventory16[22][7], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._UIinventory16[22][7], this.actor, 42, 304, 1)
        this._UIinventory16[22][7].set_rotation(18)
        spinImageTo(this._UIinventory16[22][7], 0, 0.75, Easing.elasticOut)
        this._UIinventory16On[22][7] = 1
        GrowImgInstREAL(this._UIinventory16[22][7], 200, 200, 0.3, "Back Out")
        for index11 in range(6):
            if Spelunk("ToolUnlocked", index11, 0) == 0:
                this._UIinventory16[22][round(index11 + 1)].set_alpha(0)
            elif index11 == this._GenINFO[92]:
                this._UIinventory16[22][round(index11 + 1)].set_alpha(1)
            else:
                this._UIinventory16[22][round(index11 + 1)].set_alpha(0.4)
    if Spelunk("ElixirsUnlocked", 0, 0) == 1:
        e = 0
        while e < 5:
            s = [e++]
            if this._GenINFO[80][s[0]] > 0:
                if this._GenINFO[81][s[0]] == 2:
                    moveImageTo(this._UIinventory16[21][round(s[0]
                      + 1)], round(693 + 46 * s[0]), 428, 0.8, Easing.quadIn)
                    this._GenINFO[81][s[0]] = 2.1
                    GrowImgInstREAL(this._UIinventory16[21][round(s[0]
                      + 1)], 100, 100, 0.8, "Back Out")
                    runLater(800, this.actor) with e = s:
                        this._GenINFO[81][e[0]] = 0
                elif IsXYmouseWithinBounds(693 + 46 * s[0], 739 + 46 * s[0], 428, 474) == 1:
                    if this._GenINFO[81][s[0]] == 0:
                        this._GenINFO[81][s[0]] = 1
                        moveImageTo(this._UIinventory16[21][round(s[0]
                          + 1)], round(693 + 46 * s[0]), 423, 0.35, Easing.expoOut)
                elif this._GenINFO[81][s[0]] == 1:
                    this._GenINFO[81][s[0]] = 0
                    moveImageTo(this._UIinventory16[21][round(s[0]
                      + 1)], round(693 + 46 * s[0]), 428, 0.35, Easing.expoOut)
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Spelunk`, `_customEvent_InsideCavernStuff`, `_customEvent_SpelunkStuff2`, `addImgInst`, `get_height`, `get_scaleX`, `get_width`, `get_x`, `get_y`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `splice`  
**Reads:** `CustomLists`, `MenuType2`, `Number2Letter`, `QuestComplete`, `QuestStatus`, `Spelunk`  

### _event_5

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SpelunkChapters[*]`, `SpelunkChapters[*][*]`, `SpelunkChapters[*][*][0]`, `SpelunkRocks`, `SpelunkRocks[*]`, `SpelunkRocks[*][*][0]`, `SpelunkRocks[*][*][4]`, `SpelunkUpg[*][0]`, `SpelunkUpg[*][12]`, `Spelunky[11][*]`, `Spelunky[13][*]`, `Spelunky[14][*]`, `Spelunky[7][*]`

```python
Spelunk_entry2 = save.Spelunk[5][floor(this._GenINFO[58])]
Spelunk_entry = save.Spelunk[2][floor(this._GenINFO[50])]
if this.wrapper.enabled and save.MenuType2 == 82:
    if this._GenINFO[49] != -1:
        for index in range(6):
            this._DRI = index + 6 * this._GenINFO[54]
            if this._DRI < len(save.GetPlayersUsernames):
                graphics.setFont(getFont(109))
                this._DT1 = "temp" + save.GetPlayersUsernames[floor(this._DRI)] + "temp"
                while graphics.font.getTextWidth(this._DT1) / Engine.SCALE < 126:
                    this._DT1 = "柠" + this._DT1 + "柠"
                this._DT1 = "柯" + this._DT1 + "柯"
                graphics.alpha = 0.75
                graphics.drawString(
                    this._DT1,
                    round(854 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(16
                      + 72 * index)
                )
                graphics.alpha = 1
                graphics.setFont(getFont(107))
                if save.GetPlayersUsernames[floor(this._DRI)] == save.UserInfo[0]:
                    this._DT1 = "疏@" + round(max(0, save.Lv0[19]))
                else:
                    s = save.PlayerDATABASE
                    this._DT1 = "疏@" + round(max(0, s[str(save.GetPlayersUsernames[floor(this._DRI)])].Lv0[19]))
                graphics.drawString(
                    this._DT1,
                    round(910 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(58
                      + 72 * index)
                )
                graphics.drawString("疑", 913, round(54 + 72 * index))
                graphics.setFont(getFont(557))
                this._DN1 = save.Spelunk[3][floor(this._DRI)]
                this._DN2 = Spelunk("StaminaMax", this._DRI, 0)
                this._DT1 = if this._DN1 < 10 then str(round(1000 * this._DN1)
                  / 1000) else if this._DN1 < 100 then str(round(100 * this._DN1)
                  / 100) else if this._DN1 < 1000 then str(round(10 * this._DN1)
                  / 10) else if this._DN1 < 10000
                    then str(CommaNotation(this._DN1))
                    else str(NotateNumber(this._DN1, "Big"))
                this._DT2 = if this._DN2 < 10000
                    then str(CommaNotation(this._DN2))
                    else str(NotateNumber(this._DN2, "Big"))
                graphics.drawString((this._DT1 += "]"
                  + this._DT2), round(863 - (graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE + 13) / 2), round(34
                  + 72 * index))
                graphics.drawString(
                    "戮",
                    round(856.5 + graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(32
                      + 72 * index)
                )
                if this._GenINFO[56][index] != this._DN1:
                    this._GenINFO[56][index] = this._DN1
                    if this._UIinventory16On[36][round(2 * index + 1)] == 1:
                        GrowImgInstREAL(this._UIinventory16[36][round(2
                          * index + 1)], -100 * round(96
                          * max(0, min(1 - this._DN1 / this._DN2, 1))), 100, 0.3, "Normal Out")
        graphics.setFont(getFont(33))
        this._DT1 = "Page_" + round(this._GenINFO[54] + 1)
        graphics.drawString(
            this._DT1,
            round(855 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 450
        )
        if this._GenINFO[54] > 0:
            this._DT1 = "d"
        else:
            this._DT1 = "f"
        graphics.setFont(getFont(106))
        graphics.drawString(this._DT1, 779, 442)
        if round(this._GenINFO[54] + 1) < ceil(len(save.GetPlayersUsernames) / 6):
            this._DT1 = "e"
        else:
            this._DT1 = "g"
        graphics.setFont(getFont(106))
        graphics.drawString(this._DT1, 899, 442)
    if this._GenINFO[49] != -1 and this._GenINFO[49] != 2:
        this._Fonto = fontorealz("SpelunkyAmber", 0)
        graphics.setFont(this._Fonto)
        this._DN1 = save.Spelunk[4][0]
            / Spelunk("AmberDenominator", 0, 0)
        this._DT1 = if this._DN1 < 1000000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString(
            this._DT1,
            round(90 - graphics.font.getTextWidth(this._DT1 + "列")
              / Engine.SCALE / 2), 84
        )
        graphics.drawString(
            "列",
            round(
                90
                - graphics.font.getTextWidth(this._DT1 + "列") / Engine.SCALE / 2
                + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
            ), 77
        )
        graphics.setFont(getFont(724))
        this._DN1 = 0
        for n in range(14):
            if save.Spelunk[0][n] >= 1:
                this._DN1 = round(this._DN1 + 1)
        for n in range(14):
            if save.Spelunk[0][n] >= 1:
                if n < 7:
                    graphics.drawString("?", round(214
                      + 15 * (n - 7 * floor(n / 7))
                      - 7.5 * min(7, this._DN1)), round(80
                      + 11 * floor(n / 7)))
                else:
                    graphics.drawString("?", round(169
                      + 15 * (n - 7 * floor(n / 7))), 90)
        graphics.setFont(getFont(724))
        this._DN1 = 0
        if save.Spelunk[7][0] >= 0:
            this._DN1 = round(this._DN1 + 1)
        if save.Spelunk[7][1] >= 0:
            this._DN1 = round(this._DN1 + 1)
        if save.Spelunk[7][2] >= 0:
            this._DN1 = round(this._DN1 + 1)
        if save.Spelunk[7][3] >= 0:
            this._DN1 = round(this._DN1 + 1)
        if save.Spelunk[7][4] >= 0:
            this._DN1 = round(this._DN1 + 1)
        this._DRI = 0
        for n in range(5):
            if save.Spelunk[7][n] >= 0:
                graphics.drawString(
                    str(save.Number2Letter[round(15 + save.Spelunk[7][n])]), round(329
                      + 23 * this._DRI - 11.5
                      * (this._DN1 - 1)), 77
                )
                this._DRI = round(this._DRI + 1)
        if len(this._GenINFO[82]) != 0:
            graphics.setFont(getFont(724))
            if this._GenINFO[84] == 1:
                graphics.alpha = 0.68
            graphics.drawString("$", 522, 38)
            graphics.alpha = 1
            if this._GenINFO[83] == 1 and this._GenINFO[49] == 0:
                graphics.drawString("!@@@@@@@@@@#", 443, 80)
                graphics.drawString("%", 722, 92)
                this._DN2 = 0
                for index2 in range(len(this._GenINFO[82])):
                    graphics.setFont(getFont(109))
                    this._DT1 = str(this._GenINFO[82][index2])
                    if "Depth" in this._DT1:
                        graphics.setFont(getFont(324))
                        graphics.alpha = 1
                    elif "paying_the_toll" in this._DT1:
                        graphics.alpha = 0.6
                        this._DN2 = 160 - 19 * index2
                    graphics.drawString(
                        this._DT1,
                        round(596 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(95
                          + this._DN2 + 19 * index2)
                    )
                    graphics.alpha = 1
                    if "Depth" in this._DT1:
                        this._DN2 += 10
                if IsXYmouseWithinBounds(712, 741, 83, 109) == 1 and isMouseDown():
                    this._GenINFO[83] = 0
        if this._UIinventory16On[47][0] == 1 and Spelunk("OverstimUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(315))
            graphics.drawString(
                "Lv@"
                + round(save.Spelunk[4][1]), 603, 443
            )
            this._DT1 = "{" + NotateNumber(
                Spelunk("OverstimBonus", 0, 0), "Big"
            ) + "%_Amber"
            graphics.drawString(
                this._DT1,
                round(742 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 443
            )
            graphics.setFont(getFont(80))
            if Spelunk("OverstimQtyREQ", 0, 0) >= 10000:
                this._DT1 = NotateNumber(save.Spelunk[4][2], "Big")
                  + ("/" + NotateNumber(Spelunk("OverstimQtyREQ", 0, 0), "Big"))
            else:
                this._DT1 = CommaNotation(save.Spelunk[4][2])
                  + ("/" + CommaNotation(Spelunk("OverstimQtyREQ", 0, 0)))
            graphics.drawString(
                this._DT1,
                round(671 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 458
            )
        if this._UIinventory16On[47][3] == 1
            and Spelunk("TrackometerUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(223))
            graphics.drawString(
                "Lv@"
                + round(save.Spelunk[4][8]), 38, 443
            )
            this._DT1 = "+" + NotateNumber(
                Spelunk("OverstimBonus2", 0, 0), "Big"
            ) + "%_EXP"
            graphics.drawString(
                this._DT1,
                round(172 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 443
            )
            graphics.setFont(getFont(80))
            if Spelunk("OverstimQtyREQ2", 0, 0) >= 10000:
                this._DT1 = NotateNumber(save.Spelunk[4][9], "Big")
                  + ("/" + NotateNumber(Spelunk("OverstimQtyREQ2", 0, 0), "Big"))
            else:
                this._DT1 = CommaNotation(save.Spelunk[4][9])
                  + ("/" + CommaNotation(Spelunk("OverstimQtyREQ2", 0, 0)))
            graphics.drawString(
                this._DT1,
                round(103 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 458
            )
        if Spelunk("ManicUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(724))
            graphics.drawString("뜩", 199, 452)
            if save.Spelunk[4][10] == 1:
                graphics.drawString("뛰", 253, 455)
            else:
                graphics.drawString("뚱", 210, 455)
            graphics.setFont(getFont(475))
            this._DT1 = "Manic_Mode"
            graphics.drawString(
                this._DT1,
                round(243 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 442
            )
    if this._GenINFO[83] == 1 and this._GenINFO[49] != 0:
        this._GenINFO[83] = 0
    if this._GenINFO[49] != -1:
        graphics.setFont(getFont(360))
        graphics.drawString("推", 529, 2)
        this._DN1 = Spelunk("POW", 0, 0)
        this._DT1 = if this._DN1 > 9999999
            then str(NotateNumber(this._DN1, "Big"))
            else str(CommaNotation(this._DN1))
        graphics.drawString(
            this._DT1,
            round(601 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 17
        )
        graphics.drawString(
            "接",
            round(601 - (graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2 + 29)), 8
        )
        graphics.drawString("掘", 591, 8)
    if this._GenINFO[49] == 1:
        graphics.setFont(getFont(724))
        this._DT1 = str(save.Number2Letter[floor(this._GenINFO[50])])
        graphics.drawString(
            this._DT1,
            round(190 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 134
        )
        this._DN1 = 0
        for index3 in range(len(this._GenINFO[52])):
            if this._GenINFO[52][index3] >= 0:
                this._DN1 += save.Spelunk[3][floor(this._GenINFO[52][index3])]
        if this._DN1 > 0:
            graphics.setFont(getFont(557))
            this._DT1 = if this._DN1 > 9999999
                then str(NotateNumber(this._DN1, "Big"))
                else str(CommaNotation(this._DN1))
            this._DT1 = "TEAM_STAMINA;@" + this._DT1
            graphics.drawString(
                this._DT1,
                round(548 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 13)
                  / 2), 132
            )
            graphics.drawString(
                "戮",
                round(541.5 + graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 130
            )
            AdjustImgInst(
                "width", this._UIinventory16[31], 100 + 20
                * abs(Trigg("sin", 0, 2))
            )
            AdjustImgInst(
                "height", this._UIinventory16[31], 100 + 20
                * abs(Trigg("sin", 0, 2))
            )
            this._UIinventory16[31].set_alpha(1)
        else:
            graphics.drawString("/", 493, 129)
            AdjustImgInst("width", this._UIinventory16[31], 100)
            AdjustImgInst("height", this._UIinventory16[31], 100)
            this._UIinventory16[31].set_alpha(0.5)
        this._DN1 = 191
        if Spelunk("BiggestHaulUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(724))
            this._DT1 = ">"
            graphics.drawString(
                this._DT1,
                round(240 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 174
            )
            this._Fonto = fontorealz("SpelunkyAmber", 0)
            this._Fonto.set_letterSpacing(-1)
            graphics.setFont(this._Fonto)
            if Spelunk_entry / Spelunk("AmberDenominator", 0, 0) > 100000000000000:
                this._DT1 = str(NotateNumber(Spelunk_entry
                  / Spelunk("AmberDenominator", 0, 0), "Big"))
            else:
                this._DT1 = str(CommaNotation(Spelunk_entry
                  / Spelunk("AmberDenominator", 0, 0)))
            graphics.drawString(
                this._DT1,
                round(240 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 18)
                  / 2), 190
            )
            graphics.drawString(
                "从",
                round(
                    240 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 18)
                      / 2
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 2
                ), 186
            )
            this._Fonto.set_letterSpacing(0)
            this._DN1 = 123
        graphics.setFont(getFont(724))
        if save.Spelunk[4][10] == 1:
            this._DT1 = "함"
            graphics.drawString(
                this._DT1,
                round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 - 1), 173
            )
            graphics.setFont(getFont(108))
            this._DT1 = "DEPTH_" + round(save.Spelunk[47][floor(this._GenINFO[50])])
        else:
            this._DT1 = "<"
            graphics.drawString(
                this._DT1,
                round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 174
            )
            graphics.setFont(getFont(33))
            this._DT1 = "DEPTH_" + round(save.Spelunk[1][floor(this._GenINFO[50])])
        graphics.drawString(
            this._DT1,
            round(this._DN1 - graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2), 190
        )
        if save.Spelunk[0][floor(this._GenINFO[50])] == 0:
            graphics.setFont(getFont(724))
            this._DT1 = "Lore_Boss_found_at_Depth_"
              + round(CustomLists.Spelunky[7 = TunnelBossDepth][floor(this._GenINFO[50])]
              + 1)
            graphics.drawString(
                "?",
                round(
                    189
                    - (
                        getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 22
                    ) / 2
                ), 209
            )
            graphics.setFont(getFont(109))
            graphics.alpha = (80 + 20 * Trigg("sin", 0, 2)) / 100
            graphics.drawString(
                this._DT1,
                round(
                    190
                    - (
                        getFont(109).getTextWidth(this._DT1) / Engine.SCALE - 22
                    ) / 2
                ), 211
            )
            graphics.alpha = 1
        this._DN1 = this._GenINFO[51] - floor(this._GenINFO[51])
        graphics.alpha = if this._DN1 < 0.1 then round(1000 * this._DN1)
          / 100 else if this._DN1 > 0.9 then max(0, 100 - 1200 * (this._DN1 - 0.9))
          / 100 else 1
        graphics.setFont(getFont(109))
        this._DT1 = str(CustomLists.SpelunkRocks[floor(this._GenINFO[50])][floor(this._GenINFO[51])][0])
        if this._DT1 not in save.Spelunk[6]:
            this._DT1 = "???"
        graphics.drawString(
            this._DT1,
            round(max(150, 190 - getFont(33).getTextWidth(this._DT1)
              / Engine.SCALE / 2)), 234
        )
        graphics.setFont(getFont(360))
        graphics.drawString("接", 170, 252)
        graphics.drawString("掘晚", 199, 253)
        this._DN1 = Spelunk("RockPOWreq", floor(this._GenINFO[51]), this._GenINFO[50])
        this._DT1 = if this._DN1 > 9999999
            then str(NotateNumber(this._DN1, "Big"))
            else str(CommaNotation(this._DN1))
        if round(CustomLists.SpelunkRocks[floor(this._GenINFO[50])][floor(this._GenINFO[51])][4]) == 1:
            this._DT1 += "+"
        graphics.drawString(
            this._DT1,
            round(237 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 262
        )
        graphics.alpha = 1
    if this._GenINFO[49] == 2:
        graphics.setFont(getFont(724))
        graphics.drawString('"', round(32
          + this._CaveShopXoff / max(1, this._GenINFO[60])
          * -635), 367)
        graphics.drawString("\\", 30, 2)
        graphics.drawString("]", 683, 9)
        graphics.drawString("", 342, 1)
        this._Fonto = fontorealz("SpelunkyAmber", 0)
        graphics.setFont(this._Fonto)
        this._DN1 = save.Spelunk[4][0]
            / Spelunk("AmberDenominator", 0, 0)
        this._DT1 = if this._DN1 < 1000000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString(
            this._DT1,
            round(93 - graphics.font.getTextWidth(this._DT1 + "列")
              / Engine.SCALE / 2), 11
        )
        graphics.drawString(
            "列",
            round(
                93
                - graphics.font.getTextWidth(this._DT1 + "列") / Engine.SCALE / 2
                + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
            ), 4
        )
        if save.Spelunk[5][7] >= 0:
            graphics.setFont(getFont(360))
            graphics.drawString("疑", 393, 2)
            this._Fonto = fontorealz("SpelunkyAmber", 0)
            graphics.setFont(this._Fonto)
            if Spelunk("AmberGain", 0, 0) > 999999:
                this._DT1 = NotateNumber(
                    Spelunk("AmberGain", 0, 0), "Big"
                ) + "千"
            elif Spelunk("AmberGain", 0, 0) > 99.99:
                this._DT1 = CommaNotation(Spelunk("AmberGain", 0, 0)) + "千"
            else:
                this._DT1 = StringTools.replace(
                    str(NotateNumber(Spelunk("AmberGain", 0, 0), "MultiplierInfo")), "#", "千"
                )
            graphics.drawString("从", 404, 9)
            graphics.drawString(
                this._DT1,
                round(462 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 17
            )
        graphics.setFont(getFont(360))
        this._DT1 = "{"
        if this._GenINFO[61] < 0:
            this._DT1 = "<"
        graphics.drawString(this._DT1, 709, 363)
        this._DT1 = "}"
        if this._GenINFO[61] > -1 * this._GenINFO[60]:
            this._DT1 = ">"
        graphics.drawString(this._DT1, 740, 363)
        if this._GenINFO[58] != -1:
            graphics.setFont(getFont(360))
            this._DT1 = "痛" + CustomLists.SpelunkUpg[floor(this._GenINFO[58])][0] + "痕"
            if Spelunk_entry2 == -1:
                this._DT1 = "痛Locked_upgrade痕"
            graphics.drawString(
                this._DT1,
                round(325 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 391
            )
            this._DN1 = Spelunk_entry2
            this._DN2 = Spelunk("ShopUpgMaxLV", this._GenINFO[58], 0)
            if this._DN1 >= this._DN2:
                graphics.setFont(getFont(652))
                this._DT1 = "誠" + this._DN1 + "]" + this._DN2
            else:
                graphics.setFont(getFont(650))
                this._DT1 = if this._DN2 >= 9999 then "誠"
                  + this._DN1 else "誠" + this._DN1
                  + "]" + this._DN2
            if Spelunk_entry2 == -1:
                this._DT1 = "temp"
            graphics.drawString(
                this._DT1,
                round(325 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 402
            )
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.SpelunkUpg[floor(this._GenINFO[58])][12])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(CommaNotation(Spelunk("ShopUpgBonus", this._GenINFO[58], 1)))
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + Spelunk("ShopUpgBonus", this._GenINFO[58], 1)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            if this._GenINFO[58] == 2 or this._GenINFO[58] == 9:
                this._DN5 = 0
                for index4 in range(len(save.Spelunk[1])):
                    this._DN5 = round(this._DN5 + save.Spelunk[1][index4])
                this._DT1 = StringTools.replace(this._DT1, "^", str(CommaNotation(this._DN5)))
            if this._GenINFO[58] == 3:
                this._DN5 = 0
                for index5 in range(len(save.Spelunk[2])):
                    this._DN5 = round(this._DN5 + ceil(getLOG(save.Spelunk[2][index5])))
                this._DT1 = StringTools.replace(this._DT1, "^", str(CommaNotation(this._DN5)))
            if this._GenINFO[58] == 8:
                this._DN5 = 0
                for index6 in range(len(save.GetPlayersUsernames)):
                    temp = this._DN5
                    s = save.PlayerDATABASE
                    this._DN5 = round(temp + max(0, s[str(save.GetPlayersUsernames[index6])].Lv0[19]))
                this._DT1 = StringTools.replace(this._DT1, "^", str(CommaNotation(this._DN5)))
            if this._GenINFO[58] == 1 or this._GenINFO[58] == 10:
                this._DN5 = len(save.Spelunk[6])
                this._DT1 = StringTools.replace(this._DT1, "^", str(CommaNotation(this._DN5)))
            elif this._GenINFO[58] == 54
                or this._GenINFO[58] == 55
                or this._GenINFO[58] == 56:
                this._DN5 = 0
                for index7 in range(len(save.Spelunk[1])):
                    this._DN5 = round(this._DN5 + save.Spelunk[47][index7])
                this._DT1 = StringTools.replace(this._DT1, "^", str(CommaNotation(this._DN5)))
            if this._GenINFO[58] == 5:
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(10
                  * Spelunk("StaminaRegenRate", 0, 0))
                  / 10))
            elif this._GenINFO[58] == 6:
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(Spelunk("OverstimBonus_PerLV", 0, 0))))
            elif this._GenINFO[58] == 7:
                if Spelunk("AmberGain", 0, 0) > 1000000000:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(NotateNumber(Spelunk("AmberGain", 0, 0), "Big"))
                    )
                elif Spelunk("AmberGain", 0, 0) > 100:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(Spelunk("AmberGain", 0, 0)))
                    )
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(Spelunk("AmberGain", 0, 0), "MultiplierInfo")), "#", ""
                        )
                    )
                this._DT1 = StringTools.replace(this._DT1, "~", str(floor(10
                  * Spelunk("ShopUpgBonus", 7, 0))
                  / 10))
            elif this._GenINFO[58] == 19:
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(Spelunk("ShopUpgBonus", this._GenINFO[58], 0))))
            elif this._GenINFO[58] == 21:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    StringTools.replace(
                        str(NotateNumber(1 + 7
                          * Spelunk("ShopUpgBonus", this._GenINFO[58], 1)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
            elif this._GenINFO[58] == 25:
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(1
                  + Spelunk("ShopUpgBonus", this._GenINFO[58], 1))))
            elif this._GenINFO[58] == 27:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / Spelunk("ExaltDropChance", 0, 0)))
                )
                this._DT1 = StringTools.replace(this._DT1, "#", str(round(save.Spelunk[4][3])))
            elif this._GenINFO[58] == 28:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CommaNotation(1 / Spelunk("PrismaDropChance", 0, 0)))
                )
                this._DT1 = StringTools.replace(this._DT1, "#", str(round(save.Spelunk[4][4])))
            elif this._GenINFO[58] == 40:
                this._DT1 = StringTools.replace(
                    this._DT1, "$",
                    str(CustomLists.Spelunky[13][floor(Spelunk("BestToolUnlocked", 0, 0))])
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "#",
                    str(CustomLists.Spelunky[11][floor(Spelunk("BestToolUnlocked", 0, 0))])
                )
            else:
                this._DT1 = if this._GenINFO[58] == 43
                    then StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / max(Spelunk("GrandDiscoveries_FindChance", 0, 999), 0.0000001)))
                    )
                    else StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(Spelunk("ShopUpgBonus", this._GenINFO[58], 0)))
                    )
            if Spelunk_entry2 == -1:
                this._DT1 = "Unlock_this_upgrade_to_gain_access_to_its_bonuses..."
            this._DL1 = []
            this._DL1.push(488)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            for n in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[n]),
                    round(325 - graphics.font.getTextWidth(str(this._DL3[n]))
                      / Engine.SCALE / 2), round(445.5
                      + 17 * n - 8.5 * len(this._DL3))
                )
            if Spelunk_entry2 >= Spelunk("ShopUpgMaxLV", this._GenINFO[58], 0):
                graphics.setFont(getFont(650))
                graphics.drawString("艇", 631, 398)
                graphics.setFont(getFont(652))
                this._DT1 = "MAX_LV"
                graphics.drawString(
                    this._DT1,
                    round(680 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 443
                )
            else:
                graphics.setFont(getFont(472))
                this._DN1 = save.Spelunk[4][0]
                    / Spelunk("AmberDenominator", 0, 0)
                this._DN2 = Spelunk("ShopUpgCost", this._GenINFO[58], 0)
                    / Spelunk("AmberDenominator", 0, 0)
                this._Fonto = fontorealz("SpelunkyAmber", 0)
                graphics.setFont(this._Fonto)
                this._DT1 = if this._DN1 < 100000 and this._DN2 < 100000 then CommaNotation(floor(this._DN1))
                  + "]" + CommaNotation(ceil(this._DN2)) else NotateNumber(this._DN1, "Big")
                  + "]" + NotateNumber(this._DN2, "Big")
                if this._DN1 < this._DN2:
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    this._DT1,
                    round(681 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 26) / 2), 446
                )
                graphics.setFont(this._Fonto)
                graphics.drawString(
                    "列",
                    round(
                        683
                        - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 26)
                          / 2
                        + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                    ), 439
                )
                if Spelunk_entry2 == -1:
                    graphics.setFont(getFont(724))
                    if this._DN1 < this._DN2:
                        graphics.alpha = 0.4
                    graphics.drawString("|", 626, 397)
                    graphics.alpha = 1
                else:
                    graphics.setFont(getFont(650))
                    this._DT1 = "艘"
                    if isMouseDown()
                        and IsXYmouseWithinBounds(630, 730, 396, 436) == 1
                        or this._DN1 < this._DN2:
                        this._DT1 = "艇"
                    graphics.drawString(this._DT1, 631, 398)
        else:
            graphics.setFont(getFont(360))
            this._DT1 = "痛Spelunker_Shop痕"
            graphics.drawString(
                this._DT1,
                round(325 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 393
            )
            graphics.setFont(getFont(472))
            this._DT1 = "Welcome_in_stranger!_Select_any_upgrade_you_like..._@_If_ya_got_enough_amber,_it's_all_yours!"
            this._DL1 = []
            this._DL1.push(552)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(472)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            for index8 in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[index8]),
                    round(325 - graphics.font.getTextWidth(str(this._DL3[index8]))
                      / Engine.SCALE / 2), round(448
                      + 20 * index8 - 10 * len(this._DL3))
                )
    if this._GenINFO[49] == 3:
        if this._UIinventory16On[43][0] == 1:
            if this._GenINFO[105] == 1:
                this._UIinventory16[43][0].set_alpha(0)
            else:
                this._UIinventory16[43][0].set_alpha(1)
        if this._UIinventory16On[43][1] == 1:
            if this._GenINFO[105] == 1:
                this._UIinventory16[43][1].set_alpha(0)
            else:
                this._UIinventory16[43][1].set_alpha(1)
        if this._UIinventory16On[43][2] == 1:
            if this._GenINFO[105] == 1:
                this._UIinventory16[43][2].set_alpha(0)
            else:
                this._UIinventory16[43][2].set_alpha(1)
        if this._UIinventory16On[43][3] == 1:
            if this._GenINFO[105] == 1:
                this._UIinventory16[43][3].set_alpha(0)
            else:
                this._UIinventory16[43][3].set_alpha(1)
        if this._GenINFO[105] == 1:
            graphics.setFont(getFont(724))
            graphics.drawString("狡", 617, 110)
            graphics.drawString("状状状状", 38, 113)
            for index9 in range(4):
                graphics.alpha = 1
                this._DRI = index9
                graphics.setFont(getFont(724))
                graphics.drawString("映昔昔昔昔旗", round(40 + 179 * this._DRI), 160)
                if save.Spelunk[8][round(4 * (this._DRI + round(this._GenINFO[63])))] <= 0
                    and save.Spelunk[8][round(4 * (this._DRI + round(this._GenINFO[63])) + 1)] <= 0:
                    graphics.drawString("熱", round(39 + 179 * this._DRI), 132)
                    graphics.setFont(getFont(360))
                    graphics.alpha = 0.6
                    graphics.drawString(
                        "YOU_HAVE_NOT_READ",
                        round(124 + 179 * this._DRI
                          - graphics.font.getTextWidth("YOU_HAVE_NOT_READ")
                          / Engine.SCALE / 2), 173
                    )
                    graphics.drawString(
                        "A_SINGLE_PAGE_OF",
                        round(124 + 179 * this._DRI
                          - graphics.font.getTextWidth("A_SINGLE_PAGE_OF")
                          / Engine.SCALE / 2), 188
                    )
                    graphics.drawString(
                        "THIS_CHAPTER_YET...",
                        round(124 + 179 * this._DRI
                          - graphics.font.getTextWidth("THIS_CHAPTER_YET...")
                          / Engine.SCALE / 2), 203
                    )
                else:
                    graphics.drawString(
                        str(save.Number2Letter[round(27
                          + round(this._DRI + round(this._GenINFO[63])))]), round(39
                          + 179 * this._DRI), 132
                    )
                    for index10 in range(len(CustomLists.SpelunkChapters[round(this._DRI + round(this._GenINFO[63]))])):
                        this._DN4 = index10
                        graphics.setFont(getFont(724))
                        graphics.drawString("渓", round(40
                          + 179 * this._DRI), round(164
                          + 32 * index10))
                        this._DN1 = round(save.Spelunk[8][round(4
                          * (this._DRI + round(this._GenINFO[63]))
                          + index10)])
                        if this._DN1 > 0:
                            this._DL1 = CustomLists.SpelunkChapters[round(this._DRI
                              + round(this._GenINFO[63]))][index10]
                            this._DT1 = "(Lv." + this._DN1 + ")temp" + this._DL1[0]
                            this._DT1 = StringTools.replace(
                                this._DT1, "{",
                                str(NotateNumber(Spelunk("ChapterBonus", round(this._DRI + round(this._GenINFO[63])), index10), "Small"))
                            )
                            this._DT1 = StringTools.replace(
                                this._DT1, "}",
                                StringTools.replace(
                                    str(NotateNumber(Spelunk("ChapterBonus", round(this._DRI + round(this._GenINFO[63])), index10), "MultiplierInfo")), "#", ""
                                )
                            )
                            this._DL3 = this._DT1.split("|")
                            graphics.setFont(getFont(223))
                            graphics.alpha = 1
                            for temp in range(len(this._DL3)):
                                graphics.drawString(
                                    str(this._DL3[temp]),
                                    round(128 + 179 * this._DRI
                                      - graphics.font.getTextWidth(str(this._DL3[temp]))
                                      / Engine.SCALE / 2), round(13
                                      * temp + 32 * this._DN4
                                      + 175 - 8 * (len(this._DL3) - 1))
                                )
                        else:
                            graphics.setFont(getFont(360))
                            graphics.alpha = 0.6
                            graphics.drawString(
                                "UNREAD...",
                                round(128 + 179 * this._DRI
                                  - graphics.font.getTextWidth("UNREAD...")
                                  / Engine.SCALE / 2), round(174
                                  + 32 * this._DN4)
                            )
            graphics.alpha = 1
        else:
            graphics.setFont(getFont(724))
            graphics.drawString("狩", 617, 110)
            this._DN1 = len(save.Spelunk[6])
            this._DN2 = 0
            i = len(CustomLists.SpelunkRocks)
            for n in range(i):
                this._DN2 = round(this._DN2 + (len(CustomLists.SpelunkRocks[n]) - 1))
            graphics.setFont(getFont(109))
            if this._DN1 >= this._DN2:
                graphics.setFont(getFont(223))
            this._DT1 = "蕉Total_Discoveries: "
              + round(this._DN1) + "/" + round(this._DN2)
            if Spelunk("ShopUpgBonus", 43, 0) >= 1:
                graphics.alpha = min(100, 400 * abs(Trigg("sin", 0, 0.75))) / 100
                if Trigg("sin", 0, 0.75) >= 0:
                    graphics.setFont(getFont(109))
                    this._DN1 = Spelunk("GrandDiscoveries_Total", 0, 0)
                    t = 0
                    this._DN2 = 0
                    while t < len(CustomLists.SpelunkRocks):
                        t += 1
                        this._DN2 = round(this._DN2 + 10)
                    this._DT1 = "章Total_Grand_Discoveries: "
                      + round(this._DN1) + "/"
                      + round(this._DN2)
            graphics.drawString(this._DT1, 42, 116)
            graphics.alpha = 1
            graphics.alpha = 0.85
            for n in range(4):
                this._DRI = n
                if save.Spelunk[0][round(this._DRI + round(this._GenINFO[63]))] >= 1:
                    this._DT1 = str(CustomLists.Spelunky[14 = TunnelLoreBonus][round(this._DRI
                      + round(this._GenINFO[63]))])
                    this._Fonto = getFont(109)
                    graphics.alpha = (87 + 6 * Trigg("sin", 0.15 * n, 0.8)) / 100
                else:
                    this._DT1 = "You_have_not_discovered_this_lore_yet..."
                    this._Fonto = getFont(360)
                    graphics.alpha = 0.6
                this._DL1 = []
                this._DL1.push(157)
                this._DL1.push(0)
                this._DL1.push("")
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index11 in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[index11]),
                        round(128 + 179 * this._DRI
                          - graphics.font.getTextWidth(str(this._DL3[index11]))
                          / Engine.SCALE / 2), round(258
                          + 15 * index11 - 7.5 * (len(this._DL3) - 1))
                    )
                if round(n + round(this._GenINFO[63])) == 0
                    or save.Spelunk[0][round(max(0, n + round(this._GenINFO[63]) - 1))] >= 1:
                    graphics.setFont(getFont(724))
                    this._DT1 = "-"
                    for index12 in range(round(len(CustomLists.SpelunkRocks[round(this._DRI + round(this._GenINFO[63]))]) - 1)):
                        if CustomLists.SpelunkRocks[round(this._DRI + round(this._GenINFO[63]))][index12][0] in save.Spelunk[6]:
                            this._DT1 += "(-"
                        else:
                            this._DT1 += ")-"
                    if round(len(CustomLists.SpelunkRocks[round(this._DRI + round(this._GenINFO[63]))]) - 1) > 13:
                        this._DT1 = StringTools.replace(this._DT1, "-", "押")
                    graphics.drawString(
                        this._DT1,
                        round(124 + 179 * this._DRI
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 222
                    )
                    if Spelunk("ShopUpgBonus", 43, 0) >= 1:
                        for index13 in range(10):
                            if save.Spelunk[44][round(this._DRI + round(this._GenINFO[63]))] > index13:
                                this._DT1 = "突"
                            else:
                                this._DT1 = "究"
                            graphics.drawString(this._DT1, round(8
                              * index13 + 77 * floor(index13 / 5)
                              + 43 + 179 * this._DRI), round(133
                              + round(index13 - floor(index13 / 5)) % 2
                              * 11))
        graphics.alpha = 1
        graphics.setFont(getFont(724))
        graphics.drawString("{", round(38
          + this._GenINFO[63] / max(1, this._GenINFO[65])
          * 682), 301)
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `NotateNumber`, `Spelunk`, `Trigg`, `drawString`, `fontorealz`, `getLOG`, `getTextWidth`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `Lv0`, `MenuType2`, `Number2Letter`, `PlayerDATABASE`, `Spelunk`, `UserInfo`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `SpelunkRocks[*]`, `SpelunkRocks[*][*][0]`, `Spelunky[12][*]`, `Spelunky[13][*]`, `Spelunky[16][*]`, `Spelunky[2][*]`, `Spelunky[31][*]`, `Spelunky[6][*]`

```python
if this.wrapper.enabled and save.MenuType2 == 82:
    if save.OptionsListAccount[478] < 15:
        this._DN1 = -999
        if str(save.OptionsListAccount[478]) in ["0", "5", "9", "13", "14"]:
            if this._GenINFO[49] == 0:
                this._DN1 = 289
                this._DN2 = 140
        elif str(save.OptionsListAccount[478]) in ["1", "2", "10"]:
            if this._GenINFO[49] == 1:
                this._DN1 = 291
                this._DN2 = 6
        elif str(save.OptionsListAccount[478]) in ["3", "4", "11", "12"]:
            if this._GenINFO[49] == -1:
                this._DN1 = 40
                this._DN2 = 260
        elif str(save.OptionsListAccount[478]) in ["6", "7", "8"]
            and this._GenINFO[49] == 2:
            this._DN1 = 525
            this._DN2 = 164
        if this._DN1 != -999:
            graphics.setFont(getFont(724))
            graphics.drawString("성섯섯섯섯섯섯섯섯섭", round(this._DN1 - 4), this._DN2)
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.Spelunky[31][floor(save.OptionsListAccount[478])])
            this._DL1 = []
            this._DL1.push(188)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL3 = linesofText(this._DT1, this._DL1)
            for index in range(len(this._DL3)):
                graphics.drawString(
                    str(this._DL3[index]),
                    round(this._DN1 + 105 - graphics.font.getTextWidth(str(this._DL3[index]))
                      / Engine.SCALE / 2), round(this._DN2
                      + 51 + 17 * index - 8.5
                      * (len(this._DL3) - 1))
                )
    if this._GenINFO[49] == 4:
        if this._GenINFO[69] != -1:
            this._DT1 = str(CustomLists.Spelunky[16][floor(this._GenINFO[69])])
            this._DT1 = StringTools.replace(this._DT1, "{", str(Spelunk("ElixirEffectQTY", this._GenINFO[69], 0)))
        else:
            this._DT1 = "Elixirs_are_used_while_Spelunking,_and_refill_each_time_you_enter_a_new_delve!temp@_Hover_over_any_elixir_to_see_what_it_does!"
        this._DL1 = []
        this._DL1.push(490)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL3 = linesofText(this._DT1, this._DL1)
        graphics.setFont(this._Fonto)
        for n in range(len(this._DL3)):
            graphics.drawString(
                str(this._DL3[n]),
                round(491 - graphics.font.getTextWidth(str(this._DL3[n]))
                  / Engine.SCALE / 2), round(259
                  + 16 * n - 8 * (len(this._DL3) - 1))
            )
        graphics.setFont(getFont(724))
        for n in range(len(save.Spelunk[48])):
            graphics.drawString(
                "럼",
                round(
                    45 + 48
                    * round(
                        save.Spelunk[48][n] - 4
                        * floor(save.Spelunk[48][n] / 4)
                    )
                ),
                round(143 + 49 * floor(save.Spelunk[48][n] / 4))
            )
        if isMouseDown()
            and IsXYmouseWithinBounds(46, 234, 144, 286) == 1
            and this._GenINFO[178] <= 0:
            this._GenINFO[178] -= 1
            if this._GenINFO[178] <= -19:
                this._GenINFO[178] = 1
                this._DN1 = round(
                    floor((getMouseX() - 46) / 48) + 4
                    * floor((getMouseY() - 144) / 49)
                )
                if this._DN1 < Spelunk("ElixirsOwned", 0, 0):
                    if this._DN1 in save.Spelunk[48]:
                        HxOverrides.remove(save.Spelunk[48], this._DN1)
                    elif len(save.Spelunk[48]) < Spelunk("ElixirMemorizeSlots", 0, 0):
                        save.Spelunk[48].push(this._DN1)
    if this._GenINFO[49] == -1:
        graphics.setFont(getFont(724))
        this._DT1 = str(save.Number2Letter[floor(this._GenINFO[50])])
        graphics.drawString(this._DT1, 30, 1)
        graphics.drawString(":", 827, 2)
        if this._GenINFO[73] == 1:
            if this._GenINFO[74] > 0:
                this._GenINFO[74] -= 0.35
            graphics.alpha = 10 * (10 - this._GenINFO[74]) / 100
            graphics.drawString("[", round(10 - this._GenINFO[74] + 21), 70)
            graphics.alpha = 1
        graphics.setFont(getFont(259))
        this._DT1 = "DEPTH_" + round(this._GenINFO[70] + 1)
        if round(this._GenINFO[70] + 1) == 4:
            ActionBlock("CompleteSpelunkTut", "no", 3, 0)
        if round(this._GenINFO[70] + 1) == 7:
            ActionBlock("CompleteSpelunkTut", "no", 11, 0)
        this._DN1 = 0
        if this._DummyYoff > 50:
            this._DN1 = (this._DummyYoff - 100) / 4.7
            graphics.alpha = (2 * this._DummyYoff - 100) / 100
        elif this._DummyYoff > 0:
            this._DN1 = this._DummyYoff / 3.4
            graphics.alpha = (-2 * this._DummyYoff + 100) / 100
        graphics.drawString(this._DT1, 32, round(43 + this._DN1))
        graphics.alpha = 1
        i = round(len(this._GenINFO[78]) / 2)
        for n in range(i):
            this._DN5 = 32 + 32 * n
            if "temp" == this._GenINFO[78][round(2 * n)]:
                this._Fonto = fontorealz("SpelunkyAmber", 0)
                graphics.setFont(this._Fonto)
                this._DN1 = this._GenINFO[78][round(2 * n + 1)]
                  / Spelunk("AmberDenominator", 0, 0)
                this._DT1 = if this._DN1 < 1000000000
                    then str(CommaNotation(this._DN1))
                    else str(NotateNumber(this._DN1, "Big"))
                graphics.drawString(
                    this._DT1,
                    round(931 - graphics.font.getTextWidth(this._DT1 + "列")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "列",
                    round(931 - graphics.font.getTextWidth("列")
                      / Engine.SCALE), round(this._DN5
                      - 7)
                )
            elif "a" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(244))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(936 - graphics.font.getTextWidth(this._DT1 + "/")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "/",
                    round(936 - graphics.font.getTextWidth("/")
                      / Engine.SCALE), round(this._DN5
                      - 10)
                )
            elif "b" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(557))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "脑")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "脑",
                    round(937 - graphics.font.getTextWidth("脑")
                      / Engine.SCALE), round(this._DN5
                      - 5)
                )
            elif "c" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(107))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "爸")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "爸",
                    round(937 - graphics.font.getTextWidth("爸")
                      / Engine.SCALE), round(this._DN5
                      - 7.5)
                )
            elif "d" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(107))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "爪")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "爪",
                    round(937 - graphics.font.getTextWidth("爪")
                      / Engine.SCALE), round(this._DN5
                      - 10)
                )
            elif "e" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(108))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "爪")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "爪",
                    round(937 - graphics.font.getTextWidth("爪")
                      / Engine.SCALE), round(this._DN5
                      - 7)
                )
            elif "f" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(360))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "爸")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "爸",
                    round(937 - graphics.font.getTextWidth("爸")
                      / Engine.SCALE), round(this._DN5
                      - 7)
                )
            elif "g" == this._GenINFO[78][round(2 * n)]:
                graphics.setFont(getFont(324))
                this._DN1 = round(this._GenINFO[78][round(2 * n + 1)])
                this._DT1 = str(CommaNotation(this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + "爸")
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    "爸",
                    round(937 - graphics.font.getTextWidth("爸")
                      / Engine.SCALE), round(this._DN5
                      - 7.5)
                )
            elif not ("h" != this._GenINFO[78][round(2 * n)]
                and "i" != this._GenINFO[78][round(2 * n)]
                and "j" != this._GenINFO[78][round(2 * n)]
                and "k" != this._GenINFO[78][round(2 * n)]):
                this._DT3 = if "h" == this._GenINFO[78][round(2
                  * n)] then "蔑" else if "i" == this._GenINFO[78][round(2
                  * n)] then "蓬" else if "j" == this._GenINFO[78][round(2
                  * n)] then "蒸" else "蒲"
                graphics.setFont(getFont(319))
                this._DN1 = this._GenINFO[78][round(2 * n + 1)]
                this._DT1 = str(NotateNumber(this._DN1, "Big"))
                graphics.drawString(
                    this._DT1,
                    round(937 - graphics.font.getTextWidth(this._DT1 + this._DT3)
                      / Engine.SCALE), round(this._DN5)
                )
                graphics.drawString(
                    this._DT3,
                    round(937 - graphics.font.getTextWidth(this._DT3)
                      / Engine.SCALE), round(this._DN5
                      - 12)
                )
        if this._GenINFO[48] == 0:
            graphics.setFont(getFont(557))
            graphics.drawString("谷", 84, 423)
            this._DN1 = save.Spelunk[3][floor(this._GenINFO[71])]
            this._DN2 = Spelunk("StaminaMax", this._GenINFO[71], 0)
            this._DT1 = if this._DN2 > 999999 then NotateNumber(this._DN1, "Big")
              + "]" + NotateNumber(this._DN2, "Big") else CommaNotation(ceil(this._DN1))
              + "]" + CommaNotation(this._DN2)
            graphics.drawString(this._DT1, 142, 422)
            graphics.drawString(
                "戮",
                round(144 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 420
            )
        else:
            graphics.setFont(getFont(724))
            graphics.drawString("}", 26, 414)
        if this._GenINFO[77] == 1:
            for index2 in range(len(this._GenINFO[47])):
                if this._GenINFO[47][index2][0] == -2:
                    graphics.alpha = round(100
                      * this._GenINFO[47][index2][1].get_alpha())
                      / 100
                    this._DN1 = this._GenINFO[47][index2][6]
                    graphics.setFont(getFont(724))
                    graphics.drawString(
                        "&", round(470 + 36 * (this._DN1 - 12 * floor(this._DN1 / 12))
                          + -36 * floor(this._DN1 / 12)),
                        round(6 + 5 * Trigg("sin", 0, 1.3))
                    )
                    graphics.alpha = 1
                    break
        if Spelunk("ToolkitUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(557))
            this._DT1 = str(round(CustomLists.Spelunky[12][floor(this._GenINFO[92])]
              * Spelunk("StaminaCostMulti", 0, 0)))
            graphics.drawString(this._DT1, 87, 313)
            graphics.drawString(
                "戮",
                round(87 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 311
            )
            graphics.setFont(getFont(33))
            this._DT1 = str(CustomLists.Spelunky[13][floor(this._GenINFO[92])])
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 76:
                getFont(33).set_letterSpacing(-1)
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 76:
                getFont(33).set_letterSpacing(-2)
            graphics.drawString(this._DT1, 87, 328)
            getFont(33).set_letterSpacing(0)
        if Spelunk("CanWeUseAUTO", 0, 0) == 1:
            graphics.setFont(getFont(724))
            graphics.drawString("^", 570, 455)
            this._DT1 = if this._GenINFO[96] == 0 then "=" else str(["+", "杆", "权", "杂", "杀"][floor(this._GenINFO[143])])
            graphics.drawString(this._DT1, round(611 + this._CaveAutoXoff), 458)
        if Spelunk("ElixirsUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(80))
            for index3 in range(5):
                if this._GenINFO[80][index3] > 0
                    and this._UIinventory16On[21][round(index3 + 1)] == 1:
                    this._DT1 = str(round(this._GenINFO[80][index3]))
                    graphics.drawString(
                        this._DT1,
                        round(733 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 46 * index3),
                        round(10 + this._UIinventory16[21][index3
                          + 1].get_y() / Engine.SCALE)
                    )
        this._DN1 = 0
        for n in range(13): # walks save.Number2Letter[15..27]
            if this._GenINFO[107][n] >= 1 and "NA" != CustomLists.Spelunky[2][n]:
                this._DT1 = str(CustomLists.Spelunky[2][n])
                graphics.setFont(getFont(107))
                if n == 0:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(Spelunk("ElixirEffectQTY", 0, 0))))
                    graphics.setFont(getFont(251))
                elif n == 2:
                    graphics.setFont(getFont(108))
                elif n == 3:
                    if this._GenINFO[107][3] / 10 > 10000000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(this._GenINFO[107][3]
                              / 10 * Spelunk("ElixirEffectQTY", 3, 0), "Big"))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation(this._GenINFO[107][3]
                              / 10 * Spelunk("ElixirEffectQTY", 3, 0)))
                        )
                elif n == 4:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(5 / pow(1
                              + Spelunk("ElixirEffectQTY", 4, 0)
                              / 100, this._GenINFO[107][4]
                              - 1), "MultiplierInfo")), "#", ""
                        )
                    )
                    graphics.setFont(getFont(151))
                elif n == 5:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(this._GenINFO[107][5])))
                elif n == 6:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(this._GenINFO[107][6]
                      * Spelunk("ElixirEffectQTY", 6, 0))))
                    graphics.setFont(getFont(108))
                elif n == 7:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(this._GenINFO[107][7])))
                    graphics.setFont(getFont(244))
                elif n == 10:
                    this._DT1 = StringTools.replace(this._DT1, "$", round(100
                      * this._GenINFO[107][10])
                      + ("X_POW@腾@" + round(4 * this._GenINFO[107][10])
                      + "X@>"))
                    graphics.setFont(getFont(74))
                elif n == 12:
                    this._DT1 = StringTools.replace(this._DT1, "$", StringTools.replace(str(NotateNumber(1 + 10 * this._GenINFO[107][12] / 100, "MultiplierInfo")), "#", ""))
                    graphics.setFont(getFont(151))
                graphics.drawString(
                    this._DT1,
                    round(910 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(407
                      - 25 * this._DN1)
                )
                graphics.setFont(getFont(724))
                if n == 12:
                    graphics.drawString("期", 913, round(400 - 25 * this._DN1))
                else:
                    graphics.drawString(
                        str(save.Number2Letter[round(15 + n)]), 913, round(400
                          - 25 * this._DN1)
                    )
                this._DN1 = round(this._DN1 + 1)
        for n in range(len(this._GenINFO[76])):
            if not (this._GenINFO[76][n][0] != 2 and this._GenINFO[76][n][0] != 9):
                graphics.alpha = 80 * this._GenINFO[76][n][1].get_alpha() / 100
                this._DN1 = this._GenINFO[76][n][1].get_y()
                    / Engine.SCALE + this._GenINFO[76][n][1].get_height() / Engine.SCALE
                if this._GenINFO[76][n][0] == 2:
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "柯柠@New_Discovery@柠柯",
                        round(700 - graphics.font.getTextWidth("柯柠@New_Discovery@柠柯")
                          / Engine.SCALE / 2), round(this._DN1
                          + -32)
                    )
                else:
                    graphics.alpha = 100 * this._GenINFO[76][n][1].get_alpha() / 100
                    graphics.setFont(getFont(726))
                    graphics.drawString(
                        "`",
                        round(700 - graphics.font.getTextWidth("`")
                          / Engine.SCALE / 2), round(this._DN1
                          + -34)
                    )
                graphics.alpha = 100 * this._GenINFO[76][n][1].get_alpha() / 100
                if this._GenINFO[76][n][0] == 2:
                    graphics.setFont(getFont(564))
                    this._DT1 = str(CustomLists.SpelunkRocks[floor(this._GenINFO[76][n][4])][floor(this._GenINFO[76][n][3])][0])
                else:
                    graphics.setFont(getFont(324))
                    this._DT1 = CustomLists.Spelunky[6 = TunnelNames][floor(this._GenINFO[50])]
                      + ("_竜" + save.Spelunk[44][floor(this._GenINFO[50])])
                graphics.drawString(
                    this._DT1,
                    round(701 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN1
                      + -13)
                )
                setXForImage(
                    this._GenINFO[76][n][1],
                    round(
                        700
                        - max(70, graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)
                        - (this._GenINFO[76][n][1].get_width() / Engine.SCALE + 4)
                    )
                )
                graphics.alpha = 1
            if this._GenINFO[76][n][0] == 3:
                graphics.alpha = 100 * this._GenINFO[76][n][1].get_alpha() / 100
                graphics.setFont(getFont(472))
                this._DT1 = "縁@" + CustomLists.SpelunkRocks[floor(this._GenINFO[50])][round(len(CustomLists.SpelunkRocks[floor(this._GenINFO[50])])
                  - 1)][0] + "_Defeated@練"
                graphics.drawString(
                    this._DT1,
                    round(680 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 10
                )
                graphics.setFont(getFont(360))
                this._DT1 = "New_Bonus_added_to"
                graphics.drawString(
                    this._DT1,
                    round(680 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 29
                )
                this._DT1 = "Lore_Journal"
                graphics.drawString(
                    this._DT1,
                    round(680 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 43
                )
                graphics.alpha = 1
```

**Uses:** `ActionBlock`, `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `Spelunk`, `Trigg`, `drawString`, `fontorealz`, `getTextWidth`, `get_alpha`, `get_height`, `get_width`, `get_y`, `linesofText`, `push`, `setFont`, `set_letterSpacing`  
**Reads:** `CustomLists`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `Spelunk`  

### _event_8

**Inputs:** `graphics`, `t`, `i`

**Tables:** `LegendTalents[*]`, `LegendTalents[*][0]`, `LegendTalents[*][2]`, `LegendTalents[*][4]`, `LegendTalents[*][5]`, `Spelunky[26]`, `Spelunky[26][*]`, `Spelunky[27][*]`, `Spelunky[30][*]`

```python
Spelunk_entry2 = save.Spelunk[18][floor(this._DRI)]
Spelunk_entry = save.Spelunk[18][floor(this._GenINFO[133])]
if this.wrapper.enabled:
    if save.MenuType2 == 92:
        graphics.setFont(getFont(336))
        if save.OptionsListAccount[454] > 1000000000:
            graphics.drawString(
                str(NotateNumber(save.OptionsListAccount[454], "Big")), 254, 18
            )
        else:
            graphics.drawString(
                str(CommaNotation(save.OptionsListAccount[454])), 254, 18
            )
        if save.OptionsListAccount[464] > 0:
            graphics.setFont(getFont(726))
            graphics.drawString("피", 745, 16)
        if this._GenINFO[135] == 1:
            graphics.setFont(getFont(726))
            graphics.drawString("촉쳤쳤쳤쳤쳤쳤쳤쳤쳤쳤쳐", 213, 352)
            graphics.drawString("척", 479, 362)
            graphics.setFont(getFont(472))
            for index in range(9):
                if save.OptionsListAccount[464] > index:
                    graphics.drawString(
                        StringTools.replace(str(CustomLists.Spelunky[30][index]), "}", str(round(100
                          * (1 + 5 * (save.OptionsListAccount[464] - 8) / 100))
                          / 100)), round(225 + 260
                          * floor(index / 3) - 17
                          * floor(index / 6)), round(381
                          + 22 * (index - 3 * floor(index
                          / 3)))
                    )
        graphics.setFont(getFont(726))
        graphics.drawString("헤", 4, 6)
        graphics.drawString("휘", 12, 27)
        graphics.drawString("후후후후획", 24, 27)
        this._DN1 = save.OptionsListAccount[464]
        this._DT1 = "誠" + this._DN1
        this._Fonto = if this._DN1 < 3
            then getFont(650) else if this._DN1 < 8
            then getFont(651)
            else getFont(652)
        graphics.setFont(this._Fonto)
        this._Fonto.set_letterSpacing(-1)
        graphics.drawString(
            "WORKER_CLASS",
            round(65 - graphics.font.getTextWidth("WORKER_CLASS")
              / Engine.SCALE / 2), 31
        )
        this._Fonto.set_letterSpacing(0)
        graphics.drawString(
            this._DT1,
            round(65 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 48
        )
        graphics.setFont(getFont(726))
        this._DT1 = "황"
        graphics.drawString(
            this._DT1,
            round(155 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 35
        )
        graphics.drawString("하", 33, 84)
        if save.OptionsListAccount[454] < Thingies("Clam_Cost", 9, 0):
            graphics.drawString("픽", 33, 84)
            graphics.setFont(getFont(473))
            this._Fonto = getFont(473)
        else:
            graphics.setFont(getFont(472))
            this._Fonto = getFont(472)
        if Thingies("Clam_Cost", 9, 0) < 1000000:
            this._DT1 = str(CommaNotation(Thingies("Clam_Cost", 9, 0)))
        else:
            this._DT1 = str(NotateNumber(Thingies("Clam_Cost", 9, 0), "Big"))
        graphics.drawString(
            this._DT1,
            round(155 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 18)
              / 2 + 18), 48
        )
        graphics.setFont(getFont(726))
        graphics.drawString(
            "확",
            round(155 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 18)
              / 2), 46
        )
        graphics.setFont(getFont(109))
        this._DT1 = "Success_Chance:"
          + ceil(100 * Thingies("ClamPromochance", 0, 0))
          + "%"
        graphics.drawString(
            this._DT1,
            round(107 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 71
        )
        for i in range(9): # walks save.OptionsListAccount[455..463]
            this._DRI = i
            if not (i + -1 > save.OptionsListAccount[465]):
                if i > save.OptionsListAccount[465]:
                    if save.OptionsListAccount[454] >= Thingies("Clam_PearlUpgReq", i, 0):
                        save.OptionsListAccount[465] = round(i)
                    else:
                        graphics.alpha = (70 + 10 * Trigg("sin", 0, 2)) / 100
                        graphics.setFont(getFont(472))
                        if save.OptionsListAccount[454] > 1000000000:
                            this._DT1 = "Have_" + NotateNumber(
                                Thingies("Clam_PearlUpgReq", i, 0), "Big"
                            ) + "_pearls"
                        else:
                            this._DT1 = "Have_" + CommaNotation(Thingies("Clam_PearlUpgReq", i, 0))
                              + "_pearls"
                        graphics.drawString(
                            this._DT1,
                            round(339 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 239
                              * (this._DRI - 3 * floor(this._DRI / 3))), round(72
                              + 99 * floor(this._DRI / 3))
                        )
                        this._DT1 = "at_the_same_time"
                        graphics.drawString(
                            this._DT1,
                            round(339 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 239
                              * (this._DRI - 3 * floor(this._DRI / 3))), round(90
                              + 99 * floor(this._DRI / 3))
                        )
                        this._DT1 = "to_unlock_this_upgrade"
                        graphics.drawString(
                            this._DT1,
                            round(339 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 239
                              * (this._DRI - 3 * floor(this._DRI / 3))), round(108
                              + 99 * floor(this._DRI / 3))
                        )
                        graphics.alpha = 1
                else:
                    graphics.setFont(getFont(726))
                    graphics.drawString("휘후후후후후획", round(224
                      + 239 * (this._DRI - 3 * floor(this._DRI / 3))), round(49
                      + 99 * floor(this._DRI / 3)))
                    this._DT1 = "황"
                    graphics.drawString(
                        this._DT1,
                        round(380 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 239
                          * (this._DRI - 3 * floor(this._DRI / 3))), round(57
                          + 99 * floor(this._DRI / 3))
                    )
                    graphics.drawString("혜", round(418
                      + 239 * (this._DRI - 3 * floor(this._DRI / 3))), round(54
                      + 99 * floor(this._DRI / 3)))
                    if save.OptionsListAccount[454] < Thingies("Clam_Cost", this._DRI, 0):
                        graphics.drawString("혀", round(418
                          + 239 * (this._DRI - 3 * floor(this._DRI / 3))), round(54
                          + 99 * floor(this._DRI / 3)))
                        graphics.setFont(getFont(473))
                        this._Fonto = getFont(473)
                    else:
                        graphics.setFont(getFont(472))
                        this._Fonto = getFont(472)
                    if Thingies("Clam_Cost", this._DRI, 0) < 1000000:
                        this._DT1 = str(CommaNotation(Thingies("Clam_Cost", this._DRI, 0)))
                    else:
                        this._DT1 = str(NotateNumber(Thingies("Clam_Cost", this._DRI, 0), "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(376 - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 18) / 2
                          + 18 + 239 * (this._DRI
                          - 3 * floor(this._DRI / 3))), round(70
                          + 99 * floor(this._DRI
                          / 3))
                    )
                    graphics.setFont(getFont(726))
                    graphics.drawString(
                        "확",
                        round(376 - (this._Fonto.getTextWidth(this._DT1)
                          / Engine.SCALE + 18) / 2
                          + 239 * (this._DRI - 3
                          * floor(this._DRI / 3))), round(68
                          + 99 * floor(this._DRI
                          / 3))
                    )
                    graphics.setFont(getFont(650))
                    this._DT1 = str("PEARL_VALUE CLAM_COMRADES LUCKY_DAY MULTI-SCALPING FRUGALITY PURE_PEARLS ENCYSTATION_UP SHINIER_PEARLS ANTI_INFLATION".split(" ")[floor(this._DRI)])
                    getFont(650).set_letterSpacing(-1)
                    graphics.drawString(
                        this._DT1,
                        round(287 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 239
                          * (this._DRI - 3 * floor(this._DRI / 3))), round(53
                          + 99 * floor(this._DRI / 3))
                    )
                    getFont(650).set_letterSpacing(0)
                    this._DN1 = save.OptionsListAccount[455 + i]
                    this._DT1 = "誠" + this._DN1
                    if this._DN1 < 100:
                        graphics.setFont(getFont(95))
                    elif this._DN1 < 250:
                        graphics.setFont(getFont(650))
                    elif this._DN1 < 500:
                        graphics.setFont(getFont(651))
                    else:
                        graphics.setFont(getFont(652))
                    if this._DRI == 1 and Thingies("Clam_Mobs", 0, 0) >= 25:
                        graphics.setFont(getFont(652))
                        this._DT1 = "MAX"
                    graphics.drawString(
                        this._DT1,
                        round(287 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 239
                          * (this._DRI - 3 * floor(this._DRI / 3))), round(72
                          + 99 * floor(this._DRI / 3))
                    )
                    this._DT1 = str(CustomLists.Spelunky[27][floor(this._DRI)])
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Thingies("ClamBonuses", this._DRI, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    if this._DRI == 0:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(floor(Thingies("ClamPearlValue", 0, 0))))
                    elif this._DRI == 1:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(floor(Thingies("Clam_Mobs", 0, 0))))
                    elif this._DRI == 2 or this._DRI == 4:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(floor(10000
                          * (1 - 1 / (1 + Thingies("ClamBonuses", this._DRI, 0) / 100)))
                          / 100))
                    elif this._DRI == 5:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(floor(Thingies("Clam_BlackPearlValue", 0, 0))))
                    if this._DRI == 5 and Thingies("Clam_BlackPearlValue", 0, 0) < 100:
                        this._DT1 = "Upgrade_this_once_to_add_Pure_Pearls_to_the_Clam's_Drop_Table..."
                    this._DL1 = []
                    this._DL1.push(190)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL3 = linesofText(this._DT1, this._DL1)
                    graphics.setFont(this._Fonto)
                    for index2 in range(len(this._DL3)):
                        graphics.drawString(
                            str(this._DL3[index2]),
                            round(342 + 239 * (this._DRI - 3 * floor(this._DRI / 3))
                              - graphics.font.getTextWidth(str(this._DL3[index2]))
                              / Engine.SCALE / 2), round(109
                              + 99 * floor(this._DRI / 3)
                              + 16 * index2 - 8 * (len(this._DL3) - 1))
                        )
    if save.MenuType2 == 91:
        for i in range(50):
            if "filler" != CustomLists.LegendTalents[floor(CustomLists.Spelunky[26 = LegendTalentOrder][i])][0]:
                this._DRI = CustomLists.Spelunky[26 = LegendTalentOrder][i]
                this._DT1 = "LV@" + Spelunk_entry2
                if Spelunk_entry2 >= Thingies("LegendTalent_MaxLV", this._DRI, 0):
                    graphics.setFont(getFont(652))
                elif Spelunk_entry2 < 1:
                    graphics.setFont(getFont(95))
                elif Spelunk_entry2 < 2:
                    graphics.setFont(getFont(650))
                else:
                    graphics.setFont(getFont(651))
                graphics.drawString("~", round(35
                  + 58 * (i - 10 * floor(i / 10))), round(83
                  + 64 * floor(i / 10)))
                graphics.drawString(
                    this._DT1,
                    round(70 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 58
                      * (i - 10 * floor(i / 10))), round(89
                      + 64 * floor(i / 10))
                )
        if this._GenINFO[133] == -1:
            if len(this._UIinventory16[80]) > 49
                and this._UIinventory16On[80][50] == 1
                and this._UIinventory16On[81] == 1:
                this._UIinventory16[81].set_alpha(0)
                this._UIinventory16[80][50].set_alpha(0)
            graphics.setFont(getFont(726))
            this._DT1 = "*"
            graphics.drawString(
                this._DT1,
                round(330 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 370
            )
            graphics.setFont(getFont(109))
            this._DT1 = "Available_Points:temp" + round(
                Thingies("LegendPTS_owned", 0, 0)
                - Thingies("LegendPTS_spent", 0, 0)
            )
            graphics.drawString(
                this._DT1,
                round(330 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 406
            )
            this._DT1 = "Bonuses_affect_all_players._You'll_get_+1_Point_when_you_reach_Class_LV_"
              + round(max(500, 100 * floor(save.Lv0[0] / 100) + 100))
            graphics.drawString(
                this._DT1,
                round(330 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 436
            )
        else:
            this._UIinventory16[81].set_alpha(1)
            this._UIinventory16[80][50].set_alpha(1)
            this._DL1 = CustomLists.LegendTalents[floor(this._GenINFO[133])]
            graphics.setFont(getFont(33))
            this._DN2 = CustomLists.Spelunky[26 = LegendTalentOrder].indexOf(str(this._GenINFO[133]))
            graphics.drawString(this._DL1[0]
              + "temp[" + ["Yellow", "Red", "Brown", "Green", "White"][floor(this._DN2
              / 10)] + "temp" + round(this._DN2
              - 10 * floor(this._DN2 / 10)
              + 1) + "\\", 122, 369)
            if Spelunk_entry < Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0):
                graphics.drawString("NEXT_LV", 122, 423)
            this._DT1 = "PTS;" + round(
                Thingies("LegendPTS_owned", 0, 0)
                - Thingies("LegendPTS_spent", 0, 0)
            )
            graphics.drawString(
                this._DT1,
                round(589 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 436
            )
            this._DT1 = "LV@" + Spelunk_entry
              + "]" + Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0)
            graphics.drawString(
                this._DT1,
                round(79 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 436
            )
            for index3 in range(2):
                this._DT1 = if index3 == 0 then str(this._DL1[5]) else str(CustomLists.LegendTalents[floor(this._GenINFO[133])][4])
                this._DN1 = CustomLists.LegendTalents[floor(this._GenINFO[133])][2]
                  * (Spelunk_entry + index3)
                this._DT1 = StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN1)))
                this._DT1 = StringTools.replace(this._DT1, "}", StringTools.replace(str(NotateNumber(1 + this._DN1 / 100, "MultiplierInfo")), "#", ""))
                if this._GenINFO[133] == 2:
                    this._DT1 = StringTools.replace(this._DT1, "$", str((2
                      + this._DN1 / 100)))
                elif this._GenINFO[133] == 33:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        StringTools.replace(
                            str(NotateNumber(WorkbenchStuff("TotalGildedBoostio", 0, 0), "MultiplierInfo")), "#", ""
                        )
                    )
                if this._GenINFO[133] == 37:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(Thingies("GuaranteedCrystalMobs", 0, 0))))
                if this._GenINFO[133] == 39:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(Thingies("SuperTalentPTS_LVgiven", 0, 0))))
                graphics.setFont(getFont(109))
                if index3 == 0:
                    this._DL1 = []
                    this._DL1.push(390)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL3 = linesofText(this._DT1, this._DL1)
                    for index4 in range(len(this._DL3)):
                        graphics.drawString(str(this._DL3[index4]), 127, round(385
                          + 16 * index4))
                elif Spelunk_entry < Thingies("LegendTalent_MaxLV", this._GenINFO[133], 0):
                    graphics.drawString(this._DT1, 127, 439)
    if save.MenuType2 == 89:
        graphics.setFont(getFont(726))
        graphics.drawString("temp", 3, 3)
        graphics.setFont(getFont(259))
        this._DT1 = "|"
        graphics.drawString(
            this._DT1,
            round(266 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 361
        )
        graphics.alpha = (85 + 10 * Trigg("sin", 0, 1.3)) / 100
        this._DT1 = StringTools.replace(
            str(NotateNumber(Gallery("GalleryBonusMulti", 0, 0), "MultiplierInfo")), "#", "~"
        )
        graphics.drawString(
            this._DT1,
            round(266 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 375
        )
        graphics.alpha = 1
        if this._GenINFO[131] == 1:
            graphics.setFont(getFont(726))
            graphics.drawString("^", 352, 355)
        if this._UIinventory16On[72] == 1 and this._GenINFO[127] > 0:
            if this._GenINFO[127] > 100:
                _GenINFO_value = "EquipmentNametagReplica"
                  + round(this._GenINFO[127] - 100)
                s = save.ItemDefinitionsGET
                if _GenINFO_value in save.ItemDefinitionsGET:
                    graphics.setFont(getFont(33))
                    s = save.ItemDefinitionsGET
                    this._DT1 = StringTools.replace(StringTools.replace(str(s[_GenINFO_value].displayName), "|", "temp"), "_Nametag", "")
                    graphics.drawString(
                        this._DT1,
                        round(285 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 413
                    )
                    for index5 in range(2):
                        s = save.ItemDefinitionsGET
                        if "0" != s[_GenINFO_value]["UQ" + round(index5 + 1) + "txt"]:
                            graphics.setFont(getFont(724))
                            graphics.drawString("~", 195, round(430 + 19 * index5))
                            graphics.setFont(getFont(109))
                            r = save.ItemDefinitionsGET
                            s = str(r[_GenINFO_value]["UQ" + round(index5 + 1) + "val"])
                            r = save.ItemDefinitionsGET
                            this._DT1 = str(s) + r[_GenINFO_value]["UQ"
                              + round(index5 + 1) + "txt"]
                            graphics.drawString(
                                this._DT1,
                                round(285 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), round(433
                                  + 19 * index5)
                            )
            else:
                _GenINFO_value2 = "Trophy" + round(this._GenINFO[127])
                s = save.ItemDefinitionsGET
                if _GenINFO_value2 in save.ItemDefinitionsGET:
                    graphics.setFont(getFont(33))
                    s = save.ItemDefinitionsGET
                    this._DT1 = StringTools.replace(str(s[_GenINFO_value2].displayName), "|", "temp")
                    graphics.drawString(
                        this._DT1,
                        round(285 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 413
                    )
                    for index6 in range(2):
                        s = save.ItemDefinitionsGET
                        if "0" != s[_GenINFO_value2]["UQ" + round(index6 + 1) + "txt"]:
                            graphics.setFont(getFont(724))
                            graphics.drawString("~", 195, round(430 + 19 * index6))
                            graphics.setFont(getFont(109))
                            r = save.ItemDefinitionsGET
                            s = str(r[_GenINFO_value2]["UQ"
                              + round(index6 + 1) + "val"])
                            r = save.ItemDefinitionsGET
                            this._DT1 = str(s) + r[_GenINFO_value2]["UQ"
                              + round(index6 + 1) + "txt"]
                            graphics.drawString(
                                this._DT1,
                                round(285 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), round(433
                                  + 19 * index6)
                            )
        if this._UIinventory16[68].get_alpha() > 0:
            graphics.alpha = 100 * this._UIinventory16[68].get_alpha() / 100
            this._DN4 = this._UIinventory16[68].get_x() / Engine.SCALE
            this._DN5 = this._UIinventory16[68].get_y() / Engine.SCALE
            if this._GenINFO[126] == 1 or this._GenINFO[126] == 2:
                this._DT1 = "`"
            elif not (this._GenINFO[126] != 3 and this._GenINFO[126] != 4):
                this._DT1 = "."
            graphics.setFont(getFont(724))
            graphics.drawString(
                this._DT1,
                round(210 + this._DN4 + -graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(13
                  + this._DN5)
            )
            graphics.drawString("镇", round(58 + this._DN4), round(11 + this._DN5))
            if this._GenINFO[126] == 1:
                this._DL1 = []
                this._DT1 = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
                for i in range(len(this._DT1.split(","))):
                    if cache.DNSM.GalleryTrophyBonTOT[str(this._DT1.split(",")[i])] > 0:
                        this._DL1.push(
                            "+"
                            + CommaNotation(ceil(cache.DNSM.GalleryTrophyBonTOT[str(this._DT1.split(",")[i])]))
                              + "temp" + this._DT1.split(",")[i]
                        )
                t = 0
                while t < len(CustomMaps.IDforETCbonus):
                    if not ((i = t++) >= 31 and i <= 42):
                        s = cache.DNSM.GalleryTrophyBonTOT
                        if cache.DNSM.GalleryTrophyBonTOT[str(CustomMaps.IDforETCbonus[str(round(i + 1))])] is set:
                            s = this._DL1
                            s.push(
                                "+"
                                + CommaNotation(ceil(cache.DNSM.GalleryTrophyBonTOT[str(CustomMaps.IDforETCbonus[str(round(i + 1))])]))
                                + CustomMaps.IDforETCbonus[str(round(i + 1))]
                            )
                for i in range(len(this._DL1)):
                    graphics.setFont(getFont(724))
                    graphics.drawString("~", round(15
                      + this._DN4 + 207 * (i - 2 * floor(i / 2))), round(44
                      + this._DN5 + 19 * floor(i / 2)))
                    graphics.setFont(getFont(109))
                    this._DT1 = str(this._DL1[i])
                    graphics.drawString(this._DT1, round(22
                      + this._DN4 + 207 * (i - 2 * floor(i / 2))), round(48
                      + this._DN5 + 19 * floor(i / 2)))
            elif this._GenINFO[126] == 2 or this._GenINFO[126] == 4:
                this._DT1 = if this._GenINFO[126] == 2
                    then "Ah,_trophies..._they_now_give_their_bonuses_to_all_players_all_the_time._This_way,_you_can_wear_any_trophy_you_like!CustomMaps.IDforETCbonus@___@_How_much_of_their_bonus,_you_ask?CustomMaps.IDforETCbonus@CustomMaps.IDforETCbonus*By_default,_trophies_give_just_30%_of_their_bonus._@CustomMaps.IDforETCbonus*Trophies_in_showcase_slots_however_give_more_of_their_bonus_as_shown_below:CustomMaps.IDforETCbonus@_耐_@___@___@CustomMaps.IDforETCbonus"
                    else "The_nametags..._they_also_give_their_bonuses_to_everyone_all_the_time_so_you_can_wear_whichever_one_you_like._@___@_How_much_of_their_bonus,_you_ask?CustomMaps.IDforETCbonus@CustomMaps.IDforETCbonus*By_default,_all_nametags_give_the_entire_bonus._@CustomMaps.IDforETCbonus*Collecting_multiple_of_the_same_nametag,_shown_by_the_dots_under_it,_will_increase_the_bonus_given肥_肢_@CustomMaps.IDforETCbonus*2_of_the_same_nametag_gives_1.60x_higher_bonus肥_肖_@CustomMaps.IDforETCbonus*3_of_the_same_nametag_gives_2.00x_higher_bonus肥_肋_@CustomMaps.IDforETCbonus*4_of_the_same_nametag_gives_2.30x_higher_bonus肥_肉_@CustomMaps.IDforETCbonus*5_of_the_same_nametag_gives_2.50x_higher_bonus肥_職"
                this._DL1 = []
                this._DL1.push(365)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index7 in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[index7]),
                        round(210 + this._DN4 - graphics.font.getTextWidth(str(this._DL3[index7]))
                          / Engine.SCALE / 2), round(143
                          + this._DN5 + 18 * index7
                          - 9 * (len(this._DL3) - 1))
                    )
            elif this._GenINFO[126] == 3:
                this._DL1 = []
                this._DT1 = "Weapon_Power,STR,AGI,WIS,LUK,Defence"
                for i in range(len(this._DT1.split(","))):
                    if cache.DNSM.GalleryNametagBonTOT[str(this._DT1.split(",")[i])] > 0:
                        this._DL1.push(
                            "+"
                            + CommaNotation(ceil(cache.DNSM.GalleryNametagBonTOT[str(this._DT1.split(",")[i])]))
                            + "CustomMaps.IDforETCbonus" + this._DT1.split(",")[i]
                        )
                t = 0
                while t < len(CustomMaps.IDforETCbonus):
                    i = t
                    t += 1
                    if not (i >= 31 and i <= 42):
                        s = cache.DNSM.GalleryNametagBonTOT
                        if cache.DNSM.GalleryNametagBonTOT[str(CustomMaps.IDforETCbonus[str(round(i + 1))])] is set:
                            s = this._DL1
                            s.push(
                                "+"
                                + CommaNotation(ceil(cache.DNSM.GalleryNametagBonTOT[str(CustomMaps.IDforETCbonus[str(round(i + 1))])]))
                                + CustomMaps.IDforETCbonus[str(round(i + 1))]
                            )
                for i in range(len(this._DL1)):
                    graphics.setFont(getFont(724))
                    graphics.drawString("~", round(15
                      + this._DN4 + 207 * (i - 2 * floor(i / 2))), round(44
                      + this._DN5 + 19 * floor(i / 2)))
                    graphics.setFont(getFont(109))
                    this._DT1 = str(this._DL1[i])
                    graphics.drawString(this._DT1, round(22
                      + this._DN4 + 207 * (i - 2 * floor(i / 2))), round(48
                      + this._DN5 + 19 * floor(i / 2)))
```

**Uses:** `CommaNotation`, `Gallery`, `NotateNumber`, `Thingies`, `Trigg`, `WorkbenchStuff`, `drawString`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`  
**Reads:** `CustomLists`, `CustomMaps`, `DNSM`, `ItemDefinitionsGET`, `Lv0`, `MenuType2`, `OptionsListAccount`, `Spelunk`  

### _event_9

**Inputs:** `graphics`, `t`, `i`

**Tables:** `CoralReef[*][0]`, `CoralReef[*][11]`, `CoralReef[*][12]`, `CoralReef[*][1]`, `CoralReef[*][4]`, `OrbletMarket`, `OrbletMarket[*]`, `OrbletMarket[*][0]`, `OrbletMarket[*][3]`, `OrbletMarket[*][6]`, `Spelunky[23][*]`, `Spelunky[25][*]`, `TowerInfo[*][0]`, `ZenithMarket`, `ZenithMarket[*]`, `ZenithMarket[*][0]`, `ZenithMarket[*][3]`, `ZenithMarket[*][6]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 86:
        if save.OptionsListAccount[426] == 0:
            graphics.setFont(getFont(472))
            this._DT1 = str(NotateNumber(20000000, "Big"))
            graphics.drawString(
                this._DT1,
                round(
                    this._UIinventory16[58].get_x() / Engine.SCALE
                    + (102 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                ),
                round(this._UIinventory16[58].get_y() / Engine.SCALE + 89)
            )
        else:
            for index in range(6): # walks save.OptionsListAccount[427..432]
                this._DRI = index
                if index == 0
                    or this._GenINFO[119] >= str(this._GenINFO[118]).split(",")[index]:
                    this._DN1 = Thingies("CoralKidUpgCost", index, 0)
                    if save.Divinity[24] < this._DN1:
                        this._UIinventory16[59][index].set_alpha(0.5)
                    else:
                        this._UIinventory16[59][index].set_alpha(1)
                    this._DT1 = "(Lv." + round(save.OptionsListAccount[round(427
                      + index)]) + ")temp" + CustomLists.Spelunky[25][index]
                    this._DT1 = StringTools.replace(this._DT1, "{", str(round(10
                      * Thingies("CoralKidUpgBonus", index, 0))
                      / 10))
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Thingies("CoralKidUpgBonus", index, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    if index == 3:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(save.Lv0[14]))
                    elif index == 2:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            StringTools.replace(
                                str(NotateNumber(pow(1
                                  + Thingies("CoralKidUpgBonus", 2, 0)
                                  / 100, max(0, save.Divinity[25] - 10)), "MultiplierInfo")), "#", ""
                            )
                        )
                    elif index == 4:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation((save.Spelunk[13][0]
                              + (save.Spelunk[13][1] + (save.Spelunk[13][2] + (save.Spelunk[13][3] + (save.Spelunk[13][4] + save.Spelunk[13][5])))))
                              * Thingies("CoralKidUpgBonus", index, 0)))
                        )
                    this._DT1 = StringTools.replace(
                        this._DT1, "^",
                        StringTools.replace(
                            str(NotateNumber(1 + (1
                              + Thingies("CoralKidUpgBonus", 3, 0)
                              / 100) * save.Lv0[14]
                              / (60 + save.Lv0[14]), "MultiplierInfo")), "#", ""
                        )
                    )
                    if index == 0 and Companions(0 = King Doot) == 1:
                        this._DT1 = StringTools.replace(this._DT1, "linking_the_divinity_of_your_choice_to_ALL_players!", "unlocking_Ballthezar_who_increases_Gold_Ball_gain_by_50%!")
                    this._DL1 = []
                    this._DL1.push(420)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL3 = linesofText(this._DT1, this._DL1)
                    graphics.setFont(this._Fonto)
                    for temp in range(len(this._DL3)):
                        graphics.drawString(
                            str(this._DL3[temp]),
                            round(this._UIinventory16[58].get_x() / Engine.SCALE + 30),
                            round(this._UIinventory16[58].get_y()
                              / Engine.SCALE + 116 + 17
                              * temp + 42 * this._DRI)
                        )
                    graphics.setFont(getFont(726))
                    this._DT1 = "?"
                    graphics.drawString(
                        this._DT1,
                        round(
                            this._UIinventory16[58].get_x() / Engine.SCALE
                            + (498 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2)
                        ),
                        round(this._UIinventory16[58].get_y()
                          / Engine.SCALE + 117 + 42
                          * index)
                    )
                    graphics.setFont(getFont(472))
                    this._DT1 = str(NotateNumber(this._DN1, "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(
                            this._UIinventory16[58].get_x() / Engine.SCALE
                            + (498 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2)
                        ),
                        round(this._UIinventory16[58].get_y()
                          / Engine.SCALE + 131 + 42
                          * index)
                    )
                else:
                    if this._GenINFO[119] >= str(this._GenINFO[118]).split(",")[floor(max(0, index - 1))]
                        and this._GenINFO[119] < str(this._GenINFO[118]).split(",")[index]:
                        graphics.setFont(getFont(472))
                        this._DT1 = "Requires_Total_Divinity_LV_of_"
                          + str(this._GenINFO[118]).split(",")[index]
                          + "_across_all_players"
                        graphics.drawString(
                            this._DT1,
                            round(
                                this._UIinventory16[58].get_x() / Engine.SCALE
                                + (301 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2)
                            ),
                            round(this._UIinventory16[58].get_y()
                              / Engine.SCALE + 116 + 42
                              * index)
                        )
                        graphics.setFont(getFont(109))
                        this._DT1 = "(You_current_Total_Lv:" + this._GenINFO[119] + ")"
                        graphics.drawString(
                            this._DT1,
                            round(
                                this._UIinventory16[58].get_x() / Engine.SCALE
                                + (301 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2)
                            ),
                            round(this._UIinventory16[58].get_y()
                              / Engine.SCALE + 135 + 42
                              * index)
                        )
                    else:
                        graphics.setFont(getFont(726))
                        graphics.drawString(
                            "=",
                            round(
                                this._UIinventory16[58].get_x() / Engine.SCALE
                                + (274 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2)
                            ),
                            round(this._UIinventory16[58].get_y()
                              / Engine.SCALE + 116 + 42
                              * index)
                        )
                    this._UIinventory16[59][index].set_alpha(0)
    if save.MenuType2 == 85:
        if this._GenINFO[115] == 1:
            graphics.setFont(getFont(726))
            graphics.drawString("]", round(_UIinventory16_value
              - 168), round(this._UIinventory16[57][0].get_y()
              / Engine.SCALE))
        t = 0
        _UIinventory16_value = this._UIinventory16[57][0].get_x() / Engine.SCALE
        while t < 9:
            s = t
            t += 1
            if s < save.Spelunk[4][6]:
                this._UIinventory16[57][s
                  + 10].set_rotation(15 * Trigg("sin", -0.1 * s, 1.1))
                this._UIinventory16[57][s + 10].set_alpha(1)
                graphics.setFont(getFont(109))
                this._DT1 = "+100_Max_LV_for"
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (116 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(47
                      + 47 * s)
                )
                this._DT1 = str(CustomLists.TowerInfo[round(18 + s)][0])
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (116 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(62
                      + 47 * s)
                )
                graphics.setFont(getFont(726))
                graphics.drawString("[", round(_UIinventory16_value
                  + 185), round(50 + 47 * s))
                graphics.setFont(getFont(109))
                this._DT1 = str(CustomLists.Spelunky[23][s])
                this._DT1 = StringTools.replace(this._DT1, "{", str(floor(10
                  * Thingies("DancingCoralBonus", s, 999))
                  / 10))
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Thingies("DancingCoralBonus", s, 999)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (291 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(41
                      + 47 * s)
                )
                this._DT1 = "per_" + CustomLists.TowerInfo[round(18 + s)][0] + "_LV"
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (291 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(55
                      + 47 * s)
                )
                this._DT1 = "above_Lv.200"
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (291 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(69
                      + 47 * s)
                )
            elif s == save.Spelunk[4][6]:
                this._UIinventory16[57][s + 10].set_alpha(0.7)
                getFont(33).set_letterSpacing(-1)
                graphics.setFont(getFont(33))
                this._DT1 = "Reef_Coral;Vibrant_Coral;Glowing_Coral;Char_Coral;Neon_Coral;Aegean_Coral;Gilded_Coral;Twisted_Coral;Eternal_Coral;"
                this._DT1 = "BUY_THIS_DANCE_FOR_"
                  + ceil(Thingies("DancingCoralCOST", s, 0))
                  + "temp" + this._DT1.split(";")[s]
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (180 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(46
                      + 47 * s)
                )
                getFont(33).set_letterSpacing(0)
                graphics.setFont(getFont(109))
                this._DT1 = "(Generated_Daily_in_Town);(Dropped_by_Shellslugs);(Dropped_by_Litterfish);(Dropped_by_Coralcave_Crab);(Dropped_by_Eggroll);(Dropped_by_Ancientfish);(Dropped_by_RIPtide);(Dropped_by_RIPtide);(Dropped_by_RIPtide)"
                this._DT1 = str(this._DT1.split(";")[s])
                graphics.drawString(
                    this._DT1,
                    round(_UIinventory16_value
                      + (180 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(64
                      + 47 * s)
                )
                graphics.setFont(getFont(726))
                graphics.drawString("<", round(314
                  + _UIinventory16_value), round(42
                  + 47 * s))
                if s == 0
                    and save.Spelunk[4][5] < ceil(Thingies("DancingCoralCOST", s, 0))
                    or s > 0
                    and save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED["Coral" + s] < ceil(Thingies("DancingCoralCOST", s, 0)):
                    graphics.drawString(">", round(314
                      + _UIinventory16_value), round(42
                      + 47 * s))
            else:
                this._UIinventory16[57][s + 10].set_alpha(0)
                graphics.setFont(getFont(726))
                graphics.drawString("|", round(6
                  + 13 * s % 8 * 1.3 + _UIinventory16_value), round(45
                  + 47 * s))
                graphics.drawString("\\", round(125
                  + _UIinventory16_value), round(43
                  + 47 * s))
    if save.MenuType2 == 84 and this._UIinventory16On[56][0] == 1:
        graphics.setFont(getFont(259))
        graphics.drawString(
            str(max(0, floor(save.OptionsListAccount[418]))),
            round(this._UIinventory16[56][0].get_x() / Engine.SCALE + 34),
            round(126 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
        )
        this._DN1 = save.OptionsListAccount[419]
          + (save.OptionsListAccount[420]
          + (save.OptionsListAccount[421] + save.OptionsListAccount[422]))
        for s in range(4): # walks save.OptionsListAccount[419..422]
            if this._DN1 < str(this._GenINFO[112]).split(",")[s]:
                graphics.setFont(getFont(107))
                graphics.drawString(
                    "|",
                    round(this._UIinventory16[56][0].get_x()
                      / Engine.SCALE + (16 + 83 * s)),
                    round(19 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
                )
                graphics.setFont(getFont(80))
                this._DT1 = str(round(str(this._GenINFO[112]).split(",")[s]
                  - this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(
                        this._UIinventory16[56][0].get_x() / Engine.SCALE + 52
                        + 83 * s - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2
                    ),
                    round(59 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
                )
            else:
                graphics.setFont(getFont(80))
                this._DT1 = "|" + round(save.OptionsListAccount[round(419 + s)])
                graphics.drawString(
                    this._DT1,
                    round(
                        this._UIinventory16[56][0].get_x() / Engine.SCALE + 52
                        + 83 * s - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2
                    ),
                    round(61 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
                )
                graphics.setFont(getFont(95))
                graphics.drawString(
                    str(Thingies("HoopsUpgCost", s, 0)),
                    round(this._UIinventory16[56][0].get_x()
                      / Engine.SCALE + (40 + 83 * s)),
                    round(72 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
                )
                graphics.drawString(
                    "蒙",
                    round(this._UIinventory16[56][0].get_x()
                      / Engine.SCALE + (51 + 83 * s)),
                    round(73 + this._UIinventory16[56][0].get_y() / Engine.SCALE)
                )
        if this._GenINFO[113] == -1
            or floor(save.OptionsListAccount[418]) < Thingies("HoopsUpgCost", max(0, this._GenINFO[113]), 0):
            graphics.setFont(getFont(107))
            graphics.drawString(
                "`",
                round(this._UIinventory16[56][0].get_x() / Engine.SCALE + 278),
                round(this._UIinventory16[56][0].get_y() / Engine.SCALE + 109)
            )
        this._DT1 = str(["Select_an_upgrade,_these_bonuses_are_permanent_and_affect_the_rest_of_the_game!", "+{%_Damage_to_Monsters", "+{%_Coins_dropped_by_monsters", "+{%_Class_EXP_when_killing_monsters", "+{%_Efficiency_for_all_Skills,_like_Mining_and_Choppin!"][round(this._GenINFO[113]
          + 1)])
        if this._GenINFO[113] >= 0:
            this._DT1 = StringTools.replace(this._DT1, "{", str(save.OptionsListAccount[round(419
              + this._GenINFO[113])]))
        this._DL1 = []
        this._DL1.push(192)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL3 = linesofText(this._DT1, this._DL1)
        graphics.setFont(this._Fonto)
        for s in range(len(this._DL3)):
            graphics.drawString(
                str(this._DL3[s]),
                round(
                    this._UIinventory16[56][0].get_x() / Engine.SCALE
                    + (168 - graphics.font.getTextWidth(str(this._DL3[s]))
                      / Engine.SCALE / 2)
                ),
                round(this._UIinventory16[56][0].get_y()
                  / Engine.SCALE + 119 + 15
                  * s - 7.5 * (len(this._DL3) - 1))
            )
    if save.MenuType2 == 88 and this._UIinventory16On[61][0] == 1:
        graphics.setFont(getFont(259))
        graphics.drawString(
            str(max(0, floor(save.OptionsListAccount[434]))),
            round(this._UIinventory16[61][0].get_x() / Engine.SCALE + 34),
            round(126 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
        )
        this._DN1 = save.OptionsListAccount[435]
          + (save.OptionsListAccount[436]
          + (save.OptionsListAccount[437] + save.OptionsListAccount[438]))
        for s in range(4): # walks save.OptionsListAccount[435..438]
            if this._DN1 < str(this._GenINFO[120]).split(",")[s]:
                graphics.setFont(getFont(107))
                graphics.drawString(
                    "|",
                    round(this._UIinventory16[61][0].get_x()
                      / Engine.SCALE + (16 + 83 * s)),
                    round(19 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
                )
                graphics.setFont(getFont(80))
                this._DT1 = str(round(str(this._GenINFO[120]).split(",")[s]
                  - this._DN1))
                graphics.drawString(
                    this._DT1,
                    round(
                        this._UIinventory16[61][0].get_x() / Engine.SCALE + 52
                        + 83 * s - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2
                    ),
                    round(59 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
                )
            else:
                graphics.setFont(getFont(80))
                this._DT1 = "|" + round(save.OptionsListAccount[round(435 + s)])
                graphics.drawString(
                    this._DT1,
                    round(
                        this._UIinventory16[61][0].get_x() / Engine.SCALE + 51
                        + 83 * s - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2
                    ),
                    round(61 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
                )
                graphics.setFont(getFont(95))
                graphics.drawString(
                    str(Thingies("DartsUpgCost", s, 0)),
                    round(
                        this._UIinventory16[61][0].get_x() / Engine.SCALE + 52
                        + 83 * s - graphics.font.getTextWidth(
                            Thingies("DartsUpgCost", s, 0) + "纳"
                        ) / Engine.SCALE / 2
                    ),
                    round(72 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
                )
                graphics.drawString(
                    "纳",
                    round(
                        this._UIinventory16[61][0].get_x() / Engine.SCALE + 54
                        + 83 * s - graphics.font.getTextWidth(
                            Thingies("DartsUpgCost", s, 0) + "纳"
                        ) / Engine.SCALE / 2
                        + graphics.font.getTextWidth(str(Thingies("DartsUpgCost", s, 0)))
                          / Engine.SCALE
                    ),
                    round(73 + this._UIinventory16[61][0].get_y() / Engine.SCALE)
                )
        if this._GenINFO[121] == -1
            or floor(save.OptionsListAccount[434]) < Thingies("DartsUpgCost", max(0, this._GenINFO[121]), 0):
            graphics.setFont(getFont(107))
            graphics.drawString(
                "`",
                round(this._UIinventory16[61][0].get_x() / Engine.SCALE + 278),
                round(this._UIinventory16[61][0].get_y() / Engine.SCALE + 109)
            )
        this._DT1 = str(["Select_an_upgrade,_these_bonuses_are_permanent_and_affect_the_rest_of_the_game!", "+{%_Extra_Damage_against_Monsters!", "+{_Talent_PTS_for_the_first_page!", "All_Vault_upgrades_are_}x_Cheaper!", "+{%_Movement_Speed,_so_you_can_run_faster!"][round(this._GenINFO[121]
          + 1)])
        if this._GenINFO[121] >= 0:
            this._DT1 = StringTools.replace(this._DT1, "{", str(save.OptionsListAccount[round(435
              + this._GenINFO[121])]))
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + save.OptionsListAccount[round(435
                      + this._GenINFO[121])] / 100, "MultiplierInfo")), "#", ""
                )
            )
        this._DL1 = []
        this._DL1.push(180)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL3 = linesofText(this._DT1, this._DL1)
        graphics.setFont(this._Fonto)
        for s in range(len(this._DL3)):
            graphics.drawString(
                str(this._DL3[s]),
                round(
                    this._UIinventory16[61][0].get_x() / Engine.SCALE
                    + (175 - graphics.font.getTextWidth(str(this._DL3[s]))
                      / Engine.SCALE / 2)
                ),
                round(this._UIinventory16[61][0].get_y()
                  / Engine.SCALE + 119 + 15
                  * s - 7.5 * (len(this._DL3) - 1))
            )
    if save.MenuType2 == 83:
        for index2 in range(6):
            CoralReef_entry2 = CustomLists.CoralReef[index2][12]
            CoralReef_entry = CustomLists.CoralReef[index2][11]
            this._DRI = index2
            if save.Spelunk[12][index2] == 1:
                if round(save.Spelunk[13][index2]) >= CustomLists.CoralReef[index2][1]:
                    graphics.setFont(getFont(324))
                    this._DT1 = "MAXED_OUT"
                    graphics.drawString(
                        this._DT1,
                        round(CoralReef_entry + -48
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(CoralReef_entry2
                          + 56)
                    )
                    graphics.setFont(getFont(724))
                    graphics.drawString("玻", round(CoralReef_entry
                      + 19), round(CoralReef_entry2
                      + 49))
                else:
                    if save.Spelunk[4][5] < Thingies("ReefCost", index2, 0):
                        graphics.setFont(getFont(724))
                        graphics.drawString("玻", round(CoralReef_entry
                          + 19), round(CoralReef_entry2
                          + 49))
                        graphics.setFont(getFont(74))
                    else:
                        graphics.setFont(getFont(33))
                    this._DT1 = "Cost;" + CommaNotation(ceil(Thingies("ReefCost", index2, 0)))
                    graphics.drawString(
                        this._DT1,
                        round(CoralReef_entry + -58
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(CoralReef_entry2
                          + 55)
                    )
                    graphics.setFont(getFont(724))
                    graphics.drawString(
                        "珍",
                        round(CoralReef_entry + -57
                          + getFont(33).getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(CoralReef_entry2
                          + 52)
                    )
                this._DT1 = str(CustomLists.CoralReef[index2][0])
                if index2 == 0:
                    this._DT1 = StringTools.replace(this._DT1, "{", str(round(Thingies("GrindTimeDaily", 0, 0))))
                if index2 == 4:
                    this._DT1 = StringTools.replace(
                        StringTools.replace(this._DT1, "}", str(ceil(save.Spelunk[13][4]
                          / 4))), "{",
                        str(3 * save.Spelunk[13][4])
                    )
                this._DL1 = []
                this._DL1.push(CustomLists.CoralReef[index2][4])
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index3 in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[index3]),
                        round(
                            CustomLists.CoralReef[floor(this._DRI)][11]
                            - graphics.font.getTextWidth(str(this._DL3[index3]))
                              / Engine.SCALE / 2
                        ),
                        round(CustomLists.CoralReef[floor(this._DRI)][12]
                          + 17 + 15 * index3 - 7.5
                          * (len(this._DL3) - 1))
                    )
        graphics.setFont(getFont(336))
        this._DT1 = str(CommaNotation(floor(save.Spelunk[4][5])))
        graphics.drawString(
            this._DT1,
            round(844 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 29)
              / 2), 6
        )
        graphics.drawString(
            "珍",
            round(815 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 29)
              / 2), 2
        )
        graphics.setFont(getFont(80))
        this._DT1 = CommaNotation(Thingies("ReefDayGains", 0, 0)) + "玻"
        graphics.drawString(
            this._DT1,
            round(815 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 33
        )
    if save.MenuType2 == 107:
        this._DN1 = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Orblet
        graphics.setFont(getFont(779))
        this._DT1 = if this._DN1 < 1000000
            then str(CommaNotation(this._DN1)) else if this._DN1 < 1000000000
            then CommaNotation(this._DN1 / 1000) + "K" else if this._DN1 < 1000000000000
            then CommaNotation(this._DN1 / 1000000) + "M"
            else CommaNotation(this._DN1 / 1000000000) + "B"
        graphics.drawString(
            this._DT1,
            round(118 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 56
        )
        for index4 in range(len(CustomLists.OrbletMarket)):
            this._DRI = index4
            if this._DRI == 0 or save.RoyalG[23][floor(max(0, this._DRI - 1))] >= 1:
                graphics.setFont(getFont(784))
                this._DT1 = "疾"
                graphics.drawString(this._DT1, round(39
                  + 172 * (this._DRI - 5 * floor(this._DRI / 5))), round(87
                  + 124 * floor(this._DRI / 5)))
                this._DL1 = CustomLists.OrbletMarket[floor(this._DRI)]
                this._DN1 = save.RoyalG[23][floor(this._DRI)]
                this._DN2 = this._DL1[3]
                this._Fonto = if this._DN1 >= this._DN2 then getFont(652) else if this._DN1 >= 0.6
                    * this._DN2 then getFont(651) else if this._DN1 >= 0.25
                    * this._DN2
                    then getFont(650)
                    else getFont(95)
                this._DT1 = this._DL1[0] + "temp(誠" + round(this._DN1) + ")"
                if this._DRI == 4:
                    this._DT1 = str(this._DL1[0])
                this._Fonto.set_letterSpacing(-1)
                graphics.setFont(this._Fonto)
                graphics.drawString(
                    this._DT1,
                    round(122 + 172 * (this._DRI - 5 * floor(this._DRI / 5))
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(90
                      + 124 * floor(this._DRI / 5))
                )
                this._Fonto.set_letterSpacing(0)
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL1[6])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(Thingies("OrbletMarketBonus", this._DRI, 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Thingies("OrbletMarketBonus", this._DRI, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                if this._DRI == 4:
                    if RoyalG("HasOutpost", save.CurrentMap, 0) == 1
                        and len(save.RoyalMaps[floor(save.CurrentMap)]) > 2:
                        if save.RoyalMaps[floor(save.CurrentMap)][12] == 0:
                            this._DT1 = "10%_chance_to_Glorify_the_current_Outpost"
                        else:
                            this._DT1 = "This_outpost_is_Glorified!_It_gets_+10_PTS,_2x_Rank_EXP,_and_+1_Worker."
                    else:
                        this._DT1 = "This_map_has_no_outpost."
                this._DL1 = []
                this._DL1.push(150)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL3 = linesofText(this._DT1, this._DL1)
                for temp in range(len(this._DL3)):
                    graphics.drawString(
                        str(this._DL3[temp]),
                        round(124 + 172 * (this._DRI - 5 * floor(this._DRI / 5))
                          - graphics.font.getTextWidth(str(this._DL3[temp]))
                          / Engine.SCALE / 2), round(144
                          + 124 * floor(this._DRI / 5)
                          + 16 * temp - 8 * len(this._DL3))
                    )
                if "This_outpost_is_Glorified!_It_gets_+10_PTS,_2x_Rank_EXP,_and_+1_Worker." != this._DT1:
                    this._DN3 = save.PixelHelperActor[5].ActorEvents_232._ItemsAndStorageOWNED.Orblet
                    this._DN4 = Thingies("OrbletMarketCost", this._DRI, 0)
                    this._DN4 = Thingies("OrbletMarketCost", this._DRI, 0)
                    this._DT1 = NotateNumber(this._DN3, "Big")
                      + ("/" + NotateNumber(this._DN4, "Big"))
                    this._Fonto = if this._DN3 < this._DN4
                        then getFont(473)
                        else getFont(472)
                    this._DN5 = 0
                    if this._DRI == 4:
                        this._DN5 = -12
                    if this._DN1 >= this._DN2:
                        graphics.setFont(getFont(244))
                        this._DT1 = "MAX_LEVEL"
                        graphics.drawString(
                            this._DT1,
                            round(122 + 172 * (this._DRI - 5 * floor(this._DRI / 5))
                              - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(177
                              + 124 * floor(this._DRI / 5))
                        )
                    else:
                        graphics.setFont(this._Fonto)
                        graphics.drawString(
                            this._DT1,
                            round(102 + this._DN5
                              + 172 * (this._DRI - 5
                              * floor(this._DRI / 5))
                              + 24 - (graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE + 24) / 2), round(182
                              + 124 * floor(this._DRI
                              / 5))
                        )
                        graphics.setFont(getFont(726))
                        graphics.drawString(
                            "者",
                            round(100 + this._DN5
                              + 172 * (this._DRI - 5
                              * floor(this._DRI / 5))
                              - (this._Fonto.getTextWidth(this._DT1)
                              / Engine.SCALE + 24) / 2), round(178
                              + 124 * floor(this._DRI
                              / 5))
                        )
                    graphics.setFont(getFont(726))
                    if this._DN1 >= this._DN2:
                        this._DT1 = ""
                    elif this._DN3 < this._DN4
                        or isMouseDown()
                        and IsXYmouseWithinBounds(140 + 172 * (this._DRI - 5 * floor(this._DRI / 5)), 213 + 172 * (this._DRI - 5 * floor(this._DRI / 5)), 170 + 124 * floor(this._DRI / 5), 207 + 124 * floor(this._DRI / 5)) == 1:
                        this._DT1 = if this._DRI == 4 then "접" else "肥"
                    else:
                        this._DT1 = if this._DRI == 4 then "젓" else "被"
                    this._DN5 = 0
                    if this._DRI == 4:
                        this._DN5 = -24
                    graphics.drawString(this._DT1, round(162
                      + this._DN5 + 172 * (this._DRI
                      - 5 * floor(this._DRI / 5))), round(176
                      + 124 * floor(this._DRI
                      / 5)))
    if save.MenuType2 == 93:
        graphics.setFont(getFont(726))
        if save.OptionsListAccount[488] == 0:
            graphics.drawString(
                "&",
                round(618 + 6 * Trigg("sin", 0, 4)), 47
            )
        if save.OptionsListAccount[487] == 0:
            this._DN1 = 581
            this._DT1 = "究"
        else:
            this._DN1 = 616
            this._DT1 = "穴"
        graphics.drawString(this._DT1, round(this._DN1), 49)
        this._DN1 = save.OptionsListAccount[486]
        graphics.setFont(getFont(222))
        this._DT1 = if this._DN1 < 1000000
            then str(CommaNotation(this._DN1)) else if this._DN1 < 1000000000
            then CommaNotation(this._DN1 / 1000) + "&" else if this._DN1 < 1000000000000
            then CommaNotation(this._DN1 / 1000000) + "*"
            else CommaNotation(this._DN1 / 1000000000) + "^"
        graphics.drawString(
            this._DT1,
            round(105 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 48
        )
        for index5 in range(len(CustomLists.ZenithMarket)):
            this._DRI = index5
            if this._DRI == 0 or save.Spelunk[45][floor(max(0, this._DRI - 1))] >= 1:
                graphics.setFont(getFont(726))
                this._DT1 = "刻刺制"
                graphics.drawString(this._DT1, 28, round(82 + 30 * this._DRI))
                this._DL1 = CustomLists.ZenithMarket[floor(this._DRI)]
                this._DN1 = save.Spelunk[45][floor(this._DRI)]
                this._DN2 = this._DL1[3]
                this._Fonto = if this._DN1 >= this._DN2 then getFont(652) else if this._DN1 >= 0.6
                    * this._DN2 then getFont(651) else if this._DN1 >= 0.25
                    * this._DN2
                    then getFont(650)
                    else getFont(95)
                this._DT1 = this._DL1[0] + "temp(誠" + round(this._DN1) + ")"
                this._Fonto.set_letterSpacing(-1)
                graphics.setFont(this._Fonto)
                graphics.drawString(this._DT1, 43, round(88 + 30 * this._DRI))
                this._Fonto.set_letterSpacing(0)
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL1[6])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(Thingies("ZenithMarketBonus", this._DRI, 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Thingies("ZenithMarketBonus", this._DRI, 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                graphics.drawString(this._DT1, 220, round(91 + 30 * this._DRI))
                this._DN3 = save.OptionsListAccount[486]
                this._DN4 = Thingies("ZenithMarketCost", this._DRI, 0)
                this._DN4 = Thingies("ZenithMarketCost", this._DRI, 0)
                this._DT1 = NotateNumber(this._DN3, "Big")
                  + ("/" + NotateNumber(this._DN4, "Big"))
                this._Fonto = if this._DN3 < this._DN4
                    then getFont(473)
                    else getFont(472)
                if this._DN1 >= this._DN2:
                    graphics.setFont(getFont(324))
                    this._DT1 = "MAX_LEVEL"
                    graphics.drawString(
                        this._DT1,
                        round(637 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(91
                          + 30 * this._DRI)
                    )
                else:
                    graphics.setFont(this._Fonto)
                    graphics.drawString(
                        this._DT1,
                        round(620 - (graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 24) / 2), round(90
                          + 30 * this._DRI)
                    )
                    graphics.setFont(getFont(726))
                    graphics.drawString(
                        "削",
                        round(596 - (this._Fonto.getTextWidth(this._DT1)
                          / Engine.SCALE + 24) / 2), round(86
                          + 30 * this._DRI)
                    )
                graphics.setFont(getFont(726))
                if this._DN1 >= this._DN2:
                    this._DT1 = ""
                elif this._DN3 < this._DN4
                    or isMouseDown()
                    and IsXYmouseWithinBounds(648, 699, 83 + 30 * this._DRI, 109 + 30 * this._DRI) == 1:
                    this._DT1 = "刮"
                else:
                    this._DT1 = "到"
                graphics.drawString(this._DT1, 657, round(84 + 30 * this._DRI))
```

**Uses:** `CommaNotation`, `Companions`, `IsXYmouseWithinBounds`, `NotateNumber`, `RoyalG`, `Thingies`, `Trigg`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `set_rotation`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `Divinity`, `Lv0`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `RoyalG`, `RoyalMaps`, `Spelunk`  

### _event_CompassTitan

**Inputs:** `e`

**Tables:** `ArcaneUpg`, `CompassUpg`, `CompassUpg[*][3]`, `CompassUpg[*][4]`, `CompassUpg[*][9]`, `MapDetails[*][0]`, `RANDOlist[112][*]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 81:
        if this._UIinventory16On[13] == 0:
            this._UIinventory16[13] = addImgInst("TachBG.png")
            attachImageToActor(this._UIinventory16[13], this.actor, 90, 0, 1)
            this._UIinventory16[15] = addImgInst("ArcStat.png")
            attachImageToActor(this._UIinventory16[15], this.actor, 2, 8, 1)
            this._UIinventory16On[13] = 1
            this._UIinventory16On[15] = 1
            this._GenINFO[29] = -1
            this._GenINFO[30] = 0
            this._GenINFO[31] = round(len(CustomLists.ArcaneUpg) - 8)
            this._GenINFO[34] = -1
            this._GenINFO[35] = -1
        if this._GenINFO[30] == 1:
            this._GenINFO[27] = max(0, min(371, getMouseY() - 57))
            this._GenINFO[28] = floor(min(this._GenINFO[31], this._GenINFO[27]
              / (371 / (1 + this._GenINFO[31]))))
        if this._GenINFO[34] != this._GenINFO[35]:
            this._GenINFO[35] = floor(this._GenINFO[34])
            if this._UIinventory16On[16] == 1:
                removeImage(this._UIinventory16[16])
                this._UIinventory16On[16] = 0
            if this._GenINFO[34] != -1:
                this._UIinventory16[16] = addImgInst("ArcaneHelp.png")
                attachImageToActor(this._UIinventory16[16], this.actor, 2, 168, 1)
                this._UIinventory16On[16] = 1
        if this._GenINFO[28] != this._GenINFO[29]:
            this._GenINFO[29] = floor(this._GenINFO[28])
            for index in range(8):
                if this._UIinventory16On[14][index] == 1:
                    removeImage(this._UIinventory16[14][index])
                if index + this._GenINFO[28] < ArcaneType("ArcaneUpgUNLOCKED", 0, 0):
                    this._UIinventory16[14][index] = addImgInst("ArcaneUpg"
                      + round(index + this._GenINFO[28])
                      + ".png")
                else:
                    this._UIinventory16[14][index] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory16[14][index], this.actor, 214, round(55
                  + 51 * index), 1)
                this._UIinventory16On[14][index] = 1
    elif this._UIinventory16On[13] == 1:
        if ArcaneType("ArcaneUpgBonus", 28, 0) > 0:
            save.Lab[14][21] = 1
        if ArcaneType("ArcaneUpgBonus", 35, 0) > 0:
            save.Lab[14][22] = 1
        if ArcaneType("ArcaneUpgBonus", 43, 0) > 0:
            save.Lab[14][23] = 1
        for index2 in range(4):
            this._DN1 = round(13 + index2)
            if this._DN1 == 13 or this._DN1 == 15 or this._DN1 == 16:
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index3 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index3] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index3])
                        this._UIinventory16On[floor(this._DN1)][index3] = 0
    if save.MenuType2 == 78:
        if this._UIinventory16On[9] == 0:
            this._DN1 = GetSetBonus("COPPER_SET", "Bonus", 0, -1)
            this._GenINFO[25] = 0
            this._UIinventory16[9] = addImgInst("Empz.png")
            attachImageToActor(this._UIinventory16[9], this.actor, 12, 0, 1)
            this._UIinventory16On[9] = 1
            this._UIinventory16[10] = addImgInst("EmpzEnt.png")
            GrowImgInstREAL(this._UIinventory16[10], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[10], this.actor, 134, 422, 1)
            this._UIinventory16On[10] = 1
            if save.OptionsListAccount[370] == 1:
                fadeImageTo(this._UIinventory16[10], 0.5, 0.01, Easing.linear)
                GrowImgInstREAL(this._UIinventory16[10], 75, 75, 0.01, "none")
        if save.OptionsListAccount[370] != 1:
            this._UIinventory16[10].set_rotation(6 * Trigg("sin", 0, 0.7))
        elif this._UIinventory16[10].get_alpha() == 1:
            fadeImageTo(this._UIinventory16[10], 0.5, 1, Easing.linear)
            GrowImgInstREAL(this._UIinventory16[10], 75, 75, 0.75, "none")
    elif this._UIinventory16On[9] == 1:
        this._DN1 = 9
        if this._UIinventory16On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory16[floor(this._DN1)])
            this._UIinventory16On[floor(this._DN1)] = 0
        this._DN1 = 10
        if this._UIinventory16On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory16[floor(this._DN1)])
            this._UIinventory16On[floor(this._DN1)] = 0
    if save.MenuType2 == 80:
        if this._UIinventory16On[12] == 0:
            runLater(30000, this.actor):
                this._GenINFO[26] = 1
            this._UIinventory16[12] = addImgInst("CompRaffle.png")
            attachImageToActor(this._UIinventory16[12], this.actor, 270, 42, 1)
            this._UIinventory16On[12] = 1
    elif this._UIinventory16On[12] == 1:
        this._DN1 = 12
        removeImage(this._UIinventory16[floor(this._DN1)])
        this._UIinventory16On[floor(this._DN1)] = 0
    if save.MenuType2 == 79:
        if this._UIinventory16On[11] == 0:
            this._UIinventory16[11] = addImgInst("SetsBG.png")
            attachImageToActor(this._UIinventory16[11], this.actor, 250, 11, 1)
            this._UIinventory16On[11] = 1
    elif this._UIinventory16On[11] == 1:
        this._DN1 = 11
        removeImage(this._UIinventory16[floor(this._DN1)])
        this._UIinventory16On[floor(this._DN1)] = 0
    if save.MenuType2 == 77:
        if this._UIinventory16On[7] == 0:
            this._UIinventory16[7] = addImgInst("MedBG.png")
            attachImageToActor(this._UIinventory16[7], this.actor, 25, 11, 1)
            this._UIinventory16On[7] = 1
            this._GenINFO[23] = -1
        if this._GenINFO[22] != this._GenINFO[23]:
            this._GenINFO[23] = this._GenINFO[22]
            this._DN1 = 8
            for s in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][s] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][s])
                    this._UIinventory16On[floor(this._DN1)][s] = 0
            this._UIinventory16[8] = []
            this._UIinventory16On[8] = []
            for s in range(floor(this._GenINFO[21])):
                if CustomLists.RANDOlist[112][s] in save.Compass[3]:
                    this._UIinventory16[8].push(addImgInst("CompassUpg5.png"))
                else:
                    this._UIinventory16[8].push(addImgInst("MdzNo.png"))
                this._UIinventory16On[8].push(0)
            this._DN1 = 12
            e = 0
            while e < 60:
                s = e
                e += 1
                if s + 60 * this._GenINFO[22] < len(this._UIinventory16[8]):
                    GrowImgInstREAL(this._UIinventory16[8][round(s
                      + 60 * this._GenINFO[22])], 0, 0, 0, "OriginCentered")
                    attachImageToActor(this._UIinventory16[8][round(s
                      + 60 * this._GenINFO[22])], this.actor, round(63
                      + 777 / (this._DN1 - 1)
                      * (s - this._DN1 * floor(s / this._DN1))), round(65
                      + 78 * floor(s / this._DN1)), 1)
                    this._UIinventory16On[8][round(s + 60 * this._GenINFO[22])] = 1
    elif this._UIinventory16On[7] == 1:
        this._DN1 = 7
        if this._DN1 == 7 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index4 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index4] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index4])
                    this._UIinventory16On[floor(this._DN1)][index4] = 0
        this._DN1 = 8
        if this._DN1 == 7 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory16On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)])
                this._UIinventory16On[floor(this._DN1)] = 0
        else:
            for index5 in range(len(this._UIinventory16[floor(this._DN1)])):
                if this._UIinventory16On[floor(this._DN1)][index5] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)][index5])
                    this._UIinventory16On[floor(this._DN1)][index5] = 0
    if save.MenuType2 == 76:
        if this._UIinventory16On[0] == 0:
            this._GenINFO[0] = -1
            this._TRIGGEREDtext = "a"
            this._customEvent_Compass()
            if len(this._UIinventory16[2]) < 10:
                this._UIinventory16[0] = addImgInst("CompassBG.png")
                this._UIinventory16[1] = addImgInst("CompassStats.png")
                for s in range(250):
                    if randomFloat() < 0.15:
                        this._UIinventory16[2].push(addImgInst("HoleLampSpk0.png"))
                    else:
                        this._UIinventory16[2].push(addImgInst("HoleLampSpk1.png"))
                    this._UIinventory16On[2].push(0)
                for s in range(len(CustomLists.CompassUpg)):
                    if CustomLists.CompassUpg[s][9] == 1:
                        this._UIinventory16[3].push(addImgInst("CompassCir.png"))
                    elif save.Compass[0][s] >= CustomLists.CompassUpg[s][4]:
                        this._UIinventory16[3].push(addImgInst("CompassSqMax.png"))
                    else:
                        this._UIinventory16[3].push(addImgInst("CompassSq.png"))
                    GrowImgInstREAL(this._UIinventory16[3][s], 0, 0, 0, "OriginCentered")
                    this._UIinventory16On[2].push(0)
                for s in range(len(CustomLists.CompassUpg)):
                    temp = CustomMaps.CompassIconz
                    if str(s) in CustomMaps.CompassIconz:
                        this._UIinventory16[4].push(addImgInst("CompassUpg"
                          + round(CustomMaps.CompassIconz[str(s)] + 106)
                          + ".png"))
                    elif s < 106:
                        this._UIinventory16[4].push(addImgInst("CompassUpg"
                          + s + ".png"))
                    else:
                        this._UIinventory16[4].push(addImgInst("CompassUpg0.png"))
                    GrowImgInstREAL(this._UIinventory16[4][s], 0, 0, 0, "OriginCentered")
                    this._UIinventory16On[2].push(0)
                this._UIinventory16[5] = addImgInst("CompassSqSel.png")
                GrowImgInstREAL(this._UIinventory16[5], 0, 0, 0, "OriginCentered")
                this._GenINFO[19] = []
                for s in range(len(this._UIinventory16[3])):
                    this._GenINFO[19].push(-1)
            attachImageToActor(this._UIinventory16[0], this.actor, 177, 1, 1)
            this._UIinventory16On[0] = 1
            attachImageToActor(this._UIinventory16[1], this.actor, 2, 1, 1)
            this._UIinventory16On[1] = 1
            for s in range(len(this._UIinventory16[2])):
                attachImageToActor(this._UIinventory16[2][s], this.actor, randomInt(185, 870), randomInt(10, 448), 1)
                this._UIinventory16On[2][s] = 1
                this._UIinventory16[2][s].set_alpha(0)
            this._DRI = 0
            for s in range(len(this._UIinventory16[round(3 + this._DRI)])):
                attachImageToActor(
                    this._UIinventory16[round(3 + this._DRI)][s], this.actor,
                    floor(Windwalker("CompassUpgXY", s, 0)),
                    floor(Windwalker("CompassUpgXY", s, 1)), 1
                )
                this._UIinventory16On[round(3 + this._DRI)][s] = 1
            this._DRI = 1
            for s in range(len(this._UIinventory16[round(3 + this._DRI)])):
                attachImageToActor(
                    this._UIinventory16[round(3 + this._DRI)][s], this.actor,
                    floor(Windwalker("CompassUpgXY", s, 0)),
                    floor(Windwalker("CompassUpgXY", s, 1)), 1
                )
                this._UIinventory16On[round(3 + this._DRI)][s] = 1
            attachImageToActor(this._UIinventory16[5], this.actor, 0, 0, 1)
            this._UIinventory16[5].set_alpha(0)
            this._UIinventory16On[5] = 1
        for s in range(len(this._UIinventory16[2])):
            this._UIinventory16[2][s].set_alpha(round(Trigg("sin", 0.13
              * s, 1 + 0.005 * s) * (60 + s
              / len(this._UIinventory16[2])
              * 30)) / 100)
        if isMouseDown():
            if DistanceEqn(getMouseX(), getMouseY(), this._GenINFO[2][0], this._GenINFO[2][1]) > 6
                and this._GenINFO[3] == 1:
                this._GenINFO[3] = 2
            if this._GenINFO[3] == 2:
                this._GenINFO[5][0] = getMouseX() - this._GenINFO[2][0]
                this._GenINFO[5][1] = getMouseY() - this._GenINFO[2][1]
                this._GenINFO[0] = -1
        for s in range(2):
            this._DRI = s
            for s in range(len(this._UIinventory16[round(3 + this._DRI)])):
                this._DN1 = Windwalker("CompassUpgXY", s, 0)
                this._DN2 = Windwalker("CompassUpgXY", s, 1)
                this._DN4 = 0
                setXForImage(this._UIinventory16[round(3
                  + this._DRI)][s], max(185
                  + -28 * (1 - this._GenINFO[1]), min(835
                  + 28 * (1 - this._GenINFO[1]), this._DN1)))
                setYForImage(this._UIinventory16[round(3
                  + this._DRI)][s], max(44 + -28
                  * (1 - this._GenINFO[1]), min(407
                  + 28 * (1 - this._GenINFO[1]), this._DN2)))
                if this._DN1 < 185 + -28 * (1 - this._GenINFO[1]):
                    this._DN4 += 185 + -28 * (1 - this._GenINFO[1]) - this._DN1
                elif this._DN1 > 835 + 28 * (1 - this._GenINFO[1]):
                    this._DN4 += this._DN1 - (835 + 28 * (1 - this._GenINFO[1]))
                if this._DN2 < 44 + -28 * (1 - this._GenINFO[1]):
                    this._DN4 += 44 + -28 * (1 - this._GenINFO[1]) - this._DN2
                elif this._DN2 > 407 + 28 * (1 - this._GenINFO[1]):
                    this._DN4 += this._DN2 - (407 + 28 * (1 - this._GenINFO[1]))
                this._DN4 = min(20, max(0, this._DN4))
                if this._DN4 != this._GenINFO[19][s]:
                    if this._DRI == 1:
                        this._GenINFO[19][s] = this._DN4
                    if save.Compass[0][s] >= CustomLists.CompassUpg[s][4]
                        or save.OptionsListAccount[round(357 + CustomLists.CompassUpg[s][3])] >= Windwalker("CompassUpgCost", round(s), 0):
                        this._UIinventory16[round(3
                          + this._DRI)][s].set_alpha(max(0, round(100 - 5 * this._DN4))
                          / 100)
                    else:
                        this._UIinventory16[round(3
                          + this._DRI)][s].set_alpha(round(max(0, round(100 - 5 * this._DN4))
                          / 2.5) / 100)
                if this._GenINFO[1] != this._GenINFO[18]:
                    AdjustImgInst("width", this._UIinventory16[round(3
                      + this._DRI)][s], round(100
                      * this._GenINFO[1]))
                    AdjustImgInst("height", this._UIinventory16[round(3
                      + this._DRI)][s], round(100
                      * this._GenINFO[1]))
        this._GenINFO[18] = this._GenINFO[1]
        if this._GenINFO[0] >= 0:
            if this._GenINFO[0] != this._GenINFO[8]:
                this._GenINFO[8] = this._GenINFO[0]
                removeImage(this._UIinventory16[5])
                if CustomLists.CompassUpg[floor(this._GenINFO[0])][9] == 1:
                    this._UIinventory16[5] = addImgInst("CompassCirSel.png")
                else:
                    this._UIinventory16[5] = addImgInst("CompassSqSel.png")
                GrowImgInstREAL(this._UIinventory16[5], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory16[5], this.actor, 0, 0, 1)
            this._UIinventory16[5].set_alpha(100
              * this._UIinventory16[3][floor(this._GenINFO[0])].get_alpha()
              / 100)
            setXForImage(
                this._UIinventory16[5],
                max(185 + -28 * (1 - this._GenINFO[1]), min(835
                  + 28 * (1 - this._GenINFO[1]), Windwalker("CompassUpgXY", this._GenINFO[0], 0)))
            )
            setYForImage(
                this._UIinventory16[5],
                max(44 + -28 * (1 - this._GenINFO[1]), min(407
                  + 28 * (1 - this._GenINFO[1]), Windwalker("CompassUpgXY", this._GenINFO[0], 1)))
            )
            AdjustImgInst("width", this._UIinventory16[5], round(100
              * this._GenINFO[1]))
            AdjustImgInst("height", this._UIinventory16[5], round(100
              * this._GenINFO[1]))
        else:
            this._UIinventory16[5].set_alpha(0)
    elif this._UIinventory16On[0] == 1:
        for index6 in range(7):
            this._DN1 = index6
            if this._DN1 == 0 or this._DN1 == 1 or this._DN1 == 5:
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index7 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index7] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index7])
                        this._UIinventory16On[floor(this._DN1)][index7] = 0
    if Windwalker("CompassTempest", 0, 0) == 1:
        for index8 in range(len(this._GenINFO[9])):
            this._GenINFO[9][index8][0].set_alpha(round(100
              * Trigg("cos", 0.13 * index8, 0.4
              + 0.005 * (index8 - 40 * floor(index8 / 40))))
              / 100)
            setYForImage(
                this._GenINFO[9][index8][0],
                save.NodeY[floor(this._GenINFO[9][index8][1])]
                - (50 + 16 * (1 + 2 * index8
                  / len(this._GenINFO[9])) + 32
                  * (1 + 2 * index8 / len(this._GenINFO[9]))
                  * Trigg("sin", 0.13 * index8, 0.4
                  + 0.005 * (index8 - 40 * floor(index8 / 40))))
            )
    if this._GenINFO[42][0] == 1 and this._GenINFO[42][30] == 0:
        AdjustImgInst("width", this._GenINFO[42][7], 100
          * round(699 * (1 - this._GenINFO[42][3] / max(1, this._GenINFO[42][4]))))
        for s in range(21):
            AdjustImgInst("width", this._GenINFO[42][round(8
              + s)], -100 * max(0, round(-1
              * s + 709 * min(1, 1 - this._GenINFO[42][5] / max(1, this._GenINFO[42][6])))))
        if this._GenINFO[42][3] <= 0:
            this._GenINFO[44] = 1
            ActionBlock("KillArcaneMobs", "no", 0, 0)
            this._GenINFO[42][30] = 1
            GrowImgInstREAL(this._GenINFO[42][7], 0, 100, 5, "Normal Out")
            for s in range(21):
                GrowImgInstREAL(this._GenINFO[42][round(8
                  + s)], 0, 100, 5, "Normal Out")
            this._GenINFO[42][31] = (this._GenINFO[42][6] - this._GenINFO[42][5]) / 200
            e = 0
            while e < 200:
                s = [e++]
                runLater(25 * s[0], this.actor) with e = s:
                    this._GenINFO[42][3] = this._GenINFO[42][4] * ((e[0] + 1) / 200)
                    this._GenINFO[42][5] += this._GenINFO[42][31] / 200
            runLater(5000, this.actor):
                ActionBlock("KillArcaneMobs", "no", 0, 0)
                this._GenINFO[42][30] = 0
                this._GenINFO[42][3] = this._GenINFO[42][4]
                this._GenINFO[42][5] = this._GenINFO[42][6]
            if save.CurrentMap < 50:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 25
                save.DummyText = str(DialogueETC("Arcane_Entity", "You_ran_out_of_time._Your_arcane_crystal_have_been_reset,_and_arcane_monsters_removed.", getScreenX()
                  + 280, getScreenY() + 160))
        elif this._GenINFO[42][5] <= 0:
            fadeImageTo(this._GenINFO[42][32], 1, 0.5, Easing.linear)
            e = 0
            while e < 21:
                temp = [e++]
                runLater(60 * temp[0], this.actor) with e = temp:
                    fadeImageTo(this._GenINFO[42][round(33
                      + e[0])], 1, 0.3, Easing.linear)
                    moveImageBy(this._GenINFO[42][round(33
                      + e[0])], 18, 0, 0.5, Easing.quadOut)
            runLater(1330, this.actor) given e:
                e = 0
                while e < 21:
                    n = [e++]
                    runLater(60 * n[0], this.actor) with e = n:
                        moveImageBy(this._GenINFO[42][round(33
                          + e[0])], randomInt(-13, 13), randomInt(-13, 13), 9, Easing.linear)
            runLater(6000, this.actor) given e:
                fadeImageTo(this._GenINFO[42][32], 0, 3, Easing.expoIn)
                for index9 in range(21):
                    fadeImageTo(this._GenINFO[42][round(33
                      + index9)], 0, 3, Easing.linear)
            this._GenINFO[42][0] = 2
            fadeImageTo(this._GenINFO[42][1], 0, 8, Easing.expoIn)
            fadeImageTo(this._GenINFO[42][2], 0, 8, Easing.expoIn)
            fadeImageTo(this._GenINFO[42][7], 0, 8, Easing.expoIn)
            fadeImageTo(this._GenINFO[42][29], 0, 8, Easing.expoIn)
            for temp in range(21):
                fadeImageTo(this._GenINFO[42][round(8 + temp)], 0, 8.1, Easing.expoIn)
            for temp in range(len(CustomLists.MapDetails[floor(save.CurrentMap)][0])):
                if save.CurrentMap + ("temp" + temp) not in save.Tess[0]:
                    save.Tess[0].push(save.CurrentMap + ("temp" + temp))
    if this._GenINFO[10][0] == 1:
        this._GenINFO[10][10] -= 1
        if this._GenINFO[10][10] <= 0:
            this._GenINFO[10][10] = 7
            GrowImgInstREAL(this._GenINFO[10][4], 100
              * round(694 * max(0, min(1, this._GenINFO[10][5] / max(1, this._GenINFO[10][6])))), 100, 0.15, "Normal Out")
        AdjustImgInst(
            "width", this._GenINFO[10][2], 200 + -25
            * Trigg("sin", 0, 0.6)
        )
        AdjustImgInst(
            "height", this._GenINFO[10][2], 200 + 25
            * Trigg("sin", 0, 0.6)
        )
        if this._GenINFO[10][5] <= 0:
            this._GenINFO[10][0] = 2
            temp = cache.DNSM
            temp.TotalTitanKills = cache.DNSM.TotalTitanKills + 1
            save.Compass[1][floor(this._GenINFO[10][1])] = 1
            GrowImgInstREAL(this._GenINFO[10][4], 0, 100, 0.15, "Normal Out")
            GrowImgInstREAL(this._GenINFO[10][2], 350, 135, 4, "Strong Out")
            fadeImageTo(this._GenINFO[10][2], 0, 9, Easing.expoIn)
            fadeImageTo(this._GenINFO[10][8], 0, 7, Easing.quadIn)
            fadeImageTo(this._GenINFO[10][7], 0, 7, Easing.quadIn)
            fadeImageTo(this._GenINFO[10][4], 0, 7, Easing.quadIn)
            fadeImageTo(this._GenINFO[10][3], 0, 7, Easing.quadIn)
            attachImageToActor(
                this._GenINFO[10][11],
                save.OriginPixelActor[3], 0, 158, 1
            )
            this._GenINFO[10][11].set_alpha(0)
            fadeImageTo(this._GenINFO[10][11], 1, 0.2, Easing.quadIn)
            AdjustImgInst("width", this._GenINFO[10][11], 96000)
            runLater(2000, this.actor):
                fadeImageTo(this._GenINFO[10][11], 0, 3.3, Easing.quadIn)
            e = 0
            r = getActorsOfType(getActorType(1))
            while e < len(r):
                s = r[e]
                e += 1
                if null != s and not s.dead and not s.recycled:
                    if save.MonsterDefinitionsGET[s.ActorEvents_1._MonsterType].DeathFrame == -1:
                        save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] = 0
            save.DummyText3 = "Abom"
            createRecycledActor(
                getActorType(672),
                round(62 + getScreenX()),
                round(174 + getScreenY()), 0
            )
            startShakingScreen(0.001, 1.5)
    if ArcaneType("TesseractArcanist", 0, 0) == 1:
        for index10 in range(len(this._GenINFO[37])):
            this._GenINFO[37][index10][0].set_alpha(round(100
              * (88 + 12 * Trigg("cos", 0.13 * index10, 0.4 + 0.005 * (index10 - 5 * floor(index10 / 5)))))
              / 100)
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `ArcaneType`, `DialogueETC`, `DistanceEqn`, `GetSetBonus`, `GrowImgInstREAL`, `Trigg`, `Windwalker`, `_customEvent_Compass`, `addImgInst`, `get_alpha`, `push`, `set_alpha`, `set_rotation`  
**Reads:** `Compass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber`, `DummyText`, `DummyText3`, `Lab`, `MenuType2`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeY`, `OptionsListAccount`, `OriginPixelActor`, `Tess`  

### _event_Reef

**Inputs:** `e`

**Tables:** `CoralReef[*][10]`, `CoralReef[*][1]`, `CoralReef[*][5]`, `CoralReef[*][6]`, `CoralReef[*][7]`, `CoralReef[*][8]`, `CoralReef[*][9]`, `LegendTalents[*][0]`, `Spelunky[26][*]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 300:
        for index in range(len(this._UIinventory16[77])):
            if this._UIinventory16On[77][index] == 1:
                setXForImage(
                    this._UIinventory16[77][index],
                    round(str(this._GenINFO[130][index]).split(",")[0]
                      + 3 * Trigg("sin", 0.3 * index, 1))
                )
                setYForImage(
                    this._UIinventory16[77][index],
                    round(str(this._GenINFO[130][index]).split(",")[1]
                      + 3 * Trigg("cos", 0.7 * index, 1.3))
                )
                setXForImage(
                    this._UIinventory16[78][index],
                    round(str(this._GenINFO[130][index]).split(",")[0]
                      + (3 * Trigg("sin", 0.3 * index, 1) - 5))
                )
                setYForImage(
                    this._UIinventory16[78][index],
                    round(str(this._GenINFO[130][index]).split(",")[1]
                      + (3 * Trigg("cos", 0.7 * index, 1.3) + 35))
                )
    if save.MenuType2 == 92:
        if this._UIinventory16On[82] == 0:
            this._GenINFO[135] = 0
            this._GenINFO[136] = 0
            this._GenINFO[137] = 0
            this._GenINFO[138] = 50
            this._UIinventory16[82] = addImgInst("ClamBG.png")
            attachImageToActor(this._UIinventory16[82], this.actor, 213, 6, 1)
            this._UIinventory16On[82] = 1
        if this._GenINFO[136] == 1:
            this._GenINFO[137] += 1
            if this._GenINFO[137] >= this._GenINFO[138]:
                this._GenINFO[137] = 0
                this._GenINFO[138] = max(2, this._GenINFO[138] / 1.1)
                for index2 in range(9):
                    this._DRI = index2
                    if IsXYmouseWithinBounds(226 + 239 * (this._DRI - 3 * floor(this._DRI / 3)), 456 + 239 * (this._DRI - 3 * floor(this._DRI / 3)), 47 + 99 * floor(this._DRI / 3), 140 + 99 * floor(this._DRI / 3)) == 1
                        and save.OptionsListAccount[465] >= this._DRI
                        and save.OptionsListAccount[454] >= Thingies("Clam_Cost", this._DRI, 0):
                        save.OptionsListAccount[454] -= Thingies("Clam_Cost", this._DRI, 0)
                        save.OptionsListAccount[round(455
                          + this._DRI)] = round(save.OptionsListAccount[round(455
                          + this._DRI)] + 1)
    elif this._UIinventory16On[82] == 1:
        this._DN1 = 82
        if this._UIinventory16On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory16[floor(this._DN1)])
            this._UIinventory16On[floor(this._DN1)] = 0
    if save.MenuType2 == 91:
        if len(this._UIinventory16On[80]) == 1:
            this._UIinventory16[79] = addImgInst("LegendTalentBG.png")
            this._UIinventory16[80][0] = addImgInst("LegendTalentIcon0.png")
            for index3 in range(49):
                if "filler" == CustomLists.LegendTalents[floor(CustomLists.Spelunky[26 = LegendTalentOrder][index3 + 1])][0]:
                    this._UIinventory16[80].push(addImgInst("UISkillIconLocke.png"))
                else:
                    this._UIinventory16[80].push(addImgInst("LegendTalentIcon"
                      + min(49, index3 + 1) + ".png"))
                this._UIinventory16On[80].push(0)
            this._UIinventory16[80].push(addImgInst("LegendTalentIcon0.png"))
            this._UIinventory16On[80].push(0)
            this._UIinventory16[81] = addImgInst("LegendTalentButton.png")
        if this._UIinventory16On[79] == 0:
            for r in range(50):
                clearFiltersForImage(this._UIinventory16[80][r])
            this._GenINFO[133] = -1
            this._GenINFO[134] = 1
            attachImageToActor(this._UIinventory16[79], this.actor, 14, 5, 1)
            this._UIinventory16On[79] = 1
            for r in range(50):
                attachImageToActor(this._UIinventory16[80][r], this.actor, round(42
                  + 58 * (r - 10 * floor(r / 10))), round(44
                  + 64 * floor(r / 10)), 1)
                this._UIinventory16On[80][r] = 1
                GrowImgInstREAL(this._UIinventory16[80][r], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[80][50], this.actor, 51, 377, 1)
            this._UIinventory16On[80][50] = 1
            attachImageToActor(this._UIinventory16[81], this.actor, 555, 375, 1)
            this._UIinventory16On[81] = 1
            GrowImgInstREAL(this._UIinventory16[81], 0, 0, 0, "OriginCentered")
        if Thingies("LegendPTS_owned", 0, 0) - Thingies("LegendPTS_spent", 0, 0) > 0
            or this._GenINFO[134] != 1:
            if Thingies("LegendPTS_owned", 0, 0) - Thingies("LegendPTS_spent", 0, 0) > 0
                and this._GenINFO[134] == 0:
                this._GenINFO[134] = 1
                clearFiltersForImage(this._UIinventory16[81])
        else:
            this._GenINFO[134] = 0
            setFilterForImage(
                this._UIinventory16[81],
                createSaturationFilter(0)
            )
    elif this._UIinventory16On[79] == 1:
        for index4 in range(3):
            this._DN1 = round(79 + index4)
            if this._DN1 == 79 or this._DN1 == 81 or this._DN1 == 999:
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index5 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index5] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index5])
                        this._UIinventory16On[floor(this._DN1)][index5] = 0
    if save.MenuType2 == 89:
        if len(this._UIinventory16On[63]) == 1:
            for r in range(70):
                this._DRI = round(1 + r)
                s = save.ItemDefinitionsGET
                if "Trophy" + round(this._DRI) in save.ItemDefinitionsGET
                    and this._DRI not in save.Spelunk[16]
                    and "Trophy" + round(this._DRI) in save.Cards[1]:
                    for index6 in range(48):
                        if save.Spelunk[16][index6] == -1:
                            save.Spelunk[16][index6] = this._DRI
                            break
            this._UIinventory16[62] = addImgInst("GalleryBG.png")
            this._UIinventory16[63][0] = addImgInst("GallerySlot.png")
            for r in range(47):
                this._UIinventory16[63].push(addImgInst("GallerySlot.png"))
                this._UIinventory16On[63].push(0)
            for r in range(47):
                this._UIinventory16[64].push(addImgInst("Blank.png"))
                this._UIinventory16On[64].push(0)
            for r in range(19):
                this._UIinventory16[65].push(addImgInst("Blank.png"))
                this._UIinventory16On[65].push(0)
            for r in range(19):
                this._UIinventory16[66].push(addImgInst("Blank.png"))
                this._UIinventory16On[66].push(0)
            this._UIinventory16[67][0] = addImgInst("GalleryButton0.png")
            this._UIinventory16[67].push(addImgInst("GalleryButton1.png"))
            this._UIinventory16On[67].push(0)
            this._UIinventory16[68] = addImgInst("GalleryInfoBG.png")
            this._UIinventory16[69] = addImgInst("Blank.png")
            this._UIinventory16[70] = addImgInst("GalleryBell.png")
            this._UIinventory16[71] = addImgInst("GalleryDesc.png")
            this._UIinventory16[73] = addImgInst("GalleryBub.png")
        if this._UIinventory16On[62] == 0:
            this._GenINFO[131] = 0
            for r in range(len(save.InventoryOrder)):
                if "EquipmentNametag" in str(save.InventoryOrder[r])
                    and "Replica" not in str(save.InventoryOrder[r]):
                    this._GenINFO[131] = 1
            for r in range(len(save.ChestOrder)):
                if "EquipmentNametag" in str(save.ChestOrder[r])
                    and "Replica" not in str(save.ChestOrder[r]):
                    this._GenINFO[131] = 1
            if "EquipmentNametag" in str(save.EquipmentOrder[0][14])
                and "Replica" not in str(save.EquipmentOrder[0][14]):
                this._GenINFO[131] = 1
            this._DN1 = Gallery("InitializeTrophyBonuses", -1, 0)
            this._DN1 = Gallery("InitializeNametagBonuses", -1, 0)
            this._GenINFO[123] = -1
            this._GenINFO[124] = 0
            this._GenINFO[125] = 0
            this._GenINFO[126] = 0
            this._GenINFO[127] = -1
            this._GenINFO[128] = -1
            save.DummyText3 = "butler"
            createRecycledActor(
                getActorType(672), 575, 390, 0
            )
            this._GenINFO[129] = getLastCreatedActor()
            getLastCreatedActor().growTo(
                3, 3, 0.01, Easing.linear
            )
            getLastCreatedActor().set_alpha(0)
            getLastCreatedActor().anchorToScreen()
            attachImageToActor(this._UIinventory16[62], this.actor, 8, 13, 1)
            this._UIinventory16On[62] = 1
            attachImageToActor(this._UIinventory16[67][0], this.actor, 18, 358, 1)
            this._UIinventory16On[67][0] = 1
            GrowImgInstREAL(this._UIinventory16[67][0], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[67][1], this.actor, 355, 358, 1)
            this._UIinventory16On[67][1] = 1
            GrowImgInstREAL(this._UIinventory16[67][1], 0, 0, 0, "OriginCentered")
            attachImageToActor(this._UIinventory16[68], this.actor, 526, 9, 1)
            this._UIinventory16On[68] = 1
            this._UIinventory16[68].set_alpha(0)
            attachImageToActor(this._UIinventory16[69], this.actor, 526, 9, 1)
            this._UIinventory16On[69] = 1
            this._UIinventory16[69].set_alpha(0)
            attachImageToActor(this._UIinventory16[70], this.actor, 526, 14, 1)
            this._UIinventory16On[70] = 1
            this._UIinventory16[70].set_alpha(0)
            GrowImgInstREAL(this._UIinventory16[69], 0, 0, 0, "OriginCentered")
            GrowImgInstREAL(this._UIinventory16[70], 0, 0, 0, "OriginTopCentered2")
            attachImageToActor(this._UIinventory16[71], this.actor, 98, 407, 1)
            this._UIinventory16[71].set_alpha(0)
            this._UIinventory16On[71] = 1
            attachImageToActor(this._UIinventory16[73], this.actor, 547, 52, 1)
            this._UIinventory16[73].set_alpha(0)
            this._UIinventory16On[73] = 1
            this._TRIGGEREDtext = "ab"
            this._customEvent_W7stuffo()
        if this._GenINFO[124] != this._GenINFO[125]:
            if this._GenINFO[125] == 0:
                fadeImageTo(this._UIinventory16[68], 1, 1, Easing.expoOut)
                moveImageTo(this._UIinventory16[68], 535, 9, 1, Easing.expoOut)
            if this._GenINFO[124] == 0:
                fadeImageTo(this._UIinventory16[68], 0, 1, Easing.expoOut)
                moveImageTo(this._UIinventory16[68], 523, 9, 1, Easing.expoOut)
            this._GenINFO[125] = this._GenINFO[124]
        if not isMouseDown():
            this._DN1 = -1
            for r in range(48):
                if save.Spelunk[16][r] != -1
                    and IsXYmouseWithinBounds(round(15 + 42 * (r - 12 * floor(r / 12))), round(58 + 42 * (r - 12 * floor(r / 12))), round(186 + 42 * floor(r / 12)), round(229 + 42 * floor(r / 12))) == 1:
                    this._DN1 = r
            if this._DN1 == -1:
                for index7 in range(floor(Gallery("PodiumsOwned", 0, 0))):
                    if save.Spelunk[16][round(index7 + 48)] != -1
                        and IsXYmouseWithinBounds(Gallery("PodiumX_inGallery", index7, 0), Gallery("PodiumX_inGallery", index7, 0) + 42, Gallery("PodiumY_inGallery", index7, 0), Gallery("PodiumY_inGallery", index7, 0) + 42) == 1:
                        this._DN1 = round(48 + index7)
            this._GenINFO[127] = if this._DN1 != -1 then save.Spelunk[16][floor(this._DN1)] else -1
            if this._DN1 == -1:
                for index8 in range(len(this._GenINFO[130])):
                    if getMouseX() > 524
                        and this._GenINFO[124] == 0
                        and IsXYmouseWithinBounds(str(this._GenINFO[130][index8]).split(",")[0] + (0 - getScreenX()), str(this._GenINFO[130][index8]).split(",")[0] + (36 - getScreenX()), str(this._GenINFO[130][index8]).split(",")[1] + (0 - getScreenY()), str(this._GenINFO[130][index8]).split(",")[1] + (36 - getScreenY())) == 1:
                        this._GenINFO[127] = round(100
                          + str(this._GenINFO[130][index8]).split(",")[2])
                        break
        if this._GenINFO[127] != this._GenINFO[128]:
            this._GenINFO[128] = this._GenINFO[127]
            if this._UIinventory16On[72] == 1:
                removeImage(this._UIinventory16[72])
                this._UIinventory16On[72] = 0
                this._UIinventory16[71].set_alpha(0)
            if this._GenINFO[127] >= 101:
                this._UIinventory16[72] = addImgInst("EquipmentNametagReplica"
                  + round(this._GenINFO[127] - 100)
                  + "_x1.png")
                attachImageToActor(this._UIinventory16[72], this.actor, 120, 421, 1)
                GrowImgInstREAL(this._UIinventory16[72], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory16[72], 150, 150, 0.12, "none")
                this._UIinventory16On[72] = 1
                this._UIinventory16[71].set_alpha(1)
            elif this._GenINFO[127] >= 1:
                this._UIinventory16[72] = addImgInst("Trophy"
                  + this._GenINFO[127] + "_x1.png")
                attachImageToActor(this._UIinventory16[72], this.actor, 120, 421, 1)
                GrowImgInstREAL(this._UIinventory16[72], 0, 0, 0, "OriginCentered")
                GrowImgInstREAL(this._UIinventory16[72], 150, 150, 0.12, "none")
                this._UIinventory16On[72] = 1
                this._UIinventory16[71].set_alpha(1)
        if this._UIinventory16On[72] == 1:
            this._UIinventory16[72].set_rotation(15 * Trigg("sin", 0, 1.4))
        if this._GenINFO[123] != -1:
            this._UIinventory16[69].set_alpha(0.7)
            setXForImage(
                this._UIinventory16[69],
                getMouseX() - 18
            )
            setYForImage(
                this._UIinventory16[69],
                getMouseY() - 18
            )
        else:
            this._UIinventory16[69].set_alpha(0)
        if this._UIinventory16[68].get_alpha() > 0:
            setXForImage(
                this._UIinventory16[70],
                this._UIinventory16[68].get_x() / Engine.SCALE + 18
            )
            this._UIinventory16[70].set_alpha(100
              * this._UIinventory16[68].get_alpha()
              / 100)
        else:
            this._UIinventory16[70].set_alpha(0)
    elif this._UIinventory16On[62] == 1:
        recycleActor(this._GenINFO[129])
        for index9 in range(13):
            this._DN1 = round(62 + index9)
            if this._DN1 in (62, 68, 69, 70, 71, 72, 73):
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index10 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index10] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index10])
                        this._UIinventory16On[floor(this._DN1)][index10] = 0
    if save.MenuType2 == 86:
        if len(this._UIinventory16On[59]) == 1:
            this._UIinventory16[59].push(addImgInst("Blank.png"))
            this._UIinventory16On[59].push(0)
            this._UIinventory16[59].push(addImgInst("Blank.png"))
            this._UIinventory16On[59].push(0)
            this._UIinventory16[59].push(addImgInst("Blank.png"))
            this._UIinventory16On[59].push(0)
            this._UIinventory16[59].push(addImgInst("Blank.png"))
            this._UIinventory16On[59].push(0)
            this._UIinventory16[59].push(addImgInst("Blank.png"))
            this._UIinventory16On[59].push(0)
            this._UIinventory16[59][0] = addImgInst("CoralDivUpg.png")
            this._UIinventory16[59][1] = addImgInst("CoralDivUpg.png")
            this._UIinventory16[59][2] = addImgInst("CoralDivUpg.png")
            this._UIinventory16[59][3] = addImgInst("CoralDivUpg.png")
            this._UIinventory16[59][4] = addImgInst("CoralDivUpg.png")
            this._UIinventory16[59][5] = addImgInst("CoralDivUpg.png")
        if this._UIinventory16On[58] == 0:
            this._GenINFO[118] = "0,600,900,1250,1700,2200"
            this._GenINFO[116] = -1
            this._GenINFO[117] = -1
            this._DivPTS = 0
            if save.OptionsListAccount[426] == 0:
                this._UIinventory16[58] = addImgInst("CoralDivZ.png")
                attachImageToActor(
                    this._UIinventory16[58], this.actor,
                    round(getMouseX() - 130),
                    round(getMouseY() + 50), 1
                )
                this._UIinventory16On[58] = 1
            else:
                this._UIinventory16[58] = addImgInst("CoralDiv.png")
                if getMouseX() - -53 > 350:
                    attachImageToActor(this._UIinventory16[58], this.actor, 150, 63, 1)
                else:
                    attachImageToActor(
                        this._UIinventory16[58], this.actor,
                        round(getMouseX() - -53), 63, 1
                    )
                this._UIinventory16On[58] = 1
                for index11 in range(6):
                    attachImageToActor(
                        this._UIinventory16[59][index11], this.actor,
                        round(this._UIinventory16[58].get_x() / Engine.SCALE + 537),
                        round(this._UIinventory16[58].get_y()
                          / Engine.SCALE + 114 + 42
                          * index11), 1
                    )
                    this._UIinventory16[59][index11].set_alpha(0)
                    GrowImgInstREAL(this._UIinventory16[59][index11], 0, 0, 0, "OriginCentered")
                    this._UIinventory16On[59][index11] = 1
        if this._GenINFO[116] != save.Divinity[24]:
            o = this.attributeTweens._DivPTS
            if null == o:
                (o = new TweenFloat()).doOnUpdate():
                    this._DivPTS = o.value
                this.attributeTweens._DivPTS = o
            o.tween(
                this._DivPTS,
                save.Divinity[24], Easing.expoOut, 1000
            )
            this._GenINFO[116] = save.Divinity[24]
        if this._DivPTS != this._GenINFO[117]:
            this._GenINFO[117] = this._DivPTS
            for r in range(len(this._UIinventory16[60])):
                if this._UIinventory16On[60][r] == 1:
                    removeImage(this._UIinventory16[60][r])
                    this._UIinventory16On[60][r] = 0
            this._DT1 = str(CommaNotation(this._DivPTS))
            if this._DivPTS > 99999999999999.9:
                this._DT1 = CommaNotation(this._DivPTS / 1000000000000) + "T"
            elif this._DivPTS > 99999999999.9:
                this._DT1 = CommaNotation(this._DivPTS / 1000000000) + "B"
            elif this._DivPTS > 99999999.9:
                this._DT1 = CommaNotation(this._DivPTS / 1000000) + "M"
            this._DN1 = 0
            this._DL1 = []
            this._DL2 = []
            for r in range(len(this._DT1)):
                if "," == this._DT1.charAt(r):
                    this._DL1.push(addImgInst("z_c.png"))
                    this._DN1 += 8
                elif "M" == this._DT1.charAt(r):
                    this._DL1.push(addImgInst("z_m.png"))
                    this._DN1 += 60
                elif "B" == this._DT1.charAt(r):
                    this._DL1.push(addImgInst("z_b.png"))
                    this._DN1 += 55
                elif "T" == this._DT1.charAt(r):
                    this._DL1.push(addImgInst("z_t.png"))
                    this._DN1 += 60
                else:
                    this._DL1.push(addImgInst("z_" + this._DT1.charAt(r) + ".png"))
                    this._DN1 += 19
                this._DL2.push(0)
            this._UIinventory16[60] = this._DL1
            this._UIinventory16On[60] = this._DL2
            if save.OptionsListAccount[426] == 0:
                this._DT2 = "142,124"
            else:
                this._DT2 = "302,66"
            this._DN2 = 0
            for r in range(len(this._UIinventory16[60])):
                attachImageToActor(
                    this._UIinventory16[60][r], this.actor,
                    round(this._UIinventory16[58].get_x()
                      / Engine.SCALE - this._DN1
                      / 2 + this._DT2.split(",")[0]
                      + this._DN2),
                    round(this._UIinventory16[58].get_y()
                      / Engine.SCALE + this._DT2.split(",")[1]), 1
                )
                this._UIinventory16On[60][r] = 1
                if "," == this._DT1.charAt(r):
                    this._DN2 += 8
                else:
                    this._DN2 += 19
    elif this._UIinventory16On[58] == 1:
        for index12 in range(3):
            this._DN1 = round(58 + index12)
            if this._DN1 == 58 or this._DN1 == 999 or this._DN1 == 999:
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index13 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index13] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index13])
                        this._UIinventory16On[floor(this._DN1)][index13] = 0
    if save.MenuType2 == 85:
        if len(this._UIinventory16On[57]) == 1:
            this._UIinventory16[57][0] = addImgInst("CoralBGa.png")
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            this._UIinventory16[57].push(addImgInst("CoralBGb.png"))
            this._UIinventory16On[57].push(0)
            for index14 in range(9):
                this._UIinventory16[57].push(addImgInst("Coral" + index14 + "_x1.png"))
                this._UIinventory16On[57].push(0)
        save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
        save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
        if this._UIinventory16On[57][0] == 0:
            if getMouseX() - 460 > 10:
                attachImageToActor(
                    this._UIinventory16[57][0], this.actor,
                    round(getMouseX() - 460), 10, 1
                )
            else:
                attachImageToActor(
                    this._UIinventory16[57][0], this.actor,
                    round(getMouseX() - -110), 10, 1
                )
            this._UIinventory16On[57][0] = 1
            for r in range(9):
                attachImageToActor(
                    this._UIinventory16[57][r + 1], this.actor,
                    round(this._UIinventory16[57][0].get_x()
                      / Engine.SCALE + 1), round(38
                      + 47 * r), 1
                )
                GrowImgInstREAL(this._UIinventory16[57][r
                  + 1], 0, 0, 0, "OriginCentered")
                this._UIinventory16On[57][r + 1] = 1
            for r in range(9):
                attachImageToActor(
                    this._UIinventory16[57][r + 10], this.actor,
                    round(13 + this._UIinventory16[57][0].get_x()
                      / Engine.SCALE), round(43
                      + 47 * r), 1
                )
                this._UIinventory16[57][r + 10].set_alpha(0)
                GrowImgInstREAL(this._UIinventory16[57][r
                  + 10], 0, 0, 0, "OriginCentered")
                this._UIinventory16On[57][r + 10] = 1
    elif this._UIinventory16On[57][0] == 1:
        this._DN1 = 57
        for index15 in range(len(this._UIinventory16[floor(this._DN1)])):
            if this._UIinventory16On[floor(this._DN1)][index15] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)][index15])
                this._UIinventory16On[floor(this._DN1)][index15] = 0
    if save.MenuType2 == 84:
        if len(this._UIinventory16On[56]) == 1:
            this._UIinventory16[56][0] = addImgInst("HoopShopBG.png")
            this._UIinventory16[56].push(addImgInst("HoopShop0.png"))
            this._UIinventory16On[56].push(0)
            this._UIinventory16[56].push(addImgInst("HoopShop1.png"))
            this._UIinventory16On[56].push(0)
            this._UIinventory16[56].push(addImgInst("HoopShop2.png"))
            this._UIinventory16On[56].push(0)
            this._UIinventory16[56].push(addImgInst("HoopShop3.png"))
            this._UIinventory16On[56].push(0)
        if this._UIinventory16On[56][0] == 0:
            attachImageToActor(
                this._UIinventory16[56][0], this.actor, 594,
                floor(max(10, getMouseY() - 180)), 1
            )
            this._UIinventory16On[56][0] = 1
            for index16 in range(4):
                attachImageToActor(
                    this._UIinventory16[56][index16 + 1], this.actor,
                    round(this._UIinventory16[56][0].get_x()
                      / Engine.SCALE + 15 + 83
                      * index16),
                    round(this._UIinventory16[56][0].get_y() / Engine.SCALE + 18), 1
                )
                GrowImgInstREAL(this._UIinventory16[56][index16
                  + 1], 0, 0, 0, "OriginCentered")
                this._UIinventory16On[56][index16 + 1] = 1
    elif this._UIinventory16On[56][0] == 1:
        this._DN1 = 56
        for index17 in range(len(this._UIinventory16[floor(this._DN1)])):
            if this._UIinventory16On[floor(this._DN1)][index17] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)][index17])
                this._UIinventory16On[floor(this._DN1)][index17] = 0
    if save.MenuType2 == 88:
        if len(this._UIinventory16On[61]) == 1:
            this._UIinventory16[61][0] = addImgInst("DartShopBG.png")
            this._UIinventory16[61].push(addImgInst("DartShop0.png"))
            this._UIinventory16On[61].push(0)
            this._UIinventory16[61].push(addImgInst("DartShop1.png"))
            this._UIinventory16On[61].push(0)
            this._UIinventory16[61].push(addImgInst("DartShop2.png"))
            this._UIinventory16On[61].push(0)
            this._UIinventory16[61].push(addImgInst("DartShop3.png"))
            this._UIinventory16On[61].push(0)
        if this._UIinventory16On[61][0] == 0:
            attachImageToActor(
                this._UIinventory16[61][0], this.actor, 345,
                floor(max(10, getMouseY() - 180)), 1
            )
            this._UIinventory16On[61][0] = 1
            for index18 in range(4):
                attachImageToActor(
                    this._UIinventory16[61][index18 + 1], this.actor,
                    round(this._UIinventory16[61][0].get_x()
                      / Engine.SCALE + 15 + 83
                      * index18),
                    round(this._UIinventory16[61][0].get_y() / Engine.SCALE + 18), 1
                )
                GrowImgInstREAL(this._UIinventory16[61][index18
                  + 1], 0, 0, 0, "OriginCentered")
                this._UIinventory16On[61][index18 + 1] = 1
    elif this._UIinventory16On[61][0] == 1:
        this._DN1 = 61
        for index19 in range(len(this._UIinventory16[floor(this._DN1)])):
            if this._UIinventory16On[floor(this._DN1)][index19] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)][index19])
                this._UIinventory16On[floor(this._DN1)][index19] = 0
    if save.MenuType2 == 83:
        if this._UIinventory16On[48] == 0:
            this._UIinventory16[48] = addImgInst("ReefBGtop.png")
            attachImageToActor(this._UIinventory16[48], this.actor, 279, 0, 1)
            this._UIinventory16On[48] = 1
            if len(this._UIinventory16On[49]) == 0:
                this._UIinventory16[49].push(addImgInst("ReefBG0.png"))
                this._UIinventory16[49].push(addImgInst("ReefBG1.png"))
                this._UIinventory16[49].push(addImgInst("ReefBG2.png"))
                this._UIinventory16[49].push(addImgInst("ReefBG3.png"))
                this._UIinventory16[49].push(addImgInst("ReefBG4.png"))
                this._UIinventory16[49].push(addImgInst("ReefBG5.png"))
            for r in range(6):
                if save.Spelunk[12][r] == 1:
                    attachImageToActor(
                        this._UIinventory16[49][r], this.actor,
                        floor(CustomLists.CoralReef[r][5]),
                        floor(CustomLists.CoralReef[r][6]), 1
                    )
                    this._UIinventory16On[49][r] = 1
            if this._UIinventory16On[49][floor("1")] == 1:
                bringImageToFront(this._UIinventory16[49][floor("1")])
            if this._UIinventory16On[49][floor("0")] == 1:
                bringImageToFront(this._UIinventory16[49][floor("0")])
            if this._UIinventory16On[49][floor("3")] == 1:
                bringImageToFront(this._UIinventory16[49][floor("3")])
            if this._UIinventory16On[49][floor("2")] == 1:
                bringImageToFront(this._UIinventory16[49][floor("2")])
            if len(this._UIinventory16On[50]) == 0:
                for index20 in range(6):
                    this._DRI = index20
                    if save.Spelunk[12][floor(this._DRI)] == 1:
                        for index21 in range(floor(CustomLists.CoralReef[floor(this._DRI)][1])):
                            if save.Spelunk[13][floor(this._DRI)] > index21:
                                this._UIinventory16[round(this._DRI
                                  + 50)].push(addImgInst("Reef"
                                  + save.Number2Letter[round(this._DRI + 26)]
                                  + "1.png"))
                            else:
                                this._UIinventory16[round(this._DRI
                                  + 50)].push(addImgInst("Reef"
                                  + save.Number2Letter[round(this._DRI + 26)]
                                  + "0.png"))
            for r in range(6):
                this._DRI = r
                if save.Spelunk[12][floor(this._DRI)] == 1:
                    for index22 in range(floor(CustomLists.CoralReef[floor(this._DRI)][1])):
                        GrowImgInstREAL(this._UIinventory16[round(this._DRI
                          + 50)][index22], 0, 0, 0, "OriginCentered")
                        attachImageToActor(
                            this._UIinventory16[round(this._DRI
                              + 50)][index22], this.actor,
                            round(
                                CustomLists.CoralReef[floor(this._DRI)][7]
                                + CustomLists.CoralReef[floor(this._DRI)][9] * index22
                            ),
                            round(
                                CustomLists.CoralReef[floor(this._DRI)][8]
                                + CustomLists.CoralReef[floor(this._DRI)][10]
                                  * (index22 % 2)
                            ), 1
                        )
                        this._UIinventory16On[round(this._DRI + 50)][index22] = 1
    elif this._UIinventory16On[48] == 1:
        for index23 in range(8):
            this._DN1 = round(48 + index23)
            if this._DN1 == 48 or this._DN1 == 999 or this._DN1 == 999:
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index24 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index24] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index24])
                        this._UIinventory16On[floor(this._DN1)][index24] = 0
    if save.MenuType2 == 107:
        if this._UIinventory16On[110] == 0:
            save.PixelHelperActor[5].ActorEvents_232._TRIGGERtext = "z"
            save.PixelHelperActor[5].shout("_customEvent_PostOfficeIMG")
            this._UIinventory16[110] = addImgInst("OrbletBG.png")
            attachImageToActor(this._UIinventory16[110], this.actor, 19, 31, 1)
            this._UIinventory16On[110] = 1
    elif this._UIinventory16On[110] == 1:
        removeImage(this._UIinventory16[110])
        this._UIinventory16On[110] = 0
    if save.MenuType2 == 93:
        if len(this._UIinventory16On[85]) == 1:
            this._UIinventory16[85][0] = addImgInst("ZenithBG.png")
            this._UIinventory16[85].push(addImgInst("Blank.png"))
            this._UIinventory16On[85].push(0)
            this._UIinventory16[85].push(addImgInst("Blank.png"))
            this._UIinventory16On[85].push(0)
            this._UIinventory16[85].push(addImgInst("Blank.png"))
            this._UIinventory16On[85].push(0)
            this._UIinventory16[85].push(addImgInst("Blank.png"))
            this._UIinventory16On[85].push(0)
        if this._UIinventory16On[85][0] == 0:
            attachImageToActor(this._UIinventory16[85][0], this.actor, 17, 24, 1)
            this._UIinventory16On[85][0] = 1
            this._GenINFO[147] = 1
            runLater(300, this.actor):
                this._GenINFO[147] = 0
            if save.OptionsListAccount[488] == 0:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 6
                save.DummyText = str(DialogueETC("Zenelith", "Click_the_grey_button_to_turn_on_Zenith_Cluster_Farming...", getScreenX()
                  + 770, getScreenY() + 50))
            for index25 in range(len(save.InventoryOrder)): # walks save.ItemQuantity[0..len(save.InventoryOrder) - 1], save.ItemMap[0..len(save.InventoryOrder) - 1]
                if "Quest110" == save.InventoryOrder[index25]:
                    save.OptionsListAccount[486] += save.ItemQuantity[index25]
                    save.InventoryOrder[index25] = "Blank"
                    save.ItemQuantity[index25] = 0
                    save.ItemMap[index25] = new StringMap()
    elif this._UIinventory16On[85][0] == 1:
        this._DN1 = 85
        for index26 in range(len(this._UIinventory16[floor(this._DN1)])):
            if this._UIinventory16On[floor(this._DN1)][index26] == 1:
                removeImage(this._UIinventory16[floor(this._DN1)][index26])
                this._UIinventory16On[floor(this._DN1)][index26] = 0
```

**Uses:** `CommaNotation`, `DialogueETC`, `Gallery`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Thingies`, `Trigg`, `_customEvent_W7stuffo`, `addImgInst`, `anchorToScreen`, `charAt`, `doOnUpdate`, `get_alpha`, `get_x`, `get_y`, `growTo`, `push`, `set_alpha`, `set_rotation`, `shout`, `split`, `tween`  
**Reads:** `Cards`, `ChestOrder`, `CurrentMap`, `CustomLists`, `Divinity`, `DummyNumber`, `DummyText`, `DummyText3`, `EquipmentOrder`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemMap`, `ItemQuantity`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `Spelunk`  

### _event_Spelunking

**Inputs:** `e`

**Tables:** `MapAFKtarget[*]`, `MapName`, `SpelunkRocks[*]`, `SpelunkRocks[*][*][0]`, `SpelunkUpg`, `SpelunkUpg[*][7]`, `SpelunkUpg[*][8]`

```python
if this.wrapper.enabled:
    if save.CurrentMap > 300:
        s = CustomMaps.SpelunkingOverworldZones
        r = str(save.CurrentMap)
        if r in CustomMaps.SpelunkingOverworldZones:
            temp = save.Player[0].ActorEvents_20._PlayerNode
            s = CustomMaps.SpelunkingOverworldZones
            r = str(save.CurrentMap)
            if temp == str(s[r]).split(",")[0]:
                if this._UIinventory16On[83] == 0:
                    this._UIinventory16[83] = addImgInst("SpelunkingBar.png")
                    this._UIinventory16[84] = addImgInst("SpelunkingBarF.png")
                    attachImageToActor(
                        this._UIinventory16[83],
                        save.OriginPixelActor[6],
                        round(
                            Player("actor")[0].getX() + -48
                        ),
                        round(
                            Player("actor")[0].getY() + -48
                        ), 1
                    )
                    attachImageToActor(
                        this._UIinventory16[84],
                        save.OriginPixelActor[6],
                        round(
                            Player("actor")[0].getX() + 181
                        ),
                        round(
                            Player("actor")[0].getY() + -34
                        ), 1
                    )
                    this._UIinventory16[83].set_alpha(0)
                    this._UIinventory16[84].set_alpha(0)
                    this._UIinventory16On[83] = 1
                    this._UIinventory16On[84] = 1
                if this._GenINFO[139] == 0:
                    this._GenINFO[139] = 1
                    setXForImage(
                        this._UIinventory16[83],
                        round(
                            Player("actor")[0].getX() + -48
                        )
                    )
                    setYForImage(
                        this._UIinventory16[83],
                        round(
                            Player("actor")[0].getY() + -48
                        )
                    )
                    setXForImage(
                        this._UIinventory16[84],
                        round(
                            Player("actor")[0].getX() + 181
                        )
                    )
                    setYForImage(
                        this._UIinventory16[84],
                        round(
                            Player("actor")[0].getY() + -34
                        )
                    )
                    moveImageBy(this._UIinventory16[83], 0, -25, 0.5, Easing.quadOut)
                    moveImageBy(this._UIinventory16[84], 0, -25, 0.5, Easing.quadOut)
                    fadeImageTo(this._UIinventory16[83], 1, 0.5, Easing.linear)
                    fadeImageTo(this._UIinventory16[84], 1, 0.5, Easing.linear)
                    GrowImgInstREAL(
                        this._UIinventory16[84], -100
                        * floor(194 * min(1, max(0, 1
                          - this._GenINFO[102] / Spelunk("SpelunkingSpeed", 0, 0)))), 100, 0.5, "Normal Out"
                    )
                    runLater(500, this.actor):
                        this._GenINFO[139] = 2
                setXForImage(
                    this._UIinventory16[83],
                    round(
                        Player("actor")[0].getX() + -72
                    )
                )
                setXForImage(
                    this._UIinventory16[84],
                    round(
                        Player("actor")[0].getX() + 157
                    )
                )
                if this._GenINFO[139] == 2:
                    setYForImage(
                        this._UIinventory16[83],
                        round(
                            Player("actor")[0].getY() + -73
                        )
                    )
                    setYForImage(
                        this._UIinventory16[84],
                        round(
                            Player("actor")[0].getY() + -59
                        )
                    )
                    AdjustImgInst(
                        "width", this._UIinventory16[84], -100
                        * floor(194 * min(1, max(0, 1
                          - this._GenINFO[102] / Spelunk("SpelunkingSpeed", 0, 0))))
                    )
                save.ExpType = 19
                s = CustomMaps.SpelunkingOverworldZones
                r = str(save.CurrentMap)
                save.AFKtarget = str(str(s[r]).split(",")[1])
                if this._GenINFO[102] >= Spelunk("SpelunkingSpeed", 0, 0):
                    this._GenINFO[102] = 0
                    this._GenINFO[103] = 0
                    if randomFloat() < RunCodeOfTypeXforThingY("ChanceToHarvest", "Spelunking")
                        and RunCodeOfTypeXforThingY("ChanceToHarvest", "Spelunking") > 0.05:
                        for o in range(5):
                            if not (randomInt(1, 100) + 100 * max(o - 1, 0) < Spelunk("SpelunkingSpeed", 0, 0)
                                or o == 0):
                                break
                            this._GenINFO[103] += 1
                        for o in range(floor(this._GenINFO[103])):
                            temp = this._GenINFO
                            s = save.MonsterDefinitionsGET
                            temp[104] = ceil(s[save.AFKtarget].ExpGiven * ExpMulti(19))
                            giveEXP(19, this._GenINFO[104])
                            temp = save.AFKtarget
                            s = round(Spelunk("SpelunkingOreValue", 0, 0))
                            r = round(this._GenINFO[103] - 1)
                            g = save.OtherPlayers
                            g = g[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                            l = save.OtherPlayers
                            b = l[str(save.UserInfo[0])].getXCenter() - 16
                            l = save.OtherPlayers
                            DropSomething(
                                temp, s, 0, o, r, g, 0, b,
                                l[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                            )
            elif save.ExpType == 19 and save.MenuType2 != 82:
                save.ExpType = 0
                save.AFKtarget = str(CustomLists.MapAFKtarget[CustomLists.MapName.indexOf(getCurrentSceneName())])
                s = save.PlayerDATABASE
                g = s[str(save.UserInfo[0])]
                g.AFKtarget = save.AFKtarget
                if this._GenINFO[139] == 2:
                    this._GenINFO[139] = 3
                    runLater(500, this.actor):
                        this._GenINFO[139] = 0
                    moveImageBy(this._UIinventory16[83], 0, 25, 0.5, Easing.quadOut)
                    moveImageBy(this._UIinventory16[84], 0, 25, 0.5, Easing.quadOut)
                    fadeImageTo(this._UIinventory16[83], 0, 0.5, Easing.linear)
                    fadeImageTo(this._UIinventory16[84], 0, 0.5, Easing.linear)
    if save.MenuType2 == 82:
        if this._UIinventory16On[24][0] == 0:
            if save.Lv0[19] >= 2:
                ActionBlock("CompleteSpelunkTut", "no", 14, 0)
            if save.OptionsListAccount[482] == 0 and save.OptionsListAccount[478] >= 15:
                save.OptionsListAccount[482] = 1
                save.PopupType = 185
                save.DummyNumber = 0
                createRecycledActor(
                    getActorType(40), 324, 202, 0
                )
            save.ExpType = 19
            if len(this._GenINFO[46]) == 0:
                for o in range(144):
                    this._GenINFO[46].push(0)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                for o in range(40):
                    this._DL1 = []
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._GenINFO[57].push(this._DL1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[52].push(-1)
                this._GenINFO[67].push(-1)
                this._GenINFO[67].push(-1)
                this._GenINFO[67].push(-1)
                this._GenINFO[67].push(-1)
                this._GenINFO[67].push(-1)
                this._GenINFO[68].push(0)
                this._GenINFO[68].push(0)
                this._GenINFO[68].push(0)
                this._GenINFO[80].push(0)
                this._GenINFO[81].push(0)
                this._GenINFO[80].push(0)
                this._GenINFO[81].push(0)
                this._GenINFO[80].push(0)
                this._GenINFO[81].push(0)
                this._GenINFO[80].push(0)
                this._GenINFO[81].push(0)
                this._GenINFO[80].push(0)
                this._GenINFO[81].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                this._GenINFO[110].push(0)
                for o in range(144):
                    this._UIinventory16[17].push(addImgInst("Blank.png"))
                    this._UIinventory16On[17].push(0)
                for o in range(144):
                    this._UIinventory16[18].push(addImgInst("Blank.png"))
                    this._UIinventory16On[18].push(0)
                for o in range(24):
                    this._UIinventory16[19].push(addImgInst("Blank.png"))
                    this._UIinventory16On[19].push(0)
                for o in range(14):
                    this._UIinventory16[20].push(addImgInst("Blank.png"))
                    this._UIinventory16On[20].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[21].push(addImgInst("Blank.png"))
                this._UIinventory16On[21].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                this._UIinventory16[22].push(addImgInst("Blank.png"))
                this._UIinventory16On[22].push(0)
                for o in range(25):
                    this._UIinventory16[24].push(addImgInst("Blank.png"))
                    this._UIinventory16On[24].push(0)
                this._UIinventory16[25] = addImgInst("Blank.png")
                for o in range(12):
                    this._UIinventory16[26].push(addImgInst("Blank.png"))
                    this._UIinventory16On[26].push(0)
                this._UIinventory16[27] = addImgInst("Blank.png")
                for o in range(15):
                    this._UIinventory16[28].push(addImgInst("Blank.png"))
                    this._UIinventory16On[28].push(0)
                this._UIinventory16[29] = addImgInst("Blank.png")
                for o in range(16):
                    this._UIinventory16[30].push(addImgInst("Blank.png"))
                    this._UIinventory16On[30].push(0)
                this._UIinventory16[31] = addImgInst("Blank.png")
                this._UIinventory16[32] = addImgInst("Blank.png")
                this._UIinventory16[33].push(addImgInst("Blank.png"))
                this._UIinventory16On[33].push(0)
                this._UIinventory16[33].push(addImgInst("Blank.png"))
                this._UIinventory16On[33].push(0)
                this._UIinventory16[33].push(addImgInst("Blank.png"))
                this._UIinventory16On[33].push(0)
                this._UIinventory16[33].push(addImgInst("Blank.png"))
                this._UIinventory16On[33].push(0)
                this._UIinventory16[33].push(addImgInst("Blank.png"))
                this._UIinventory16On[33].push(0)
                this._UIinventory16[34] = addImgInst("CavePlayerBG.png")
                for o in range(24):
                    this._UIinventory16[35].push(addImgInst("Blank.png"))
                    this._UIinventory16On[35].push(0)
                for o in range(12):
                    this._UIinventory16[36].push(addImgInst("Blank.png"))
                    this._UIinventory16On[36].push(0)
                for o in range(15):
                    this._UIinventory16[37].push(addImgInst("Blank.png"))
                    this._UIinventory16On[37].push(0)
                for o in range(40):
                    this._UIinventory16[38].push(addImgInst("Blank.png"))
                    this._UIinventory16On[38].push(0)
                for o in range(40):
                    this._UIinventory16[39].push(addImgInst("Blank.png"))
                    this._UIinventory16On[39].push(0)
                for o in range(40):
                    this._UIinventory16[40].push(addImgInst("Blank.png"))
                    this._UIinventory16On[40].push(0)
                this._UIinventory16[43].push(addImgInst("Blank.png"))
                this._UIinventory16On[43].push(0)
                this._UIinventory16[43].push(addImgInst("Blank.png"))
                this._UIinventory16On[43].push(0)
                this._UIinventory16[43].push(addImgInst("Blank.png"))
                this._UIinventory16On[43].push(0)
                this._UIinventory16[43].push(addImgInst("Blank.png"))
                this._UIinventory16On[43].push(0)
                for o in range(17):
                    this._UIinventory16[45].push(addImgInst("Blank.png"))
                    this._UIinventory16On[45].push(0)
                this._UIinventory16[46].push(addImgInst("Blank.png"))
                this._UIinventory16On[46].push(0)
                this._UIinventory16[46].push(addImgInst("Blank.png"))
                this._UIinventory16On[46].push(0)
                this._UIinventory16[46].push(addImgInst("Blank.png"))
                this._UIinventory16On[46].push(0)
                this._UIinventory16[46].push(addImgInst("Blank.png"))
                this._UIinventory16On[46].push(0)
                this._UIinventory16[46].push(addImgInst("Blank.png"))
                this._UIinventory16On[46].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                this._UIinventory16[47].push(addImgInst("Blank.png"))
                this._UIinventory16On[47].push(0)
                for o in range(2):
                    this._DRI = o
                    for index in range(len(save.GetPlayersUsernames)):
                        this._UIinventory16[round(19
                          + 16 * this._DRI)][round(2
                          * index)] = addImgInst("headBIG.png")
                        s = save.PlayerDATABASE
                        s = s[str(save.GetPlayersUsernames[index])].CharacterClass
                        save.DummyNumber = s
                        if save.DummyNumber < 5:
                            if save.DummyNumber == 4:
                                setFilterForImage(
                                    this._UIinventory16[round(19
                                      + 16 * this._DRI)][round(2
                                      * index)],
                                    createSaturationFilter(0)
                                )
                            else:
                                setFilterForImage(
                                    this._UIinventory16[round(19
                                      + 16 * this._DRI)][round(2
                                      * index)],
                                    createHueFilter(10)
                                )
                        elif save.DummyNumber < 6:
                            setFilterForImage(
                                this._UIinventory16[round(19
                                  + 16 * this._DRI)][round(2
                                  * index)],
                                createHueFilter(136)
                            )
                        elif save.DummyNumber < 18:
                            setFilterForImage(
                                this._UIinventory16[round(19
                                  + 16 * this._DRI)][round(2
                                  * index)],
                                createHueFilter(182)
                            )
                        elif save.DummyNumber < 30:
                            setFilterForImage(
                                this._UIinventory16[round(19
                                  + 16 * this._DRI)][round(2
                                  * index)],
                                createHueFilter(300)
                            )
                        elif save.DummyNumber < 250:
                            setFilterForImage(
                                this._UIinventory16[round(19
                                  + 16 * this._DRI)][round(2
                                  * index)],
                                createHueFilter(90)
                            )
                save.dummyActor = []
                temp = save.dummyActor
                s = save.OtherPlayers
                temp.push(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
                s = []
                temp = Engine.engine
                save.DummyList = s
                save.DummyList.push(save.dummyActor[0].getAnimation())
                save.DummyList.push(save.dummyActor[0].getCurrentFrame())
                save.dummyActor[0].setAnimation("1")
                for o in range(len(save.GetPlayersUsernames)):
                    s = save.PlayerDATABASE
                    if "Blank" != s[str(save.GetPlayersUsernames[o])].EquipmentOrder[0][8]:
                        g = save.PlayerDATABASE
                        temp = "EquipmentHats38" != g[str(save.GetPlayersUsernames[o])].EquipmentOrder[0][8]
                    else:
                        temp = false
                    if temp:
                        temp = Engine.engine
                        l = save.PlayerDATABASE
                        save.DummyText = str(l[str(save.GetPlayersUsernames[o])].EquipmentOrder[0][8])
                    else:
                        temp = Engine.engine
                        l = save.PlayerDATABASE
                        save.DummyText = str(l[str(save.GetPlayersUsernames[o])].EquipmentOrder[0][0])
                    if "Blank" != save.DummyText:
                        temp = save.dummyActor[0]
                        s = save.ItemDefinitionsGET
                        temp.setCurrentFrame(floor(s[save.DummyText].ID + 2))
                    else:
                        save.dummyActor[0].setCurrentFrame(0)
                    this._UIinventory16[19][round(2
                      * o + 1)] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
                    this._UIinventory16[35][round(2
                      * o + 1)] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
            this._GenINFO[49] = 0
            this._GenINFO[50] = -1
            this._GenINFO[51] = 0
            this._GenINFO[55] = 0
            this._GenINFO[83] = 0
            this._GenINFO[90] = 0
            this._GenINFO[174] = 0
            this._GenINFO[52][0] = -1
            this._GenINFO[52][1] = -1
            this._GenINFO[52][2] = -1
            this._GenINFO[52][3] = -1
            this._GenINFO[52][4] = -1
            this._GenINFO[52][5] = -1
            this._GenINFO[52][6] = -1
            this._GenINFO[52][7] = -1
            this._GenINFO[52][8] = -1
            this._GenINFO[52][9] = -1
            this._GenINFO[52][10] = -1
            this._GenINFO[52][11] = -1
            this._DN1 = Spelunk("ShopUpgBonus", -1, 0)
            this._DN1 = 0
            for o in range(len(CustomLists.SpelunkUpg)):
                this._DN2 = 92 * (CustomLists.SpelunkUpg[o][7] - 7)
                if this._DN2 > this._DN1:
                    this._DN1 = this._DN2
            this._GenINFO[60] = this._DN1
            this._TRIGGEREDtext = "abd"
            this._customEvent_SpelunkStuff()
        if this._GenINFO[49] != -1 and this._GenINFO[49] != 2:
            for index2 in range(3):
                this._DRI = round(index2 + 1)
                if this._UIinventory16On[33][floor(this._DRI)] > 0
                    or this._UIinventory16[33][floor(this._DRI)].get_rotation() != 0:
                    this._GenINFO[68][index2] = max(0, this._GenINFO[68][index2] - 7)
                    this._UIinventory16[33][floor(this._DRI)].set_rotation(Math.sin(0.01745329251994278
                      * this._GenINFO[68][index2])
                      * this._GenINFO[68][index2]
                      / 1000 * 12)
                if Spelunk("ElixirsUnlocked", 0, 0) == 1 and this._DRI == 2:
                    this._UIinventory16[33][floor(this._DRI)].set_alpha(1)
                if Spelunk("4thtabUnlocked", 0, 0) == 1 and this._DRI == 3:
                    this._UIinventory16[33][floor(this._DRI)].set_alpha(1)
            if this._UIinventory16On[47][0] == 1
                and Spelunk("OverstimUnlocked", 0, 0) == 1:
                this._UIinventory16[47][0].set_alpha(1)
                this._UIinventory16[47][1].set_alpha(1)
                this._UIinventory16[47][2].set_alpha(1)
                if save.Spelunk[4][2] >= Spelunk("OverstimQtyREQ", 0, 0):
                    save.Spelunk[4][2] -= Spelunk("OverstimQtyREQ", 0, 0)
                    save.Spelunk[4][1] = round(save.Spelunk[4][1] + 1)
                if save.Spelunk[4][2] != this._GenINFO[87]:
                    this._GenINFO[87] = save.Spelunk[4][2]
                    this._DN1 = round(
                        135
                        * max(
                            0,
                            min(
                                1, 1
                                - save.Spelunk[4][2]
                                / Spelunk("OverstimQtyREQ", 0, 0)
                            )
                        )
                    )
                    GrowImgInstREAL(this._UIinventory16[47][1], -100
                      * this._DN1, 350, 0.5, "Strong Out")
                setXForImage(
                    this._UIinventory16[47][2],
                    round(732 + this._UIinventory16[47][1].get_width()
                      / Engine.SCALE * -1)
                )
            if this._UIinventory16On[47][3] == 1
                and Spelunk("TrackometerUnlocked", 0, 0) == 1:
                this._UIinventory16[47][3].set_alpha(1)
                this._UIinventory16[47][4].set_alpha(1)
                this._UIinventory16[47][5].set_alpha(1)
                if save.Spelunk[4][9] >= Spelunk("OverstimQtyREQ2", 0, 0):
                    save.Spelunk[4][9] -= Spelunk("OverstimQtyREQ2", 0, 0)
                    save.Spelunk[4][8] = round(save.Spelunk[4][8] + 1)
                if save.Spelunk[4][9] != this._GenINFO[177]:
                    this._GenINFO[177] = save.Spelunk[4][9]
                    this._DN1 = round(
                        135
                        * max(
                            0,
                            min(
                                1, 1
                                - save.Spelunk[4][9]
                                / Spelunk("OverstimQtyREQ2", 0, 0)
                            )
                        )
                    )
                    GrowImgInstREAL(this._UIinventory16[47][4], -100
                      * this._DN1, 350, 0.5, "Strong Out")
                setXForImage(
                    this._UIinventory16[47][5],
                    round(164 + this._UIinventory16[47][4].get_width()
                      / Engine.SCALE * -1)
                )
        if this._GenINFO[49] == 1:
            if this._UIinventory16On[32] == 1:
                this._GenINFO[51] += 0.0032
                this._DN1 = this._GenINFO[51] - floor(this._GenINFO[51])
                if this._DN1 < 0.1:
                    this._UIinventory16[32].set_alpha(round(1000 * this._DN1) / 100)
                elif this._DN1 > 0.9:
                    this._UIinventory16[32].set_alpha(max(0, round(100
                      - 1200 * (this._DN1 - 0.9)))
                      / 100)
                else:
                    this._UIinventory16[32].set_alpha(1)
                if floor(this._GenINFO[51]) != floor(this._GenINFO[55]):
                    if floor(this._GenINFO[51]) >= round(len(CustomLists.SpelunkRocks[floor(this._GenINFO[50])]) - 1):
                        this._GenINFO[51] = 0
                    this._GenINFO[55] = floor(this._GenINFO[51])
                    removeImage(this._UIinventory16[32])
                    this._UIinventory16[32] = addImgInst("CaveRock"
                      + save.Number2Letter[floor(this._GenINFO[50])]
                      + floor(this._GenINFO[51])
                      + ".png")
                    if CustomLists.SpelunkRocks[floor(this._GenINFO[50])][floor(this._GenINFO[51])][0] not in save.Spelunk[6]:
                        setFilterForImage(
                            this._UIinventory16[32],
                            createBrightnessFilter(-100)
                        )
                    this._UIinventory16[32].set_alpha(0)
                    attachImageToActor(
                        this._UIinventory16[32], this.actor,
                        round(117 - this._UIinventory16[32].get_width()
                          / Engine.SCALE / 2),
                        round(276 - this._UIinventory16[32].get_height()
                          / Engine.SCALE), 1
                    )
            for index3 in range(12):
                if this._UIinventory16On[35][round(2 * index3)] == 1:
                    if index3 in this._GenINFO[52]:
                        this._DN3 = this._GenINFO[52].indexOf(index3)
                        this._DN1 = round(50 * this._DN3
                          - 25 * min(Spelunk("PlayerSelectSlots", this._GenINFO[50], 0)
                          - 1, 7) + 537)
                        if this._DN3 >= 8:
                            this._DN1 = round(50 * round(this._DN3 - 8)
                              + 200 * floor((this._DN3 - 8) / 2)
                              + 362)
                        this._DN2 = round(168 + 50 * floor(this._DN3 / 8))
                        setXForImage(this._UIinventory16[35][round(2
                          * index3)], round(this._DN1))
                        setYForImage(this._UIinventory16[35][round(2
                          * index3)], round(this._DN2))
                        setXForImage(this._UIinventory16[35][round(2
                          * index3 + 1)], round(this._DN1
                          + -22))
                        setYForImage(this._UIinventory16[35][round(2
                          * index3 + 1)], round(this._DN2
                          + -36))
                        this._UIinventory16[35][round(2 * index3)].set_alpha(1)
                        this._UIinventory16[35][round(2 * index3 + 1)].set_alpha(1)
                    else:
                        this._UIinventory16[35][round(2 * index3)].set_alpha(0)
                        this._UIinventory16[35][round(2 * index3 + 1)].set_alpha(0)
        elif this._GenINFO[49] == 2:
            this._DN1 = 0
            for o in range(len(CustomLists.SpelunkUpg)):
                this._DRI = o
                this._DL1 = []
                this._DL1.push(-1)
                this._DL1.push(-1)
                this._DL1.push(-1)
                this._DL1.push(-1)
                this._DL1.push(-1)
                this._DL1.push(-1)
                if Spelunk("ShopUpgVisible", this._DRI, 0) == 1:
                    this._DL1[0] = 25 + (this._CaveShopXoff
                      + 92 * CustomLists.SpelunkUpg[floor(this._DRI)][7])
                    this._DL1[1] = 31 + 81 * CustomLists.SpelunkUpg[floor(this._DRI)][8]
                    if this._DL1[0] > -5 and this._DL1[0] < 700:
                        if this._DRI != this._GenINFO[57][floor(this._DN1)][4]:
                            if this._DRI == this._GenINFO[58]:
                                this._GenINFO[57][floor(this._DN1)][6] = 1
                            this._GenINFO[57][floor(this._DN1)][4] = this._DRI
                            if this._UIinventory16On[40][floor(this._DN1)] == 1:
                                removeImage(this._UIinventory16[40][floor(this._DN1)])
                            this._UIinventory16[40][floor(this._DN1)] = addImgInst("CaveShopUpg"
                              + this._DRI + ".png")
                            GrowImgInstREAL(this._UIinventory16[40][floor(this._DN1)], 1, 1, 1, "OriginCentered")
                            AdjustImgInst("width", this._UIinventory16[40][floor(this._DN1)], 200)
                            AdjustImgInst("height", this._UIinventory16[40][floor(this._DN1)], 200)
                            attachImageToActor(this._UIinventory16[40][floor(this._DN1)], this.actor, 0, 0, 1)
                            if this._GenINFO[57][floor(this._DN1)][6] == 1:
                                setFilterForImage(
                                    this._UIinventory16[40][floor(this._DN1)],
                                    createBrightnessFilter(20)
                                )
                            if this._GenINFO[57][floor(this._DN1)][6] == 1:
                                setFilterForImage(
                                    this._UIinventory16[38][floor(this._DN1)],
                                    createBrightnessFilter(30)
                                )
                            else:
                                clearFiltersForImage(this._UIinventory16[38][floor(this._DN1)])
                        if save.Spelunk[5][floor(this._DRI)] == -1:
                            this._DN3 = 1
                        elif save.Spelunk[5][floor(this._DRI)] == Spelunk("ShopUpgMaxLV", this._DRI, 0):
                            this._DN3 = 2
                        else:
                            this._DN3 = 0
                        if this._DN3 != this._GenINFO[57][floor(this._DN1)][3]:
                            this._GenINFO[57][floor(this._DN1)][3] = this._DN3
                            if this._UIinventory16On[38][floor(this._DN1)] == 1:
                                removeImage(this._UIinventory16[38][floor(this._DN1)])
                            this._UIinventory16[38][floor(this._DN1)] = addImgInst("CaveShopSq"
                              + this._DN3 + ".png")
                            GrowImgInstREAL(this._UIinventory16[38][floor(this._DN1)], 1, 1, 1, "OriginCentered")
                            attachImageToActor(this._UIinventory16[38][floor(this._DN1)], this.actor, 0, 0, 1)
                            if this._GenINFO[57][floor(this._DN1)][6] == 1:
                                setFilterForImage(
                                    this._UIinventory16[38][floor(this._DN1)],
                                    createBrightnessFilter(30)
                                )
                        this._DN2 = 100
                        if this._DL1[0] < 25:
                            this._DN2 = max(0, 3.35 * (this._DL1[0] - -5))
                        elif this._DL1[0] > 670:
                            this._DN2 = max(0, 3.35 * (700 - this._DL1[0]))
                        this._DN3 = min(670, max(25, this._DL1[0]))
                        o = 0
                        while o < 3:
                            g = o
                            o += 1
                            if g != 1:
                                this._UIinventory16[round(38
                                  + g)][floor(this._DN1)].set_alpha(this._DN2
                                  / 100)
                            elif Spelunk("ShopUpgBuyable", this._DRI, 0) == 1:
                                this._UIinventory16[39][floor(this._DN1)].set_alpha(this._DN2
                                  / 100)
                            else:
                                this._UIinventory16[39][floor(this._DN1)].set_alpha(0)
                            setXForImage(this._UIinventory16[round(38
                              + g)][floor(this._DN1)], round(this._DN3
                              + 31 * floor(g / 2)))
                            setYForImage(this._UIinventory16[round(38
                              + g)][floor(this._DN1)], round(this._DL1[1]
                              + 29 * floor(g / 2)))
                        if this._GenINFO[57][floor(this._DN1)][3] == 1:
                            this._UIinventory16[40][floor(this._DN1)].set_alpha(0)
                        if this._GenINFO[57][floor(this._DN1)][6] == 1
                            and this._GenINFO[58] != this._GenINFO[57][floor(this._DN1)][4]:
                            this._GenINFO[57][floor(this._DN1)][6] = 0
                            clearFiltersForImage(this._UIinventory16[38][floor(this._DN1)])
                            clearFiltersForImage(this._UIinventory16[39][floor(this._DN1)])
                            clearFiltersForImage(this._UIinventory16[40][floor(this._DN1)])
                        elif this._GenINFO[57][floor(this._DN1)][6] == 0
                            and this._GenINFO[58] == this._GenINFO[57][floor(this._DN1)][4]:
                            this._GenINFO[57][floor(this._DN1)][6] = 1
                            setFilterForImage(
                                this._UIinventory16[38][floor(this._DN1)],
                                createBrightnessFilter(30)
                            )
                            setFilterForImage(
                                this._UIinventory16[39][floor(this._DN1)],
                                createBrightnessFilter(25)
                            )
                            setFilterForImage(
                                this._UIinventory16[40][floor(this._DN1)],
                                createBrightnessFilter(20)
                            )
                        this._DN1 = round(this._DN1 + 1)
            for o in range(round(40 - this._DN1)):
                this._DRI = round(39 - o)
                this._UIinventory16[38][floor(this._DRI)].set_alpha(0)
                this._UIinventory16[39][floor(this._DRI)].set_alpha(0)
                this._UIinventory16[40][floor(this._DRI)].set_alpha(0)
            for o in range(40):
                this._DRI = o
                bringImageToFront(this._UIinventory16[39][floor(this._DRI)])
                bringImageToFront(this._UIinventory16[40][floor(this._DRI)])
            if this._GenINFO[59] == 1:
                this._CaveShopXoff = -1 * this._GenINFO[60]
                  * max(0, min(1, (getMouseX() - 49) / 635))
                this._GenINFO[61] = this._CaveShopXoff
                this._GenINFO[62] = this._CaveShopXoff
            if this._GenINFO[61] != this._GenINFO[62]:
                this._GenINFO[62] = this._GenINFO[61]
                N = this.attributeTweens._CaveShopXoff
                if null == N:
                    (N = new TweenFloat()).doOnUpdate():
                        this._CaveShopXoff = N.value
                    this.attributeTweens._CaveShopXoff = N
                N.tween(this._CaveShopXoff, this._GenINFO[61], Easing.quadOut, 280)
            if IsXYmouseWithinBounds(629, 730, 400, 436) == 1
                and isMouseDown()
                and this._GenINFO[58] >= 0:
                this._GenINFO[144] = round(this._GenINFO[144] + 1)
                if this._GenINFO[144] >= this._GenINFO[145]
                    and Spelunk("ShopUpgBuyable", this._GenINFO[58], 0) == 1:
                    save.Spelunk[4][0] -= Spelunk("ShopUpgCost", this._GenINFO[58], 0)
                    save.Spelunk[5][floor(this._GenINFO[58])] = round(save.Spelunk[5][floor(this._GenINFO[58])]
                      + 1)
                    this._DN1 = Spelunk("ShopUpgBonus", -1, 0)
                    for index4 in range(40):
                        if this._GenINFO[58] == this._GenINFO[57][index4][4]:
                            AdjustImgInst("width", this._UIinventory16[40][index4], 250)
                            AdjustImgInst("height", this._UIinventory16[40][index4], 165)
                            GrowImgInstREAL(this._UIinventory16[40][index4], 200, 200, 1.2, "Bounce Out")
                    this._GenINFO[144] = 0
                    this._GenINFO[145] = max(4, this._GenINFO[145] / 1.12)
        elif this._GenINFO[49] == 3:
            if this._GenINFO[64] == 1:
                this._GenINFO[63] = this._GenINFO[65]
                  * max(0, min(1, (getMouseX() - 50) / 682))
            if round(this._GenINFO[63]) != this._GenINFO[66]:
                this._GenINFO[66] = round(this._GenINFO[63])
                this._TRIGGEREDtext = "j"
                this._customEvent_SpelunkStuff()
        elif this._GenINFO[49] == 4:
            for index5 in range(5):
                if this._GenINFO[67][index5] != save.Spelunk[7][index5]:
                    this._GenINFO[67][index5] = save.Spelunk[7][index5]
                    this._DRI = round(12 + index5)
                    if save.Spelunk[7][index5] != -1:
                        if this._UIinventory16On[45][floor(this._DRI)] == 1:
                            removeImage(this._UIinventory16[45][floor(this._DRI)])
                        this._UIinventory16[45][floor(this._DRI)] = addImgInst("CaveElix"
                          + save.Spelunk[7][index5]
                          + ".png")
                        GrowImgInstREAL(this._UIinventory16[45][floor(this._DRI)], 1, 1, 1, "OriginCentered")
                        AdjustImgInst("width", this._UIinventory16[45][floor(this._DRI)], 200)
                        AdjustImgInst("height", this._UIinventory16[45][floor(this._DRI)], 200)
                        this._UIinventory16[45][floor(this._DRI)].set_alpha(0)
                        attachImageToActor(this._UIinventory16[45][floor(this._DRI)], this.actor, round(275
                          + 92 * index5), 152, 1)
                        moveImageBy(this._UIinventory16[45][floor(this._DRI)], 0, 15, 0.5, Easing.quadOut)
                        fadeImageTo(this._UIinventory16[45][floor(this._DRI)], 1, 0.5, Easing.linear)
                        this._UIinventory16On[45][floor(this._DRI)] = 1
                    elif this._UIinventory16On[45][floor(this._DRI)] == 1:
                        moveImageBy(this._UIinventory16[45][floor(this._DRI)], 0, -15, 0.5, Easing.quadOut)
                        fadeImageTo(this._UIinventory16[45][floor(this._DRI)], 0, 0.5, Easing.linear)
            this._GenINFO[69] = -1
            if IsXYmouseWithinBounds(46, 234, 144, 286) == 1:
                this._DN1 = round(
                    floor((getMouseX() - 46) / 48) + 4
                    * floor((getMouseY() - 144) / 49)
                )
                if this._DN1 < Spelunk("ElixirsOwned", 0, 0):
                    this._GenINFO[69] = this._DN1
            elif IsXYmouseWithinBounds(256, 726, 144, 235) == 1:
                this._DN1 = floor((getMouseX() - 254) / 96)
                if save.Spelunk[7][floor(this._DN1)] >= 0:
                    this._GenINFO[69] = save.Spelunk[7][floor(this._DN1)]
        else:
            temp = this._GenINFO[49] == -1
    elif this._UIinventory16On[24][0] == 1:
        save.ExpType = getValueForScene(
            save.SceneEvents_n, "_DefaultExpType"
        )
        for o in range(31):
            this._DN1 = round(17 + o)
            if str(this._DN1) in "25 27 29 31 32 34 41 42 44".split(" "):
                if this._UIinventory16On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory16[floor(this._DN1)])
                    this._UIinventory16On[floor(this._DN1)] = 0
            else:
                for index6 in range(len(this._UIinventory16[floor(this._DN1)])):
                    if this._UIinventory16On[floor(this._DN1)][index6] == 1:
                        removeImage(this._UIinventory16[floor(this._DN1)][index6])
                        this._UIinventory16On[floor(this._DN1)][index6] = 0
        this._DN1 = len(this._GenINFO[47])
        if this._DN1 > 0:
            for index7 in range(floor(this._DN1)):
                this._DRI = this._DN1 - (index7 + 1)
                removeImage(this._GenINFO[47][floor(this._DRI)][1])
                removeImage(this._GenINFO[47][floor(this._DRI)][2])
                removeImage(this._GenINFO[47][floor(this._DRI)][3])
                this._GenINFO[47].splice(floor(this._DRI), 1)
        this._DN1 = len(this._GenINFO[76])
        if this._DN1 > 0:
            for index8 in range(floor(this._DN1)):
                this._DRI = this._DN1 - (index8 + 1)
                removeImage(this._GenINFO[76][floor(this._DRI)][1])
                this._GenINFO[76].splice(floor(this._DRI), 1)
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `DropSomething`, `ExpMulti`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Player`, `RunCodeOfTypeXforThingY`, `Spelunk`, `_customEvent_SpelunkStuff`, `addImgInst`, `doOnUpdate`, `getAnimation`, `getCurrentFrame`, `getX`, `getXCenter`, `getY`, `get_height`, `get_rotation`, `get_width`, `giveEXP`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `set_alpha`, `set_rotation`, `splice`, `split`, `tween`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyNumber`, `DummyText`, `ExpType`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `Lv0`, `MenuType2`, `MonsterDefinitionsGET`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `Player`, `PlayerDATABASE`, `PopupType`, `SceneEvents_n`, `Spelunk`, `UserInfo`, `dummyActor`  

### init

**Tables:** `MapAFKtarget[*]`, `NinjaInfo[40]`, `RANDOlist[112]`, `Spelunky[19]`, `Spelunky[19][*]`, `Titans`, `Titans[*][10]`, `Titans[*][11]`, `Titans[*][12]`, `Titans[*][1]`, `Titans[*][2]`, `Titans[*][3]`, `Titans[*][4]`

```python
RoyalMaps_entry = save.RoyalMaps[floor(save.CurrentMap)][0]
MapAFKtarget_entry2 = CustomLists.MapAFKtarget[floor(save.CurrentMap)]
entry_entry = str(MapAFKtarget_entry2)
NodeX_entry = save.NodeX[floor(this._GenINFO[176][floor(this._DRI)])]
this.actor.anchorToScreen()
save.PixelHelperActor[26] = this.actor
createRecycledActor(
    getActorType(741), 0, 0, 0
)
this._MeatDisp = 0
this._CaveAutoXoff = 0
this._CaveShopXoff = 0
this._DummyYoff = 0
save.NONdummies[67] = 0
if GetBuffBonuses(420, 1) >= 0.1:
    save.NONdummies[67] = 1
save.NONdummies[68] = 0
if GetBuffBonuses(585, 1) >= 0.1:
    save.NONdummies[68] = 1
runLater(500, this.actor):
    if Companions(30 = Mr Pig) == 1:
        save.BundlesReceived.bun_i = 1
runPeriodically(1000, this.actor) given i:
    if save.Bubba[1][0] > 0:
        save.Bubba[0][0] += Bubbastuff("MeatsliceRate", 0, 0)
        save.Bubba[0][7] += 1
        save.Bubba[0][13] += 1
        if save.MenuType2 == 94:
            n = this.attributeTweens._MeatDisp
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._MeatDisp = n.value
                this.attributeTweens._MeatDisp = n
            n.tween(
                this._MeatDisp,
                save.Bubba[0][0], Easing.linear, 1000
            )
            this._GenINFO[154] = 1
            for s in range(10):
                runLater(100 * s, this.actor):
                    save.Bubba[0][4] += Bubbastuff("MeatsliceRate", 0, 0) / 10
            runLater(100, this.actor):
                this._GenINFO[154] += -0.1
            runLater(200, this.actor):
                this._GenINFO[154] += -0.1
            runLater(300.00000000000006, this.actor):
                this._GenINFO[154] += -0.1
            runLater(400, this.actor):
                this._GenINFO[154] += -0.1
            runLater(500, this.actor):
                this._GenINFO[154] += -0.1
            runLater(600.0000000000001, this.actor):
                this._GenINFO[154] += -0.1
            runLater(700.0000000000001, this.actor):
                this._GenINFO[154] += -0.1
            runLater(800, this.actor):
                this._GenINFO[154] += -0.1
            runLater(900, this.actor):
                this._GenINFO[154] += -0.1
            for s in range(30):
                runLater(33 * (s + 1), this.actor):
                    save.Bubba[0][1 = Bubba happiness] = max(0, save.Bubba[0][1 = Bubba happiness]
                      - Bubbastuff("HappinessLoss", 0, 0)
                      / 30)
        else:
            save.Bubba[0][4] += Bubbastuff("MeatsliceRate", 0, 0)
            save.Bubba[0][1 = Bubba happiness] = max(0, save.Bubba[0][1 = Bubba happiness]
              - Bubbastuff("HappinessLoss", 0, 0))
runPeriodically(5000, this.actor) given t:
    if save.CurrentMap % 50 != 0 and save.OptionsListAccount[487] == 1:
        for s in range(len(save.InventoryOrder)):
            this._DRI = s
            if str(save.InventoryOrder[floor(this._DRI)]).startswith("EquipmentStatues")
                and save.ItemQuantity[floor(this._DRI)] >= 1000000:
                s = floor(save.ItemQuantity[floor(this._DRI)] / 1000000)
                r = save.OtherPlayers
                r = r[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                temp = temp[str(save.UserInfo[0])].getXCenter() - 36
                o = save.OtherPlayers
                u = str(save.UserInfo[0])
                DropSomething("Quest110", s, 0, 0, 0, r, 0, temp, o[u].ActorEvents_20._PlayerNode)
                s = 0
                r = floor(randomFloat() + Thingies("ZenithMarketBonus", 3, 0) / 100)
                while s < r:
                    s += 1
                    temp = floor(save.ItemQuantity[floor(this._DRI)] / 1000000)
                    o = randomInt(0, 4)
                    u = save.OtherPlayers
                    u = u[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                    g = save.OtherPlayers
                    g = g[str(save.UserInfo[0])].getXCenter() - 36
                    DropSomething(
                        "Quest110", temp, 0, o, 5, u, 0, g,
                        save.OtherPlayers[str(save.UserInfo[0])].ActorEvents_20._PlayerNode
                    )
                if randomFloat() < RoyalG("ZenithAutoEXPchance", 0, 0) / 100:
                    s = save.ItemDefinitionsGET
                    this._DN1 = s[str(save.InventoryOrder[floor(this._DRI)])].ID
                    s = save.ItemQuantity[floor(this._DRI)]
                    r = (
                        1
                        + max(
                            0, 0.1
                            * ArbitraryCode("StatueOnyxOwned") + 0.15
                            * ArbitraryCode("StatueZenithOwned")
                        )
                    )
                        * RoyalG("StatueEXPmulti", this._DN1, 0)
                    this._DN2 = s * r
                    save.StatueLevels[floor(this._DN1)][1] += this._DN2
                    if save.StatueG[floor(this._DN1)] >= 1:
                        s = save.PlayerDATABASE
                        s = keys(s)
                        r = len(s)
                        temp = 0
                        while temp < r:
                            o = s[temp++]
                            save.PlayerDATABASE[str(o)].StatueLevels[floor(this._DN1)][1] = save.StatueLevels[floor(this._DN1)][1]
                save.ItemQuantity[floor(this._DRI)] = max(1, save.ItemQuantity[floor(this._DRI)]
                  - 1000000 * floor(save.ItemQuantity[floor(this._DRI)] / 1000000))
runLater(200, this.actor) given t:
    if save.OptionsListAccount[69] >= 3 and save.OptionsListAccount[488] == 0:
        if save.CurrentMap == 302:
            runLater(1000, this.actor) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                save.DummyText = str(DialogueETC("Zenelith", "Click_on_me,_let's_begin_Cluster_Farming...", getScreenX()
                  + 613, getScreenY() + 143))
        elif save.CurrentMap >= 300:
            runLater(4000, this.actor) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 5
                save.DummyText = str(DialogueETC("Zenelith", "Come_visit_me_at_the_Doodlefish_map.._I_have_more_to_show_you...", getScreenX()
                  + 360, getScreenY() + 75))
if save.CurrentMap >= 301 and "Quest105" in save.ChestOrder:
    for index in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
        if "Quest105" == save.ChestOrder[index]:
            save.ChestOrder[index] = "Blank"
            save.ChestQuantity[index] = 0
            runLater(1500, this.actor) given e:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 7
                e = Engine.engine
                save.DummyText = str(DialogueETC("Storage_Chest", "The_unstable_reliquarium_inside_of_me_has_shattered.", getScreenX()
                  + 598, getScreenY() + 464))
runLater(100, this.actor) given e:
    t = 0
    while t < len(CustomLists.Spelunky[19]):
        e = t++
        if save.Spelunk[12][e] == 0
            and save.CurrentMap == str(CustomLists.Spelunky[19][e]).split(",")[2]:
            Spelunky_entry = str(CustomLists.Spelunky[19][e])
            save.DummyNumber3 = e
            t = Engine.engine
            save.DummyNumber2 = Spelunky_entry.split(",")[3]
              * pow(10, Spelunky_entry.split(",")[4])
            save.DummyText3 = "FishCage"
            save.DummyNumber = 1
            createRecycledActor(
                getActorType(672), Spelunky_entry.split(",")[0], Spelunky_entry.split(",")[1], 0
            )
            save.DummyText3 = "Fishie" + e
            createRecycledActor(
                getActorType(672), Spelunky_entry.split(",")[0]
                  + Spelunky_entry.split(",")[5], Spelunky_entry.split(",")[6]
                  + (Spelunky_entry.split(",")[1] - 25), 0
            )
            save.DummyText3 = "FishCage"
            save.DummyNumber = 0
            createRecycledActor(
                getActorType(672), Spelunky_entry.split(",")[0], Spelunky_entry.split(",")[1], 0
            )
            break
this._DN1 = ArcaneType("ArcaneMapMulti_bon", 0, 99)
runLater(3000, this.actor) given t:
    if ArcaneType("TesseractArcanist", 0, 0) == 1
        and save.CurrentMap > 99
        and "63_0" not in save.Tess[0]:
        runLater(2200, this.actor):
            Teleport(0)
        save.DummyText3 = "KillDialogueEarly"
        save.DummyNumber = 5
        save.DummyText = str(DialogueETC("Lava_Flame2", "You_shouldn't_be_here_lmao_@_I'm_sending_you_back_to_W1", getScreenX()
          + 280, getScreenY() + 120))
runPeriodically(1000, this.actor):
    if save.Lv0[19] > 0:
        this._GenINFO[101] += 1
        this._TRIGGEREDtext = "f"
        this._customEvent_SpelunkStuff2()
runLater(50, this.actor) given t:
    if save.CurrentMap == 300:
        this._DL1 = "623,764 470,764 326,764 191,764 39,764 525,538 365,538 205,538 45,538 462,334 288,334 103,334 320,117 138,117".split(" ")
        for index2 in range(14):
            this._GenINFO[106].push(addImgInst("CaveDoor" + index2 + ".png"))
            GrowImgInstREAL(this._GenINFO[106][index2], 1, 1, 1, "OriginCentered")
            GrowImgInstREAL(this._GenINFO[106][index2], 200, 200, 0.01, "none")
            attachImageToActor(
                this._GenINFO[106][index2],
                save.OriginPixelActor[6], floor(str(this._DL1[index2]).split(",")[0]), round(2
                  + str(this._DL1[index2]).split(",")[1]), 1
            )
            if Spelunk("CavesUnlocked", 0, 0) <= index2:
                this._GenINFO[106][index2].set_alpha(0)
this._GenINFO = []
this._GenINFO.push(-1)
this._GenINFO.push(1)
this._GenINFO.push([])
this._GenINFO[2].push(0)
this._GenINFO[2].push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[4].push(-186)
this._GenINFO[4].push(-329)
this._GenINFO.push([])
this._GenINFO[5].push(0)
this._GenINFO[5].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
if Windwalker("CompassTempest", 0, 0) == 1:
    i = 0
    while i < round(getSceneWidth() / 960 * 80 * (getSceneWidth() / 540)):
        r = [i++]
        runLater(10 * floor(r[0] / 10), this.actor) with t = r given i:
            this._DL1 = []
            this._DL1.push(addImgInst("TempestSpark"
              + floor(save.CurrentMap / 50)
              + ".png"))
            this._DL1.push(randomInt(0, floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")
              - 1)))
            this._GenINFO[9].push(this._DL1)
            this._DN1 = 25 * randomInt(1, 4)
            attachImageToActor(
                this._GenINFO[9][t[0]][0],
                save.OriginPixelActor[6],
                randomInt(
                    floor(save.NodeX[floor(this._GenINFO[9][t[0]][1])]),
                    floor(save.NodeLength[floor(this._GenINFO[9][t[0]][1])])
                ),
                floor(
                    save.NodeY[floor(this._GenINFO[9][t[0]][1])]
                    - (50 + 16 * (1 + 2 * t[0]
                      / len(this._GenINFO[9]))
                      + 32 * (1 + 2 * t[0] / len(this._GenINFO[9]))
                      * Trigg("sin", 0.13 * t[0], 0.4
                      + 0.005 * (t[0] - 40 * floor(t[0] / 40))))
                ), 1
            )
            this._GenINFO[9][t[0]][0].set_alpha(round(100
              * Trigg("cos", 0.13 * t[0], 0.4 + 0.005 * (t[0] - 40 * floor(t[0] / 40))))
              / 100)
            GrowImgInstREAL(this._GenINFO[9][t[0]][0], this._DN1, this._DN1, 0.01, "none")
            this._DL1 = []
this._GenINFO.push([])
this._GenINFO[10].push(0)
if Windwalker("CompassTempest", 0, 0) == 1:
    runLater(40, this.actor) given t:
        t = 0
        i = len(CustomLists.Titans)
        while t < i:
            n = [t++]
            if save.CurrentMap == CustomLists.Titans[n[0]][2]
                and save.Compass[1][n[0]] == 0:
                this._DL1 = []
                this._DL1.push(1)
                this._DL1.push(n[0])
                this._DL1.push(addImgInst("Titan" + n[0] + ".png"))
                this._DL1.push(addImgInst("TitanHP"
                  + floor(save.CurrentMap / 50)
                  + ".png"))
                this._DL1.push(addImgInst("B4hpBar.png"))
                this._DL1.push(CustomLists.Titans[n[0]][1])
                this._DL1.push(CustomLists.Titans[n[0]][1])
                this._DL1.push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("Titan" + n[0] + ".png"), floor(CustomLists.Titans[n[0]][11]), floor(CustomLists.Titans[n[0]][12]), 50, 50))))
                this._DL1[7].set_scaleY(100 * Engine.SCALE / 100)
                this._DL1[7].set_scaleX(100 * Engine.SCALE / 100)
                this._DL1.push(addImgInst("TitanHPbg"
                  + floor(save.CurrentMap / 50)
                  + ".png"))
                this._DL1.push(0)
                this._DL1.push(0)
                this._DL1.push(addImgInst("TitanKill.png"))
                this._DL1.push(Windwalker("TitanWeakness", n[0], 0))
                this._GenINFO[10] = this._DL1
                CreateMonster(
                    "BossPart",
                    CustomLists.Titans[n[0]][3],
                    round(CustomLists.Titans[n[0]][4] - 32)
                )
                getLastCreatedActor().setY(
                    getLastCreatedActor().getY() - 55
                )
                GrowImgInstREAL(this._GenINFO[10][2], 0, 0, 0, "OriginBotCenter")
                attachImageToActor(
                    this._GenINFO[10][2],
                    save.OriginPixelActor[6],
                    round(
                        CustomLists.Titans[n[0]][4]
                        - this._GenINFO[10][2].get_width() / Engine.SCALE / 2
                    ),
                    round(
                        save.NodeY[floor(CustomLists.Titans[n[0]][3])]
                        - this._GenINFO[10][2].get_height() / Engine.SCALE + 2
                    ), 1
                )
                AdjustImgInst("width", this._GenINFO[10][2], 200)
                AdjustImgInst("height", this._GenINFO[10][2], 200)
                attachImageToActor(
                    this._GenINFO[10][8],
                    save.OriginPixelActor[3], 85, -2, 1
                )
                attachImageToActor(
                    this._GenINFO[10][7],
                    save.OriginPixelActor[3], 96, 9, 1
                )
                attachImageToActor(
                    this._GenINFO[10][4],
                    save.OriginPixelActor[3], 149, 30, 1
                )
                attachImageToActor(
                    this._GenINFO[10][3],
                    save.OriginPixelActor[3], 85, -2, 1
                )
                AdjustImgInst("width", this._GenINFO[10][4], 69400)
                if n[0] > 0:
                    runPeriodically(1000 * max(2, 5
                      - 0.7 * floor(save.CurrentMap
                      / 50)), this.actor) with t = n given i:
                        if save.Compass[1][t[0]] == 0:
                            save.WeaponType = 2
                            save.DummyList = []
                            save.DummyNumber3 = Player("node")[0]
                            save.DummyList.push(randomInt(floor(Player("actor")[0].getX()
                              + 40), floor(Player("actor")[0].getX()
                              - 40)))
                            save.DummyList.push(save.NodeY[floor(save.DummyNumber3)])
                            save.DummyList.push(
                                1.5 * 0.35
                                * CustomLists.Titans[floor(this._GenINFO[10][1])][10]
                            )
                            save.DummyNumber5 = 66.43
                            createRecycledActor(
                                getActorType(198),
                                CustomLists.Titans[t[0]][4],
                                round(
                                    save.NodeY[floor(CustomLists.Titans[t[0]][3])]
                                    - this._GenINFO[10][2].get_height()
                                      / Engine.SCALE + 2
                                ), 0
                            )
                            this._GenINFO[16] += 1
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
runLater(100, this.actor) given t:
    if Windwalker("CompassTempest", 0, 0) == 1:
        runPeriodically(500, this.actor) given t:
            if this._GenINFO[15] == -1:
                t = save.MonsterDefinitionsGET
                if "FIGHTING" == t[save.AFKtarget].AFKtype:
                    n = this._GenINFO
                    t = CustomMaps.MonsterDrops
                    n[15] = Windwalker("MobWeakness", t[save.AFKtarget][0][2], 0)
            else:
                t.repeats = false
this._GenINFO.push(0)
this._GenINFO.push(0)
if MapAFKtarget_entry2 in save.Compass[3]:
    this._GenINFO[17] = 1
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(250)
this._GenINFO.push(len(CustomLists.RANDOlist[112]))
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(floor((this._GenINFO[21] - 1) / 60))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(33)
this._GenINFO.push(33)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push([])
if ArcaneType("TesseractArcanist", 0, 0) == 1:
    i = 0
    s = round(
        getSceneWidth() / 960 * 13
        * (getSceneWidth() / 540)
    )
    while i < s:
        r = [i++]
        runLater(10, this.actor) with t = r given i:
            i = 0
            n = getActorsOfType(getActorType(67))
            while i < len(n):
                s = n[i]
                i += 1
                if not (null == s or s.dead or s.recycled):
                    this._GenINFO[38] = s
            this._DL1 = []
            FirebaseStorage.makeRandom(round(10000
              * (5 + save.CurrentMap + 0.0081 * t[0] * (5 + save.CurrentMap))))
            this._DL1.push(addImgInst("ArcCry"
              + save.Number2Letter[floor(min(2, floor(3 * FirebaseStorage.getRandom())))]
              + floor(save.CurrentMap / 50)
              + ".png"))
            FirebaseStorage.makeRandom(round(10000
              * (6 + save.CurrentMap + 0.0081 * t[0] * (6 + save.CurrentMap))))
            this._DL1.push(floor(min(FirebaseStorage.getRandom()
              * getValueForScene(save.SceneEvents_n, "_NumberOfNodes"), getValueForScene(save.SceneEvents_n, "_NumberOfNodes")
              - 1)))
            this._GenINFO[37].push(this._DL1)
            if save.NodeLength[floor(this._DL1[1])] - save.NodeX[floor(this._DL1[1])] > 110
                and (save.NodeLength[floor(this._DL1[1])] - save.NodeX[floor(this._DL1[1])] > 350 or this._DL1[1] not in this._GenINFO[39]):
                this._GenINFO[39].push(this._DL1[1])
                this._DN1 = 25 * randomInt(1, 4)
                attachImageToActor(
                    this._GenINFO[37][t[0]][0], this._GenINFO[38],
                    floor(
                        20
                        + save.NodeX[floor(this._GenINFO[37][t[0]][1])]
                        + FirebaseStorage.getRandom() * (
                            -50
                            + save.NodeLength[floor(this._GenINFO[37][t[0]][1])]
                            - save.NodeX[floor(this._GenINFO[37][t[0]][1])]
                        )
                    ),
                    floor(
                        save.NodeY[floor(this._GenINFO[37][t[0]][1])]
                        - (1 + this._GenINFO[37][t[0]][0].get_height() / Engine.SCALE)
                    ), 1
                )
                this._GenINFO[37][t[0]][0].set_alpha(round(100
                  * (88 + 12 * Trigg("cos", 0.13 * t[0], 0.4 + 0.005 * (t[0] - 5 * floor(t[0] / 5)))))
                  / 100)
                GrowImgInstREAL(this._GenINFO[37][t[0]][0], 100
                  * pow(-1, floor(4 * FirebaseStorage.getRandom())), 100, 0.01, "none")
            this._DL1 = []
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[42].push(0)
if ArcaneType("TesseractArcanist", 0, 0) == 1:
    runPeriodically(10000, this.actor):
        this._DN5 = ArcaneType("ArcaneMapMulti_bon", 0, 99)
    runLater(40, this.actor) given t:
        if "Nothing" != MapAFKtarget_entry2
            and "Z" != MapAFKtarget_entry2
            and getCurrentSceneName() not in CustomLists.NinjaInfo[40]:
            t = save.MonsterDefinitionsGET
            i = entry_entry
            if i in save.MonsterDefinitionsGET:
                t = save.MonsterDefinitionsGET
                i = entry_entry
                if "FIGHTING" == t[i].AFKtype
                    and save.CurrentMap + "_0" not in save.Tess[0]:
                    runLater(5000, this.actor) given e:
                        if save.CurrentMap == 1:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 25
                            save.DummyText = str(DialogueETC("Arcane_Entity", "Greetings_my_child._Use_your_new_talents_to_summon_an_Arcane_Crystal,_which_will_release_Arcane_Mobs_when_charged_with_normal_kills._@_Defeat_enough_Arcane_Mobs_before_time_runs_out_to_unlock_new_maps.", getScreenX()
                              + 10, getScreenY() + 223))
                    this._DL1 = []
                    this._DL1.push(1)
                    n = this._DL1
                    t = save.MonsterDefinitionsGET
                    i = entry_entry
                    n.push(addImgInst("Mface" + t[i].MonsterFace + ".png"))
                    this._DL1.push(addImgInst("ArcBar.png"))
                    this._DL1.push(ArcaneType("TimeLeft", 0, 0))
                    this._DL1.push(this._DL1[3])
                    this._DL1.push(ArcaneType("KillsReq", 0, 0))
                    this._DL1.push(this._DL1[5])
                    this._DL1.push(addImgInst("BlackBarZ.png"))
                    for i in range(21):
                        this._DL1.push(addImgInst("BlackSq.png"))
                    this._DL1.push(addImgInst("TitanKill.png"))
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(addImgInst("TitanKill.png"))
                    for i in range(21):
                        this._DL1.push(addImgInst("ARCANE_BARRIER_LIFTED".charAt(i)
                          + "_i.png"))
                    this._GenINFO[42] = this._DL1
                    attachImageToActor(
                        this._GenINFO[42][29],
                        save.OriginPixelActor[3], 0, -140, 1
                    )
                    AdjustImgInst("width", this._GenINFO[42][29], 96000)
                    attachImageToActor(
                        this._GenINFO[42][2],
                        save.OriginPixelActor[3], 87, 2, 1
                    )
                    attachImageToActor(
                        this._GenINFO[42][1],
                        save.OriginPixelActor[3], 90, 5, 1
                    )
                    attachImageToActor(
                        this._GenINFO[42][7],
                        save.OriginPixelActor[3], 128, 18, 1
                    )
                    for i in range(21):
                        attachImageToActor(
                            this._GenINFO[42][round(8 + i)],
                            save.OriginPixelActor[3], round(836 - i), round(23 + i), 1
                        )
                    attachImageToActor(
                        this._GenINFO[42][32],
                        save.OriginPixelActor[3], 0, 52, 1
                    )
                    AdjustImgInst("width", this._GenINFO[42][32], 98000)
                    AdjustImgInst("height", this._GenINFO[42][32], 39)
                    this._GenINFO[42][32].set_alpha(0)
                    this._DN1 = 0
                    for i in range(21):
                        attachImageToActor(
                            this._GenINFO[42][round(33 + i)],
                            save.OriginPixelActor[3], round(this._DN1 + 283), 82, 1
                        )
                        this._DN1 = (this._GenINFO[42][round(33 + i)].get_width()
                          / Engine.SCALE * 2) + (2
                          + this._DN1)
                        GrowImgInstREAL(this._GenINFO[42][round(33
                          + i)], 200, 200, 0, "none")
                        this._GenINFO[42][33 + i].set_alpha(0)
                    runPeriodically(10, this.actor):
                        if this._GenINFO[42][30] == 0 and this._GenINFO[42][0] == 1:
                            this._GenINFO[42][3] -= 0.01
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(6)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.CurrentMap > 300:
    runPeriodically(40, this.actor):
        this._GenINFO[102] += 0.04
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO[107].push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push("0,12,80,200")
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
runLater(100, this.actor) given t:
    if save.CurrentMap == 200 or save.CurrentMap == 305:
        for index3 in range(len(save.GetPlayersUsernames)):
            s = this._GenINFO
            r = this._GenINFO[119]
            temp = save.PlayerDATABASE
            s[119] = round(r + temp[str(save.GetPlayersUsernames[index3])].Lv0[14])
this._GenINFO.push("0,40,150,250")
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
runLater(50, this.actor):
    if save.CurrentMap == 300:
        this._TRIGGEREDtext = "cd"
        this._customEvent_W7stuffo()
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(50)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DN1 = Thingies("ReliquariumInPosession", -1, 0)
runLater(500, this.actor) given t:
    if save.CurrentMap != 312
        and Thingies("ReliquariumInPosession", -1, 0) == 1
        and save.CurrentMap >= 301:
        t = 0
        i = getActorsOfType(getActorType(47))
        while t < len(i):
            s = i[t]
            t += 1
            if not (null == s or s.dead or s.recycled):
                if s.ActorEvents_47._PortalID != -1:
                    s.disableActorDrawing()
        this._GenINFO[140] = 0
this._GenINFO.push(60)
this._GenINFO.push(60)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(35)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(30)
this._GenINFO.push(0)
this._GenINFO.push(0)
runLater(50, this.actor):
    if save.CurrentMap == 100:
        this._TRIGGEREDtext = "a"
        this._customEvent_HatrackStuff()
this._GenINFO.push(1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push("none")
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
if save.CharacterClass == 16:
    runLater(10, this.actor) given t:
        if len(save.RoyalMaps[floor(save.CurrentMap)]) >= 3:
            t = 0
            i = getActorsOfType(getActorType(67))
            while t < len(i):
                n = i[t]
                t += 1
                if not (null == n or n.dead or n.recycled):
                    this._GenINFO[38] = n
            n = ceil(
                getValueForScene(
                    save.SceneEvents_n, "_NumberOfNodes"
                ) / 2
            )
            this._DN1 = max(2, n)
            for n in range(floor(this._DN1)):
                this._DRI = n
                this._DN2 = 0
                this._DN3 = -1
                for index4 in range(floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes"))): # walks save.NodeLength[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1], save.NodeX[0..floor(getValueForScene(save.SceneEvents_n, "_NumberOfNodes")) - 1]
                    if index4 not in this._GenINFO[176]
                        and save.NodeLength[index4] - save.NodeX[index4] > this._DN2:
                        n = save.NodeLength[index4]
                        this._DN2 = n - save.NodeX[index4]
                        this._DN3 = index4
                    if index4 == round(getValueForScene(save.SceneEvents_n, "_NumberOfNodes") - 1)
                        and this._DN3 >= 0:
                        this._GenINFO[176].push(this._DN3)
            for n in range(len(this._GenINFO[176])):
                this._DRI = n
                this._DN1 = floor(((save.NodeLength[floor(this._GenINFO[176][floor(this._DRI)])]
                  - NodeX_entry) / 60))
                this._DN3 = ((save.NodeLength[floor(this._GenINFO[176][floor(this._DRI)])]
                  - NodeX_entry) - 60 * this._DN1)
                  / 2
                for index5 in range(floor(this._DN1)):
                    this._GenINFO[175].push(addImgInst("RGfence"
                      + save.Number2Letter[floor(save.RoyalMaps[floor(save.CurrentMap)][10])]
                      + min(2, max(0, floor((20 * RoyalMaps_entry + (4 * RoyalMaps_entry + 2 * RoyalMaps_entry)) / 100)))
                      + ".png"))
                    attachImageToActor(
                        this._GenINFO[175][round(len(this._GenINFO[175])
                          - 1)], this._GenINFO[38], floor(this._DN3
                          + NodeX_entry + 60 * index5),
                        floor(save.NodeY[floor(this._GenINFO[176][floor(this._DRI)])]
                          - 105), 1
                    )
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._UIinventory16 = []
this._UIinventory16On = []
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory16.push(this._DL1)
this._UIinventory16On.push(this._DL2)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this._UIinventory16.push(addImgInst("Blank.png"))
this._UIinventory16On.push(0)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CompassTitan)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_2)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_pressed)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Spelunking)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_4)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_7)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Reef)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_8)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_9)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_10)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_HatsBubba)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_11)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_12)
)
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `ArcaneType`, `Bubbastuff`, `Companions`, `CreateMonster`, `DialogueETC`, `DropSomething`, `GetBuffBonuses`, `GrowImgInstREAL`, `Player`, `RoyalG`, `Spelunk`, `Teleport`, `Thingies`, `Trigg`, `Windwalker`, `_customEvent_HatrackStuff`, `_customEvent_SpelunkStuff2`, `_customEvent_W7stuffo`, `addImgInst`, `addListener`, `anchorToScreen`, `charAt`, `disableActorDrawing`, `doOnUpdate`, `getX`, `getXCenter`, `getY`, `get_height`, `get_width`, `push`, `setY`, `set_alpha`, `set_scaleX`, `set_scaleY`, `split`, `tween`, `v`  
**Reads:** `AFKtarget`, `Bubba`, `BundlesReceived`, `CharacterClass`, `ChestOrder`, `ChestQuantity`, `Compass`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyNumber`, `DummyNumber2`, `DummyNumber3`, `DummyNumber5`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `InventoryOrder`, `ItemDefinitionsGET`, `ItemQuantity`, `Lv0`, `MenuType2`, `MonsterDefinitionsGET`, `NONdummies`, `NodeLength`, `NodeX`, `NodeY`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `RoyalMaps`, `SceneEvents_n`, `Spelunk`, `StatueG`, `StatueLevels`, `Tess`, `UserInfo`, `WeaponType`  
