# ActorEvents_623

20 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_FarmingStuff](#_customevent_farmingstuff)
- [_customEvent_NinjaStuff](#_customevent_ninjastuff)
- [_customEvent_SummonStuff](#_customevent_summonstuff)
- [_customEvent_SummonUPGq](#_customevent_summonupgq)
- [_customEvent_SummonUnitq](#_customevent_summonunitq)
- [_customEvent_dreamStuffs](#_customevent_dreamstuffs)
- [_customEvent_weeklyStuffs](#_customevent_weeklystuffs)
- [_event_](#_event_)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_12](#_event_12)
- [_event_13](#_event_13)
- [_event_2](#_event_2)
- [_event_3](#_event_3)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_7](#_event_7)
- [_event_9](#_event_9)
- [init](#init)

---

### _customEvent_FarmingStuff

**Tables:** `NinjaInfo[29][*]`, `SeedInfo`, `SeedInfo[*][2]`, `SeedInfo[*][3]`

```python
if "a" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "a", "")
    if this._DN1 < len(save.FarmPlot):
        this._DL1 = save.FarmPlot[floor(this._DN1)]
        if FarmingStuffs("OGunlocked", 0, 0) == 1
            and round(FarmingStuffs("OGmulti", this._DN1, 0)) != round(this._GenINFO[159][floor(this._DN1)]):
            this._GenINFO[159][floor(this._DN1)] = round(FarmingStuffs("OGmulti", this._DN1, 0))
            for n in range(len(this._UIinventory14[85][floor(this._DN1)])):
                if this._UIinventory14On[85][floor(this._DN1)][n] == 1:
                    removeImage(this._UIinventory14[85][floor(this._DN1)][n])
            this._DT1 = CommaNotation(FarmingStuffs("OGmulti", this._DN1, 0)) + "x"
            this._UIinventory14[85][floor(this._DN1)] = []
            this._UIinventory14On[85][floor(this._DN1)] = []
            if round(FarmingStuffs("OGmulti", this._DN1, 0)) > 1.5:
                this._DN2 = 0
                for n in range(len(this._DT1)):
                    if "," == this._DT1.charAt(n):
                        this._UIinventory14[85][floor(this._DN1)].push(addImgInst("comma_z.png"))
                    elif "x" == this._DT1.charAt(n):
                        this._UIinventory14[85][floor(this._DN1)].push(addImgInst("multi_z.png"))
                    else:
                        this._UIinventory14[85][floor(this._DN1)].push(addImgInst(this._DT1.charAt(n)
                          + "_z.png"))
                    this._UIinventory14On[85][floor(this._DN1)].push(1)
                    this._DN2 += this._UIinventory14[85][floor(this._DN1)][n].get_width()
                      / Engine.SCALE
                this._DN3 = 0
                for n in range(len(this._DT1)):
                    attachImageToActor(
                        this._UIinventory14[85][floor(this._DN1)][n],
                        save.OriginPixelActor[6], round(this._GenINFO[53][0]
                          + (this._DN3 - this._DN2
                          / 2) + (205 + 86 * (this._DN1
                          - 9 * floor(this._DN1 / 9)))), round(this._GenINFO[53][1]
                          + -13 + (332 + -111 * floor(this._DN1
                          / 9))), 1
                    )
                    this._DN3 += this._UIinventory14[85][floor(this._DN1)][n].get_width()
                      / Engine.SCALE
        this._DN2 = if this._DL1[0] == -1 then 0 else round(6
          * this._DL1[0] + (1 + floor(5
          * min(1, this._DL1[1] / FarmingStuffs("GrowthReq", this._DN1, 0)))))
        if this._DN2 != this._GenINFO[52][floor(this._DN1)]:
            if this._UIinventory14On[28][floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[28][floor(this._DN1)])
                this._UIinventory14On[28][floor(this._DN1)] = 0
            if this._DN1 < len(this._UIinventory14On[29]):
                for index in range(len(this._UIinventory14On[29][floor(this._DN1)])):
                    if this._UIinventory14On[29][floor(this._DN1)][index] == 1:
                        removeImage(this._UIinventory14[29][floor(this._DN1)][index])
                        this._UIinventory14On[29][floor(this._DN1)][index] = 0
            this._UIinventory14[28][floor(this._DN1)] = addImgInst("FarmPlant"
              + this._DN2 + ".png")
            attachImageToActor(
                this._UIinventory14[28][floor(this._DN1)],
                save.OriginPixelActor[6], round(this._GenINFO[53][0]
                  + (164 + 86 * (this._DN1 - 9
                  * floor(this._DN1 / 9)))), round(this._GenINFO[53][1]
                  + (332 + -111 * floor(this._DN1
                  / 9))), 1
            )
            this._UIinventory14On[28][floor(this._DN1)] = 1
            this._GenINFO[52][floor(this._DN1)] = this._DN2
            if this._DL1[1] >= FarmingStuffs("GrowthReq", this._DN1, 0)
                and this._DL1[4] > 0:
                if save.Research[10][floor(this._DN1)] == 1:
                    this._UIinventory14[29][floor(this._DN1)][0] = addImgInst("FarmStickerM"
                      + max(0, save.FarmPlot[floor(this._DN1)][0])
                      + ".png")
                    attachImageToActor(
                        this._UIinventory14[29][floor(this._DN1)][0],
                        save.OriginPixelActor[6], round(this._GenINFO[53][0]
                          + (185 + 86 * (this._DN1
                          - 9 * floor(this._DN1 / 9)))), round(this._GenINFO[53][1]
                          + (350 + -111 * floor(this._DN1
                          / 9))), 1
                    )
                    this._UIinventory14On[29][floor(this._DN1)][0] = 1
                    GrowImgInstREAL(this._UIinventory14[29][floor(this._DN1)][0], 1, 1, 1, "OriginCrops")
                    GrowImgInstREAL(this._UIinventory14[29][floor(this._DN1)][0], 180, 180, 1, "Bounce Out")
                else:
                    for index2 in range(floor(this._DL1[4])):
                        this._UIinventory14[29][floor(this._DN1)][index2] = addImgInst("FarmCrop"
                          + FarmingStuffs("CropType", this._DN1, 0)
                          + ".png")
                        attachImageToActor(
                            this._UIinventory14[29][floor(this._DN1)][index2],
                            save.OriginPixelActor[6], round(this._GenINFO[53][0]
                              + (176 + randomInt(0, 48)
                              + 86 * (this._DN1 - 9
                              * floor(this._DN1 / 9)))), round(this._GenINFO[53][1]
                              + (340 + randomInt(0, 32)
                              + -111 * floor(this._DN1
                              / 9))), 1
                        )
                        this._UIinventory14On[29][floor(this._DN1)][index2] = 1
                        GrowImgInstREAL(this._UIinventory14[29][floor(this._DN1)][index2], 1, 1, 1, "OriginCrops")
            if this._UIinventory14On[37][floor(this._DN1)] == 1
                and this._UIinventory14On[37][floor(this._DN1 + 36)] == 1:
                bringImageToFront(this._UIinventory14[37][floor(this._DN1)])
                bringImageToFront(this._UIinventory14[37][floor(this._DN1 + 36)])
if "j" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "j", "")
    giveEXP(
        16,
        (
            5 + 25
            * save.FarmPlot[floor(this._DN1)][0]
            * pow(2, save.FarmPlot[floor(this._DN1)][0])
            * pow(1.25, save.FarmPlot[floor(this._DN1)][2])
        )
        * FarmingStuffs("FarmingEXP", 0, 0)
        * FarmingStuffs("OGmulti", this._DN1, 0)
    )
    if FarmingStuffs("BasketUpgQTY", 99, 5) == 1
        and (this._DN1 == 0 or save.FarmRank[0][floor(max(0, this._DN1 - 1))] >= 1):
        save.FarmRank[1][floor(this._DN1)] += (1
          + FarmingStuffs("BasketUpgQTY", 0, 7)
          / 100)
            * (
                1
                + FarmingStuffs("LankRankUpgBonus", 2, 0)
                * save.FarmRank[0][floor(max(0, this._DN1 - 1))] / 100
            )
            * (save.FarmPlot[floor(this._DN1)][0] + 1)
            * FarmingStuffs("OGmulti", this._DN1, 0)
            * (1 + FarmingStuffs("LandRankUpgBonusTOTAL", 2, 0) / 100)
        while save.FarmRank[1][floor(this._DN1)] >= FarmingStuffs("LankRankEXPreq", this._DN1, 0):
            save.FarmRank[1][floor(this._DN1)] -= FarmingStuffs("LankRankEXPreq", this._DN1, 0)
            save.FarmRank[0][floor(this._DN1)] = round(save.FarmRank[0][floor(this._DN1)]
              + 1)
            if not (save.FarmRank[1][floor(this._DN1)] >= FarmingStuffs("LankRankEXPreq", this._DN1, 0)
                or save.OptionsListAccount[306] != 0):
                this._TRIGGEREDtext += "st"
if "b" in this._TRIGGEREDtext:
    i = FarmingStuffs("NewPlotUnlocked", 1, 1)
    save.DummyNumber = i
    while len(save.FarmPlot) < FarmingStuffs("PlotOwned", 1, 0):
        i = []
        e = Engine.engine
        save.DummyList2 = i
        save.DummyList2.push(-1)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.DummyList2.push(0)
        save.FarmPlot.push(save.DummyList2)
        this._DL3 = []
        this._DL3.push(addImgInst("FarmCrop0.png"))
        this._UIinventory14[29].push(this._DL3)
        this._DL3 = []
        this._DL3.push(0)
        this._UIinventory14On[29].push(this._DL3)
        this._GenINFO[52].push(-1)
        this._UIinventory14[28].push(addImgInst("FarmPlant0.png"))
        this._UIinventory14On[28].push(0)
        this._DL3 = []
        this._DL3.push(addImgInst("FarmCrop0.png"))
        this._UIinventory14[85].push(this._DL3)
        this._DL3 = []
        this._DL3.push(0)
        this._UIinventory14On[85].push(this._DL3)
if "c" in this._TRIGGEREDtext:
    if save.QuestComplete.Lafu_Shi2 == 0:
        save.QuestStatus.Lafu_Shi2[0] += 1
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "c", "")
    e = 0
    while e < randomInt(4, 7):
        e += 1
        this._DN3 = len(this._GenINFO[56])
        this._DL1 = []
        if "WaterDropz" == this._DT3:
            this._DL1.push(addImgInst("FarmLeafW.png"))
        elif save.FarmPlot[floor(this._DN1)][0] == 0:
            this._DL1.push(addImgInst("FarmLeaf" + randomInt(0, 1) + ".png"))
        else:
            this._DL1.push(addImgInst("FarmLeaf"
              + round(save.FarmPlot[floor(this._DN1)][0] + 1)
              + ".png"))
        this._DL1.push(204 + 30 * pow(-1, randomInt(1, 2))
          * randomFloat() + 86 * (this._DN1 - 9 * floor(this._DN1 / 9)))
        if "WaterDropz" == this._DT3:
            this._DL1.push(379 + 5 * pow(-1, randomInt(1, 2))
              * randomFloat() + -111 * floor(this._DN1 / 9))
        else:
            this._DL1.push(367 + 20 * pow(-1, randomInt(1, 2))
              * randomFloat() + -111 * floor(this._DN1 / 9))
        this._DL1.push(0)
        this._DL1.push(0)
        this._GenINFO[56].push(this._DL1)
        this._DL1.push(0.1 * randomInt(-2, 2))
        this._DL1.push(randomFloatBetween(-0.8, -1.1))
        this._DL1.push(randomFloat())
        this._DL2 = this._GenINFO[56][floor(this._DN3)]
        attachImageToActor(
            this._DL2[0],
            save.OriginPixelActor[6], round(this._GenINFO[53][0]
              + this._DL2[1]), round(this._GenINFO[53][1]
              + this._DL2[2]), 1
        )
if "d" in this._TRIGGEREDtext:
    for n in range(5):
        if this._UIinventory14On[31][n] == 0:
            attachImageToActor(this._UIinventory14[31][n], this.actor, round(102
              + 82 * n), 100, 1)
            this._UIinventory14On[31][n] = 1
            GrowImgInstREAL(this._UIinventory14[31][n], 1, 1, 1, "OriginTopCentered")
        if n == this._GenINFO[57]:
            clearFiltersForImage(this._UIinventory14[31][n])
        else:
            setFilterForImage(
                this._UIinventory14[31][n],
                createBrightnessFilter(-40)
            )
    for n in range(5):
        this._DRI = n
        for index3 in range(len(this._UIinventory14On[round(32 + this._DRI)])):
            if this._UIinventory14On[round(32 + this._DRI)][index3] == 1:
                removeImage(this._UIinventory14[round(32 + this._DRI)][index3])
                this._UIinventory14On[round(32 + this._DRI)][index3] = 0
    if this._GenINFO[57] == 0:
        for index4 in range(8):
            this._UIinventory14[32][index4] = addImgInst("FarmStBk0.png")
            attachImageToActor(this._UIinventory14[32][index4], this.actor, round(88
              + 196 * (index4 - 4 * floor(index4 / 4))), round(157
              + 155 * floor(index4 / 4)), 1)
            this._UIinventory14On[32][index4] = 1
            if FarmingStuffs("MarketUpgUnlocked", 0, 0) > index4:
                this._UIinventory14[33][index4] = addImgInst("FarmStFood"
                  + this._GenINFO[58][index4]
                  + ".png")
            else:
                this._UIinventory14[33][index4] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory14[33][index4], this.actor, round(94
              + 196 * (index4 - 4 * floor(index4 / 4))), round(234
              + 155 * floor(index4 / 4)), 1)
            this._UIinventory14On[33][index4] = 1
            this._UIinventory14[34][index4] = addImgInst("Blank.png")
            if FarmingStuffs("MarketUpgUnlocked", 0, 0) > index4:
                this._UIinventory14[34][index4] = addImgInst("FarmCrop"
                  + FarmingStuffs("MarketCostType", 0, index4)
                  + ".png")
            attachImageToActor(this._UIinventory14[34][index4], this.actor, round(98
              + 196 * (index4 - 4 * floor(index4 / 4))), round(267
              + 155 * floor(index4 / 4)), 1)
            this._UIinventory14On[34][index4] = 1
    elif this._GenINFO[57] == 1:
        for index5 in range(8):
            this._UIinventory14[32][index5] = addImgInst("FarmStBk1.png")
            attachImageToActor(this._UIinventory14[32][index5], this.actor, round(88
              + 196 * (index5 - 4 * floor(index5 / 4))), round(157
              + 155 * floor(index5 / 4)), 1)
            this._UIinventory14On[32][index5] = 1
            if FarmingStuffs("MarketUpgUnlocked", 1, 0) > index5:
                this._UIinventory14[33][index5] = addImgInst("FarmStFood"
                  + this._GenINFO[58][index5
                  + 8] + ".png")
            else:
                this._UIinventory14[33][index5] = addImgInst("Blank.png")
            attachImageToActor(this._UIinventory14[33][index5], this.actor, round(94
              + 196 * (index5 - 4 * floor(index5 / 4))), round(234
              + 155 * floor(index5 / 4)), 1)
            this._UIinventory14On[33][index5] = 1
            this._UIinventory14[34][index5] = addImgInst("Blank.png")
            if FarmingStuffs("MarketUpgUnlocked", 1, 0) > index5:
                this._UIinventory14[34][index5] = addImgInst("FarmCropBean.png")
            attachImageToActor(this._UIinventory14[34][index5], this.actor, round(98
              + 196 * (index5 - 4 * floor(index5 / 4))), round(268
              + 155 * floor(index5 / 4)), 1)
            this._UIinventory14On[34][index5] = 1
    elif this._GenINFO[57] == 2:
        this._TRIGGEREDtext = "e"
    elif this._GenINFO[57] == 3:
        this._GenINFO[182] = 0
        for index6 in range(8):
            this._UIinventory14[32][index6] = addImgInst("FarmStBk2.png")
            attachImageToActor(this._UIinventory14[32][index6], this.actor, round(88
              + 196 * (index6 - 4 * floor(index6 / 4))), round(157
              + 155 * floor(index6 / 4)), 1)
            this._UIinventory14On[32][index6] = 1
            this._UIinventory14[33][index6] = addImgInst("FarmStFood"
              + this._GenINFO[58][index6
              + 16] + ".png")
            attachImageToActor(this._UIinventory14[33][index6], this.actor, round(94
              + 196 * (index6 - 4 * floor(index6 / 4))), round(234
              + 155 * floor(index6 / 4)), 1)
            this._UIinventory14On[33][index6] = 1
            this._UIinventory14[34][index6] = addImgInst("FarmCrop"
              + FarmingStuffs("MarketCostType", 3, index6)
              + ".png")
            attachImageToActor(this._UIinventory14[34][index6], this.actor, round(98
              + 196 * (index6 - 4 * floor(index6 / 4))), round(268
              + 155 * floor(index6 / 4)), 1)
            this._UIinventory14On[34][index6] = 1
    elif this._GenINFO[57] == 4:
        this._TRIGGEREDtext = "x"
if "e" in this._TRIGGEREDtext and this._GenINFO[57] == 2:
    if len(this._UIinventory14[35]) < 150:
        e = 0
        while e < 150:
            e += 1
            this._UIinventory14[35].push(addImgInst("Blank.png"))
            this._UIinventory14On[35].push(0)
    else:
        for index7 in range(150):
            if this._UIinventory14On[35][index7] == 1:
                removeImage(this._UIinventory14[35][index7])
                this._UIinventory14On[35][index7] = 0
    this._DN2 = this._GenINFO[61]
    this._DN1 = this._GenINFO[64][floor(this._DN2)]
    for n in range(150):
        this._DN2 = this._DN1 + n
        if this._DN2 <= CustomLists.SeedInfo[len(CustomLists.SeedInfo) - 1][3]:
            i = save.FarmCrop
            if str(this._DN2) in save.FarmCrop:
                this._UIinventory14[35][n] = addImgInst("FarmCrop" + this._DN2 + ".png")
            else:
                this._UIinventory14[35][n] = addImgInst("FarmEmpty.png")
            attachImageToActor(this._UIinventory14[35][n], this.actor, 0, 0, 1)
            this._UIinventory14On[35][n] = 1
            AdjustImgInst("width", this._UIinventory14[35][n], 200)
            AdjustImgInst("height", this._UIinventory14[35][n], 200)
    this._TRIGGEREDtext += "f"
if "f" in this._TRIGGEREDtext:
    this._DN1 = -50
    this._DN4 = 0
    this._DN3 = 0
    this._DN2 = 0
    for index8 in range(150):
        if this._UIinventory14On[35][index8] == 1:
            this._DRI = this._GenINFO[64][floor(this._GenINFO[61])] + index8
            if this._DRI < this._GenINFO[64][floor(this._GenINFO[61] + (this._DN3 + 1))]:
                this._DN1 = round(this._DN1 + 50)
            else:
                this._DN1 = 0
                this._DN2 = round(this._DN2 + 62)
                this._DN3 = round(this._DN3 + 1)
            i = 0
            this._DN4 = 0
            while i < len(CustomLists.SeedInfo):
                r = i
                i += 1
                if r != 0 and this._DRI >= CustomLists.SeedInfo[r][2]:
                    this._DN4 += 45
            setXForImage(this._UIinventory14[35][index8], round(103 + this._DN1))
            this._DN4 = 204 + this._DN4
              + (this._DN2 - (62 * (this._GenINFO[61] - floor(this._GenINFO[61]))
              + 28 * this._GenINFO[61]))
            if this._DN4 < 164:
                this._UIinventory14[35][index8].set_alpha(max(0, round(100
                  - 3.5 * (164 - this._DN4)))
                  / 100)
            elif this._DN4 > 424:
                this._UIinventory14[35][index8].set_alpha(max(0, round(100
                  - 3.5 * (this._DN4 - 424)))
                  / 100)
            else:
                this._UIinventory14[35][index8].set_alpha(1)
            setYForImage(this._UIinventory14[35][index8], max(164, min(424, round(this._DN4))))
if "Z" in this._TRIGGEREDtext:
    if this._UIinventory14On[30] == 1
        and (this._GenINFO[57] == 2 or this._GenINFO[57] == 3 and this._GenINFO[182] == 1)
        and IsXYmouseWithinBounds(92, 871, 160, 475) == 1:
        this._GenINFO[60] = max(0, min(283, this._GenINFO[60]
          + 29 * (this._GenINFO[67] - save.NONdummies[0])))
        this._GenINFO[61] = min(this._GenINFO[63], this._GenINFO[60]
          / (329 / (1 + this._GenINFO[63])))
        if this._GenINFO[61] != this._GenINFO[62]:
            this._GenINFO[62] = this._GenINFO[61]
            this._TRIGGEREDtext = "e"
            this._customEvent_FarmingStuff()
    if save.MenuType2 == 56
        and this._GenINFO[80] == 0
        and this._GenINFO[86] == 0
        and this._GenINFO[92] == 0:
        if this._GenINFO[67] - save.NONdummies[0] < 0:
            if save.Ninja[102][0] < floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
                and save.Ninja[102][0] < 4:
                save.Ninja[102][0] = round(save.Ninja[102][0] + 1)
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
        elif this._GenINFO[67] - save.NONdummies[0] > 0 and save.Ninja[102][0] > 0:
            save.Ninja[102][0] = round(save.Ninja[102][0] - 1)
            this._TRIGGEREDtext = "b"
            this._customEvent_NinjaStuff()
    if save.MenuType2 == 57 and IsXYmouseWithinBounds(198, 839, 32, 475) == 1:
        this._GenINFO[104] = max(0, min(388, this._GenINFO[104]
          + 2 * (this._GenINFO[67] - save.NONdummies[0])
          * (388 / (1 + this._GenINFO[107]))))
        this._GenINFO[105] = min(this._GenINFO[107], this._GenINFO[104]
          / (388 / (1 + this._GenINFO[107])))
        if this._GenINFO[105] != this._GenINFO[106]:
            this._GenINFO[106] = this._GenINFO[105]
            this._TRIGGEREDtext = "m"
            this._customEvent_NinjaStuff()
    this._GenINFO[67] = save.NONdummies[0]
if "g" in this._TRIGGEREDtext and this._GenINFO[69] > 0:
    for index9 in range(len(save.FarmPlot)):
        if save.FarmPlot[index9][0] >= 0:
            if save.FarmPlot[index9][4] != 0:
                save.FarmPlot[index9][6] += this._GenINFO[69]
                  * FarmingStuffs("GrowthRate", index9, 0)
            elif save.FarmPlot[index9][1] + this._GenINFO[69] * FarmingStuffs("GrowthRate", index9, 0) >= FarmingStuffs("GrowthReq", index9, 0):
                save.FarmPlot[index9][6] += (save.FarmPlot[index9][1]
                  + this._GenINFO[69] * FarmingStuffs("GrowthRate", index9, 0)
                  - FarmingStuffs("GrowthReq", index9, 0))
        while save.FarmPlot[index9][6] >= FarmingStuffs("GrowthReq", index9, 0):
            if save.FarmPlot[index9][6] > 10000 * FarmingStuffs("GrowthReq", index9, 0):
                save.FarmPlot[index9][6] = 10000 * FarmingStuffs("GrowthReq", index9, 0)
            elif save.FarmPlot[index9][6] > 1000 * FarmingStuffs("GrowthReq", index9, 0)
                and FarmingStuffs("NextOGchance", index9, 0) < 0.001:
                if randomFloat() < 1000 * FarmingStuffs("NextOGchance", index9, 0):
                    save.FarmPlot[index9][5] = round(save.FarmPlot[index9][5] + 1)
                    TaskProgress(5, 1, "add", 1)
                    if FarmingStuffs("AttemptMegacropGrowth", save.FarmPlot[index9][0], pow(2, save.FarmPlot[index9][5])) == 1
                        and save.Research[10][index9] == 0:
                        save.Research[10][index9] = 1
                        save.Research[9][floor(save.FarmPlot[index9][0])] = round(save.Research[9][floor(save.FarmPlot[index9][0])]
                          + 1)
                        this._GenINFO[52][index9] = -1
                        save.OptionsListAccount[607] = 0
                save.FarmPlot[index9][6] -= 1000 * FarmingStuffs("GrowthReq", index9, 0)
            elif save.FarmPlot[index9][6] > 50 * FarmingStuffs("GrowthReq", index9, 0)
                and FarmingStuffs("NextOGchance", index9, 0) < 0.02:
                if randomFloat() < 50 * FarmingStuffs("NextOGchance", index9, 0):
                    save.FarmPlot[index9][5] = round(save.FarmPlot[index9][5] + 1)
                    TaskProgress(5, 1, "add", 1)
                    if FarmingStuffs("AttemptMegacropGrowth", save.FarmPlot[index9][0], pow(2, save.FarmPlot[index9][5])) == 1
                        and save.Research[10][index9] == 0:
                        save.Research[10][index9] = 1
                        save.Research[9][floor(save.FarmPlot[index9][0])] = round(save.Research[9][floor(save.FarmPlot[index9][0])]
                          + 1)
                        this._GenINFO[52][index9] = -1
                        save.OptionsListAccount[607] = 0
                save.FarmPlot[index9][6] -= 50 * FarmingStuffs("GrowthReq", index9, 0)
            else:
                if randomFloat() < FarmingStuffs("NextOGchance", index9, 0):
                    save.FarmPlot[index9][5] = round(save.FarmPlot[index9][5] + 1)
                    TaskProgress(5, 1, "add", 1)
                    if FarmingStuffs("AttemptMegacropGrowth", save.FarmPlot[index9][0], pow(2, save.FarmPlot[index9][5])) == 1
                        and save.Research[10][index9] == 0:
                        save.Research[10][index9] = 1
                        save.Research[9][floor(save.FarmPlot[index9][0])] = round(save.Research[9][floor(save.FarmPlot[index9][0])]
                          + 1)
                        this._GenINFO[52][index9] = -1
                        save.OptionsListAccount[607] = 0
                save.FarmPlot[index9][6] -= FarmingStuffs("GrowthReq", index9, 0)
        if save.FarmPlot[index9][0] >= 0 and save.FarmPlot[index9][4] == 0:
            save.FarmPlot[index9][1] += this._GenINFO[69]
              * FarmingStuffs("GrowthRate", index9, 0)
            if save.FarmPlot[index9][1] >= FarmingStuffs("GrowthReq", index9, 0):
                if randomFloat() < FarmingStuffs("NextCropChance", index9, 0)
                    and save.FarmPlot[index9][3] == 0:
                    save.FarmPlot[index9][2] = round(save.FarmPlot[index9][2] + 1)
                save.FarmPlot[index9][4] = FarmingStuffs("CropsOnVine", index9, 0)
    this._GenINFO[69] = 0
if "h" in this._TRIGGEREDtext:
    this._GenINFO[71][0] = 0
    this._GenINFO[71][1] = 0
    this._GenINFO[71][2] = 0
    this._GenINFO[71][3] = 0
    this._GenINFO[71][4] = 0
    e = save.FarmCrop
    e = keys(e)
    i = len(e)
    n = 0
    while n < i:
        s = e[n++]
        if save.FarmCrop[str(s)] >= 100000 and save.FarmUpg[17] > 0:
            this._GenINFO[71][4] += 1
        if save.FarmCrop[str(s)] >= 10000 and save.FarmUpg[16] > 0:
            this._GenINFO[71][3] += 1
        if save.FarmCrop[str(s)] >= 2500 and save.FarmUpg[14] > 0:
            this._GenINFO[71][2] += 1
        if save.FarmCrop[str(s)] >= 1000 and save.FarmUpg[12] > 0:
            this._GenINFO[71][1] += 1
        if save.FarmCrop[str(s)] >= 200 and save.FarmUpg[11] > 0:
            this._GenINFO[71][0] += 1
if "i" in this._TRIGGEREDtext:
    for index10 in range(len(this._UIinventory14[60])):
        if not (this._UIinventory14On[60][index10] != 1
            or (100 * this._UIinventory14[60][index10].get_scaleX() > 101 or save.Ninja[104][index10] != 2)
            and (100 * this._UIinventory14[60][index10].get_scaleX() > 141 or save.Ninja[104][index10] != 3)):
            removeImage(this._UIinventory14[60][index10])
            this._UIinventory14On[60][index10] = 0
        if save.Ninja[104][index10] >= 1 and this._UIinventory14On[60][index10] == 0:
            attachImageToActor(
                this._UIinventory14[60][index10],
                save.OriginPixelActor[6],
                round(1768 + CustomLists.NinjaInfo[29][round(3 * index10)]),
                round(519 + CustomLists.NinjaInfo[29][round(1 + 3 * index10)]), 1
            )
            this._UIinventory14On[60][index10] = 1
            GrowImgInstREAL(this._UIinventory14[60][index10], 1, 1, 1, "OriginCrops")
            if save.Ninja[104][index10] == 2:
                AdjustImgInst("width", this._UIinventory14[60][index10], 133)
                AdjustImgInst("height", this._UIinventory14[60][index10], 133)
            if save.Ninja[104][index10] == 3:
                AdjustImgInst("width", this._UIinventory14[60][index10], 165)
                AdjustImgInst("height", this._UIinventory14[60][index10], 165)
if "r" in this._TRIGGEREDtext:
    if len(this._UIinventory14[37]) < 72:
        this._DL1 = []
        this._DL2 = []
        e = 0
        while e < 72:
            e += 1
            this._DL1.push(addImgInst("Blank.png"))
            this._DL2.push(0)
        this._UIinventory14.push(this._DL1)
        this._UIinventory14On.push(this._DL2)
    for n in range(72):
        if this._UIinventory14On[37][n] == 1:
            removeImage(this._UIinventory14[37][n])
            this._UIinventory14On[37][n] = 0
    for n in range(36):
        this._UIinventory14[37][n] = addImgInst("FarmCropInfo.png")
    e = 0
    while e < 36:
        n = e
        e += 1
        if n < len(save.FarmPlot) and save.FarmPlot[n][0] >= 0:
            this._UIinventory14[37][n + 36] = addImgInst("FarmCrop"
              + FarmingStuffs("CropType", n, 0)
              + ".png")
    for n in range(len(save.FarmPlot)):
        if save.FarmPlot[n][0] != -1:
            attachImageToActor(
                this._UIinventory14[37][n],
                save.OriginPixelActor[6], round(this._GenINFO[53][0]
                  + (167 + 86 * (n - 9 * floor(n / 9)))), round(this._GenINFO[53][1]
                  + (323 + -111 * floor(n / 9))), 1
            )
            this._UIinventory14On[37][n] = 1
            attachImageToActor(
                this._UIinventory14[37][n + 36],
                save.OriginPixelActor[6], round(this._GenINFO[53][0]
                  + (187 + 86 * (n - 9 * floor(n / 9)))), round(this._GenINFO[53][1]
                  + (330 + -111 * floor(n / 9))), 1
            )
            this._UIinventory14On[37][n + 36] = 1
            AdjustImgInst("width", this._UIinventory14[37][n + 36], 200)
            AdjustImgInst("height", this._UIinventory14[37][n + 36], 200)
if "w" in this._TRIGGEREDtext and len(this._UIinventory14[88]) < 19:
    this._UIinventory14[87] = addImgInst("RankBG.png")
    this._DL1 = []
    this._DL2 = []
    e = 0
    while e < 20:
        e += 1
        this._DL1.push(addImgInst("RankNon.png"))
        this._DL2.push(0)
    this._UIinventory14[88] = this._DL1
    this._UIinventory14On[88] = this._DL2
    this._DL1 = []
    this._DL2 = []
    for index11 in range(36):
        if save.FarmRank[0][index11] > 99:
            this._DN1 = 6
        elif save.FarmRank[0][index11] > 74:
            this._DN1 = 5
        elif save.FarmRank[0][index11] > 49:
            this._DN1 = 4
        elif save.FarmRank[0][index11] > 24:
            this._DN1 = 3
        elif save.FarmRank[0][index11] > 9:
            this._DN1 = 2
        elif save.FarmRank[0][index11] > 4:
            this._DN1 = 1
        else:
            this._DN1 = 0
        this._DL1.push(addImgInst("RankStar" + round(this._DN1) + ".png"))
        this._DL2.push(0)
    this._UIinventory14[89] = this._DL1
    this._UIinventory14On[89] = this._DL2
    this._DL1 = []
    this._DL2 = []
    e = 0
    while e < 36:
        e += 1
        this._DL1.push(addImgInst("RankBar.png"))
        this._DL2.push(0)
    this._UIinventory14[90] = this._DL1
    this._UIinventory14On[90] = this._DL2
if "s" in this._TRIGGEREDtext:
    this._DRI = 0
    for r in range(len(this._UIinventory14On[round(89 + this._DRI)])):
        if this._UIinventory14On[round(89 + this._DRI)][r] == 1:
            removeImage(this._UIinventory14[round(89 + this._DRI)][r])
            this._UIinventory14On[round(89 + this._DRI)][r] = 0
    this._DRI = 1
    for r in range(len(this._UIinventory14On[round(89 + this._DRI)])):
        if this._UIinventory14On[round(89 + this._DRI)][r] == 1:
            removeImage(this._UIinventory14[round(89 + this._DRI)][r])
            this._UIinventory14On[round(89 + this._DRI)][r] = 0
if "t" in this._TRIGGEREDtext and FarmingStuffs("BasketUpgQTY", 99, 5) == 1:
    for index12 in range(36):
        this._DN4 = 0
        if index12 == 0 or save.FarmRank[0][floor(max(0, index12 - 1))] >= 1:
            this._DN4 = 1
        if index12 >= len(save.FarmPlot):
            this._DN4 = 0
        if this._DN4 == 1:
            attachImageToActor(
                this._UIinventory14[89][index12],
                save.OriginPixelActor[6], round(this._GenINFO[53][0]
                  + (164 + 86 * (index12 - 9
                  * floor(index12 / 9)))), round(this._GenINFO[53][1]
                  + (409 + -111 * floor(index12
                  / 9))), 1
            )
            this._UIinventory14On[89][index12] = 1
            attachImageToActor(
                this._UIinventory14[90][index12],
                save.OriginPixelActor[6], round(this._GenINFO[53][0]
                  + (245 + 86 * (index12 - 9
                  * floor(index12 / 9)))), round(this._GenINFO[53][1]
                  + (413 + -111 * floor(index12
                  / 9))), 1
            )
            AdjustImgInst("height", this._UIinventory14[90][index12], 0)
            this._UIinventory14On[90][index12] = 1
if "u" in this._TRIGGEREDtext:
    if this._UIinventory14On[87] == 1:
        removeImage(this._UIinventory14[87])
        this._UIinventory14On[87] = 0
    this._DRI = 0
    for index13 in range(len(this._UIinventory14On[round(88 + this._DRI)])):
        if this._UIinventory14On[round(88 + this._DRI)][index13] == 1:
            clearFiltersForImage(this._UIinventory14[round(88 + this._DRI)][index13])
            removeImage(this._UIinventory14[round(88 + this._DRI)][index13])
            this._UIinventory14On[round(88 + this._DRI)][index13] = 0
if "v" in this._TRIGGEREDtext:
    this._GenINFO[173] = 0
    for n in range(36):
        this._GenINFO[173] = round(this._GenINFO[173] + save.FarmRank[0][n])
    if this._UIinventory14On[87] == 0:
        attachImageToActor(this._UIinventory14[87], this.actor, 152, 3, 1)
        this._UIinventory14On[87] = 1
    for n in range(20):
        if this._UIinventory14On[88][n] == 1:
            removeImage(this._UIinventory14[88][n])
        if save.FarmRank[2][n] > 0.5:
            this._UIinventory14[88][n] = addImgInst("RankUpg" + n + ".png")
        else:
            this._UIinventory14[88][n] = addImgInst("RankNon.png")
        GrowImgInstREAL(this._UIinventory14[88][n], 0, 0, 0, "OriginCentered")
        attachImageToActor(this._UIinventory14[88][n], this.actor, round(162
          + 51 * (n - 5 * floor(n / 5))), round(48
          + 56 * floor(n / 5)), 1)
        this._UIinventory14On[88][n] = 1
        if not (save.FarmRank[2][n] > 99 or (n + 1) % 5 == 0):
            if save.FarmRank[2][n] > 24:
                setFilterForImage(
                    this._UIinventory14[88][n],
                    createSaturationFilter(10)
                )
            elif save.FarmRank[2][n] > 0.5:
                setFilterForImage(
                    this._UIinventory14[88][n],
                    createHueFilter(330)
                )
if "x" in this._TRIGGEREDtext:
    this._GenINFO[189] = 0
    for n in range(len(this._UIinventory14On[36])):
        if this._UIinventory14On[36][n] == 1:
            removeImage(this._UIinventory14[36][n])
            this._UIinventory14On[36][n] = 0
    this._UIinventory14[36] = []
    this._UIinventory14On[36] = []
    this._GenINFO[188] = []
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("FarmStickerBlocker.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    this._UIinventory14[36].push(addImgInst("Blank.png"))
    for n in range(len(save.Research[9])):
        this._DRI = n
        s = 0
        while s < round(save.Research[9][floor(this._DRI)]):
            s += 1
            this._UIinventory14[36].push(addImgInst("FarmStickerS"
              + this._DRI + ".png"))
            this._GenINFO[188].push(this._DRI)
    if Summoning("EventShopOwned", 37, 0) == 1:
        this._UIinventory14[36].push(addImgInst("FarmStickerSrift.png"))
        this._GenINFO[188].push(0)
    if Summoning("EventShopOwned", 49, 0) == 1:
        this._UIinventory14[36].push(addImgInst("FarmStickerSdog.png"))
        this._GenINFO[188].push(0)
    e = 0
    while e < len(this._UIinventory14[36]):
        e += 1
        this._UIinventory14On[36].push(0)
    attachImageToActor(this._UIinventory14[36][1], this.actor, 95, 164, 1)
    this._UIinventory14On[36][1] = 1
    if this._GenINFO[186] == -1:
        for index14 in range(len(save.Research[9])):
            if save.Research[9][index14] > 0:
                this._UIinventory14[36][round(2
                  + index14)] = addImgInst("FarmStickerB"
                  + index14 + ".png")
                GrowImgInstREAL(this._UIinventory14[36][round(2
                  + index14)], 1, 1, 1, "OriginCentered")
                AdjustImgInst("width", this._UIinventory14[36][round(2 + index14)], 30)
                AdjustImgInst("height", this._UIinventory14[36][round(2 + index14)], 30)
                attachImageToActor(
                    this._UIinventory14[36][round(2 + index14)], this.actor,
                    round(116 + 650 / (FarmingStuffs("NumberOfBigStickers", 0, 0) - 1)
                      * index14), 174, 1
                )
                this._UIinventory14On[36][round(2 + index14)] = 1
                GrowImgInstREAL(this._UIinventory14[36][round(2
                  + index14)], 100, 100, 0.3
                  + 0.04 * index14, "Back Out")
    else:
        this._UIinventory14[36][0] = addImgInst("FarmStickerB"
          + this._GenINFO[186] + ".png")
        GrowImgInstREAL(this._UIinventory14[36][0], 1, 1, 1, "OriginCentered")
        AdjustImgInst("width", this._UIinventory14[36][0], 40)
        AdjustImgInst("height", this._UIinventory14[36][0], 40)
        attachImageToActor(this._UIinventory14[36][0], this.actor, 163, 174, 1)
        this._UIinventory14On[36][0] = 1
        GrowImgInstREAL(this._UIinventory14[36][0], 100, 100, 0.26, "None")
        this._UIinventory14[36][0].set_rotation(-58)
        spinImageTo(this._UIinventory14[36][0], 0, 1.05, Easing.elasticOut)
    this._DN1 = FarmingStuffs("StickersPerRow", 0, 0)
    for n in range(floor(max(0, round(len(this._UIinventory14[36]) - 14)))):
        attachImageToActor(this._UIinventory14[36][round(14
          + n)], this.actor, round(104
          + 714 / (this._DN1 - 1) * (n - floor(n / this._DN1) * this._DN1)), round(278
          + 42 * floor(n / this._DN1)), 1)
        this._UIinventory14On[36][round(14 + n)] = 1
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `FarmingStuffs`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Ninja`, `Summoning`, `TaskProgress`, `_customEvent_FarmingStuff`, `_customEvent_NinjaStuff`, `addImgInst`, `charAt`, `get_scaleX`, `get_width`, `giveEXP`, `push`, `set_alpha`, `set_rotation`  
**Reads:** `CustomLists`, `DummyList2`, `DummyNumber`, `FarmCrop`, `FarmPlot`, `FarmRank`, `FarmUpg`, `MenuType2`, `NONdummies`, `Ninja`, `OptionsListAccount`, `OriginPixelActor`, `QuestComplete`, `QuestStatus`, `Research`  

### _customEvent_NinjaStuff

**Tables:** `JadeUpg[*][3]`, `NinjaInfo[*]`, `NinjaInfo[*][*]`, `NinjaInfo[1][*]`, `NinjaInfo[24][*]`, `NinjaInfo[2][*]`, `NinjaInfo[6][*]`, `NinjaInfo[7][*]`, `NinjaInfo[8][*]`, `NinjaUpg`, `NinjaUpg[*]`, `NinjaUpg[*][0]`, `NinjaUpg[*][10]`, `NinjaUpg[*][11]`, `NinjaUpg[*][1]`, `NinjaUpg[*][2]`, `NinjaUpg[*][3]`, `NinjaUpg[*][9]`

```python
NinjaInfo_entry = CustomLists.NinjaInfo[2][floor(Ninja("FloorsUnlocked", 0, 0) - 1)]
if "a" in this._TRIGGEREDtext:
    for t in range(19):
        this._DN1 = 38 + t
        if this._DN1 in (42, 47, 52, 56, 999):
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index])
                    this._UIinventory14On[floor(this._DN1)][index] = 0
    for t in range(5):
        this._DN1 = 82 + t
        if t == 3:
            this._DN1 = 86
        if t == 4:
            this._DN1 = 94
        for index2 in range(len(this._UIinventory14On[floor(this._DN1)])):
            if this._UIinventory14On[floor(this._DN1)][index2] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)][index2])
                this._UIinventory14On[floor(this._DN1)][index2] = 0
    for t in range(len(this._GenINFO[73])):
        if this._GenINFO[73][t][1] == 1:
            this._GenINFO[77][t] = this._GenINFO[73][t][0].getX() - 15
            recycleActor(this._GenINFO[73][t][0])
            recycleActor(this._GenINFO[73][t][2])
            this._GenINFO[73][t][0] = "none"
            this._GenINFO[73][t][1] = 0
    for t in range(len(this._GenINFO[79])):
        if this._GenINFO[79][t][1] == 1:
            recycleActor(this._GenINFO[79][t][0])
            this._GenINFO[79][t][0] = "none"
            this._GenINFO[79][t][1] = 0
    if this._GenINFO[95][1] == 1:
        recycleActor(this._GenINFO[95][0])
        this._GenINFO[95][0] = "none"
        this._GenINFO[95][1] = 0
    this._GenINFO[100][0] = ""
    this._GenINFO[100][1] = ""
    this._GhostY = 0
if "b" in this._TRIGGEREDtext:
    if save.Ninja[100][0] == 0.08 and save.Ninja[103][13] >= 1:
        save.Ninja[100][0] = 1
        this._GenINFO[100][0] = "Be_careful_up_there,_the_Guests_haven't_seen_any_visitors_in_years..."
    this._GenINFO[99] = 0
    this._TRIGGEREDtext += "f"
    if len(this._UIinventory14On[38]) < 7:
        this._UIinventory14[38][0] = addImgInst("NjBorderA.png")
        this._UIinventory14[38].push(addImgInst("NjBorderB.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderC.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderC.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderC.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderD.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderD.png"))
        this._UIinventory14[38].push(addImgInst("NjBorderD.png"))
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
        this._UIinventory14On[38].push(0)
    if len(this._UIinventory14On[39]) < 2:
        this._UIinventory14[39].push(addImgInst("Blank.png"))
        this._UIinventory14On[39].push(0)
        this._UIinventory14[39].push(addImgInst("Blank.png"))
        this._UIinventory14On[39].push(0)
    if this._UIinventory14On[38][0] == 0:
        attachImageToActor(this._UIinventory14[38][0], this.actor, 2, 0, 1)
        this._UIinventory14On[38][0] = 1
        attachImageToActor(this._UIinventory14[38][1], this.actor, 55, 450, 1)
        this._UIinventory14On[38][1] = 1
        attachImageToActor(this._UIinventory14[38][2], this.actor, 68, 0, 1)
        this._UIinventory14On[38][2] = 1
        attachImageToActor(this._UIinventory14[38][5], this.actor, 951, 0, 1)
        this._UIinventory14On[38][5] = 1
        attachImageToActor(this._UIinventory14[38][3], this.actor, 68, 150, 1)
        this._UIinventory14On[38][3] = 1
        attachImageToActor(this._UIinventory14[38][6], this.actor, 951, 150, 1)
        this._UIinventory14On[38][6] = 1
        attachImageToActor(this._UIinventory14[38][4], this.actor, 68, 300, 1)
        this._UIinventory14On[38][4] = 1
        attachImageToActor(this._UIinventory14[38][7], this.actor, 951, 300, 1)
        this._UIinventory14On[38][7] = 1
    for t in range(3):
        if this._UIinventory14On[39][t] == 1:
            removeImage(this._UIinventory14[39][t])
        this._UIinventory14[39][t] = addImgInst("NjR"
          + round(3 * (save.Ninja[102][0] + 1) - (t + 1))
          + ".png")
        if 3 * (save.Ninja[102][0] + 1) - (t + 1) >= Ninja("FloorsUnlocked", 0, 0):
            this._UIinventory14[39][t] = addImgInst("NjRz.png")
        attachImageToActor(this._UIinventory14[39][t], this.actor, 77, 150 * t, 1)
        this._UIinventory14On[39][t] = 1
    for t in range(len(this._UIinventory14On[86])):
        if this._UIinventory14On[86][t] == 1:
            removeImage(this._UIinventory14[86][t])
    this._UIinventory14[86] = []
    this._UIinventory14On[86] = []
    this._DN1 = 0
    if save.Ninja[102][0] == 0:
        for index3 in range(len(save.Ninja[107])):
            if save.Ninja[107][index3] == 1:
                this._UIinventory14[86].push(addImgInst("NjTrP" + index3 + ".png"))
                this._UIinventory14On[86].push(1)
                AdjustImgInst("width", this._UIinventory14[86][len(this._UIinventory14[86])
                  - 1], 50)
                AdjustImgInst("height", this._UIinventory14[86][len(this._UIinventory14[86])
                  - 1], 50)
                attachImageToActor(this._UIinventory14[86][len(this._UIinventory14[86])
                  - 1], this.actor, round(164
                  + 31 * this._DN1), round(371
                  + this._DN1 % 2 * 3), 1)
                this._UIinventory14[86].push(addImgInst("NjTrPstand"
                  + this._DN1 % 2 + ".png"))
                this._UIinventory14On[86].push(1)
                attachImageToActor(this._UIinventory14[86][len(this._UIinventory14[86])
                  - 1], this.actor, round(162
                  + 31 * this._DN1), round(401
                  + this._DN1 % 2 * 3), 1)
                this._DN1 = round(this._DN1 + 1)
    if save.Ninja[102][4] == 0:
        for index4 in range(3):
            this._DN1 = 82 + index4
            this._DRI = index4 + 3 * save.Ninja[102][0]
            this._DRI2 = index4
            if this._DRI > 0 and this._DRI < Ninja("FloorsUnlocked", 0, 0):
                for index5 in range(len(this._UIinventory14On[floor(this._DN1)])):
                    if this._UIinventory14On[floor(this._DN1)][index5] == 1:
                        removeImage(this._UIinventory14[floor(this._DN1)][index5])
                        this._UIinventory14On[floor(this._DN1)][index5] = 0
                this._UIinventory14[floor(this._DN1)] = []
                this._UIinventory14On[floor(this._DN1)] = []
                this._UIinventory14[floor(this._DN1)].push(addImgInst("NjQmarkL.png"))
                attachImageToActor(this._UIinventory14[floor(this._DN1)][0], this.actor, 78, floor(1
                  + 150 * (2 - this._DRI2)), 1)
                this._UIinventory14On[floor(this._DN1)].push(1)
                for index6 in range(floor(len(CustomLists.NinjaInfo[floor(12 + this._DRI)]) / 2)):
                    if CustomLists.NinjaInfo[floor(12 + this._DRI)][2 * index6] in save.Ninja[106]:
                        this._UIinventory14[floor(this._DN1)].push(addImgInst(CustomLists.NinjaInfo[floor(12
                          + this._DRI)][2 * index6]
                          + ".png"))
                    else:
                        this._UIinventory14[floor(this._DN1)].push(addImgInst("NjQmark.png"))
                    AdjustImgInst("height", this._UIinventory14[floor(this._DN1)][index6
                      + 1], 50)
                    AdjustImgInst("width", this._UIinventory14[floor(this._DN1)][index6
                      + 1], 50)
                    attachImageToActor(this._UIinventory14[floor(this._DN1)][index6
                      + 1], this.actor, 80 + 28
                      * index6, floor(13 + 150 * (2 - this._DRI2)), 1)
                    this._UIinventory14On[floor(this._DN1)].push(1)
    for t in range(3):
        this._DRI = t + 3 * save.Ninja[102][0]
        if this._DRI > 0
            and this._DRI < 12
            and this._DRI < Ninja("FloorsUnlocked", 0, 0):
            if this._GenINFO[79][t][1] == 0:
                save.DummyNumber5 = t
                save.DummyText3 = "NinjaBoss"
                createRecycledActor(
                    getActorType(358), 482,
                    round(314 + CustomLists.NinjaInfo[1][floor(this._DRI)]
                      + round(-150 * round(this._DRI - 3 * floor(this._DRI / 3)))), 0
                )
            else:
                this._GenINFO[79][t][0].enableActorDrawing()
                this._GenINFO[79][t][0].setCurrentFrame(round(this._GenINFO[79][t][0].ActorEvents_358._PersonalNUM
                  + 3 * save.Ninja[102][0] - 1))
                this._GenINFO[79][t][0].setY(round(264
                  + CustomLists.NinjaInfo[1][floor(this._DRI)]
                  + round(-150 * round(this._DRI - 3 * floor(this._DRI / 3)))))
        elif this._GenINFO[79][t][1] == 1:
            this._GenINFO[79][t][0].disableActorDrawing()
        if this._DRI == 0:
            if this._GenINFO[95][1] == 0:
                save.DummyText3 = "NinjaJan"
                createRecycledActor(
                    getActorType(358), 477, round(363
                      + round(-150 * round(this._DRI - 3 * floor(this._DRI / 3)))), 0
                )
            else:
                this._GenINFO[95][0].enableActorDrawing()
        elif save.Ninja[102][0] != 0 and this._GenINFO[95][1] == 1:
            this._GenINFO[95][0].disableActorDrawing()
    for t in range(len(save.GetPlayersUsernames)):
        this._DRI = t
        if this._GenINFO[74] == this._DRI
            or save.Ninja[floor(this._DRI)][0] < Ninja("FloorsUnlocked", 0, 0)
            and save.Ninja[floor(this._DRI)][0] >= 3 * save.Ninja[102][0]
            and save.Ninja[floor(this._DRI)][0] <= 3 * save.Ninja[102][0] + 2:
            if this._GenINFO[73][floor(this._DRI)][1] == 0:
                save.DummyNumber5 = this._DRI
                save.DummyText3 = "Ninja"
                createRecycledActor(
                    getActorType(358), this._GenINFO[77][floor(this._DRI)], 397 + -150
                    * round(
                        save.Ninja[floor(this._DRI)][0] - 3
                        * floor(save.Ninja[floor(this._DRI)][0] / 3)
                    ), 0
                )
                save.DummyNumber5 = this._DRI
                save.DummyText3 = "NinjaWep"
                createRecycledActor(
                    getActorType(358), this._GenINFO[77][floor(this._DRI)], 397 + -150
                    * round(
                        save.Ninja[floor(this._DRI)][0] - 3
                        * floor(save.Ninja[floor(this._DRI)][0] / 3)
                    ), 0
                )
            else:
                this._GenINFO[73][floor(this._DRI)][0].enableActorDrawing()
                this._GenINFO[73][floor(this._DRI)][2].enableActorDrawing()
                if "NjWep" in str(save.Ninja[floor(13 + 4 * this._DRI)][0]):
                    o = this._GenINFO[73][floor(this._DRI)][2].ActorEvents_358._PersonalLIST
                    u = CustomMaps.NjEQ
                    o[1] = u[str(save.Ninja[floor(13 + 4 * this._DRI)][0])][4]
        elif this._GenINFO[73][floor(this._DRI)][1] == 1:
            this._GenINFO[73][floor(this._DRI)][0].disableActorDrawing()
            this._GenINFO[73][floor(this._DRI)][2].disableActorDrawing()
    if this._UIinventory14On[40][0] == 1:
        removeImage(this._UIinventory14[40][0])
        this._UIinventory14On[40][0] = 0
    if this._UIinventory14On[40][1] == 1:
        removeImage(this._UIinventory14[40][1])
        this._UIinventory14On[40][1] = 0
    if not (save.Ninja[102][0] < floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
        and save.Ninja[102][0] < 4):
        attachImageToActor(this._UIinventory14[40][0], this.actor, 4, 12, 1)
        this._UIinventory14On[40][0] = 1
    if save.Ninja[102][0] <= 0:
        attachImageToActor(this._UIinventory14[40][1], this.actor, 4, 67, 1)
        this._UIinventory14On[40][1] = 1
    for t in range(len(this._UIinventory14On[41])):
        if this._UIinventory14On[41][t] == 1:
            removeImage(this._UIinventory14[41][t])
            this._UIinventory14On[41][t] = 0
    if Ninja("FloorsUnlocked", 0, 0) - 1 >= 3 * save.Ninja[102][0]
        and Ninja("FloorsUnlocked", 0, 0) - 1 <= 3 * save.Ninja[102][0] + 2:
        this._UIinventory14[41][0] = addImgInst("NjD"
          + round(Ninja("FloorsUnlocked", 0, 0) - 1)
          + ".png")
        attachImageToActor(
            this._UIinventory14[41][0], this.actor, round(806 + NinjaInfo_entry),
            round(
                320 + -150
                * round(
                    Ninja("FloorsUnlocked", 0, 0) - 1 - 3
                    * floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
                )
            ), 1
        )
        this._UIinventory14On[41][0] = 1
        this._UIinventory14[41][1] = addImgInst("NinjaBar0.png")
        attachImageToActor(
            this._UIinventory14[41][1], this.actor, round(838 + NinjaInfo_entry),
            round(
                314 + -150
                * round(
                    Ninja("FloorsUnlocked", 0, 0) - 1 - 3
                    * floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
                )
            ), 1
        )
        this._UIinventory14On[41][1] = 1
        this._UIinventory14[41][2] = addImgInst("NinjaBarF0.png")
        attachImageToActor(
            this._UIinventory14[41][2], this.actor, round(839 + NinjaInfo_entry),
            round(
                314 + -150
                * round(
                    Ninja("FloorsUnlocked", 0, 0) - 1 - 3
                    * floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
                )
            ), 1
        )
        GrowImgInstREAL(
            this._UIinventory14[41][2], 100
            * max(
                0,
                floor(
                    80
                    * (
                        1
                        - save.Ninja[100][floor(Ninja("FloorsUnlocked", 0, 0) - 1)]
                        / Ninja(
                            "DoorMaxHP",
                            Ninja("FloorsUnlocked", 0, 0) - 1, 0
                        )
                    )
                )
            ), 100, 0, "none"
        )
        this._UIinventory14On[41][2] = 1
    i = len(this._UIinventory14On[50])
    for t in range(i):
        if this._UIinventory14On[50][t] == 1:
            removeImage(this._UIinventory14[50][t])
            this._UIinventory14On[50][t] = 0
    this._UIinventory14[50] = []
    this._UIinventory14On[50] = []
    this._GenINFO[90] = []
    for t in range(3):
        this._DRI = 3 * save.Ninja[102][0] + t
        if Ninja("FloorsUnlocked", 0, 0) > this._DRI:
            i = 0
            while i < 12:
                r = i
                i += 1
                if r < len(save.GetPlayersUsernames)
                    and this._DRI == CustomLists.NinjaInfo[7][r]
                    and save.Ninja[r][3] < CustomLists.NinjaInfo[8 = ActionDisp][r]:
                    this._UIinventory14[50].push(addImgInst("NinjaBar2.png"))
                    attachImageToActor(
                        this._UIinventory14[50][round(len(this._UIinventory14[50])
                          - 1)], this.actor,
                        round(-5 + CustomLists.NinjaInfo[6][r]), round(367
                          + -150 * (this._DRI - 3 * floor(this._DRI / 3))), 1
                    )
                    this._UIinventory14On[50].push(1)
                    this._UIinventory14[50].push(addImgInst("NinjaBarF2.png"))
                    attachImageToActor(
                        this._UIinventory14[50][round(len(this._UIinventory14[50])
                          - 1)], this.actor,
                        round(-4 + CustomLists.NinjaInfo[6][r]), round(367
                          + -150 * (this._DRI - 3 * floor(this._DRI / 3))), 1
                    )
                    GrowImgInstREAL(
                        this._UIinventory14[50][round(len(this._UIinventory14[50])
                          - 1)], 100
                        * max(
                            0,
                            floor(
                                80
                                * (
                                    1
                                    - save.Ninja[r][3]
                                    / CustomLists.NinjaInfo[8 = ActionDisp][r]
                                )
                            )
                        ), 100, 0, "none"
                    )
                    this._UIinventory14On[50].push(1)
                    this._GenINFO[90].push(r)
    if this._UIinventory14On[56] == 1:
        removeImage(this._UIinventory14[56])
        this._UIinventory14On[56] = 0
    if len(this._GenINFO[101]) != 0
        and this._GenINFO[80] == 0
        and this._GenINFO[92] == 0
        and this._GenINFO[102] == 0:
        this._UIinventory14[56] = addImgInst("Njloot.png")
        attachImageToActor(this._UIinventory14[56], this.actor, 67, 384, 1)
        this._UIinventory14On[56] = 1
        GrowImgInstREAL(this._UIinventory14[56], 1, 1, 1, "OriginCentered")
if "c" in this._TRIGGEREDtext:
    this._GenINFO[99] = 0
    for index7 in range(9):
        this._DN1 = 42 + index7
        if index7 == 8:
            this._DN1 = 94
        if this._DN1 == 42 or this._DN1 == 47 or this._DN1 == 999:
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index8 in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index8] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index8])
                    this._UIinventory14On[floor(this._DN1)][index8] = 0
if "d" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory14[42], this.actor, 77, 0, 1)
    this._UIinventory14On[42] = 1
    if this._GenINFO[79][0][1] == 1:
        this._GenINFO[79][0][0].disableActorDrawing()
    if this._GenINFO[79][1][1] == 1:
        this._GenINFO[79][1][0].disableActorDrawing()
    if this._GenINFO[79][2][1] == 1:
        this._GenINFO[79][2][0].disableActorDrawing()
    for index9 in range(len(save.GetPlayersUsernames)):
        if this._GenINFO[73][index9][1] == 1:
            this._GenINFO[73][index9][0].disableActorDrawing()
            this._GenINFO[73][index9][2].disableActorDrawing()
    if this._GenINFO[95][1] == 1:
        this._GenINFO[95][0].disableActorDrawing()
if "e" in this._TRIGGEREDtext:
    if this._GenINFO[85] == 0:
        for index10 in range(len(save.GetPlayersUsernames)):
            u = save.PlayerDATABASE
            r = u[str(save.GetPlayersUsernames[index10])].CharacterClass
            save.DummyNumber = r
            if save.DummyNumber < 5:
                if save.DummyNumber == 3:
                    setFilterForImage(
                        this._UIinventory14[48][index10],
                        createHueFilter(215)
                    )
                elif save.DummyNumber == 4:
                    setFilterForImage(
                        this._UIinventory14[48][index10],
                        createSaturationFilter(0)
                    )
                else:
                    setFilterForImage(
                        this._UIinventory14[48][index10],
                        createHueFilter(10)
                    )
            elif save.DummyNumber < 6:
                setFilterForImage(
                    this._UIinventory14[48][index10],
                    createHueFilter(136)
                )
            elif save.DummyNumber < 18:
                setFilterForImage(
                    this._UIinventory14[48][index10],
                    createHueFilter(182)
                )
            elif save.DummyNumber < 30:
                setFilterForImage(
                    this._UIinventory14[48][index10],
                    createHueFilter(300)
                )
            elif save.DummyNumber < 250:
                setFilterForImage(
                    this._UIinventory14[48][index10],
                    createHueFilter(90)
                )
        this._GenINFO[85] = 1
    for t in range(len(this._UIinventory14[48])):
        if this._UIinventory14On[48][t] == 1:
            removeImage(this._UIinventory14[48][t])
            this._UIinventory14On[48][t] = 0
    for t in range(6):
        if Ninja("PlayerUntied", round(floor(t) + 6 * this._GenINFO[81]), 0) == 1:
            attachImageToActor(this._UIinventory14[48][floor(t
              + 6 * this._GenINFO[81])], this.actor, round(257
              + 354 * (t - 2 * floor(t / 2))), round(29
              + 66 * floor(t / 2)), 1)
            this._UIinventory14On[48][floor(t + 6 * this._GenINFO[81])] = 1
        if this._UIinventory14On[49][t] == 1:
            removeImage(this._UIinventory14[49][t])
        this._DT1 = str(save.Ninja[floor(4 * t + 24 * this._GenINFO[81] + 12)][0])
        this._UIinventory14[49][t] = if "Blank" != this._DT1
            then addImgInst(
                "NjHat"
                + CustomMaps.NjEQ[this._DT1][1] + ".png"
            )
            else addImgInst("Blank.png")
        attachImageToActor(this._UIinventory14[49][t], this.actor, round(243
          + 354 * (t - 2 * floor(t / 2))), round(12
          + 66 * floor(t / 2)), 1)
        AdjustImgInst("width", this._UIinventory14[49][t], 200)
        AdjustImgInst("height", this._UIinventory14[49][t], 200)
        this._UIinventory14On[49][t] = 1
    for t in range(51):
        if this._UIinventory14On[94][t] == 1:
            removeImage(this._UIinventory14[94][t])
            this._UIinventory14On[94][t] = 0
    for t in range(12):
        this._DRI = round(t + 12 * this._GenINFO[81])
        if save.Spelunk[14][floor(this._DRI)] > 0:
            this._UIinventory14[94][t] = addImgInst("NjBorderS"
              + min(save.Spelunk[14][floor(this._DRI)], 9)
              + ".png")
            attachImageToActor(this._UIinventory14[94][t], this.actor, round(66
              * (t - 4 * floor(t / 4)) + 222
              * (floor(t / 2) - 2 * floor(t / 4))
              + 448), round(16 + 66 * floor(t / 4)), 1)
            this._UIinventory14On[94][t] = 1
    for t in range(39):
        this._DRI = round(t + 24)
        if save.Spelunk[14][floor(this._DRI)] > 0:
            this._UIinventory14[94][t + 12] = addImgInst("NjBorderS"
              + min(save.Spelunk[14][floor(this._DRI)], 7)
              + ".png")
            attachImageToActor(this._UIinventory14[94][t
              + 12], this.actor, round(87
              + 66 * (t - 13 * floor(t / 13))), round(246
              + 66 * floor(t / 13)), 1)
            this._UIinventory14On[94][t + 12] = 1
    for t in range(24):
        if this._UIinventory14On[43][t] == 1:
            removeImage(this._UIinventory14[43][t])
        if "Blank" == save.Ninja[floor(12 + (t + 24 * this._GenINFO[81]))][0]:
            this._UIinventory14[43][t] = if t % 4 == 0
                then addImgInst("NjItemB0.png") else if t % 4 == 1
                then addImgInst("NjItemB1.png")
                else addImgInst("NjItemB2.png")
            if Ninja("PlayerUntied", round(floor(t / 4) + 6 * this._GenINFO[81]), 0) == 0:
                this._UIinventory14[43][t] = addImgInst("NjItemB3.png")
        else:
            this._UIinventory14[43][t] = addImgInst(save.Ninja[floor(12
              + (t + 24 * this._GenINFO[81]))][0]
              + ".png")
        attachImageToActor(this._UIinventory14[43][t], this.actor, round(66
          * (t - 8 * floor(t / 8)) + 90
          * (floor(t / 4) - 2 * floor(t / 8))
          + 319), round(19 + 66 * floor(t / 8)), 1)
        this._UIinventory14On[43][t] = 1
    for t in range(39): # walks save.Ninja[60..98]
        if this._UIinventory14On[44][t] == 1:
            removeImage(this._UIinventory14[44][t])
        this._UIinventory14[44][t] = addImgInst(save.Ninja[60 + t][0] + ".png")
        attachImageToActor(this._UIinventory14[44][t], this.actor, round(90
          + 66 * (t - 13 * floor(t / 13))), round(249
          + 66 * floor(t / 13)), 1)
        this._UIinventory14On[44][t] = 1
    this._DN5 = Ninja("NinjaBonus", -1, 0)
if "f" in this._TRIGGEREDtext and save.Ninja[102][2] > 0:
    this._DN5 = 0
    i = len(save.GetPlayersUsernames)
    for t in range(i): # walks save.Ninja[0..i - 1], save.GetPlayersUsernames[0..i - 1]
        this._DN4 = 0
        this._DRI = t
        if Ninja("PlayerUntied", t, 0) == 1:
            save.Ninja[t][1] += save.Ninja[102][2]
                * Ninja("ActionSpd", t, 0)
            while save.Ninja[t][1] >= Ninja("ActionREQ", t, 0):
                this._DN6 = 1
                for r in range(10):
                    if save.Ninja[floor(this._DRI)][1] > 100 * Ninja("ActionREQ", this._DRI, 0) * pow(2, r):
                        this._DN6 = 100 * pow(2, r)
                if randomFloat() < Ninja("DetectionDEC", t, 0)
                    and save.Ninja[100][0] >= 2:
                    if randomFloat() > min(0.9, Ninja("NinjaBonus", this._DRI, 0) / 100):
                        save.Ninja[t][1] -= Ninja("KOtime", t, 0) * this._DN6
                        save.Spelunk[15][floor(save.Ninja[t][0])] += 1
                        for index11 in range(len(save.GetPlayersUsernames)):
                            if Ninja("NinjaBonus", index11, 1) > 0
                                and this._DRI != index11
                                and save.Ninja[floor(this._DRI)][0] == save.Ninja[index11][0]
                                and save.Ninja[index11][1] > 0:
                                if randomFloat() < Ninja("DetectionDEC", index11, 0)
                                    and randomFloat() > min(0.9, Ninja("NinjaBonus", index11, 0) / 100):
                                    save.Ninja[index11][1] -= Ninja("KOtime", index11, 0)
                                      * this._DN6
                                    save.Spelunk[15][floor(save.Ninja[index11][0])] += this._DN6
                                save.Ninja[floor(this._DRI)][1] += (Ninja("KOtime", this._DRI, 0)
                                  * this._DN6 + 1)
                                save.Spelunk[15][floor(save.Ninja[floor(this._DRI)][0])] = max(0, save.Spelunk[15][floor(save.Ninja[floor(this._DRI)][0])]
                                  + -1 * this._DN6)
                                break
                elif Ninja("ActionDisp", t, 0) == 1 or Ninja("ActionDisp", t, 0) == 0:
                    if Ninja("NinjaBonus", t, 3) > 0:
                        this._DN2 = t
                        for index12 in range(len(save.GetPlayersUsernames)):
                            u = save.PlayerDATABASE
                            o = u[str(save.GetPlayersUsernames[index12])].Lv0[17]
                            u = save.PlayerDATABASE
                            if o > u[str(save.GetPlayersUsernames[floor(this._DN2)])].Lv0[17]:
                                o = save.PlayerDATABASE
                                o = o[str(save.GetPlayersUsernames[index12])].Exp0[17]
                                u = save.PlayerDATABASE
                                if o > u[str(save.GetPlayersUsernames[floor(this._DN2)])].Exp0[17]:
                                    this._DN2 = index12
                    else:
                        this._DN2 = t
                    if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == this._DN2:
                        save.Exp0[17] += Ninja("xp", t, 0) * this._DN6
                    else:
                        s = save.PlayerDATABASE
                        s = s[str(save.GetPlayersUsernames[floor(this._DN2)])].Exp0
                        r = save.PlayerDATABASE
                        s[17] = r[str(save.GetPlayersUsernames[floor(this._DN2)])].Exp0[17]
                          + Ninja("xp", t, 0) * this._DN6
                    if Ninja("ActionDisp", t, 0) == 1:
                        save.Ninja[102][1] += Ninja("coin", t, 0) * this._DN6
                    this._DN4 += this._DN6
                elif Ninja("ActionDisp", t, 0) == 3:
                    save.Ninja[100][floor(save.Ninja[t][0])] += Ninja("door", t, 0)
                      * this._DN6
                elif Ninja("ActionDisp", t, 0) == 4:
                    for index13 in range(len(save.GetPlayersUsernames)):
                        if Ninja("PlayerUntied", index13, 0) == 0
                            and save.Ninja[floor(this._DRI)][0] == CustomLists.NinjaInfo[7][index13]:
                            save.Ninja[index13][3] += Ninja("untie", this._DRI, 0)
                              * this._DN6
                            this._DN5 = 1
                            break
                save.Ninja[t][1] -= Ninja("ActionREQ", t, 0) * this._DN6
            if save.Ninja[t][1] < -2 * Ninja("KOtime", t, 0):
                save.Ninja[t][1] = -0.5 * Ninja("KOtime", t, 0)
            if this._DN4 > 0 and Ninja("NLbonuses", 14, 0) > 0:
                this._DT2 = str(floor(100 * Ninja("ItemFindOdds", t, this._DN4)))
                this._DN4 = floor(Ninja("ItemFindOdds", t, this._DN4) + randomFloat())
                s = 0
                while s < floor(this._DN4):
                    s += 1
                    this._DN1 = Ninja("GenerateItem", this._DRI, 0)
                    if save.Ninja[100][0] == 1.5:
                        save.Ninja[100][0] = 2
                    TaskProgress(5, 5, "add", 1)
                if this._GenINFO[102] != 1 and this._UIinventory14On[56] == 0:
                    this._DL1 = []
                    if this._DN4 == 0:
                        s = save.PlayerDATABASE
                        if s[str(save.GetPlayersUsernames[t])].PersonalValuesMap.Gender == 0:
                            this._DT1 = "he"
                        else:
                            s = save.PlayerDATABASE
                            this._DT1 = if s[str(save.GetPlayersUsernames[t])].PersonalValuesMap.Gender == 1 then "she" else "they"
                        this._DL1.push(
                            save.GetPlayersUsernames[t]
                            + "_found_nothing_(" + this._DT1
                              + "_had_a_" + this._DT2
                              + "%_chance_to_find_an_item)"
                        )
                        this._DL1.push(0)
                        this._GenINFO[169] = 0
                    else:
                        if this._DN4 == 1:
                            this._DL1.push(save.GetPlayersUsernames[t]
                              + ("_found_" + this._DN4 + "_item!"))
                        else:
                            this._DL1.push(save.GetPlayersUsernames[t]
                              + ("_found_" + this._DN4 + "_items!"))
                        this._DL1.push(1)
                        this._GenINFO[169] += 1
                    if this._GenINFO[169] >= 6:
                        Reg_ach_add_status(369, 10)
                    this._GenINFO[101].push(this._DL1)
    if this._DN5 == 1:
        for index14 in range(12):
            this._DRI = index14
            i = 0
            this._GenINFO[89][floor(this._DRI)] = 0
            while i < 12:
                r = i
                i += 1
                if r < len(save.GetPlayersUsernames)
                    and this._DRI == CustomLists.NinjaInfo[7][r]
                    and save.Ninja[r][3] < CustomLists.NinjaInfo[8 = ActionDisp][r]:
                    this._GenINFO[89][floor(this._DRI)] = CustomLists.NinjaInfo[6][r]
                    break
    save.Ninja[102][2] = 0
if "g" in this._TRIGGEREDtext:
    for index15 in range(round(len(this._UIinventory14On[50]) / 2)):
        GrowImgInstREAL(
            this._UIinventory14[50][1 + 2 * index15], 100
            * max(
                0,
                floor(
                    80
                    * (
                        1
                        - save.Ninja[floor(this._GenINFO[90][index15])][3]
                        / CustomLists.NinjaInfo[8 = ActionDisp][floor(this._GenINFO[90][index15])]
                    )
                )
            ), 100, 0.6, "none"
        )
    GrowImgInstREAL(
        this._UIinventory14[41][2], 100
        * max(
            0,
            floor(
                80
                * (
                    1
                    - save.Ninja[100][floor(Ninja("FloorsUnlocked", 0, 0) - 1)]
                    / Ninja(
                        "DoorMaxHP",
                        Ninja("FloorsUnlocked", 0, 0) - 1, 0
                    )
                )
            )
        ), 100, 0.6, "none"
    )
if "h" in this._TRIGGEREDtext:
    for index16 in range(4):
        this._DN1 = 52 + index16
        if this._DN1 == 52 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index17 in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index17] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index17])
                    this._UIinventory14On[floor(this._DN1)][index17] = 0
if "j" in this._TRIGGEREDtext:
    this._UIinventory14[52] = addImgInst("NjUpg.png")
    attachImageToActor(this._UIinventory14[52], this.actor, 77, 0, 1)
    this._UIinventory14On[52] = 1
    for t in range(len(CustomLists.NinjaUpg)):
        this._UIinventory14[54][t] = addImgInst("NjUpgI" + t + ".png")
    if this._GenINFO[79][1][1] == 1:
        this._GenINFO[79][1][0].disableActorDrawing()
    if this._GenINFO[79][2][1] == 1:
        this._GenINFO[79][2][0].disableActorDrawing()
    for t in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames) - 1]
        if this._GenINFO[73][t][1] == 1 and save.Ninja[t][0] % 3 != 0:
            this._GenINFO[73][t][0].disableActorDrawing()
            this._GenINFO[73][t][2].disableActorDrawing()
if "i" in this._TRIGGEREDtext:
    this._DN1 = 53
    for r in range(len(this._UIinventory14On[floor(this._DN1)])):
        if this._UIinventory14On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory14[floor(this._DN1)][r])
            this._UIinventory14On[floor(this._DN1)][r] = 0
    this._DN1 = 54
    for r in range(len(this._UIinventory14On[floor(this._DN1)])):
        if this._UIinventory14On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory14[floor(this._DN1)][r])
            this._UIinventory14On[floor(this._DN1)][r] = 0
    this._DN1 = 55
    for r in range(len(this._UIinventory14On[floor(this._DN1)])):
        if this._UIinventory14On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory14[floor(this._DN1)][r])
            this._UIinventory14On[floor(this._DN1)][r] = 0
    for index18 in range(len(CustomLists.NinjaUpg)):
        this._DL1 = CustomLists.NinjaUpg[index18]
        if index18 > 16:
            if save.Spelunk[13][3] > round(index18 - 17):
                attachImageToActor(this._UIinventory14[54][index18], this.actor, round(this._DL1[10]), round(this._DL1[11]), 1)
                this._UIinventory14On[54][index18] = 1
        elif index18 == 13 or save.Ninja[103][floor(this._DL1[9])] >= 1:
            attachImageToActor(this._UIinventory14[53][index18], this.actor, round(this._DL1[10]), round(this._DL1[11]), 1)
            this._UIinventory14On[53][index18] = 1
            attachImageToActor(this._UIinventory14[54][index18], this.actor, round(6
              + this._DL1[10]), round(6 + this._DL1[11]), 1)
            this._UIinventory14On[54][index18] = 1
        else:
            attachImageToActor(this._UIinventory14[55][index18], this.actor, round(this._DL1[0]), round(this._DL1[1]), 1)
            this._UIinventory14On[55][index18] = 1
            AdjustImgInst("width", this._UIinventory14[55][index18], round(100
              * this._DL1[2]))
            AdjustImgInst("height", this._UIinventory14[55][index18], round(100
              * this._DL1[3]))
if "k" in this._TRIGGEREDtext:
    for index19 in range(3):
        this._DN1 = 57 + index19
        if this._DN1 == 57 or this._DN1 == 999 or this._DN1 == 999:
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index20 in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index20] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index20])
                    this._UIinventory14On[floor(this._DN1)][index20] = 0
if "l" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory14[57], this.actor, 137, 0, 1)
    this._UIinventory14On[57] = 1
if "n" in this._TRIGGEREDtext:
    this._GenINFO[110] = len(str(save.Ninja[102][9])) + 3
if "m" in this._TRIGGEREDtext:
    for index21 in range(5):
        this._DRI = floor(index21 + this._GenINFO[105])
        if this._UIinventory14On[58][index21] == 1:
            removeImage(this._UIinventory14[58][index21])
        if this._DRI < Ninja("EmporiumOptions", 0, 0):
            this._UIinventory14[58][index21] = addImgInst("NjJupg"
              + CustomLists.JadeUpg[floor(CustomLists.NinjaInfo[24][floor(this._DRI)])][3]
              + ".png")
        else:
            this._UIinventory14[58][index21] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory14[58][index21], this.actor, 206, round(46
          + 85 * index21), 1)
        this._UIinventory14On[58][index21] = 1
        if this._UIinventory14On[59][index21] == 1:
            removeImage(this._UIinventory14[59][index21])
            this._UIinventory14On[59][index21] = 0
        if str(save.Number2Letter[floor(CustomLists.NinjaInfo[24][floor(this._DRI)])]) in str(save.Ninja[102][9]):
            attachImageToActor(this._UIinventory14[59][index21], this.actor, 696, round(53
              + 85 * index21), 1)
            this._UIinventory14On[59][index21] = 1
            GrowImgInstREAL(this._UIinventory14[59][index21], 1, 1, 1, "OriginTopCentered")
            if "DONTSPIN" != this._DT3 and this._GenINFO[111][index21] < 480:
                this._GenINFO[111][index21] = 720
this._TRIGGEREDtext.indexOf("o")
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Ninja`, `Reg_ach_add_status`, `TaskProgress`, `addImgInst`, `disableActorDrawing`, `enableActorDrawing`, `getX`, `indexOf`, `push`, `setCurrentFrame`, `setY`  
**Reads:** `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyNumber5`, `DummyText3`, `Exp0`, `GetPlayersUsernames`, `Ninja`, `Number2Letter`, `PlayerDATABASE`, `Spelunk`, `UserInfo`  

### _customEvent_SummonStuff

**Tables:** `DeathNoteMobs`, `DeathNoteMobs[*]`, `DeathNoteMobs[*][*]`, `SummonEnemies[0]`, `SummonEnemies[0][*]`, `SummonUPG`, `SummonUPG[*][0]`, `SummonUPG[*][1]`, `SummonUPG[*][2]`, `SummonUPG[*][9]`, `SummonUnits[*][4]`, `SummonUnits[*][5]`

```python
if "a" in this._TRIGGEREDtext:
    this._DN1 = StringTools.replace(this._TRIGGEREDtext, "a", "")
    this._DN2 = round(146 + 111 * this._DN1)
    if this._GenINFO[115][floor(this._DN1)][4] == -1:
        this._GenINFO[115][floor(this._DN1)][0] = Summoning("UnitTypeDraw", this._DN1, 0)
        if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 5:
            this._GenINFO[115][floor(this._DN1)][0] = 0
        this._GenINFO[115][floor(this._DN1)][1] = 1
        this._GenINFO[115][floor(this._DN1)][2] = ceil(Summoning("UnitCost", this._GenINFO[115][floor(this._DN1)][0], 0))
        this._GenINFO[115][floor(this._DN1)][3] = 0
        if Summoning("SummUpgBonus", 8, 0) >= 1:
            this._GenINFO[115][floor(this._DN1)][6] = ceil(pow(randomFloat(), 2)
              * randomInt(floor(CustomLists.SummonUnits[floor(this._GenINFO[115][floor(this._DN1)][0])][4]), floor(CustomLists.SummonUnits[floor(this._GenINFO[115][floor(this._DN1)][0])][5])))
            this._GenINFO[115][floor(this._DN1)][2] = ceil(Summoning("UnitCost", this._GenINFO[115][floor(this._DN1)][0], 1))
            this._GenINFO[115][floor(this._DN1)][2] = randomFloatBetween(0.7, 0.9)
              * this._GenINFO[115][floor(this._DN1)][2]
        else:
            this._GenINFO[115][floor(this._DN1)][6] = 1
        if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 3
            or randomFloat() < min(0.15, 0.01 * Summoning("SummUpgBonus", 32, 0))
            and Summoning("SummUpgBonus", 32, 0) >= 0.1:
            this._GenINFO[115][floor(this._DN1)][1] = ceil(this._GenINFO[115][floor(this._DN1)][1]
              + 3)
            this._GenINFO[115][floor(this._DN1)][2] = 2
              * this._GenINFO[115][floor(this._DN1)][2]
        this._GenINFO[115][floor(this._DN1)][2] = ceil(this._GenINFO[115][floor(this._DN1)][2])
        this._GenINFO[115][floor(this._DN1)][1] = round(this._GenINFO[115][floor(this._DN1)][1]
          * max(1, min(2, ceil(randomFloat() + (Summoning("SummUpgBonus", 22, 0) + (Summoning("SummUpgBonus", 28, 0) + Summoning("SummUpgBonus", 48, 0))) / 100))))
        if this._UIinventory14On[67][floor(this._DN1)] == 1:
            removeImage(this._UIinventory14[67][floor(this._DN1)])
        this._UIinventory14[67][floor(this._DN1)] = addImgInst("SumCard"
          + this._GenINFO[115][floor(this._DN1)][0]
          + ".png")
        attachImageToActor(this._UIinventory14[67][floor(this._DN1)], this.actor, floor(this._DN2), 564, 1)
        this._UIinventory14On[67][floor(this._DN1)] = 1
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 364, 0.5, Easing.expoOut)
    elif this._GenINFO[115][floor(this._DN1)][4] == 0:
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 361, 0.1, Easing.linear)
    elif this._GenINFO[115][floor(this._DN1)][4] == 1:
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 356, 0.1, Easing.linear)
        setFilterForImage(
            this._UIinventory14[67][floor(this._DN1)],
            createBrightnessFilter(15)
        )
    elif this._GenINFO[115][floor(this._DN1)][4] == 2:
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 500, 0.4, Easing.quadOut)
        fadeImageTo(this._UIinventory14[67][floor(this._DN1)], 0, 0.4, Easing.linear)
    elif this._GenINFO[115][floor(this._DN1)][4] == 3:
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 364, 0.17, Easing.expoOut)
    elif this._GenINFO[115][floor(this._DN1)][4] == 4:
        moveImageTo(this._UIinventory14[67][floor(this._DN1)], this._DN2, 368, 0.17, Easing.expoOut)
        this._UIinventory14[67][floor(this._DN1)].set_alpha(0.5)
    if this._GenINFO[115][floor(this._DN1)][5] == 1:
        clearFiltersForImage(this._UIinventory14[67][floor(this._DN1)])
    if this._GenINFO[115][floor(this._DN1)][5] == 4:
        this._UIinventory14[67][floor(this._DN1)].set_alpha(1)
    this._GenINFO[115][floor(this._DN1)][5] = this._GenINFO[115][floor(this._DN1)][4]
this._TRIGGEREDtext.indexOf("b")
if "c" in this._TRIGGEREDtext:
    for r in range(len(this._GenINFO[120])):
        removeImage(this._GenINFO[120][r][4])
    for r in range(len(this._GenINFO[121])):
        removeImage(this._GenINFO[121][r][4])
    this._GenINFO[120] = []
    this._GenINFO[121] = []
if "d" in this._TRIGGEREDtext:
    if this._GenINFO[114] == 2:
        save.Summon[3][0] = round(save.Summon[3][0] - -1)
        if CustomLists.SummonEnemies[0][floor(this._GenINFO[132])] not in save.Summon[1]:
            save.Summon[1].push(CustomLists.SummonEnemies[0][floor(this._GenINFO[132])])
        if this._GenINFO[146] == 9:
            save.OptionsListAccount[319] = round(this._GenINFO[174] + 1)
        if this._GenINFO[146] == 11:
            temp = save.KRbest
            r = "SummzTrz" + Thingies("SumStoneType", 0, 0)
            temp[r] = this._GenINFO[180] + 1
        runLater(1500, this.actor) given i:
            for a in range(len(this._GenINFO[120])):
                fadeImageTo(this._GenINFO[120][a][4], 0, 0.5, Easing.linear)
            for a in range(len(this._GenINFO[121])):
                fadeImageTo(this._GenINFO[121][a][4], 0, 0.5, Easing.linear)
            runLater(400, this.actor):
                if this._UIinventory14On[80][1] == 0:
                    this._UIinventory14[80][1] = addImgInst("SumChestS.png")
                    attachImageToActor(this._UIinventory14[80][1], this.actor, 378, 189, 1)
                    this._UIinventory14On[80][1] = 1
                    GrowImgInstREAL(this._UIinventory14[80][1], 1, 1, 1, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory14[80][1], 0)
                    AdjustImgInst("height", this._UIinventory14[80][1], 0)
                    GrowImgInstREAL(this._UIinventory14[80][1], 100, 100, 2, "Normal Out")
                    if this._GenINFO[146] == 9:
                        this._UIinventory14[80][0] = addImgInst("SumChestB.png")
                        attachImageToActor(this._UIinventory14[80][0], this.actor, 416, 15, 1)
                    else:
                        this._UIinventory14[80][0] = addImgInst("SumChestA.png")
                        attachImageToActor(this._UIinventory14[80][0], this.actor, 420, 25, 1)
                    this._UIinventory14On[80][0] = 1
                    GrowImgInstREAL(this._UIinventory14[80][0], 1, 1, 1, "OriginCentered")
                    if this._GenINFO[146] == 9:
                        moveImageTo(this._UIinventory14[80][0], 416, 115, 2, Easing.quadOut)
                    else:
                        moveImageTo(this._UIinventory14[80][0], 420, 125, 2, Easing.quadOut)
                    this._UIinventory14[80][0].set_alpha(0)
                    fadeImageTo(this._UIinventory14[80][0], 1, 2, Easing.linear)
                    runLater(3200, this.actor):
                        if this._GenINFO[114] == 2:
                            this._GenINFO[114] = 2.1
    else:
        runLater(2450, this.actor) given i:
            for a in range(len(this._GenINFO[120])):
                fadeImageTo(this._GenINFO[120][a][4], 0, 1, Easing.linear)
            for a in range(len(this._GenINFO[121])):
                fadeImageTo(this._GenINFO[121][a][4], 0, 1, Easing.linear)
        runLater(3500, this.actor) given t:
            for n in range(len(this._GenINFO[120])):
                removeImage(this._GenINFO[120][n][4])
            for n in range(len(this._GenINFO[121])):
                removeImage(this._GenINFO[121][n][4])
            for n in range(len(this._GenINFO[131])):
                if this._GenINFO[131][n][0] == 2:
                    this._DRI = n
                    for index in range(len(this._GenINFO[131][floor(this._DRI)][2])):
                        removeImage(this._GenINFO[131][floor(this._DRI)][2][index])
                elif this._GenINFO[131][n][0] != 1:
                    removeImage(this._GenINFO[131][n][2])
            this._GenINFO[131] = []
            this._GenINFO[120] = []
            this._GenINFO[121] = []
            this._GenINFO[114] = -1
            this._GenINFO[117] = Summoning("ManaStart", -1, 0)
            this._GenINFO[118] = 0
            this._GenINFO[119] = 0
            this._GenINFO[122] = 0
            this._GenINFO[123] = this._GenINFO[124]
            this._GenINFO[125] = this._GenINFO[126]
            this._GenINFO[127] = this._GenINFO[128]
            this._GenINFO[129] = 0
            this._GenINFO[130] = 0
            this._GenINFO[162] = 0
            this._GenINFO[163] = 0
            this._GenINFO[164] = 0
            if save.CurrentMap == 216:
                save.MenuType2 = 0
                this._GenINFO[114] = -1
                while save.Holes[7][13] < floor(getLOG(Holes("GambitPts", 777, 0))):
                    save.Holes[7][13] = round(save.Holes[7][13] + 1)
                    save.DummyNumber = Holes("createOpal", randomInt(250, 650), 120)
if "z" in this._TRIGGEREDtext:
    this._DL1 = str(this._GenINFO[133]).split(",")
    for index2 in range(8):
        if this._GenINFO[135][index2] == 0
            and Summoning("SummRockUnlocked", index2, 0) == 1:
            attachImageToActor(
                this._GenINFO[134][index2],
                save.OriginPixelActor[6], floor(175
                  + this._DL1[2 * index2]), floor(686
                  + this._DL1[2 * index2 + 1]), 1
            )
            this._GenINFO[135][index2] = 1
if "f" in this._TRIGGEREDtext:
    for r in range(8):
        this._DN1 = 69 + r
        if this._DN1 in (69, 73, 75, 76, 999):
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index3 in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index3] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index3])
                    this._UIinventory14On[floor(this._DN1)][index3] = 0
    this._DN1 = 95
    for r in range(len(this._UIinventory14On[floor(this._DN1)])):
        if this._UIinventory14On[floor(this._DN1)][r] == 1:
            removeImage(this._UIinventory14[floor(this._DN1)][r])
            this._UIinventory14On[floor(this._DN1)][r] = 0
if "e" in this._TRIGGEREDtext:
    this._DT1 = "433,217;399,239;474,232;408,276;494,267;432,312;473,303;0,0;"
    if Spelunk("DoWeHaveLoreN1", 4, 0) == 1:
        this._DT1 = "434,210;392,220;472,229;378,258;492,264;397,290;468,295;429,305"
    for r in range(8):
        if Summoning("SummRockUnlocked", r, 0) == 1
            and this._UIinventory14On[95][r] == 0:
            attachImageToActor(this._UIinventory14[95][r], this.actor, round(str(this._DT1.split(";")[r]).split(",")[0]), round(str(this._DT1.split(";")[r]).split(",")[1]), 1)
            this._UIinventory14On[95][r] = 1
    for r in range(len(CustomLists.SummonUPG)):
        if this._UIinventory14On[70][r] == 0:
            this._DN1 = 0
            if CustomLists.SummonUPG[r][9] == -1
                or r == 71
                and Spelunk("DoWeHaveLoreN1", 4, 0) == 1
                or save.Summon[0][floor(CustomLists.SummonUPG[r][9])] >= 1:
                this._DN1 = 1
            if this._DN1 == 1:
                this._DN1 = CustomLists.SummonUPG[r][0]
                this._DN2 = CustomLists.SummonUPG[r][1]
                this._UIinventory14[70][r] = addImgInst("SumUpgBr"
                  + CustomLists.SummonUPG[r][2]
                  + ".png")
                attachImageToActor(this._UIinventory14[70][r], this.actor, round(this._DN1), round(this._DN2), 1)
                this._UIinventory14On[70][r] = 1
                this._UIinventory14[71][r] = addImgInst("SumUpgIc" + r + ".png")
                attachImageToActor(this._UIinventory14[71][r], this.actor, round(this._DN1), round(this._DN2), 1)
                this._UIinventory14On[71][r] = 1
if "g" in this._TRIGGEREDtext:
    for index4 in range(len(this._UIinventory14On[74])):
        if this._UIinventory14On[74][index4] == 1:
            removeImage(this._UIinventory14[74][index4])
            this._UIinventory14On[74][index4] = 0
    this._UIinventory14[74] = []
    this._UIinventory14On[74] = []
    this._GenINFO[190] = 0
if "h" in this._TRIGGEREDtext:
    this._DN2 = 73
    if this._UIinventory14On[floor(this._DN2)] == 1:
        removeImage(this._UIinventory14[floor(this._DN2)])
        this._UIinventory14On[floor(this._DN2)] = 0
    this._DN2 = 74
    this._DN2 = 75
    if this._UIinventory14On[floor(this._DN2)] == 1:
        removeImage(this._UIinventory14[floor(this._DN2)])
        this._UIinventory14On[floor(this._DN2)] = 0
    this._DN2 = 76
    if this._UIinventory14On[floor(this._DN2)] == 1:
        removeImage(this._UIinventory14[floor(this._DN2)])
        this._UIinventory14On[floor(this._DN2)] = 0
    if this._GenINFO[136] != -1:
        this._DN1 = CustomLists.SummonUPG[floor(this._GenINFO[136])][0] + 48
        this._DN2 = CustomLists.SummonUPG[floor(this._GenINFO[136])][1] - 50
        if this._DN1 > 495:
            this._DN1 -= 400
        this._UIinventory14[73] = addImgInst("SumUpgSel.png")
        attachImageToActor(this._UIinventory14[73], this.actor, floor(this._DN1), floor(max(60, min(this._DN2, 307))), 1)
        this._UIinventory14On[73] = 1
        this._UIinventory14[76] = addImgInst("SumUpgBt"
          + CustomLists.SummonUPG[floor(this._GenINFO[136])][2]
          + ".png")
        attachImageToActor(this._UIinventory14[76], this.actor, floor(this._DN1
          + 19), floor(max(60, min(this._DN2, 307))
          + 11), 1)
        this._UIinventory14On[76] = 1
        this._UIinventory14[75] = addImgInst("SumUpgIc" + this._GenINFO[136] + ".png")
        attachImageToActor(this._UIinventory14[75], this.actor, floor(this._DN1
          + 24), floor(max(60, min(this._DN2, 307))
          + 19), 1)
        this._UIinventory14On[75] = 1
if "y" in this._TRIGGEREDtext:
    for index5 in range(8):
        if Summoning("SummRockUnlocked", index5, 0) == 1:
            save.Summon[2][index5] += Summoning("SummRockEssGen", index5, 0)
              * (this._GenINFO[140] / 3600)
    save.Summon[3][1] += this._GenINFO[140]
    this._GenINFO[140] = 0
if "x" in this._TRIGGEREDtext:
    this._GenINFO[143][0] = 0
    this._GenINFO[143][1] = 0
    this._GenINFO[143][2] = 0
    this._GenINFO[143][3] = 0
    this._GenINFO[143][4] = 0
    this._GenINFO[143][5] = 0
    this._GenINFO[143][6] = 0
    this._GenINFO[143][7] = 0
    this._GenINFO[143][8] = 0
    for index6 in range(len(save.Summon[1])):
        this._DRI = index6
        if str(save.Summon[1][floor(this._DRI)]).startswith("Pet"):
            this._GenINFO[143][0] += 1
        else:
            for index7 in range(len(CustomLists.DeathNoteMobs)):
                if save.Summon[1][floor(this._DRI)] in CustomLists.DeathNoteMobs[index7]:
                    this._GenINFO[143][index7 + 1] += 1
    this._DN1 = 0
    this._DN1 = round(this._DN1 + this._GenINFO[143][0])
    this._DN1 = round(this._DN1 + this._GenINFO[143][1])
    this._DN1 = round(this._DN1 + this._GenINFO[143][2])
    this._DN1 = round(this._DN1 + this._GenINFO[143][3])
    this._DN1 = round(this._DN1 + this._GenINFO[143][4])
    this._DN1 = round(this._DN1 + this._GenINFO[143][5])
    this._DN1 = round(this._DN1 + this._GenINFO[143][6])
    this._DN1 = round(this._DN1 + this._GenINFO[143][7])
    this._DN1 = round(this._DN1 + this._GenINFO[143][8])
    this._DN1 = round(this._DN1 + save.OptionsListAccount[319])
    this._GenINFO[143][9] = this._DN1
if "w" in this._TRIGGEREDtext:
    for r in range(len(this._GenINFO[150])):
        removeImage(this._GenINFO[150][r])
    this._GenINFO[150] = []
    this._DN2 = this._GenINFO[143][9]
    while this._DN2 >= 100:
        this._DN2 -= 100
        this._GenINFO[150].push(addImgInst("SumT3.png"))
    while this._DN2 >= 25:
        this._DN2 -= 25
        this._GenINFO[150].push(addImgInst("SumT2.png"))
    while this._DN2 >= 5:
        this._DN2 -= 5
        this._GenINFO[150].push(addImgInst("SumT1.png"))
    while this._DN2 >= 1:
        this._DN2 -= 1
        this._GenINFO[150].push(addImgInst("SumT0.png"))
    for r in range(len(this._GenINFO[150])):
        if len(this._GenINFO[150]) > 7:
            attachImageToActor(
                this._GenINFO[150][r],
                save.OriginPixelActor[6], round(521
                  + 12 * r - 6 * len(this._GenINFO[150])),
                floor(747 + 5 * Trigg("sin", 0.05 * r, 1)), 1
            )
        else:
            attachImageToActor(
                this._GenINFO[150][r],
                save.OriginPixelActor[6], round(521
                  + 15 * r - 7.5 * len(this._GenINFO[150])),
                floor(747 + 5 * Trigg("sin", 0.05 * r, 1)), 1
            )
    this._GenINFO[149] = this._GenINFO[143][9]
if "v" in this._TRIGGEREDtext:
    this._GenINFO[153] = []
    for r in range(floor(save.GemItemsPurchased[137])):
        this._GenINFO[153].push("Z" + r)
        if "Z" + r not in this._GenINFO[152]:
            this._DT1 = "Z" + r
            temp = this._GenINFO[152]
            r = this._DT1
            temp[r] = []
            this._GenINFO[152][this._DT1].push(addImgInst("SumFamA.png"))
            this._GenINFO[152][this._DT1].push(randomInt(-1, 1))
            if this._GenINFO[152][this._DT1][1] == -1:
                this._GenINFO[152][this._DT1].push(-1)
            else:
                this._GenINFO[152][this._DT1].push(1)
            this._GenINFO[152][this._DT1].push(randomInt(150, 550))
            attachImageToActor(
                this._GenINFO[152][this._DT1][0],
                save.OriginPixelActor[6], floor(this._GenINFO[152][this._DT1][3]),
                round(861 - this._GenINFO[152][this._DT1][0].get_height()
                  / Engine.SCALE), 1
            )
            if randomInt(1, 3) == 1:
                setOrderForImage(
                    this._GenINFO[152][this._DT1][0],
                    getOrderForImage(this._GenINFO[152][str(this._GenINFO[153][0])][0])
                      + 1
                )
            GrowImgInstREAL(this._GenINFO[152][this._DT1][0], 1, 1, 1, "OriginBotCenter")
    for r in range(len(save.Summon[4])):
        this._DRI = r
        for index8 in range(floor(save.Summon[4][floor(this._DRI)])):
            this._GenINFO[153].push(save.Number2Letter[floor(this._DRI)] + str(index8))
    for r in range(len(this._GenINFO[153])):
        this._DT1 = str(this._GenINFO[153][r])
        if this._DT1 not in this._GenINFO[152]:
            temp = this._GenINFO[152]
            r = this._DT1
            temp[r] = []
            this._GenINFO[152][this._DT1].push(addImgInst("SumFam"
              + save.Number2Letter.indexOf(this._DT1.charAt(0))
              + ".png"))
            if save.QuestComplete.Sussy_Gene3 == 0
                and save.Number2Letter.indexOf(this._DT1.charAt(0)) == 4:
                save.QuestStatus.Sussy_Gene3[0] = 1
            this._GenINFO[152][this._DT1].push(randomInt(-1, 1))
            if this._GenINFO[152][this._DT1][1] == -1:
                this._GenINFO[152][this._DT1].push(-1)
            else:
                this._GenINFO[152][this._DT1].push(1)
            this._GenINFO[152][this._DT1].push(randomInt(150, 550))
            attachImageToActor(
                this._GenINFO[152][this._DT1][0],
                save.OriginPixelActor[6], floor(this._GenINFO[152][this._DT1][3]),
                round(861 - this._GenINFO[152][this._DT1][0].get_height()
                  / Engine.SCALE), 1
            )
            if randomInt(1, 3) == 1:
                setOrderForImage(
                    this._GenINFO[152][this._DT1][0],
                    getOrderForImage(this._GenINFO[152][str(this._GenINFO[153][0])][0])
                      + 1
                )
            GrowImgInstREAL(this._GenINFO[152][this._DT1][0], 1, 1, 1, "OriginBotCenter")
    this._DL1 = Utils.mapToList(this._GenINFO[152], "keys")
    for r in range(len(this._DL1)):
        this._DN1 = len(this._DL1) - (r + 1)
        if this._DL1[floor(this._DN1)] not in this._GenINFO[153]:
            removeImage(this._GenINFO[152][str(this._DL1[floor(this._DN1)])][0])
            r = str(this._DL1[floor(this._DN1)])
            if r in this._GenINFO[152]:
                delete_[r]
if "i" in this._TRIGGEREDtext:
    this._DL1 = Utils.mapToList(this._GenINFO[152], "keys")
    for r in range(len(this._DL1)):
        this._DRI2 = r
        if "Z" not in str(this._DL1[r]):
            this._DN4 = save.Number2Letter.indexOf(str(this._DL1[r]).charAt(0))
            this._DN5 = this._GenINFO[154][2] / 3600 * 10
            o = floor(this._DN4)
            for index9 in range(o):
                this._DN5 *= 4 + index9
            this._DN3 = this._DN5 *= Summoning("SummEXPgain", 0, 0)
            r = 0
            while r < 150 and (r++, this._DN3 > 0):
                for index10 in range(80):
                    this._DN2 = index10 + 1
                    if not not (this._DN3 < 10 * pow(10, index10 + 1)):
                        break
                if (this._DN3 -= pow(10, this._DN2)) < 0.05 * this._DN5:
                    this._DN3 = 0
                this._DL2 = []
                this._DL2.push(addImgInst("SumExp.png"))
                this._DL2.push(0)
                attachImageToActor(
                    this._DL2[0],
                    save.OriginPixelActor[6],
                    floor(this._GenINFO[152][str(this._DL1[floor(this._DRI2)])][0].get_x()
                      / Engine.SCALE),
                    floor(
                        this._GenINFO[152][str(this._DL1[floor(this._DRI2)])][0].get_y()
                          / Engine.SCALE
                        - this._GenINFO[152][str(this._DL1[floor(this._DRI2)])][0].get_height()
                          / Engine.SCALE
                    ), 1
                )
                GrowImgInstREAL(this._DL2[0], 1, 1, 1, "OriginCentered")
                this._DL2[0].set_alpha(0)
                fadeImageTo(this._DL2[0], 1, 0.6, Easing.linear)
                GrowImgInstREAL(this._DL2[0], 100
                  * this._DN2, 100 * this._DN2, 1.1, "Strong Out")
                moveImageBy(this._DL2[0], randomInt(-40, 40)
                  * (1 + this._DN2 / 2), randomInt(-10, -40)
                  * (1 + this._DN2 / 2), 3.2, Easing.quadOut)
                this._GenINFO[155].push(this._DL2)
            giveEXP(18, this._DN5)
if "j" in this._TRIGGEREDtext:
    this._GenINFO[174] = save.OptionsListAccount[319]
    for index11 in range(4):
        if Summoning("EndlessModifierID", 2, 99) == 1:
            this._GenINFO[123 + index11] = 1
        elif Summoning("EndlessModifierID", 4, 99) == 1:
            this._GenINFO[123 + index11] = round(2
              * (5 + pow(3 * this._GenINFO[146], 1)
              + 15 * floor(this._GenINFO[146] / 5)))
        elif Summoning("EndlessModifierID", 8, 99) == 1:
            this._GenINFO[123 + index11] = round(10
              * (5 + pow(3 * this._GenINFO[146], 1)
              + 15 * floor(this._GenINFO[146] / 5)))
        elif Summoning("EndlessModifierID", 7, 99) == 1 and index11 >= 2:
            this._GenINFO[123 + index11] = 3
        elif Summoning("EndlessModifierID", 6, 99) == 1 and index11 >= 2:
            this._GenINFO[123 + index11] = round(13
              * (5 + pow(3 * this._GenINFO[146], 1)
              + 15 * floor(this._GenINFO[146] / 5)))
        else:
            this._GenINFO[123 + index11] = round(5
              + pow(3 * this._GenINFO[146], 1)
              + 15 * floor(this._GenINFO[146] / 5))
            if this._GenINFO[146] == 7:
                this._GenINFO[123 + index11] = 100
    if save.CurrentMap == 216:
        this._GenINFO[123] = 50
        this._GenINFO[124] = 50
        this._GenINFO[125] = 999999999
        this._GenINFO[126] = 999999999
    if Summoning("EndlessModifierID", 10, 99) == 1:
        this._GenINFO[116] = 7
    else:
        this._GenINFO[116] = round(3
          + (Summoning("SummUpgBonus", 25, 0) + Summoning("SummUpgBonus", 34, 0)))
    this._GenINFO[175] = 0
    if Summoning("EndlessModifierID", 3, 99) == 1:
        this._GenINFO[175] = 15
    this._GenINFO[179] = 0
    this._GenINFO[127] = 250 - 50 * this._GenINFO[146]
    this._GenINFO[162] = 0
    this._GenINFO[163] = 0
    this._GenINFO[164] = 0
    this._GenINFO[166] = 0
    this._GenINFO[132] = if this._GenINFO[146] == 0
        then CustomLists.SummonEnemies[0].indexOf("Pet1")
          + this._GenINFO[143][0] else if this._GenINFO[146] == 9
        then round(CustomLists.SummonEnemies[0].indexOf("rift1")
          + min(4, floor(save.OptionsListAccount[319]
          / 20))) else if this._GenINFO[146] == 10
        then round(CustomLists.SummonEnemies[0].indexOf("Crystal1")
          + save.PixelHelperActor[25].ActorEvents_670._GenINFO[188]) else if this._GenINFO[146] == 11
        then round(
            CustomLists.SummonEnemies[0].indexOf("babaMummy")
            + Thingies("SumStoneType", 0, 0)
        )
        else CustomLists.SummonEnemies[0].indexOf(CustomLists.DeathNoteMobs[floor(this._GenINFO[146]
          - 1)][floor(this._GenINFO[143][floor(this._GenINFO[146])])])
    this._GenINFO[144][0] = max(2, min(4, 4 - floor(this._GenINFO[146] / 2)))
    this._GenINFO[144][1] = max(1, min(4, 4 - floor((this._GenINFO[146] + 1) / 2)))
    if this._GenINFO[146] == 9 and save.OptionsListAccount[319] % 7 == 5:
        this._GenINFO[144][0] = 4
        this._GenINFO[144][1] = 4
    if this._GenINFO[146] == 9 and save.OptionsListAccount[319] % 7 == 2:
        this._GenINFO[144][0] = 2
        this._GenINFO[144][1] = 2
    if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 4:
        this._GenINFO[144][0] = 4
        this._GenINFO[144][1] = 4
    elif save.CurrentMap == 216:
        this._GenINFO[144][0] = 2
        this._GenINFO[144][1] = 1
    elif this._GenINFO[146] == 11:
        this._GenINFO[144][0] = 3
        this._GenINFO[144][1] = 2
    this._GenINFO[128] = 600
        / (
            1 + 2
            * Summoning("OpponentDifficulty", 0, 0)
            / (Summoning("OpponentDifficulty", 0, 0) + 40)
        )
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Holes`, `Spelunk`, `Summoning`, `Thingies`, `Trigg`, `addImgInst`, `charAt`, `getLOG`, `get_height`, `get_x`, `get_y`, `giveEXP`, `indexOf`, `push`, `set_alpha`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber`, `GemItemsPurchased`, `Holes`, `KRbest`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `Summon`  

### _customEvent_SummonUPGq

**Tables:** `SummonUPG[*][10]`, `SummonUPG[*][2]`, `SummonUPG[*][8]`

```python
SummonUPG_entry = floor(CustomLists.SummonUPG[floor(this._GenINFO[136])][2])
if IsXYmouseWithinBounds(this._UIinventory14[73].get_x() / Engine.SCALE, this._UIinventory14[73].get_x() / Engine.SCALE + 346, this._UIinventory14[73].get_y() / Engine.SCALE, this._UIinventory14[73].get_y() / Engine.SCALE + 155) == 1:
    if IsXYmouseWithinBounds(this._UIinventory14[73].get_x() / Engine.SCALE + 308, this._UIinventory14[73].get_x() / Engine.SCALE + 346, this._UIinventory14[73].get_y() / Engine.SCALE, this._UIinventory14[73].get_y() / Engine.SCALE + 28) == 1
        and CustomLists.SummonUPG[floor(this._GenINFO[136])][10] == 1
        and Holes("Gambit_SummoningDoublersLeft", 0, 0) >= 1
        and -1 in save.Holes[28]
        and this._GenINFO[136] not in save.Holes[28]:
        save.Holes[28][save.Holes[28].indexOf(-1)] = this._GenINFO[136]
    if IsXYmouseWithinBounds(this._UIinventory14[73].get_x() / Engine.SCALE + 239, this._UIinventory14[73].get_x() / Engine.SCALE + 346, this._UIinventory14[73].get_y() / Engine.SCALE + 38, this._UIinventory14[73].get_y() / Engine.SCALE + 70) == 1
        and save.Summon[2][SummonUPG_entry] >= Summoning("UpgCost", this._GenINFO[136], 0)
        and save.Summon[0][floor(this._GenINFO[136])] < CustomLists.SummonUPG[floor(this._GenINFO[136])][8]:
        save.Summon[2][SummonUPG_entry] -= Summoning("UpgCost", this._GenINFO[136], 0)
        save.Summon[0][floor(this._GenINFO[136])] = round(save.Summon[0][floor(this._GenINFO[136])]
          + 1)
        if save.QuestComplete.Lafu_Shi6 == 0:
            save.QuestStatus.Lafu_Shi6[0] += 1
        if round(save.Summon[0][floor(this._GenINFO[136])]) == 1:
            this._TRIGGEREDtext = "ehz"
            this._customEvent_SummonStuff()
        if this._GenINFO[136] == 2:
            if randomFloat() < min(0.8, Thingies("LegendPTS_bonus", 4, 0) / 100):
                save.Summon[0][floor(this._GenINFO[136])] = round(max(0, save.Summon[0][floor(this._GenINFO[136])]
                  + -1))
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 1
                save.DummyText = str(DialogueETC("Info", "FREE_FAMILIAR!", getScreenX()
                  + 280, getScreenY() + -20))
            this._DN2 = 0
            if Summoning("SummUpgBonus", 39, 0) > 0.5:
                if randomFloat() < 0.125 * (1 + Summoning("SummUpgBonus", 39, 0) / 100):
                    this._DN2 = 1
                elif randomFloat() < 0.02 * (1 + Summoning("SummUpgBonus", 39, 0) / 100):
                    this._DN2 = 2
            save.Summon[4][floor(this._DN2)] = min(30, round(save.Summon[4][floor(this._DN2)]
              + 1))
            if randomFloat() < getbonus2(2, 596, -1) / 100:
                save.Summon[4][floor(this._DN2)] = min(30, round(save.Summon[4][floor(this._DN2)]
                  + 1))
            if Summoning("SummUpgBonus", 6, 0) > 0:
                for index in range(7):
                    if save.Summon[4][index] >= 3 + index:
                        save.Summon[4][index] = round(save.Summon[4][index]
                          - (3 + index))
                        save.Summon[4][index + 1] = round(save.Summon[4][index + 1] + 1)
            this._TRIGGEREDtext = "v"
            this._customEvent_SummonStuff()
        this._DN5 = 0
        for t in range(len(save.Summon[0])):
            this._DN5 += save.Summon[0][t]
        cache.DNSM.CalcTalentMAP[595] = this._DN5
        this._GenINFO[170] = floor(this._DN5 / 100)
    this._DN1 = 1
```

**Uses:** `DialogueETC`, `Holes`, `IsXYmouseWithinBounds`, `Summoning`, `Thingies`, `_customEvent_SummonStuff`, `get_x`, `get_y`, `getbonus2`, `indexOf`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber`, `DummyText`, `DummyText3`, `Holes`, `QuestComplete`, `QuestStatus`, `Summon`  

### _customEvent_SummonUnitq

**Tables:** `SummonUnits[*][0]`, `SummonUnits[*][2]`

```python
SummonUnits_entry = CustomLists.SummonUnits[floor(this._DL1[0])][0]
this._DN4 = 0
this._DN3 = 0
for n in range(floor(this._GenINFO[116])):
    if this._GenINFO[115][n][4] == 1:
        this._DN4 += this._GenINFO[115][n][1]
for n in range(floor(this._GenINFO[116])):
    this._DRI = n
    if this._GenINFO[115][floor(this._DRI)][4] == 1:
        this._GenINFO[164] += 1
        this._GenINFO[115][floor(this._DRI)][6] -= 1
        if this._GenINFO[115][floor(this._DRI)][6] <= 0:
            this._GenINFO[115][floor(this._DRI)][4] = 2
        if Summoning("SummUpgBonus", 76, 0) > 0.1
            and this._GenINFO[117] >= 100 * this._GenINFO[115][floor(this._DRI)][2]:
            this._GenINFO[185] += 1
        this._GenINFO[117] -= this._GenINFO[115][floor(this._DRI)][2]
        this._DN5 = this._GenINFO[115][floor(this._DRI)][1]
        for index in range(floor(this._DN5)):
            this._DL1 = []
            this._DL1.push(this._GenINFO[115][floor(this._DRI)][0])
            if this._DL1[0] == 3:
                this._GenINFO[167][1] += 1
                if save.QuestComplete.Sussy_Gene1 == 0 and this._GenINFO[167][1] >= 5:
                    save.QuestStatus.Sussy_Gene1[1] = 1
            if save.QuestComplete.Sussy_Gene1 == 0 and this._DL1[0] == 0:
                save.QuestStatus.Sussy_Gene1[2] += 1
            if save.QuestComplete.Sussy_Gene2 == 0
                and this._DL1[0] == 4
                and this._DN5 >= 8:
                save.QuestStatus.Sussy_Gene2[2] = 1
            if this._DL1[0] == 0:
                this._GenINFO[167][7] = 0
            else:
                this._GenINFO[167][7] += 1
                if save.QuestComplete.Sussy_Gene3 == 0 and this._GenINFO[167][7] >= 7:
                    save.QuestStatus.Sussy_Gene3[1] = 1
            this._DL1.push(Summoning("UnitHP", this._DL1[0], 0))
            this._DL1.push(Summoning("UnitDMG", this._DL1[0], 0))
            this._DL1.push(Summoning("UnitSpd", this._DL1[0], 0))
            this._DL1.push(addImgInst("SummMob" + this._DL1[0] + ".png"))
            this._DL1.push(
                min(83, getMouseX()) + 25
                * Math.sin(this._DN3 / (this._DN4 - 6 * floor((this._DN4 - 1) / 6))
                  * 6.283185307179401) * ceil(this._DN3
                  / 6)
            )
            this._DL1.push(
                getMouseY() + 25
                * Math.cos(this._DN3 / (this._DN4 - 6 * floor((this._DN4 - 1) / 6))
                  * 6.283185307179401) * ceil(this._DN3
                  / 6)
            )
            this._DL1.push(CustomLists.SummonUnits[floor(this._DL1[0])][2])
            this._DL1.push(0)
            this._DL1.push(randomInt(1, 10))
            this._DL1.push(0)
            this._DL1[5] = min(85, max(27 + this._DL1[7], this._DL1[5]))
            this._DL1[6] = max(25 + 29
              * this._GenINFO[144][0] + SummonUnits_entry
              / 2, min(338 - 29 * this._GenINFO[144][1]
              - SummonUnits_entry / 2, this._DL1[6]))
            if this._DL1[0] == 5:
                this._DL1[1] *= (1 + Summoning("SummUpgBonus", 26, 0) / 100)
            if this._DL1[0] == 1:
                this._DL1[2] *= (1 + Summoning("SummUpgBonus", 45, 0) / 100)
            if this._DL1[0] == 6:
                this._DL1[1] *= (1 + Summoning("SummUpgBonus", 69, 0) / 100)
            attachImageToActor(this._DL1[4], this.actor, floor(this._DL1[5]
              - this._DL1[7]), floor(this._DL1[6]
              - SummonUnits_entry / 2), 1)
            GrowImgInstREAL(this._DL1[4], 1, 1, 1, "OriginBotCenter")
            this._GenINFO[120].push(this._DL1)
            if index == 0:
                for index2 in range(len(this._GenINFO[121])):
                    if this._GenINFO[121][index2][1] > 0.05
                        and DistanceEqn(getMouseX(), getMouseY(), this._GenINFO[121][index2][5], this._GenINFO[121][index2][6]) < 100:
                        this._GenINFO[121][index2][1] -= Summoning("SpikePlacementDMG", 0, 0)
                        if Summoning("SummUpgBonus", 15, 0) > 0
                            and save.OptionsListAccount[321] == 0:
                            this._DL3 = []
                            this._DL3.push(2)
                            this._DL3.push(5)
                            this._DL3.push([])
                            if Summoning("SpikePlacementDMG", 0, 0) > 1000000:
                                for index3 in range(len((floor(Summoning("SpikePlacementDMG", 0, 0) / 1000000) + "M"))):
                                    this._DL3[2].push(addImgInst((floor(Summoning("SpikePlacementDMG", 0, 0) / 1000000)
                                      + "M").charAt(index3)
                                      + "_s.png"))
                            else:
                                for index4 in range(len(str(round(Summoning("SpikePlacementDMG", 0, 0))))):
                                    this._DL3[2].push(addImgInst(str(round(Summoning("SpikePlacementDMG", 0, 0))).charAt(index4)
                                      + "_s.png"))
                            this._GenINFO[131].push(this._DL3)
                            this._DRI2 = index2
                            for index5 in range(len(this._DL3[2])):
                                attachImageToActor(this._DL3[2][index5], this.actor, round(7
                                  * index5 - 3.5 * len(this._DL3[2])
                                  + this._GenINFO[121][floor(this._DRI2)][5]), floor(this._GenINFO[121][floor(this._DRI2)][6]
                                  - (7 + this._GenINFO[121][floor(this._DRI2)][7])), 1)
                                fadeImageTo(this._DL3[2][index5], 0, 1.4, Easing.expoIn)
                                moveImageBy(this._DL3[2][index5], 0, -17, 2.15, Easing.elasticOut)
            this._DN3 += 1
        break
this._DN1 = 0
for n in range(floor(this._GenINFO[116])):
    this._DRI = n
    if this._GenINFO[115][floor(this._DRI)][4] == 1:
        this._DRI = n
        if (this._DN1 += this._GenINFO[115][floor(this._DRI)][2]) > this._GenINFO[117]:
            this._GenINFO[115][floor(this._DRI)][4] = 3
```

**Uses:** `DistanceEqn`, `GrowImgInstREAL`, `Summoning`, `addImgInst`, `charAt`, `push`  
**Reads:** `CustomLists`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`  

### _customEvent_dreamStuffs

**Tables:** `MapDetails[*][0][0]`, `RANDOlist[95][*]`, `RANDOlist[96][*]`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(7):
        this._DN1 = 20 + index
        if this._DN1 == 22 or this._DN1 == 23 or this._DN1 == 25:
            if this._UIinventory14On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory14[floor(this._DN1)])
                this._UIinventory14On[floor(this._DN1)] = 0
        else:
            for index2 in range(len(this._UIinventory14On[floor(this._DN1)])):
                if this._UIinventory14On[floor(this._DN1)][index2] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)][index2])
                    this._UIinventory14On[floor(this._DN1)][index2] = 0
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory14[25], this.actor, 766, 186, 1)
    this._UIinventory14On[25] = 1
    for t in range(5):
        if Dreamstuff("CloudsOwned", 0) > t:
            if Dreamstuff("CloudsTask", t) >= 36:
                this._UIinventory14[20][t] = addImgInst("Dream_Cloud2.png")
            else:
                this._UIinventory14[20][t] = addImgInst("Dream_Cloud.png")
            attachImageToActor(
                this._UIinventory14[20][t], this.actor,
                round(Dreamstuff("CloudX", t)),
                round(Dreamstuff("CloudY", t)), 1
            )
            this._UIinventory14On[20][t] = 1
    for t in range(len(this._UIinventory14On[21])):
        attachImageToActor(
            this._UIinventory14[21][t], this.actor,
            round(CustomLists.RANDOlist[95][t] + -9),
            round(CustomLists.RANDOlist[96][t] + -9), 1
        )
        this._UIinventory14On[21][t] = 1
    attachImageToActor(this._UIinventory14[22], this.actor, 65, 257, 1)
    this._UIinventory14On[22] = 1
    attachImageToActor(this._UIinventory14[23], this.actor, 754, 260, 1)
    this._UIinventory14On[23] = 1
    AdjustImgInst(
        "width", this._UIinventory14[23], 100
        * max(
            -686,
            min(
                0, -686
                * (
                    1
                    - save.Dream[0]
                    / Dreamstuff("BarFillReq", 0)
                )
            )
        )
    )
    e = 0
    while e < 14:
        t = e
        e += 1
        if t < Dreamstuff("UpgUnlocked", 0):
            this._UIinventory14[24][t] = addImgInst("Dream_Upg1.png")
        else:
            this._UIinventory14[24][t] = addImgInst("Dream_Upg0.png")
        attachImageToActor(this._UIinventory14[24][t], this.actor, round(67
          + 101 * (t - 7 * floor(t / 7))), round(291
          + 89 * floor(t / 7)), 1)
        this._UIinventory14On[24][t] = 1
    for t in range(14): # walks save.Dream[2..15 = Equinox upgrade levels]
        if save.Dream[t + 2] > 0:
            attachImageToActor(this._UIinventory14[26][t], this.actor, round(77
              + 101 * (t - 7 * floor(t / 7))), round(364
              + 89 * floor(t / 7)), 1)
            this._UIinventory14On[26][t] = 1
            GrowImgInstREAL(
                this._UIinventory14[26][t], 100
                * min(
                    64,
                    max(
                        0,
                        save.Dream[t + 2]
                        / Dreamstuff("UpgMaxLV", round(t)) * 64
                    )
                ), 100, 0.8, "StrongOut"
            )
if "c" in this._TRIGGEREDtext:
    this._DN3 = 0
    r = []
    s = cache.DNSM
    cache.DNSM.CalcTalentDL1 = r
    for t in range(len(save.ChestOrder)): # walks save.ChestQuantity[0..len(save.ChestOrder) - 1]
        if save.ChestQuantity[t] >= 10000000:
            if save.ChestOrder[t] not in cache.DNSM.CalcTalentDL1:
                cache.DNSM.CalcTalentDL1.push(save.ChestOrder[t])
    this._DN3 = len(cache.DNSM.CalcTalentDL1)
    this._DN1 = Dreamstuff("CloudProgressTOTAL,0", this._DN3)
    this._DN1 = Dreamstuff("CloudProgressTOTAL,11", this._DN3)
    Dreamstuff("CloudProgressTOTAL,28", this._DN3)
    this._DN1 = 9999
    for t in range(len(save.GetPlayersUsernames)):
        s = save.PlayerDATABASE
        this._DN1 = min(s[str(save.GetPlayersUsernames[t])].Lv0[0], this._DN1)
        s = save.PlayerDATABASE
        this._DN2 = Dreamstuff(
            "CloudProgressTOTAL,9",
            s[str(save.GetPlayersUsernames[t])].Lv0[8]
        )
    if this._DN1 >= 100:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,2", 1)
    if this._DN1 >= 250:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,10", 1)
    if this._DN1 >= 500:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,22", 1)
    if this._DN1 >= 1000:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,41", 1)
    this._DN1 = 0
    this._DN1 = (this._DN1 += save.Refinery[3][1]) + save.Refinery[4][1]
    this._DN1 = (this._DN1 += save.Refinery[5][1]) + save.Refinery[6][1]
    this._DN1 = (this._DN1 += save.Refinery[7][1]) + save.Refinery[8][1]
    this._DN2 = Dreamstuff("CloudProgressTOTAL,3", this._DN1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,17", this._DN1)
    this._DN1 = 0
    for t in range(70):
        this._DN1 = max(this._DN1, save.Printer[6 + 2 * t])
    for t in range(60):
        this._DN1 = max(this._DN1, save.PrinterXtra[1 + 2 * t])
    if this._DN1 >= 1000000:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,4", 1)
    if this._DN1 >= 1000000000:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,26", 1)
    this._DN2 = 0
    this._DN1 = 0
    for t in range(6):
        if save.TotemInfo[0][t] >= 50:
            this._DN1 += 1
        if save.TotemInfo[0][t] >= 121:
            this._DN2 += 1
    this._DN3 = Dreamstuff("CloudProgressTOTAL,5", this._DN1)
    this._DN3 = Dreamstuff("CloudProgressTOTAL,27", this._DN2)
    this._DN1 = 0
    if save.DungUpg[5][0] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][1] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][2] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][3] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][4] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][5] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][6] >= 50:
        this._DN1 += 1
    if save.DungUpg[5][7] >= 50:
        this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,7", this._DN1)
    this._DN1 = 0
    this._DN1 = (this._DN1 += save.ShrineInfo[0 = Woodular Shrine][3])
      + save.ShrineInfo[1 = Isaccian Shrine][3]
    this._DN1 = (this._DN1 += save.ShrineInfo[2 = Crystal Shrine][3])
      + save.ShrineInfo[3 = Pantheon Shrine][3]
    this._DN1 = (this._DN1 += save.ShrineInfo[4 = Clover Shrine][3])
      + save.ShrineInfo[5 = Summereading Shrine][3]
    this._DN1 = (this._DN1 += save.ShrineInfo[6 = Crescent Shrine][3])
      + save.ShrineInfo[7 = Undead Shrine][3]
    this._DN1 += save.ShrineInfo[8 = Primordial Shrine][3]
    this._DN2 = Dreamstuff("CloudProgressTOTAL,13", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,21",
        save.CauldronInfo[4][20]
    )
    this._DN1 = 0
    for t in range(96): # walks save.CogOrder[0..95]
        if "Cog3B0" == save.CogOrder[round(t)]:
            this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,15", this._DN1)
    this._DN1 = 0
    for t in range(24): # walks save.GamingSprout[0..23]
        if save.GamingSprout[t][1] == 9:
            this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,23", this._DN1)
    save.DummyNumber3 = 1
    save.DummyNumber4 = 0
    r = CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
      - save.KillsLeft2Advance[floor(save.DummyNumber3)][0]
    save.DummyNumber4 = r
    s = save.PlayerDATABASE
    e = keys(s)
    i = len(e)
    t = 0
    while t < i:
        r = e[t++]
        if save.UserInfo[0] != r:
            s = Engine.engine
            save.DummyNumber4 += (
                CustomLists.MapDetails[floor(save.DummyNumber3)][0][0]
                - save.PlayerDATABASE[str(r)].KillsLeft2Advance[floor(save.DummyNumber3)][0]
            )
    if save.DummyNumber4 >= 100000000000:
        this._DN2 = Dreamstuff("CloudProgressTOTAL,25", 1)
    this._DN1 = 0
    s = save.Cards[0]
    e = keys(s)
    i = len(e)
    t = 0
    while t < i:
        r = e[t++]
        s = save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
        if str(r) in save.PixelHelperActor[6].ActorEvents_312._GenINFO[45]
            and RunCodeOfTypeXforThingY("CardLv", str(r)) >= 6:
            this._DN1 = round(this._DN1 + 1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,30", this._DN1)
    this._DN1 = min(10, save.OptionsListAccount[262])
      + min(12, save.OptionsListAccount[279])
    this._DN2 = Dreamstuff("CloudProgressTOTAL,31", this._DN1)
    this._DN1 = save.OptionsListAccount[158]
    this._DN2 = Dreamstuff("CloudProgressTOTAL,32", this._DN1)
    this._DN1 = 0
    for t in range(len(save.Meals[0])):
        this._DN1 += save.Meals[0][t]
    this._DN2 = Dreamstuff("CloudProgressTOTAL,33", this._DN1)
    this._DN1 = 0
    for t in range(len(save.Ninja[106])):
        if str(save.Ninja[106][t]).startswith("NjItem"):
            this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,34", this._DN1)
    this._DN1 = 0
    s = save.KRbest
    e = keys(s)
    i = len(e)
    t = 0
    while t < i:
        r = e[t++]
        if save.KRbest[str(r)] >= 100:
            this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,35", this._DN1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,76", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,36",
        save.OptionsListAccount[596]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,37",
        SushiStuff("UniqueSushi", 0, 0)
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,38",
        save.OptionsListAccount[464]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,66",
        save.OptionsListAccount[464]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,39",
        round(save.OptionsListAccount[369 = Emperor kills] + 1)
    )
    this._DN1 = 0
    for t in range(96): # walks save.CogOrder[0..95]
        if "CogCry" in str(save.CogOrder[round(t)]):
            this._DN1 += 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,40", this._DN1)
    this._DN1 = 0
    for t in range(len(save.Spelunk[9])):
        this._DN1 = max(this._DN1, save.Spelunk[9][t])
    this._DN2 = Dreamstuff("CloudProgressTOTAL,42", this._DN1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,49", this._DN1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,57", this._DN1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,70", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,43",
        len(save.Research[11])
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,65",
        len(save.Research[11])
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,44",
        ArbitraryCode("TotalQuestsComplete")
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,45",
        save.Holes[1][4]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,46",
        save.Holes[19][0]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,47",
        save.OptionsListAccount[319]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,48",
        Holes2("GambitPts", 777, 0)
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,50",
        round(save.Holes[11][55] + 1)
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,51",
        save.Holes[11][8]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,52",
        FarmingStuffs("TotalStickers", 0, 0)
    )
    this._DN1 = 0
    for t in range(len(save.Spelunk[14])):
        this._DN1 = max(this._DN1, save.Spelunk[14][t])
    this._DN2 = Dreamstuff("CloudProgressTOTAL,53", this._DN1)
    this._DN1 = 0
    for t in range(len(save.Ninja[104])):
        if save.Ninja[104][t] >= 3:
            this._DN1 = round(this._DN1 + 1)
    this._DN2 = Dreamstuff("CloudProgressTOTAL,54", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,55",
        save.Bubba[1][8]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,56",
        len(save.Cards[1])
    )
    this._DN1 = max(
        Summoning("GrimoireBonesDropDEC", 0, 0),
        ArcaneType("ExtraTachyon", 0, 0)
    )
    this._DN2 = Dreamstuff("CloudProgressTOTAL,58", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,59",
        min(2000000000, save.Gaming[8])
    )
    this._DN1 = 0
    for t in range(len(save.GetPlayersUsernames)):
        s = save.PlayerDATABASE
        if s[str(save.GetPlayersUsernames[t])].Lv0[0] >= 1500:
            this._DN1 = 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,61", this._DN1)
    this._DN1 = 0
    if 21 in save.Spelunk[16] or 24 in save.Spelunk[16]:
        this._DN1 = 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,62", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,63",
        save.OptionsListAccount[594]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,64",
        SushiStuff("UniqueSushi", 0, 0)
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,67",
        save.OptionsListAccount[596]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,68",
        FarmingStuffs("TotalStickers", 0, 0)
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,69",
        save.Bubba[1][8]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,71",
        save.Spelunk[44][0]
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,72",
        save.OptionsListAccount[473]
    )
    this._DN1 = 0
    if 20 in save.Ribbon:
        this._DN1 = 1
    this._DN2 = Dreamstuff("CloudProgressTOTAL,73", this._DN1)
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,74",
        len(save.Spelunk[6])
    )
    this._DN2 = Dreamstuff(
        "CloudProgressTOTAL,75",
        save.OptionsListAccount[232]
    )
if not ("x" not in this._TRIGGEREDtext
    or (this._DN2 = max(0, FarmingStuffs("LankRankPTSleft", 0, 0)), this._DN2 < 1 or (this._GenINFO[171] + 1) % 5 == 0 and save.FarmRank[2][floor(this._GenINFO[171])] >= FarmingStuffs("LandRank5thColumnMaxLV", 0, 0))):
    save.FarmRank[2][floor(this._GenINFO[171])] = round(save.FarmRank[2][floor(this._GenINFO[171])]
      + 1)
    if not (save.FarmRank[2][floor(this._GenINFO[171])] != 1
        and save.FarmRank[2][floor(this._GenINFO[171])] != 25
        and save.FarmRank[2][floor(this._GenINFO[171])] != 100):
        this._TRIGGEREDtext = "v"
        this._customEvent_FarmingStuff()
    AdjustImgInst("width", this._UIinventory14[88][floor(this._GenINFO[171])], 40)
    AdjustImgInst("height", this._UIinventory14[88][floor(this._GenINFO[171])], 40)
    GrowImgInstREAL(this._UIinventory14[88][floor(this._GenINFO[171])], 100, 100, 0.6, "Bounce Out")
```

**Uses:** `AdjustImgInst`, `ArbitraryCode`, `ArcaneType`, `Dreamstuff`, `FarmingStuffs`, `GrowImgInstREAL`, `Holes2`, `RunCodeOfTypeXforThingY`, `Summoning`, `SushiStuff`, `_customEvent_FarmingStuff`, `addImgInst`, `push`  
**Reads:** `Bubba`, `Cards`, `CauldronInfo`, `ChestOrder`, `ChestQuantity`, `CogOrder`, `CustomLists`, `DNSM`, `Dream`, `DummyNumber3`, `DummyNumber4`, `DungUpg`, `FarmRank`, `Gaming`, `GamingSprout`, `GetPlayersUsernames`, `Holes`, `KRbest`, `KillsLeft2Advance`, `Meals`, `Ninja`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `Printer`, `PrinterXtra`, `Refinery`, `Research`, `Ribbon`, `ShrineInfo`, `Spelunk`, `TotemInfo`, `UserInfo`  

### _customEvent_weeklyStuffs

**Tables:** `WeeklyBOSS[*][6]`, `WeeklyBOSS[*][7]`, `WeeklySHOP[0]`, `WeeklySHOP[0][*][2]`, `WeeklySHOP[1][*][2]`

```python
GetPlayersUsernames_entry = str(save.GetPlayersUsernames[floor(this._GenINFO[28])])
if "a" in this._TRIGGEREDtext
    and (save.CurrentMap < 20 or save.CurrentMap > 23)
    and "Tutorial" not in getCurrentSceneName():
    if this._UIinventory14On[13] == 1:
        removeImage(this._UIinventory14[13])
        this._UIinventory14On[13] = 0
    if this._UIinventory14On[14] == 1:
        removeImage(this._UIinventory14[14])
        this._UIinventory14On[14] = 0
    if save.OptionsListAccount[185] >= len(save.GetPlayersUsernames):
        this._UIinventory14[13] = addImgInst("Blank.png")
        this._UIinventory14[14] = addImgInst("Blank.png")
    else:
        this._UIinventory14[13] = addImgInst("headBIG.png")
        s = save.PlayerDATABASE
        s = s[GetPlayersUsernames_entry].CharacterClass
        save.DummyNumber = s
        if save.DummyNumber < 5:
            setFilterForImage(
                this._UIinventory14[13],
                createHueFilter(10)
            )
        elif save.DummyNumber < 6:
            setFilterForImage(
                this._UIinventory14[13],
                createHueFilter(136)
            )
        elif save.DummyNumber < 18:
            setFilterForImage(
                this._UIinventory14[13],
                createHueFilter(182)
            )
        elif save.DummyNumber < 30:
            setFilterForImage(
                this._UIinventory14[13],
                createHueFilter(300)
            )
        elif save.DummyNumber < 250:
            setFilterForImage(
                this._UIinventory14[13],
                createHueFilter(90)
            )
        AdjustImgInst("width", this._UIinventory14[13], 150)
        AdjustImgInst("height", this._UIinventory14[13], 150)
        save.dummyActor = []
        i = save.dummyActor
        s = save.OtherPlayers
        i.push(s[str(save.UserInfo[0])].ActorEvents_20._HelmetActor)
        save.DummyList = []
        save.DummyList.push(save.dummyActor[0].getAnimation())
        save.DummyList.push(save.dummyActor[0].getCurrentFrame())
        save.dummyActor[0].setAnimation("1")
        s = save.PlayerDATABASE
        if "Blank" != s[GetPlayersUsernames_entry].EquipmentOrder[0][8]:
            s = save.PlayerDATABASE
            i = "EquipmentHats38" != s[GetPlayersUsernames_entry].EquipmentOrder[0][8]
        else:
            i = false
        if i:
            s = save.PlayerDATABASE
            save.DummyText = str(s[GetPlayersUsernames_entry].EquipmentOrder[0][8])
        else:
            s = save.PlayerDATABASE
            save.DummyText = str(s[GetPlayersUsernames_entry].EquipmentOrder[0][0])
        if "Blank" != save.DummyText:
            i = save.dummyActor[0]
            s = save.ItemDefinitionsGET
            i.setCurrentFrame(floor(s[save.DummyText].ID + 2))
        else:
            save.dummyActor[0].setCurrentFrame(0)
        this._UIinventory14[14] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
        this._UIinventory14[14] = new BitmapWrapper(new Bitmap(getImageForActor(save.dummyActor[0])))
        this._UIinventory14[14].set_scaleY(3)
        this._UIinventory14[14].set_scaleX(3)
        save.dummyActor[0].setAnimation(str(save.DummyList[0]))
        save.dummyActor[0].setCurrentFrame(floor(save.DummyList[1]))
if "z" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory14[13], this.actor, round(38
      + this._GenINFO[29]), round(184
      + this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[14], this.actor, round(5
      + this._GenINFO[29]), round(130
      + this._GenINFO[30]), 1)
    this._UIinventory14On[13] = 1
    this._UIinventory14On[14] = 1
if "b" in this._TRIGGEREDtext:
    if this._GenINFO[36] == 1:
        recycleActor(this._GenINFO[35])
        this._GenINFO[36] = 0
    save.MenuType2 = 0
    this._GenINFO[42] = 0
    this._GenINFO[31] = 0
    this._GenINFO[29] = 275
    this._GenINFO[30] = 1
    this._GenINFO[32] = 288
    if this._UIinventory14On[10] == 1:
        removeImage(this._UIinventory14[10])
        this._UIinventory14On[10] = 0
    if this._UIinventory14On[11] == 1:
        removeImage(this._UIinventory14[11])
        this._UIinventory14On[11] = 0
    if this._UIinventory14On[12] == 1:
        removeImage(this._UIinventory14[12])
        this._UIinventory14On[12] = 0
    if this._UIinventory14On[13] == 1:
        removeImage(this._UIinventory14[13])
        this._UIinventory14On[13] = 0
    if this._UIinventory14On[14] == 1:
        removeImage(this._UIinventory14[14])
        this._UIinventory14On[14] = 0
    if this._UIinventory14On[15] == 1:
        removeImage(this._UIinventory14[15])
        this._UIinventory14On[15] = 0
    if this._UIinventory14On[16] == 1:
        removeImage(this._UIinventory14[16])
        this._UIinventory14On[16] = 0
    for o in range(len(this._UIinventory14On[17])):
        if this._UIinventory14On[17][o] == 1:
            this._UIinventory14[17][o].set_alpha(1)
            removeImage(this._UIinventory14[17][o])
            this._UIinventory14On[17][o] = 0
    if this._UIinventory14On[18] == 1:
        removeImage(this._UIinventory14[18])
        this._UIinventory14On[18] = 0
    for o in range(len(this._UIinventory14On[19])):
        if this._UIinventory14On[19][o] == 1:
            removeImage(this._UIinventory14[19][o])
            this._UIinventory14On[19][o] = 0
if "c" in this._TRIGGEREDtext and this._UIinventory14On[10] == 0:
    save.MenuType2 = 52
    this._WeekPOW = 0
    if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.OptionsListAccount[185]
        or not (WeeklyBoss("BossTask", 0) >= 10 and WeeklyBoss("BossTask", 0) <= 14 or WeeklyBoss("BossTask", 0) == 16 or WeeklyBoss("BossTask", 0) == 22):
        u = this.attributeTweens._WeekPOW
        if null == u:
            (u = new TweenFloat()).doOnUpdate():
                this._WeekPOW = u.value
            this.attributeTweens._WeekPOW = u
        u.tween(
            this._WeekPOW,
            WeeklyBoss("POW", 0), Easing.quadOut, 1500
        )
    this._WeekHP = save.OptionsListAccount[186]
    if this._GenINFO[36] == 0:
        save.DummyText3 = "Weekly" + WeeklyBoss("BossID", 0)
        createRecycledActor(
            getActorType(358),
            CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][6],
            CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][7], 0
        )
        getLastCreatedActor().setZIndex(
            this.actor.getZIndex() + 1
        )
        this._GenINFO[35] = getLastCreatedActor()
        this._GenINFO[36] = 1
    this._GenINFO[33] = 0
    this._GenINFO[31] = 0
    this._GenINFO[29] = 275
    this._GenINFO[30] = 1
    this._GenINFO[32] = 288
    attachImageToActor(this._UIinventory14[18], this.actor, 440, 32, 1)
    this._UIinventory14On[18] = 1
    attachImageToActor(this._UIinventory14[16], this.actor, round(this._GenINFO[32]), 13, 1)
    this._UIinventory14On[16] = 1
    for index in range(4):
        this._UIinventory14[17][index] = if index < 2
            then new BitmapWrapper(new Bitmap(getSubImage(getExternalImage(CustomLists.WeeklySHOP[0][floor(this._GenINFO[41][index])][2] + ".png"), 0, 0, 321, 66))) else if this._GenINFO[41][index] == 5
            then addImgInst("FoodG" + this._GenINFO[43]
              + ".png") else if this._GenINFO[41][index] == 6
            then addImgInst("EquipmentStatues" + this._GenINFO[44] + ".png")
            else addImgInst(
                CustomLists.WeeklySHOP[1][floor(this._GenINFO[41][index])][2] + ".png"
            )
        attachImageToActor(this._UIinventory14[17][index], this.actor, round(19
          + this._GenINFO[32]), round(70
          + 101 * index), 1)
        this._UIinventory14On[17][index] = 1
    attachImageToActor(this._UIinventory14[10], this.actor, round(this._GenINFO[29]), round(this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[11], this.actor, round(70
      + this._GenINFO[29]), round(9
      + this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[12], this.actor, round(72
      + this._GenINFO[29]), round(11
      + this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[13], this.actor, round(38
      + this._GenINFO[29]), round(184
      + this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[14], this.actor, round(5
      + this._GenINFO[29]), round(130
      + this._GenINFO[30]), 1)
    attachImageToActor(this._UIinventory14[15], this.actor, round(20
      + this._GenINFO[29]), round(262
      + this._GenINFO[30]), 1)
    this._UIinventory14On[10] = 1
    this._UIinventory14On[11] = 1
    this._UIinventory14On[12] = 1
    this._UIinventory14On[13] = 1
    this._UIinventory14On[14] = 1
    this._UIinventory14On[15] = 1
if "d" in this._TRIGGEREDtext and this._GenINFO[39] == 1:
    moveImageTo(this._UIinventory14[18], 440, 32, 0.3, Easing.quadOut)
    this._GenINFO[39] = 0
    this._GenINFO[40] = 1
    runLater(400, this.actor):
        this._GenINFO[40] = 0
if "e" in this._TRIGGEREDtext:
    for index2 in range(round(len(CustomLists.WeeklySHOP[0]) + 1)): # walks save.Number2Letter[0..round(len(CustomLists.WeeklySHOP[0]) + 1) - 1]
        if this._UIinventory14On[19][index2] == 0:
            if index2 == 0:
                this._UIinventory14[19][index2] = new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("UImain.png"), 0, 0, 36, 36)))
            else:
                s = save.WeeklyBoss
                this._UIinventory14[19][index2] = if s[("UI_"
                  + save.Number2Letter[index2])] == 1
                    then new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("UImain_" + save.Number2Letter[index2] + ".png"), 0, 0, 36, 36)))
                    else addImgInst("MaxCapBag3_x1.png")
            attachImageToActor(this._UIinventory14[19][index2], this.actor, round(52
              + 41 * (index2 - 8 * floor(index2 / 8))), round(15
              * floor(index2 / 16) + 43 * floor(index2 / 8)
              + 155), 1)
            this._UIinventory14On[19][index2] = 1
    this._UIinventory14[17][0].set_alpha(0)
    this._UIinventory14[17][1].set_alpha(0)
    this._UIinventory14[17][2].set_alpha(0)
    this._UIinventory14[17][3].set_alpha(0)
if "f" in this._TRIGGEREDtext:
    this._GenINFO[42] = 0
    for index3 in range(len(this._UIinventory14On[19])):
        if this._UIinventory14On[19][index3] == 1:
            removeImage(this._UIinventory14[19][index3])
            this._UIinventory14On[19][index3] = 0
    this._UIinventory14[17][0].set_alpha(1)
    this._UIinventory14[17][1].set_alpha(1)
    this._UIinventory14[17][2].set_alpha(1)
    this._UIinventory14[17][3].set_alpha(1)
```

**Uses:** `AdjustImgInst`, `WeeklyBoss`, `addImgInst`, `doOnUpdate`, `getAnimation`, `getCurrentFrame`, `getZIndex`, `indexOf`, `push`, `setAnimation`, `setCurrentFrame`, `setZIndex`, `set_alpha`, `set_scaleX`, `set_scaleY`, `tween`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyList`, `DummyNumber`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `ItemDefinitionsGET`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `PlayerDATABASE`, `UserInfo`, `WeeklyBoss`, `dummyActor`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `WeeklyACTION[*][0]`, `WeeklyACTION[*][4]`, `WeeklyBOSS[*][0]`, `WeeklyBOSS[*][6]`, `WeeklySHOP[0]`, `WeeklySHOP[0][*]`, `WeeklySHOP[0][*][0]`, `WeeklySHOP[1][*]`, `WeeklySHOP[1][*][3]`, `WeeklyTASK[*][0]`, `WeeklyTASK[*][2]`, `WeeklyTASK[*][3]`

```python
if this.wrapper.enabled and this._UIinventory14On[10] == 1:
    if this._GenINFO[33] != 0:
        this._GenINFO[29] = this._WeekX1
        this._GenINFO[32] = this._WeekX2
        if this._GenINFO[29] == 412
            and this._GenINFO[33] == 1
            or this._GenINFO[29] == 275
            and this._GenINFO[33] == 2:
            this._GenINFO[33] = 0
        setXForImage(this._UIinventory14[10], round(this._GenINFO[29]))
        setXForImage(this._UIinventory14[11], round(70 + this._GenINFO[29]))
        setXForImage(this._UIinventory14[12], round(72 + this._GenINFO[29]))
        setXForImage(this._UIinventory14[13], round(38 + this._GenINFO[29]))
        setXForImage(this._UIinventory14[14], round(5 + this._GenINFO[29]))
        setXForImage(this._UIinventory14[15], round(20 + this._GenINFO[29]))
        setXForImage(this._UIinventory14[16], round(this._GenINFO[32]))
        setXForImage(this._UIinventory14[17][0], round(19 + this._GenINFO[32]))
        setXForImage(this._UIinventory14[17][1], round(19 + this._GenINFO[32]))
        setXForImage(this._UIinventory14[17][2], round(19 + this._GenINFO[32]))
        setXForImage(this._UIinventory14[17][3], round(19 + this._GenINFO[32]))
        if this._GenINFO[36] == 1:
            this._GenINFO[35].setX(round(CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][6]
              + (this._GenINFO[29] - 241 - this._GenINFO[35].getWidth() / 2)))
    if save.MenuType2 != 52 or save.MenuType != 0 and save.MenuType != 6:
        save.BlockMovement = 1
        this._TRIGGEREDtext = "b"
        this._customEvent_weeklyStuffs()
    if this._GenINFO[28] >= len(save.GetPlayersUsernames):
        graphics.setFont(getFont(318))
        graphics.drawString("!", round(93 + this._GenINFO[29]), 224)
        AdjustImgInst("width", this._UIinventory14[15], 0)
    graphics.setFont(getFont(315))
    this._DT1 = str(CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][0])
    graphics.drawString(this._DT1, round(72 + this._GenINFO[29]), 30)
    this._DN1 = (WeeklyBoss("BossHPmax", 0) - this._WeekHP)
        / WeeklyBoss("BossHPmax", 0)
    if this._DN1 > 0.75:
        graphics.setFont(getFont(80))
    if save.OptionsListAccount[187] >= 5
        and round(this._WeekHP - WeeklyBoss("BossHPmax", 0)) > save.OptionsListAccount[203]:
        save.OptionsListAccount[203] = round(this._WeekHP - WeeklyBoss("BossHPmax", 0))
    this._DT1 = str(round(WeeklyBoss("BossHPmax", 0) - this._WeekHP))
    graphics.drawString(
        this._DT1,
        round(this._GenINFO[29] - graphics.font.getTextWidth(this._DT1)
          / Engine.SCALE + 335), 14
    )
    AdjustImgInst("width", this._UIinventory14[12], 26500 * max(0, min(1, this._DN1)))
    graphics.setFont(getFont(315))
    this._DT1 = ""
    t = 0
    while t < floor(save.OptionsListAccount[187]):
        t += 1
        this._DT1 += "|"
    t = 0
    while t < round(5 - save.OptionsListAccount[187]):
        t += 1
        this._DT1 += "`"
    graphics.drawString(
        this._DT1,
        round(this._GenINFO[29] - graphics.font.getTextWidth(this._DT1)
          / Engine.SCALE + 337), 29
    )
    graphics.setFont(getFont(109))
    if this._GenINFO[28] >= len(save.GetPlayersUsernames):
        this._DT1 = "No_more_characters..."
    else:
        this._DT1 = str(save.GetPlayersUsernames[floor(this._GenINFO[28])])
    graphics.alpha = 0.5
    graphics.drawString(this._DT1, round(88 + this._GenINFO[29]), 166)
    graphics.alpha = 1
    if this._GenINFO[28] >= len(save.GetPlayersUsernames):
        this._DT1 = "There_will_be_a_new_boss_in_@temp" + timeDisp2(
            604800
            - (
                save.TimeAway.GlobalTime - 604800
                * floor(save.TimeAway.GlobalTime / 604800)
            )
        )
    else:
        this._DT1 = str(CustomLists.WeeklyTASK[floor(WeeklyBoss("BossTask", 0))][0])
    this._DL1 = []
    this._DL1.push(230)
    this._DL1.push(0)
    this._DL1.push("")
    this._Fonto = getFont(109)
    this._DL1.push(this._Fonto)
    this._DL2 = linesofText(this._DT1, this._DL1)
    i = len(this._DL2)
    for n in range(i):
        graphics.drawString(
            str(this._DL2[n]),
            round(260 + this._GenINFO[29]
              - graphics.font.getTextWidth(str(this._DL2[n]))
              / Engine.SCALE / 2), round(round(204 + 15 * n - 8.5 * len(this._DL2)))
        )
    if this._GenINFO[28] < len(save.GetPlayersUsernames):
        this._DT1 = StringTools.replace(
            str(CustomLists.WeeklyTASK[floor(WeeklyBoss("BossTask", 0))][2]), "{",
            str(round(WeeklyBoss("TaskQTY", 0)
              * (this._WeekPOW / max(0.01, WeeklyBoss("POW", 0)))))
        )
        graphics.drawString(
            this._DT1,
            round(this._GenINFO[29] - graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2 + 236), 245
        )
        AdjustImgInst("width", this._UIinventory14[15], 31900
          * max(0, min(1, this._WeekPOW)))
        graphics.setFont(getFont(220))
        graphics.drawString(
            str(CustomLists.WeeklyTASK[floor(WeeklyBoss("BossTask", 0))][3]), round(92
              + this._GenINFO[29]), 176
        )
    graphics.setFont(getFont(315))
    t = 0
    while t < 12:
        n = t
        t += 1
        if n < len(save.GetPlayersUsernames):
            if this._GenINFO[28] == n:
                this._DT1 = "$"
            elif n < this._GenINFO[28]:
                this._DT1 = "#"
            else:
                this._DT1 = "^"
        else:
            this._DT1 = ""
        graphics.drawString(this._DT1, round(18
          + this._GenINFO[34][n - 6 * floor(n / 6)]
          + this._GenINFO[29]), round(219
          + (this._GenINFO[34][n - 6 * floor(n / 6) + 6] + 14 * floor(n / 6))))
    graphics.setFont(getFont(109))
    this._DN3 = 0
    for n in range(3):
        this._DRI = n
        if this._GenINFO[28] >= len(save.GetPlayersUsernames):
            if n == 0:
                if save.OptionsListAccount[190] == 0:
                    this._DT1 = "Reset_the_raid_back_to_the_start!_All_choices_stay_the_same,_but_trophies_wont_drop_from_boss_difficulties_you_already_beat."
                else:
                    this._DT1 = "Wait_until_tomorrow_for_another_reset._Same_time_that_your_shop_resets,_that's_the_daily_reset_timer."
            else:
                this._DT1 = "temp"
        else:
            this._DT1 = StringTools.replace(
                str(CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", n))][0]), "{",
                str(floor(WeeklyBoss("ChoiceQTY", n)
                  * (this._WeekPOW / max(0.01, WeeklyBoss("POW", 0)))))
            )
        this._DT1 = StringTools.replace(StringTools.replace(StringTools.replace(this._DT1, "MISC", "千"), "BUFF", "久"), "ATTACK", "奇")
        this._DL1 = []
        this._DL1.push(275)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL2 = linesofText(this._DT1, this._DL1)
        for index in range(len(this._DL2)):
            graphics.drawString(
                str(this._DL2[index]),
                round(168 + this._GenINFO[29]
                  - graphics.font.getTextWidth(str(this._DL2[index]))
                  / Engine.SCALE / 2), round(round(308
                  + 17 * index + (61 * this._DRI - 8.5 * len(this._DL2))))
            )
        if (this._GenINFO[28] >= len(save.GetPlayersUsernames) and (n != 0 or save.OptionsListAccount[190] == 1) or this._GenINFO[28] < len(save.GetPlayersUsernames) and (CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", n))][4] == 0 and save.WeeklyBoss.f >= 1 or CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", n))][4] == 1 and save.WeeklyBoss.h >= 1))
            and (this._GenINFO[28] >= len(save.GetPlayersUsernames) or save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.OptionsListAccount[185] or not (WeeklyBoss("BossTask", 0) >= 10 and WeeklyBoss("BossTask", 0) <= 14 or WeeklyBoss("BossTask", 0) == 16 or WeeklyBoss("BossTask", 0) == 22)):
            graphics.setFont(getFont(318))
            graphics.drawString("@", round(313
              + this._GenINFO[29]), round(280
              + 61 * n))
            graphics.setFont(getFont(109))
            this._DN3 = round(this._DN3 + 1)
        if this._DN3 >= 3 and this._GenINFO[28] < len(save.GetPlayersUsernames):
            graphics.setFont(getFont(318))
            graphics.drawString("`", round(336 + this._GenINFO[29]), 78)
    if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) != save.OptionsListAccount[185]
        and (WeeklyBoss("BossTask", 0) >= 10 and WeeklyBoss("BossTask", 0) <= 14 or WeeklyBoss("BossTask", 0) == 16 or WeeklyBoss("BossTask", 0) == 22)
        and this._GenINFO[28] < len(save.GetPlayersUsernames):
        graphics.setFont(getFont(318))
        graphics.drawString("$", round(94 + this._GenINFO[29]), 225)
        graphics.drawString("@", round(313 + this._GenINFO[29]), 280)
        graphics.drawString("@", round(313 + this._GenINFO[29]), 341)
        graphics.drawString("@", round(313 + this._GenINFO[29]), 402)
        this._WeekPOW = 0
        AdjustImgInst("width", this._UIinventory14[15], 31900
          * max(0, min(1, this._WeekPOW)))
        graphics.setFont(getFont(315))
        this._DT1 = "Swap_to_" + save.GetPlayersUsernames[floor(save.OptionsListAccount[185])]
          + "_to_select_a_move"
        graphics.drawString(this._DT1, round(129 + this._GenINFO[29]), 238)
    if not (this._GenINFO[39] != 1 and this._GenINFO[40] != 1):
        graphics.setFont(getFont(169))
        this._DT1 = str(timeDisp2(604800
          - (save.TimeAway.GlobalTime
          - 604800 * floor(save.TimeAway.GlobalTime / 604800))))
        if round(this._UIinventory14[18].get_x() / Engine.SCALE + 113.5 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2) > 394 + this._GenINFO[29]:
            graphics.drawString(
                this._DT1,
                round(
                    this._UIinventory14[18].get_x() / Engine.SCALE + 113.5
                    - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2
                ), 352
            )
    if this._GenINFO[31] == 1 or this._GenINFO[33] == 2:
        if this._GenINFO[47] == 1:
            graphics.setFont(getFont(109))
            graphics.drawString(
                "NEW\\",
                round(247 + (this._GenINFO[32] + 10 * SinTime(2))), 28
            )
        if this._GenINFO[42] == 1:
            graphics.setFont(getFont(309))
            graphics.drawString("(", round(292 + this._GenINFO[32]), 20)
            graphics.setFont(getFont(318))
            for n in range(round(len(CustomLists.WeeklySHOP[0]) + 1)): # walks save.Number2Letter[0..round(len(CustomLists.WeeklySHOP[0]) + 1) - 1]
                s = save.WeeklyBoss
                if s[("UI_" + save.Number2Letter[n])] == 1 or n == 0:
                    s = save.WeeklyBoss
                    if s[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))] == n:
                        this._DT1 = "="
                    else:
                        this._DT1 = ""
                else:
                    this._DT1 = "~"
                graphics.drawString(this._DT1, round(49
                  + 41 * (n - 8 * floor(n / 8))), round(15
                  * floor(n / 16) + 43 * floor(n / 8)
                  + 152))
            graphics.setFont(getFont(109))
            this._DN3 = 1
            t = save.WeeklyBoss
            t = keys(t)
            i = len(t)
            n = 0
            while n < i:
                if str(t[n++]).startswith("UI_"):
                    this._DN3 += 1
            s = save.WeeklyBoss
            if s[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))] > 0:
                i = CustomLists.WeeklySHOP[0]
                s = save.WeeklyBoss
                this._DT2 = str(i[round(s[("set"
                  + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))]
                  - 1)][0])
            else:
                this._DT2 = "Default_UI"
            this._DT1 = "Select_your_Main-bar_UI_here!temp@_You_can_set_one_for_each_of_your_characters._@_You_must_change_maps_after_selecting_new_UI._@_You_currently_have_"
              + this._DT2 + "_selected."
            this._DL1 = []
            this._DL1.push(320)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for n in range(len(this._DL2)):
                graphics.alpha = if n == 2 then 0.6 else 1
                graphics.drawString(
                    str(this._DL2[n]),
                    round(213 - graphics.font.getTextWidth(str(this._DL2[n]))
                      / Engine.SCALE / 2), round(round(17
                      * n + 4 * floor((n + 1) / 2)
                      + 59))
                )
            graphics.alpha = 1
        graphics.setFont(getFont(324))
        this._DT1 = str(save.OptionsListAccount[188])
        this._DN2 = 54 + this._GenINFO[32]
        if this._DN2 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE < this._GenINFO[29]:
            graphics.drawString(
                this._DT1,
                round(this._DN2 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 27
            )
        if this._GenINFO[42] == 0:
            for index2 in range(4):
                this._DN3 = 101 * index2
                if index2 > 1 and this._GenINFO[32] + 345 < this._GenINFO[29]:
                    graphics.setFont(getFont(109))
                    this._DT1 = str(CustomLists.WeeklySHOP[1][floor(this._GenINFO[41][index2])][3])
                    this._DL1 = []
                    this._DL1.push(216)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL2 = linesofText(this._DT1, this._DL1)
                    for index3 in range(len(this._DL2)):
                        graphics.drawString(
                            str(this._DL2[index3]),
                            round(216 + this._GenINFO[32]
                              - graphics.font.getTextWidth(str(this._DL2[index3]))
                              / Engine.SCALE / 2), round(round(305
                              + 15 * index3 - 8.5 * len(this._DL2)
                              + (this._DN3 - 202)))
                        )
                graphics.setFont(getFont(259))
                this._DL1 = if index2 < 2
                    then CustomLists.WeeklySHOP[0][floor(this._GenINFO[41][index2])]
                    else CustomLists.WeeklySHOP[1][floor(this._GenINFO[41][index2])]
                this._DT1 = str(this._DL1[0])
                this._DT1 = this._DT1.toUpperCase()
                this._DN2 = 20 + this._GenINFO[32]
                if this._DN2 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE < this._GenINFO[29]:
                    graphics.drawString(this._DT1, round(this._DN2), round(49
                      + this._DN3))
                graphics.setFont(getFont(319))
                this._DT1 = str(this._DL1[1])
                this._DN2 = 317 + this._GenINFO[32]
                if this._DN2 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE < this._GenINFO[29]:
                    graphics.drawString(
                        this._DT1,
                        round(this._DN2 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE), round(53
                          + this._DN3)
                    )
                graphics.setFont(getFont(309))
                this._DN2 = 245 + this._GenINFO[32]
                this._DT1 = "<"
                if this._DN2 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE < this._GenINFO[29]:
                    if this._DN2 + (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 40) < this._GenINFO[29]:
                        graphics.drawString("`", round(this._DN2
                          + 72), round(round(47 + this._DN3)))
                    if index2 < 2:
                        s = save.WeeklyBoss
                        i = s[("UI_" + save.Number2Letter[floor(this._GenINFO[41][index2]
                          + 1)])] == 1
                    else:
                        i = false
                    if i:
                        graphics.drawString("|", round(this._DN2
                          + -30), round(round(51 + this._DN3)))
                    else:
                        graphics.drawString("^", round(this._DN2), round(round(50
                          + this._DN3)))
                        if save.OptionsListAccount[188] < this._DL1[1]:
                            graphics.drawString("<", round(this._DN2), round(round(50
                              + this._DN3)))
```

**Uses:** `AdjustImgInst`, `SinTime`, `WeeklyBoss`, `_customEvent_weeklyStuffs`, `drawString`, `getTextWidth`, `getWidth`, `get_x`, `indexOf`, `linesofText`, `push`, `setFont`, `setX`, `timeDisp2`, `toUpperCase`  
**Reads:** `BlockMovement`, `CustomLists`, `GetPlayersUsernames`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `TimeAway`, `UserInfo`, `WeeklyBoss`  

### _event_10

**Inputs:** `graphics`, `i`, `n`

**Tables:** `JadeUpg[*][0]`, `JadeUpg[*][6]`, `NinjaInfo[*]`, `NinjaInfo[24][*]`, `NinjaInfo[8][*]`, `NinjaUpg`, `NinjaUpg[*][10]`, `NinjaUpg[*][11]`, `NinjaUpg[*][4]`, `NinjaUpg[*][5]`, `NinjaUpg[*][6]`, `NinjaUpg[*][9]`, `RANDOlist[100][*]`, `RANDOlist[102][*]`

```python
Ninja_entry7 = save.Ninja[102][0]
Ninja_entry6 = save.Ninja[100][0]
Ninja_entry5 = save.Ninja[102][1]
Ninja_entry4 = save.Ninja[floor(this._DN3)][1]
Ninja_entry3 = str(save.Ninja[floor(this._DN3)][0])
Ninja_entry2 = save.Ninja[floor(this._GenINFO[74])][1]
ActionDisp_entry = floor(CustomLists.NinjaInfo[24][floor(this._DRI)])
Ninja_entry = save.Ninja[100][floor(Ninja("FloorsUnlocked", 0, 0) - 1)]
if this.wrapper.enabled:
    if save.MenuType2 == 57:
        graphics.setFont(getFont(628))
        graphics.drawString('"', 805, round(this._GenINFO[104] + 49))
        for r in range(5):
            this._DRI = floor(r + this._GenINFO[105])
            if this._DRI < Ninja("EmporiumOptions", 0, 0):
                if str(save.Number2Letter[ActionDisp_entry]) not in str(save.Ninja[102][9]):
                    graphics.setFont(getFont(628))
                    this._DT3 = ":"
                    if this._GenINFO[109] != r
                        and Ninja_entry5 >= Ninja("EmporiumCost", this._DRI, 0):
                        this._DT3 = ";"
                    graphics.drawString(this._DT3, 681, round(76 + 85 * r))
                    graphics.setFont(getFont(151))
                    this._DT1 = str(NotateNumber(Ninja("EmporiumCost", this._DRI, 0), "Big"))
                    graphics.drawString(
                        "*",
                        round(733 - graphics.font.getTextWidth("*" + this._DT1)
                          / Engine.SCALE / 2), round(55
                          + 85 * r)
                    )
                    if Ninja_entry5 < Ninja("EmporiumCost", this._DRI, 0):
                        graphics.setFont(getFont(74))
                    graphics.drawString(
                        this._DT1,
                        round(733 - getFont(151).getTextWidth("*" + this._DT1)
                          / Engine.SCALE / 2 + getFont(151).getTextWidth("*")
                          / Engine.SCALE), round(58
                          + 85 * r)
                    )
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.JadeUpg[ActionDisp_entry][0])
                graphics.drawString(this._DT1, 346, round(51 + 85 * r))
                graphics.setFont(getFont(109))
                this._DL1 = []
                this._DL1.push(308)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(
                    str(CustomLists.JadeUpg[ActionDisp_entry][6]), this._DL1
                )
                for index in range(len(this._DL2)):
                    graphics.drawString(str(this._DL2[index]), 346, round(73
                      + 17 * index + 85 * round(this._DRI - floor(this._GenINFO[105]))))
            else:
                graphics.alpha = 0.5
                graphics.setFont(getFont(472))
                if round(this._DRI - Ninja("EmporiumOptions", 0, 0) + 1) == 1:
                    this._DT1 = round(this._DRI - Ninja("EmporiumOptions", 0, 0) + 1)
                      + "_other_upgrade_must_be_purchased_first..."
                else:
                    this._DT1 = round(this._DRI - Ninja("EmporiumOptions", 0, 0) + 1)
                      + "_other_upgrades_must_be_purchased_first..."
                graphics.drawString(
                    this._DT1,
                    round(501 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(79
                      + 85 * r)
                )
            graphics.alpha = 1
        graphics.setFont(getFont(151))
        this._DT1 = str(NotateNumber(Ninja_entry5, "Big"))
        graphics.drawString(
            this._DT1,
            round(
                761
                - graphics.font.getTextWidth("*" + this._DT1) / Engine.SCALE / 2
                + graphics.font.getTextWidth("*") / Engine.SCALE
            ), 26
        )
        graphics.drawString(
            "*",
            round(761 - graphics.font.getTextWidth("*" + this._DT1)
              / Engine.SCALE / 2), 23
        )
        for r in range(5):
            if this._UIinventory14On[59][r] == 1
                and (this._GenINFO[111][r] > 0 or this._UIinventory14[59][r].get_rotation() != 0):
                this._GenINFO[111][r] = max(0, this._GenINFO[111][r] - 9)
                this._UIinventory14[59][r].set_rotation(Math.sin(0.01745329251994278
                  * this._GenINFO[111][r]) * this._GenINFO[111][r]
                  / 1000 * 17)
    if save.MenuType2 == 56:
        this._TRIGGEREDtext += "f"
        graphics.setFont(getFont(628))
        if Ninja_entry6 < 0.08:
            graphics.drawString("O", 4, 161)
        if Ninja_entry6 < 2:
            graphics.drawString("O", 4, 216)
        if Ninja_entry6 >= 0.08:
            graphics.setFont(getFont(151))
            this._DT1 = str(NotateNumber(Ninja_entry5, "Big"))
            if "E" in this._DT1:
                this._DT2 = ""
                if len(this._DT1) > 7:
                    this._DT1 = this._DT1.substring(0, 4)
                      + this._DT1.substring(5, len(this._DT1))
            else:
                this._DT2 = "}"
            graphics.drawString(
                this._DT1,
                round(
                    33
                    - graphics.font.getTextWidth(this._DT2 + this._DT1)
                      / Engine.SCALE / 2
                    + graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                ), 135
            )
            graphics.drawString(
                this._DT2,
                round(33 - graphics.font.getTextWidth(this._DT2 + this._DT1)
                  / Engine.SCALE / 2), 133
            )
        if save.OptionsListAccount[231] >= 1:
            graphics.setFont(getFont(628))
            graphics.drawString("猪", 2, 263)
            graphics.setFont(getFont(652))
            this._DT1 = str(CustomLists.RANDOlist[100][floor(save.OptionsListAccount[231])])
            graphics.drawString(
                this._DT1,
                round(34 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 270
            )
        n = this._GenINFO[74] != -1
        if this._GenINFO[80] == 0 and this._GenINFO[92] == 0:
            if Ninja_entry6 == 0.08:
                graphics.setFont(getFont(628))
                graphics.drawString(
                    "迷",
                    round(round(83 + 5 * Trigg("sin", 0, 2))), 169
                )
            graphics.alpha = round(this._FontOpac) / 100
            if save.Ninja[102][7] == 0:
                graphics.setFont(getFont(316))
                this._DN5 = 0
                for index2 in range(12): # walks save.Ninja[0..11], save.GetPlayersUsernames[0..11]
                    if this._GenINFO[73][index2][1] == 1
                        and save.Ninja[index2][0] >= 3 * Ninja_entry7
                        and save.Ninja[index2][0] < 3 * (1 + Ninja_entry7):
                        this._DT2 = str(save.GetPlayersUsernames[index2])
                        this._DT3 = "£"
                        while graphics.font.getTextWidth(this._DT3) / Engine.SCALE < graphics.font.getTextWidth(this._DT2) / Engine.SCALE + 8:
                            this._DT3 += "€"
                        this._DT3 += "₹"
                        if index2 != save.GetPlayersUsernames.indexOf(save.UserInfo[0]):
                            temp = save.PlayerDATABASE
                            n = temp[str(save.GetPlayersUsernames[index2])].Exp0[17]
                            temp = save.PlayerDATABASE
                            if n >= temp[str(save.GetPlayersUsernames[index2])].ExpReq0[17]:
                                this._DN5 = 1
                                graphics.drawString(
                                    "¥",
                                    round(
                                        this._GenINFO[73][index2][0].getXCenter() + 3
                                        + graphics.font.getTextWidth(this._DT3)
                                          / Engine.SCALE / 2
                                    ),
                                    round(this._GenINFO[73][index2][0].getY() + 41)
                                )
                        graphics.drawString(
                            this._DT3,
                            round(
                                this._GenINFO[73][index2][0].getXCenter() + 2
                                - round(graphics.font.getTextWidth(this._DT3)
                                  / Engine.SCALE / 2)
                            ),
                            round(this._GenINFO[73][index2][0].getY() + 42)
                        )
                        graphics.drawString(
                            this._DT2,
                            round(
                                this._GenINFO[73][index2][0].getXCenter() + 2
                                - round(graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE / 2)
                            ),
                            round(this._GenINFO[73][index2][0].getY() + 45)
                        )
                if this._DN5 == 1:
                    this._DN1 = 79
                    if 14 + 3 * Ninja_entry7 >= Ninja("FloorsUnlocked", 0, 0):
                        this._DN1 = 83 + 28 * (len(CustomLists.NinjaInfo[floor(14
                          + 3 * Ninja_entry7)]) / 2
                          + 1)
                    graphics.drawString("₣", this._DN1, 4)
            graphics.setFont(getFont(80))
            if this._UIinventory14On[41][2] == 1:
                if Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0) - 1, 0) - Ninja_entry <= 0:
                    this._DT1 = "<"
                elif Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0) - 1, 0) - Ninja_entry < 1000:
                    this._DT1 = NotateNumber(max(0, ceil(Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0) - 1, 0)
                      - Ninja_entry)), "Big")
                      + ("/" + NotateNumber(Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0)
                      - 1, 0), "Big"))
                else:
                    this._DT1 = NotateNumber(max(0, Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0)
                      - 1, 0) - Ninja_entry), "Big")
                      + ("/" + NotateNumber(Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0)
                      - 1, 0), "Big"))
                if Ninja("FloorsUnlocked", 0, 0) - 1 == 11:
                    this._DT1 = "`temp\\"
                if this._GenINFO[86] == 1:
                    this._DT1 = ""
                if Ninja("FloorsUnlocked", 0, 0) == 1:
                    if Ninja_entry6 == 0
                        or Ninja_entry6 == 0.07
                        or Ninja_entry6 == 0.09:
                        this._DT1 = "<"
                    elif Ninja_entry6 in (0.01, 0.03, 0.05, 0.06, 0.08):
                        this._DT1 = "*"
                    elif not (Ninja_entry6 != 0.02 and Ninja_entry6 != 0.04):
                        this._DT1 = "&"
                graphics.drawString(
                    this._DT1,
                    round(
                        this._UIinventory14[41][2].get_x() / Engine.SCALE + 41
                        - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2
                    ),
                    round(this._UIinventory14[41][2].get_y() / Engine.SCALE - 10)
                )
            n = round(len(this._UIinventory14On[50]) / 2)
            for r in range(n):
                ActionDisp_entry = CustomLists.NinjaInfo[8 = ActionDisp][floor(this._GenINFO[90][r])]
                if this._UIinventory14On[50][1 + 2 * r] == 1:
                    this._DN1 = max(0, ActionDisp_entry
                      - save.Ninja[floor(this._GenINFO[90][r])][3])
                    this._DT1 = if this._DN1 < 1000
                        then NotateNumber(ceil(this._DN1), "Big")
                          + ("/" + NotateNumber(ActionDisp_entry, "Big"))
                        else NotateNumber(this._DN1, "Big")
                          + ("/" + NotateNumber(ActionDisp_entry, "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(
                            this._UIinventory14[50][1
                              + 2 * r].get_x() / Engine.SCALE
                              + 41
                            - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2
                        ),
                        round(this._UIinventory14[50][1
                          + 2 * r].get_y() / Engine.SCALE
                          - 10)
                    )
                    if this._DN1 <= 0:
                        this._TRIGGEREDtext = "b"
                        this._customEvent_NinjaStuff()
            if Ninja("NLbonuses", 21, 0) > 0:
                graphics.setFont(getFont(316))
                graphics.alpha = round(0.85 * this._FontOpac) / 100
                i = 0
                while i < 3:
                    r = i
                    i += 1
                    if r + 3 * Ninja_entry7 > 0
                        and r + 3 * Ninja_entry7 < Ninja("FloorsUnlocked", 0, 0):
                        this._DN1 = 1 + Thingies("FuneralStealthz", round(r
                          + 3 * Ninja_entry7), 0)
                          / 100
                        graphics.drawString("献", 80, round(342 + -150 * r))
                        this._DT1 = if this._DN1 > 100 then CommaNotation(this._DN1)
                          + "x" else if this._DN1 > 10 then round(10 * this._DN1)
                            / 10 + "x" else StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "x")
                        graphics.drawString(
                            this._DT1,
                            round(121 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(345
                              + -150 * r)
                        )
            graphics.alpha = 1
            if this._GenINFO[74] != -1:
                this._DN1 = round(3 * Ninja_entry7
                  + (2 - min(2, floor(getMouseY() / 150))))
                if Ninja("FloorsUnlocked", 0, 0) > this._DN1:
                    this._DN1 = max(79, min(779, getMouseX() - 85))
                    if getMouseY() < 150:
                        this._DN2 = max(45, getMouseY()) - -35
                    else:
                        this._DN2 = min(439, getMouseY()) - 144
                    this._DN2 = max(4, this._DN2)
                    graphics.setFont(getFont(628))
                    graphics.drawString("x", round(this._DN1), round(this._DN2))
                    this._DN3 = ceil(100 * Ninja("DetectionDEC", this._GenINFO[74], -1))
                    this._DT1 = if this._DN3 >= 60 then "A" else if this._DN3 >= 30 then "B" else if this._DN3 > 0 then "C" else "D"
                    if round(3 * Ninja_entry7 + (2 - min(2, floor(getMouseY() / 150)))) == 0:
                        this._DT1 = "K"
                    graphics.drawString(this._DT1, round(this._DN1
                      + 92), round(this._DN2 + 22))
                    if Ninja("ActionDisp", this._GenINFO[74], -1) == 0:
                        this._DT1 = "G"
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 3:
                        this._DT1 = "F"
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 4:
                        this._DT1 = "H"
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 5:
                        this._DT1 = "L"
                    else:
                        this._DT1 = "E"
                    graphics.drawString(this._DT1, round(this._DN1
                      + 7), round(this._DN2 + 5))
                    graphics.setFont(getFont(80))
                    if ceil(this._DN3) == 100:
                        graphics.drawString(ceil(this._DN3)
                          + "%", round(this._DN1 + 91), round(this._DN2 + 59))
                    else:
                        graphics.drawString(ceil(this._DN3)
                          + "%", round(this._DN1 + 94), round(this._DN2 + 59))
                    this._DN4 = Ninja("ActionREQ", this._GenINFO[74], -1)
                    if Ninja("DetectionDEC", this._GenINFO[74], -1) == 1:
                        this._DN5 = 0
                    else:
                        this._DN3 = 1 / (1 - Ninja("DetectionDEC", this._GenINFO[74], -1))
                          - 1
                        this._DN3 *= 1 - min(0.9, Ninja("NinjaBonus", this._GenINFO[74], 0)
                          / 100)
                        this._DN5 = 3600
                            * Ninja("ActionSpd", this._GenINFO[74], -1)
                            / (this._DN4 + this._DN3
                              * (this._DN4 + Ninja("KOtime", this._GenINFO[74], -1)))
                    if save.Ninja[102][3] == 1:
                        this._DT3 = "€/hr"
                    else:
                        this._DT3 = "€"
                        this._DN5 = 1
                    if Ninja("ActionDisp", this._GenINFO[74], -1) == 1:
                        this._DT1 = str(NotateNumber(Ninja("coin", this._GenINFO[74], -1)
                          * this._DN5, "Big")) + this._DT3
                        graphics.setFont(getFont(475))
                        this._DT2 = str(NotateNumber(Ninja("xp", this._GenINFO[74], -1)
                          * this._DN5, "Big")) + this._DT3
                        graphics.drawString(
                            this._DT2,
                            round(this._DN1 + 48 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), round(56
                              + this._DN2)
                        )
                        graphics.setFont(getFont(137))
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 3:
                        graphics.setFont(getFont(315))
                        this._DT1 = str(NotateNumber(Ninja("door", this._GenINFO[74], -1)
                          * this._DN5, "Big")) + this._DT3
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 4:
                        graphics.setFont(getFont(223))
                        this._DT1 = str(NotateNumber(Ninja("untie", this._GenINFO[74], -1)
                          * this._DN5, "Big")) + this._DT3
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 0:
                        graphics.setFont(getFont(475))
                        this._DT1 = str(NotateNumber(Ninja("xp", this._GenINFO[74], -1)
                          * this._DN5, "Big")) + this._DT3
                    elif Ninja("ActionDisp", this._GenINFO[74], -1) == 5:
                        graphics.setFont(getFont(315))
                        this._DT1 = "Detected!"
                        this._DT2 = "Respawn_in~"
                        graphics.drawString(
                            this._DT2,
                            round(this._DN1 + 48 - graphics.font.getTextWidth(this._DT2)
                              / Engine.SCALE / 2), round(56
                              + this._DN2)
                        )
                    graphics.drawString(
                        this._DT1,
                        round(this._DN1 + 48 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(28
                          + this._DN2)
                    )
                    graphics.setFont(getFont(109))
                    this._DN5 = Ninja_entry2
                    this._DN4 = Ninja("ActionREQ", this._GenINFO[74], -1)
                    if Ninja_entry2 < 0:
                        this._DN3 = max(0, (0 - Ninja_entry2)
                          / Ninja("ActionSpd", this._GenINFO[74], -1))
                        this._DN4 = Ninja("KOtime", this._GenINFO[74], -1)
                        graphics.setFont(getFont(315))
                    else:
                        this._DN3 = max(0, (this._DN4 - Ninja_entry2)
                          / Ninja("ActionSpd", this._GenINFO[74], -1))
                    this._DT1 = if this._DN3 > 5400 then ceil(this._DN3 / 3600)
                      + "hr" else if this._DN3 > 60 then ceil(this._DN3 / 60)
                      + "min" else floor(this._DN3)
                      + "sec"
                    graphics.drawString(
                        this._DT1,
                        round(this._DN1 + 31 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(75
                          + this._DN2)
                    )
                    graphics.strokeSize = 3
                    if Ninja_entry2 < 0:
                        r = 153
                        n = 153
                        if null == n:
                            n = 0
                        graphics.strokeColor = 255 << 16 | n << 8 | r
                        graphics.drawLine(round(this._DN1
                          + 59), round(80 + this._DN2), round(this._DN1
                          + 59 + 96 * min(1, 1 - (this._DN5 + this._DN4)
                          / this._DN4)), round(80
                          + this._DN2))
                    else:
                        r = 255
                        n = 255
                        i = 255
                        if null == n:
                            n = 0
                        if null == i:
                            i = 0
                        graphics.strokeColor = i << 16 | n << 8 | r
                        graphics.drawLine(round(this._DN1
                          + 59), round(80 + this._DN2), round(this._DN1
                          + 59 + 96 * min(1, this._DN5 / this._DN4)), round(80
                          + this._DN2))
            if Ninja_entry7 == 0:
                if this._GenINFO[100][0] != this._GenINFO[100][1]:
                    this._GhostY = 0
                    this._GenINFO[100][3] = 0
                    this._GenINFO[100][1] = this._GenINFO[100][0]
                    if "" != this._GenINFO[100][0]:
                        u = this.attributeTweens._GhostY
                        if null == u:
                            (u = new TweenFloat()).doOnUpdate():
                                this._GhostY = u.value
                            this.attributeTweens._GhostY = u
                        u.tween(this._GhostY, 10, Easing.quadOut, 700)
                if "" != this._GenINFO[100][0] and this._GenINFO[95][1] == 1:
                    this._GenINFO[100][3] += 0.01
                    if this._GenINFO[100][3] > min(9.5, 3 + len(str(this._GenINFO[100][0])) / 16):
                        if this._GhostY > 0:
                            g = this.attributeTweens._GhostY
                            if null == g:
                                (g = new TweenFloat()).doOnUpdate():
                                    this._GhostY = g.value
                                this.attributeTweens._GhostY = g
                            g.tween(this._GhostY, 0, Easing.expoOut, 500)
                            runLater(550, this.actor):
                                if this._GhostY == 0:
                                    this._GenINFO[100][0] = ""
                                    this._GenINFO[100][1] = this._GenINFO[100][0]
                        this._GenINFO[100][3] = -100
                    this._DN1 = max(100, min(820, this._GenINFO[95][0].getXCenter()
                      - 96))
                    this._DN2 = 280 - this._GhostY
                    graphics.alpha = min(100, 12 * this._GhostY) / 100
                    graphics.setFont(getFont(628))
                    graphics.drawString("X", round(this._DN1), round(this._DN2))
                    graphics.setFont(getFont(109))
                    this._DL1 = []
                    this._DL1.push(174)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL2 = linesofText(str(this._GenINFO[100][0]), this._DL1)
                    for index3 in range(len(this._DL2)):
                        graphics.drawString(
                            str(this._DL2[index3]),
                            round(99 + this._DN1 - round(graphics.font.getTextWidth(str(this._DL2[index3]))
                              / Engine.SCALE / 2)), round(43
                              + 16 * index3 - 8.5 * len(this._DL2)
                              + this._DN2)
                        )
                    graphics.alpha = 1
            if this._GenINFO[161] != -1:
                this._DN2 = 0
                for index4 in range(len(save.Ninja[107])):
                    if save.Ninja[107][index4] == 1:
                        if this._GenINFO[161] == this._DN2:
                            this._DN3 = index4
                            break
                        this._DN2 += 1
                this._DT2 = str(CustomMaps.NjEQ["NjTrP" + this._DN3][5])
                this._DT2 = StringTools.replace(
                    this._DT2, "}",
                    str(NotateNumber(1 + CustomMaps.NjEQ["NjTrP"
                      + this._DN3][3] / 100, "MultiplierInfo"))
                )
                this._DT2 = StringTools.replace(this._DT2, "{", str(CustomMaps.NjEQ["NjTrP"
                  + this._DN3][3]))
                this._DT2 = StringTools.replace(this._DT2, "#", "")
                this._DT3 = "{"
                while getFont(244).getTextWidth(this._DT3) / Engine.SCALE < getFont(109).getTextWidth(this._DT2) / Engine.SCALE + 15:
                    this._DT3 += "|"
                this._DT3 += "}"
                this._DN1 = min(
                    850,
                    max(
                        85
                        + getFont(244).getTextWidth(this._DT3)
                          / Engine.SCALE / 2, 177
                          + 31 * this._GenINFO[161]
                    )
                )
                this._DN3 = 330 + this._GenINFO[161] % 2 * 3
                graphics.setFont(getFont(244))
                graphics.drawString(
                    this._DT3,
                    round(this._DN1 - graphics.font.getTextWidth(this._DT3)
                      / Engine.SCALE / 2), round(this._DN3)
                )
                graphics.setFont(getFont(109))
                graphics.drawString(
                    this._DT2,
                    round(this._DN1 - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), round(this._DN3
                      + 7)
                )
            if this._GenINFO[102] == 1:
                for index5 in range(len(this._GenINFO[101])):
                    this._DRI = index5
                    this._DT1 = str(this._GenINFO[101][floor(this._DRI)][0])
                    if this._GenINFO[101][floor(this._DRI)][1] == 1:
                        this._DT2 = "T"
                        while getFont(628).getTextWidth(this._DT2) / Engine.SCALE < getFont(109).getTextWidth(this._DT1) / Engine.SCALE:
                            this._DT2 += "U"
                        this._DT2 += "V"
                    else:
                        this._DT2 = "Q"
                        while getFont(628).getTextWidth(this._DT2) / Engine.SCALE < getFont(109).getTextWidth(this._DT1) / Engine.SCALE:
                            this._DT2 += "R"
                        this._DT2 += "S"
                    this._DN3 = -28 * this._DRI
                      + -10 * max(0, min(1, this._Yloot - this._DRI / 3))
                      + 371
                    graphics.alpha = 100 * max(0, min(1, this._Yloot - this._DRI / 3))
                      / 100
                    graphics.setFont(getFont(628))
                    graphics.drawString(this._DT2, 80, round(this._DN3))
                    graphics.setFont(getFont(109))
                    graphics.drawString(this._DT1, 87, round(this._DN3 + 7))
                    graphics.alpha = 1
        elif this._GenINFO[80] == 1:
            if this._GenINFO[99] == 1:
                graphics.setFont(getFont(628))
                graphics.drawString("N", 821, 225)
                graphics.setFont(getFont(315))
                graphics.drawString("Select_item_to_trash_permanently", 597, 230)
            i = 0
            this._DN5 = 0
            while i < 63:
                r = i
                i += 1
                if r < 24:
                    this._DN3 = round(r + (12 + 24 * this._GenINFO[81]))
                    this._DN1 = round(66 * (r - 8 * floor(r / 8))
                      + 90 * (floor(r / 4) - 2 * floor(r / 8))
                      + 319)
                    this._DN2 = round(19 + 66 * floor(r / 8))
                else:
                    this._DN3 = round(r + 36)
                    this._DRI = r - 24
                    this._DN1 = round(90 + 66
                      * (this._DRI - 13 * floor(this._DRI / 13)))
                    this._DN2 = round(249 + 66 * floor(this._DRI / 13))
                    if "NjItem0" == save.Ninja[floor(this._DN3)][0]:
                        this._DN5 += 1
                if "Blank" != save.Ninja[floor(this._DN3)][0] and Ninja_entry4 != 0:
                    this._DT1 = "{" + Ninja_entry4
                    this._DN4 = Ninja("LVcolour", Ninja_entry4, 0)
                    if this._DN4 == 0:
                        graphics.setFont(getFont(109))
                        this._DT1 = StringTools.replace(this._DT1, "{", "+")
                    elif this._DN4 == 1:
                        graphics.setFont(getFont(137))
                    elif this._DN4 == 2:
                        graphics.setFont(getFont(315))
                    elif this._DN4 == 3:
                        graphics.setFont(getFont(352))
                    elif this._DN4 == 4:
                        graphics.setFont(getFont(223))
                        this._DT1 = StringTools.replace(this._DT1, "{", "+")
                    else:
                        graphics.setFont(getFont(475))
                    graphics.drawString("齐", round(this._DN1 + 1), round(this._DN2 + 1))
                    graphics.drawString(
                        this._DT1,
                        round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE + 54), round(this._DN2
                          + 2)
                    )
            if this._DN5 >= 5:
                Reg_ach_add_status(371, 10)
            graphics.setFont(getFont(628))
            for r in range(5):
                if save.Ninja[102][round(r + 3)] == 0:
                    this._DT1 = "Y"
                else:
                    this._DT1 = "Z"
                graphics.drawString(
                    this._DT1,
                    round(204 + 11 * save.Ninja[102][round(r + 3)]), round(103 + 22 * r)
                )
            for r in range(6):
                if Ninja("PlayerUntied", round(floor(r) + 6 * this._GenINFO[81]), 0) == 1:
                    graphics.setFont(getFont(109))
                    if 6 * this._GenINFO[81] + r < len(save.GetPlayersUsernames):
                        this._DT1 = str(save.GetPlayersUsernames[floor(6
                          * this._GenINFO[81] + r)])
                    else:
                        this._DT1 = ""
                    graphics.drawString(
                        this._DT1,
                        round(275 + 354 * (r - 2 * floor(r / 2))
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(68
                          + 66 * floor(r / 2))
                    )
            if save.Ninja[102][6] == 1:
                graphics.setFont(getFont(108))
                for index6 in range(6):
                    if Ninja("PlayerUntied", round(floor(index6) + 6 * this._GenINFO[81]), 0) == 1
                        and 6 * this._GenINFO[81] + index6 < len(save.GetPlayersUsernames):
                        if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == 6 * this._GenINFO[81] + index6:
                            this._DT1 = ">" + round(save.Lv0[17])
                        else:
                            temp = save.PlayerDATABASE
                            this._DT1 = ">" + round(temp[str(save.GetPlayersUsernames[round(6
                              * this._GenINFO[81] + index6)])].Lv0[17])
                        graphics.drawString("[", round(275
                          + 354 * (index6 - 2 * floor(index6 / 2))
                          - (21 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
                          / 2), round(17 + 66 * floor(index6 / 2)))
                        graphics.drawString(
                            this._DT1,
                            round(296 + 354 * (index6
                              - 2 * floor(index6 / 2))
                              - (21 + graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE) / 2), round(19
                              + 66 * floor(index6 / 2))
                        )
            graphics.setFont(getFont(33))
            this._DT1 = "PAGE_" + (this._GenINFO[81] + 1)
            graphics.drawString(
                this._DT1,
                round(159 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 53
            )
            graphics.setFont(getFont(628))
            if this._GenINFO[81] == 0:
                this._DT1 = if this._GenINFO[81] == 0 then "w" else "v"
                graphics.drawString(this._DT1, 203, 49)
            if this._GenINFO[81] == 1:
                this._DT1 = if this._GenINFO[81] == 0 then "w" else "v"
                graphics.drawString(this._DT1, 97, 49)
            graphics.drawString("u", 6, 215)
            graphics.setFont(getFont(151))
            this._DT1 = str(NotateNumber(Ninja_entry5, "Big"))
            graphics.drawString(this._DT1, 122, 229)
            if this._GenINFO[97] >= 0:
                if this._GenINFO[97] < 24:
                    this._DN3 = round(this._GenINFO[97] + (12 + 24 * this._GenINFO[81]))
                    this._DN1 = round(66 * (this._GenINFO[97]
                      - 8 * floor(this._GenINFO[97] / 8))
                      + 90 * (floor(this._GenINFO[97] / 4)
                      - 2 * floor(this._GenINFO[97] / 8))
                      + 319)
                    this._DN2 = round(19 + 66 * floor(this._GenINFO[97] / 8))
                else:
                    this._DN3 = round(this._GenINFO[97] + 36)
                    this._DRI = this._GenINFO[97] - 24
                    this._DN1 = round(90 + 66
                      * (this._DRI - 13 * floor(this._DRI / 13)))
                    this._DN2 = round(249 + 66 * floor(this._DRI / 13))
                this._DN1 = round(min(733, max(84, this._DN1 - 78)))
                this._DN2 = round(this._DN2 - 110)
                if this._DN2 < 15:
                    this._DN2 = round(this._DN2 + 173)
                graphics.setFont(getFont(628))
                graphics.drawString("M", round(this._DN1), round(this._DN2))
                graphics.setFont(getFont(319))
                temp = CustomMaps.NjEQ
                this._DT1 = str(temp[Ninja_entry3][2])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 105.5), round(this._DN2
                      + 9)
                )
                this._DN5 = this._GenINFO[97]
                this._DN5 = if this._DN5 < 24 then round(12
                  + (this._DN5 + 24 * this._GenINFO[81])) else round(12
                  + (this._DN5 + 24))
                temp = CustomMaps.NjEQ
                o = save.Ninja
                if temp[str(o[floor(this._DN3)][0])][0] == 0:
                    temp = CustomMaps.NjEQ
                    this._DT2 = temp[Ninja_entry3][3] + "temp@_Hats_are_just_cosmetic."
                else:
                    temp = CustomMaps.NjEQ
                    o = save.Ninja
                    if temp[str(o[floor(this._DN3)][0])][0] == 1:
                        temp = CustomMaps.NjEQ
                        if temp[Ninja_entry3][1] == 1:
                            this._DT2 = "When_equipped,_deal_damage_to_the_door_to_unlock_the_next_floor."
                            graphics.setFont(getFont(109))
                            this._DT1 = "Base_Damage:"
                            this._DT3 = NotateNumber(
                                Ninja("ItemStat", this._DN5, 0), "Big"
                            ) + "€"
                            graphics.drawString(
                                this._DT1,
                                round(this._DN1 + 107.5
                                  - round(graphics.font.getTextWidth(this._DT1
                                  + this._DT3) / Engine.SCALE
                                  / 2)), round(this._DN2
                                  + 31 + 48)
                            )
                            graphics.setFont(getFont(315))
                            graphics.drawString(
                                this._DT3,
                                round(this._DN1 + 107.5
                                  + graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE - graphics.font.getTextWidth(this._DT1
                                  + this._DT3) / Engine.SCALE
                                  / 2), round(this._DN2
                                  + 31 + 48)
                            )
                        else:
                            temp = CustomMaps.NjEQ
                            if temp[Ninja_entry3][1] == 2:
                                this._DT2 = "When_equipped,_untie_any_trapped_ninja_on_the_same_floor."
                                graphics.setFont(getFont(109))
                                this._DT1 = "Base_Rate:"
                                this._DT3 = NotateNumber(
                                    Ninja("ItemStat", this._DN5, 0), "Big"
                                ) + "€"
                                graphics.drawString(
                                    this._DT1,
                                    round(this._DN1 + 107.5
                                      - round(graphics.font.getTextWidth(this._DT1
                                      + this._DT3) / Engine.SCALE
                                      / 2)), round(this._DN2
                                      + 31 + 48)
                                )
                                graphics.setFont(getFont(223))
                                graphics.drawString(
                                    this._DT3,
                                    round(this._DN1 + 107.5
                                      + graphics.font.getTextWidth(this._DT1)
                                      / Engine.SCALE - graphics.font.getTextWidth(this._DT1
                                      + this._DT3) / Engine.SCALE
                                      / 2), round(this._DN2
                                      + 31 + 48)
                                )
                            else:
                                temp = CustomMaps.NjEQ
                                if temp[Ninja_entry3][1] == 0:
                                    this._DT2 = "When_equipped,_you_search_for_Jade_and_Items_faster."
                                    graphics.setFont(getFont(109))
                                    this._DT1 = "Base_Rate:"
                                    this._DT3 = NotateNumber(
                                        Ninja("ItemStat", this._DN5, 0), "Big"
                                    ) + "%"
                                    graphics.drawString(
                                        this._DT1,
                                        round(this._DN1 + 107.5
                                          - round(graphics.font.getTextWidth(this._DT1
                                          + this._DT3) / Engine.SCALE
                                          / 2)), round(this._DN2
                                          + 31 + 48)
                                    )
                                    graphics.setFont(getFont(352))
                                    graphics.drawString(
                                        this._DT3,
                                        round(this._DN1 + 107.5
                                          + graphics.font.getTextWidth(this._DT1)
                                          / Engine.SCALE - graphics.font.getTextWidth(this._DT1
                                          + this._DT3) / Engine.SCALE
                                          / 2), round(this._DN2
                                          + 31 + 48)
                                    )
                                else:
                                    this._DT2 = "Yo."
                    else:
                        temp = CustomMaps.NjEQ
                        o = save.Ninja
                        if temp[str(o[floor(this._DN3)][0])][0] == 2:
                            temp = CustomMaps.NjEQ
                            if "Gold_" in str(temp[Ninja_entry3][2]):
                                temp = CustomMaps.NjEQ
                                this._DT2 = StringTools.replace(
                                    str(temp[Ninja_entry3][4]), "{",
                                    str(NotateNumber(Ninja("ItemStat", this._DN5, 0)
                                      * (1 + Ninja("GemstoneBonus", 3, 0)
                                      / 100) * (1 + Thingies("LegendPTS_bonus", 6, 0)
                                      / 100) * (1 + Thingies("SneakSymbolBon", Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 0)
                                      / 100), "Big"))
                                )
                                this._DT2 = StringTools.replace(
                                    this._DT2, "}",
                                    str(NotateNumber(1
                                      + Ninja("ItemStat", this._DN5, 0)
                                      * (1 + Ninja("GemstoneBonus", 3, 0) / 100)
                                      * (1 + Thingies("LegendPTS_bonus", 6, 0) / 100)
                                      * (1 + Thingies("SneakSymbolBon", Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 0) / 100)
                                      / 100, "MultiplierInfo"))
                                )
                            else:
                                temp = CustomMaps.NjEQ
                                this._DT2 = StringTools.replace(
                                    str(temp[Ninja_entry3][4]), "{",
                                    str(NotateNumber(Ninja("ItemStat", this._DN5, 0)
                                      * (1 + Thingies("SneakSymbolBon", Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 0)
                                      / 100), "Big"))
                                )
                                this._DT2 = StringTools.replace(
                                    this._DT2, "}",
                                    str(NotateNumber(1
                                      + Ninja("ItemStat", this._DN5, 0)
                                      * (1 + Thingies("SneakSymbolBon", Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 0)
                                      / 100) / 100, "MultiplierInfo"))
                                )
                            this._DT2 = StringTools.replace(this._DT2, "#", "")
                        else:
                            temp = CustomMaps.NjEQ
                            o = save.Ninja
                            if temp[str(o[floor(this._DN3)][0])][0] == 3:
                                temp = CustomMaps.NjEQ
                                this._DT2 = str(temp[Ninja_entry3][4])
                            else:
                                temp = CustomMaps.NjEQ
                                o = save.Ninja
                                if temp[str(o[floor(this._DN3)][0])][0] == 4:
                                    temp = CustomMaps.NjEQ
                                    this._DT2 = str(temp[Ninja_entry3][4])
                                else:
                                    temp = CustomMaps.NjEQ
                                    o = save.Ninja
                                    if temp[str(o[floor(this._DN3)][0])][0] == 5:
                                        temp = CustomMaps.NjEQ
                                        o = save.Ninja
                                        n = str(temp[str(o[floor(this._DN3)][0])][4])
                                        this._DT2 = str(temp[str(o[floor(this._DN3)][0])][4])
                                        i = Thingies(
                                            "SneakSymbolChanceBase",
                                            Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 0
                                        )
                                        temp = CustomMaps.NjEQ
                                        this._DT2 = StringTools.replace(n, "{", round(1000
                                          * min(1, i * temp[Ninja_entry3][3]))
                                          / 10 + "%")
                                        this._DT2 = StringTools.replace(
                                            this._DT2, "}",
                                            str(round(save.Spelunk[14][floor(Thingies("ItemIDtoSymbolLVID", this._DN3, 0))]
                                              + 1))
                                        )
                                        this._DT2 = StringTools.replace(
                                            StringTools.replace(
                                                this._DT2, "$",
                                                str(NotateNumber(1
                                                  + Thingies("SneakSymbolBon", Thingies("ItemIDtoSymbolLVID", this._DN3, 0), 999)
                                                  / 100, "MultiplierInfo"))
                                            ), "#", ""
                                        )
                                    else:
                                        this._DT2 = "I'm_not_sure_why_you're_seeing_this..."
                graphics.setFont(getFont(109))
                this._DL1 = []
                this._DL1.push(176)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT2, this._DL1)
                for index7 in range(len(this._DL2)):
                    temp = CustomMaps.NjEQ
                    if temp[Ninja_entry3][0] == 1 and index7 < 3:
                        graphics.alpha = 0.6
                    else:
                        temp = CustomMaps.NjEQ
                        if temp[Ninja_entry3][0] == 0 and index7 + 1 == len(this._DL2):
                            graphics.alpha = 0.6
                        else:
                            graphics.alpha = 1
                    graphics.drawString(
                        str(this._DL2[index7]),
                        round(this._DN1 + 107.5
                          - round(graphics.font.getTextWidth(str(this._DL2[index7]))
                          / Engine.SCALE / 2)), round(this._DN2
                          + (31 + 16 * index7))
                    )
                graphics.alpha = 1
        elif this._GenINFO[92] == 1:
            graphics.setFont(getFont(319))
            i = 0
            while i < len(CustomLists.NinjaUpg):
                r = i
                i += 1
                if r > 16:
                    if save.Spelunk[13][3] > round(r - 17):
                        graphics.setFont(getFont(80))
                        this._DT1 = "寸" + save.Ninja[103][r]
                        graphics.drawString(
                            this._DT1,
                            round(
                                CustomLists.NinjaUpg[r][10] + 22
                                - round(graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2)
                            ),
                            round(CustomLists.NinjaUpg[r][11] + 30)
                        )
                elif r == 13 or save.Ninja[103][floor(CustomLists.NinjaUpg[r][9])] >= 1:
                    graphics.setFont(getFont(319))
                    this._DT1 = "&@" + save.Ninja[103][r]
                    graphics.drawString(
                        this._DT1,
                        round(
                            CustomLists.NinjaUpg[r][10] + 38
                            - round(graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2)
                        ),
                        round(CustomLists.NinjaUpg[r][11] + 56)
                    )
            graphics.setFont(getFont(628))
            graphics.drawString("u", 6, 160)
            if this._GenINFO[93] != -1:
                if this._GenINFO[93] > 16:
                    graphics.drawString(
                        "盒",
                        round(CustomLists.NinjaUpg[floor(this._GenINFO[93])][10] - 1),
                        round(CustomLists.NinjaUpg[floor(this._GenINFO[93])][11] - 1)
                    )
                else:
                    graphics.drawString(
                        "I",
                        round(CustomLists.NinjaUpg[floor(this._GenINFO[93])][10]),
                        round(CustomLists.NinjaUpg[floor(this._GenINFO[93])][11])
                    )
                graphics.drawString("J", 92, 93)
                graphics.setFont(getFont(151))
                this._DN1 = Ninja_entry5
                this._DN2 = Ninja("JadeUpgCost", this._GenINFO[93], 0)
                graphics.drawString(NotateNumber(this._DN1, "Big")
                  + "]" + NotateNumber(this._DN2, "Big"), 113, 97)
                graphics.setFont(getFont(628))
                this._DT1 = "z"
                if this._DN2 > pow(10, 15):
                    this._DT1 = "烹"
                if this._DN1 >= this._DN2:
                    this._DT1 = "y"
                    if this._DN2 > pow(10, 15):
                        this._DT1 = "焚"
                graphics.drawString(this._DT1, 214, 90)
                this._DT1 = str(CustomLists.NinjaUpg[floor(this._GenINFO[93])][4])
                this._DN3 = save.Ninja[103][floor(this._GenINFO[93])]
                    * CustomLists.NinjaUpg[floor(this._GenINFO[93])][5]
                this._DT2 = StringTools.replace(
                    str(CustomLists.NinjaUpg[floor(this._GenINFO[93])][6]), "{",
                    str(NotateNumber(this._DN3, "Big"))
                )
                this._DT2 = StringTools.replace(this._DT2, "}", str(NotateNumber(1
                  + this._DN3 / 100, "MultiplierInfo")))
                this._DT2 = StringTools.replace(this._DT2, "#", "")
            else:
                this._DT1 = "NINJA_KNOWLEDGE"
                this._DT2 = "Select_an_upgrade_and_spend_jade_coins_to_level_it_up._These_affect_all_your_Ninja_Twins!"
            graphics.setFont(getFont(319))
            graphics.drawString(
                this._DT1,
                round(193 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 20
            )
            graphics.setFont(getFont(109))
            this._DL1 = []
            this._DL1.push(197)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT2, this._DL1)
            for r in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[r]),
                    round(195 - round(graphics.font.getTextWidth(str(this._DL2[r]))
                      / Engine.SCALE / 2)), round(65
                      + 15 * r - 8.5 * len(this._DL2))
                )
            graphics.setFont(getFont(628))
            i = 0
            while i < len(CustomLists.NinjaUpg):
                r = i
                i += 1
                if r > 16:
                    if save.Spelunk[13][3] > round(r - 17)
                        and Ninja_entry5 >= Ninja("JadeUpgCost", r, 0):
                        graphics.drawString(
                            "盔",
                            round(CustomLists.NinjaUpg[r][10] + 35),
                            round(CustomLists.NinjaUpg[r][11] + -4)
                        )
                elif (r == 13 or save.Ninja[103][floor(CustomLists.NinjaUpg[r][9])] >= 1)
                    and Ninja_entry5 >= Ninja("JadeUpgCost", r, 0):
                    graphics.drawString(
                        "大",
                        round(CustomLists.NinjaUpg[r][10] + 60),
                        round(CustomLists.NinjaUpg[r][11] + -3)
                    )
            if this._GenINFO[93] == 6:
                graphics.setFont(getFont(652))
                graphics.drawString("Ü", 312, 11)
                graphics.drawString("对", 312, 117)
                for r in range(8): # walks save.OptionsListAccount[233..240]
                    if save.OptionsListAccount[round(233 + r)] <= 0:
                        graphics.drawString(":", round(320
                          + 125 * (r - 3 * floor(r / 3))), round(33
                          + 42 * floor(r / 3)))
                for r in range(8): # walks save.OptionsListAccount[233..240]
                    this._DN1 = r
                    if r == 0 or r == 7:
                        graphics.setFont(getFont(475))
                    elif r == 1 or r == 6:
                        graphics.setFont(getFont(137))
                    elif r == 2:
                        graphics.setFont(getFont(315))
                    elif r == 3:
                        graphics.setFont(getFont(223))
                    elif r == 4:
                        graphics.setFont(getFont(315))
                    elif r == 5:
                        graphics.setFont(getFont(352))
                    if save.OptionsListAccount[round(233 + r)] > 0:
                        this._DT1 = str(NotateNumber(round(save.OptionsListAccount[round(233 + r)]), "Big"))
                        graphics.drawString(
                            this._DT1,
                            round(338 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 125
                              * (r - 3 * floor(r / 3))), round(63
                              + 39 * floor(r / 3))
                        )
                        this._DT1 = str(CustomLists.RANDOlist[102][r])
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            str(NotateNumber(Ninja("GemstoneBonus", r, 0), "Big"))
                        )
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(100 * (1
                              - 1 / (1 + Ninja("GemstoneBonus", r, 0) / 100)), "Big"))
                        )
                        this._DL1 = this._DT1.split("@")
                        for index8 in range(len(this._DL1)):
                            graphics.drawString(str(this._DL1[index8]), round(353
                              + 125 * (this._DN1 - 3 * floor(this._DN1 / 3))), round(42
                              + 15 * index8 + 39 * floor(this._DN1 / 3)))
```

**Uses:** `CommaNotation`, `Ninja`, `NotateNumber`, `Reg_ach_add_status`, `Thingies`, `Trigg`, `_customEvent_NinjaStuff`, `doOnUpdate`, `drawLine`, `drawString`, `getTextWidth`, `getXCenter`, `getY`, `get_rotation`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_rotation`, `split`, `substring`, `tween`  
**Reads:** `CustomLists`, `CustomMaps`, `GetPlayersUsernames`, `Lv0`, `MenuType2`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PlayerDATABASE`, `Spelunk`, `UserInfo`  

### _event_11

**Inputs:** `e`

**Tables:** `SummonEnemies[0][*]`, `SummonEnemies[1][*]`, `SummonEnemies[2][*]`, `SummonEnemies[3][*]`, `SummonUPG`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 59:
        save.ExpType = 18
        if this._UIinventory14On[63] == 0:
            this._GenINFO[117] = Summoning("ManaStart", -1, 0)
            this._UIinventory14[63] = addImgInst("SumBG.png")
            attachImageToActor(this._UIinventory14[63], this.actor, 0, 0, 1)
            this._UIinventory14On[63] = 1
            if this._GenINFO[144][0] > 0:
                this._UIinventory14[79][2] = new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("SumUpgBG.png"), 17, 25, 899, round(24 + 29 * (this._GenINFO[144][0] - 1)))))
                attachImageToActor(this._UIinventory14[79][2], this.actor, 25, 21, 1)
                this._UIinventory14On[79][2] = 1
                attachImageToActor(this._UIinventory14[79][0], this.actor, 25, round(50
                  + 29 * (this._GenINFO[144][0] - 1)), 1)
                AdjustImgInst("height", this._UIinventory14[79][0], -100)
                AdjustImgInst("width", this._UIinventory14[79][0], 89900)
                this._UIinventory14On[79][0] = 1
            if this._GenINFO[144][1] > 0:
                this._UIinventory14[79][3] = new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("SumUpgBG.png"), 17, round(433 - (27 + 29 * (this._GenINFO[144][1] - 1))), 899, round(27 + 29 * (this._GenINFO[144][1] - 1)))))
                attachImageToActor(this._UIinventory14[79][3], this.actor, 25, round(345
                  + -29 * this._GenINFO[144][1]), 1)
                this._UIinventory14On[79][3] = 1
                attachImageToActor(this._UIinventory14[79][1], this.actor, 25, round(340
                  + -29 * this._GenINFO[144][1]), 1)
                AdjustImgInst("width", this._UIinventory14[79][1], 89900)
                this._UIinventory14On[79][1] = 1
            attachImageToActor(this._UIinventory14[64][0], this.actor, 26, 346, 1)
            this._UIinventory14On[64][0] = 1
            AdjustImgInst("width", this._UIinventory14[64][0], 0)
            attachImageToActor(this._UIinventory14[64][1], this.actor, 923, 346, 1)
            this._UIinventory14On[64][1] = 1
            AdjustImgInst("width", this._UIinventory14[64][1], 0)
            attachImageToActor(this._UIinventory14[65], this.actor, 29, 366, 1)
            this._UIinventory14On[65] = 1
            for index in range(floor(this._GenINFO[116])):
                this._UIinventory14[66][index] = addImgInst("SumCardBG.png")
                attachImageToActor(this._UIinventory14[66][index], this.actor, round(146
                  + 111 * index), 364, 1)
                this._UIinventory14On[66][index] = 1
            if this._GenINFO[146] == 9:
                this._UIinventory14[92] = addImgInst("SummHand.png")
                attachImageToActor(this._UIinventory14[92], this.actor, 1090, 144, 1)
                this._UIinventory14On[92] = 1
                this._UIinventory14[93] = addImgInst("SummHandCard.png")
                attachImageToActor(this._UIinventory14[93], this.actor, 972, 140, 1)
                this._UIinventory14On[93] = 1
                moveImageBy(this._UIinventory14[92], -350, 0, 1.3, Easing.quadOut)
                moveImageBy(this._UIinventory14[93], -350, 0, 1.3, Easing.quadOut)
                runLater(1500, this.actor):
                    if this._UIinventory14On[92] == 1
                        and this._UIinventory14[92].get_x() / Engine.SCALE > -10:
                        moveImageBy(this._UIinventory14[92], 500, 0, 2, Easing.quadIn)
        if this._GenINFO[114] == 0:
            if isMouseDown()
                and IsXYmouseWithinBounds(0, 960, 20 + 29 * this._GenINFO[144][0], 344 - 29 * this._GenINFO[144][1]) == 1:
                this._GenINFO[176] -= 1
                if this._GenINFO[176] <= 0:
                    this._GenINFO[176] = 8
                    this._customEvent_SummonUnitq()
            for r in range(floor(this._GenINFO[116])):
                if this._GenINFO[166] == 0:
                    this._DRI = r
                    if this._GenINFO[115][floor(this._DRI)][4] != 2
                        and this._UIinventory14[67][r].get_y() / Engine.SCALE < 370:
                        if this._GenINFO[117] >= this._GenINFO[115][floor(this._DRI)][2]:
                            this._GenINFO[115][floor(this._DRI)][4] = 1
                        break
            this._DN1 = 0
            for r in range(floor(this._GenINFO[116])):
                if this._DN1 + this._GenINFO[115][r][2] <= this._GenINFO[117]
                    and this._GenINFO[115][r][4] == 4:
                    this._GenINFO[115][r][4] = 3
                elif this._DN1 + this._GenINFO[115][r][2] > this._GenINFO[117]
                    and (this._GenINFO[115][r][4] == -1 or this._GenINFO[115][r][4] == 3):
                    this._GenINFO[115][r][4] = 4
            this._DN1 = 0
            for r in range(floor(this._GenINFO[116])):
                if this._UIinventory14[67][r].get_y() / Engine.SCALE > 498
                    and this._GenINFO[115][r][4] == 2:
                    this._DN1 += 1
            if this._DN1 == this._GenINFO[116]:
                if Summoning("SummUpgBonus", 41, 0) > 0.5:
                    this._GenINFO[163] += this._GenINFO[164]
                      * Summoning("SummUpgBonus", 41, 0)
                this._GenINFO[164] = 0
                for index2 in range(floor(this._GenINFO[116])):
                    this._GenINFO[115][index2][4] = -1
                this._GenINFO[166] = 1
                runLater(200, this.actor):
                    this._GenINFO[166] = 0
            for r in range(floor(this._GenINFO[116])):
                if this._GenINFO[115][r][4] != this._GenINFO[115][r][5]:
                    this._TRIGGEREDtext = "a" + r
                    this._customEvent_SummonStuff()
            this._GenINFO[127] -= 1
            if this._GenINFO[127] <= 0
                and not (this._GenINFO[146] == 11 and this._GenINFO[179] >= 1):
                this._GenINFO[179] = 1
                this._GenINFO[129] += 1
                if this._GenINFO[146] > 0:
                    this._GenINFO[127] = this._GenINFO[128]
                      / (1 + this._GenINFO[129] / (this._GenINFO[129] + 25))
                else:
                    this._GenINFO[127] = this._GenINFO[128]
                      / (1 + 3 * this._GenINFO[129] / (this._GenINFO[129] + 25))
                if Summoning("EndlessModifierID", 6, 99) == 1:
                    this._GenINFO[129] += 1
                if this._GenINFO[175] > 0:
                    this._GenINFO[175] -= 1
                    this._GenINFO[129] -= 1
                    this._GenINFO[127] = 5 + this._GenINFO[175]
                e = 0
                while e < floor(this._GenINFO[146] + 1):
                    r = e++
                    if not (this._GenINFO[146] == 11 and r > 0):
                        runLater(1000 * (0.05 + (0.05
                          + 0.5 * floor(this._GenINFO[146] / 2))
                          * r), this.actor) given e:
                            if this._GenINFO[114] == 0:
                                this._DL1 = []
                                this._DL1.push(0)
                                this._DL1.push(Summoning("EnemyHP", 0, 0))
                                this._DL1.push(Summoning("EnemyDMG", 0, 0))
                                this._DL1.push(Summoning("EnemySpd", this._DL1[0], 0))
                                e = this._DL1
                                e.push(new BitmapWrapper(new Bitmap(save.PixelHelperActor[22].ActorEvents_548._MobImgMap[str(CustomLists.SummonEnemies[0][floor(this._GenINFO[132])])])))
                                this._DL1.push(max(870, min(913, randomInt(870, 913))))
                                this._DL1.push(randomInt(floor(35
                                  + 29 * this._GenINFO[144][0]), floor(320
                                  - 29 * this._GenINFO[144][1])))
                                if this._GenINFO[146] >= 7
                                    and randomFloat() < 0.4
                                    and len(this._GenINFO[120]) > 3:
                                    this._DL1[6] = this._GenINFO[120][randomInt(0, len(this._GenINFO[120])
                                      - 2)][6] + randomInt(-30, 30)
                                this._DL1.push(CustomLists.SummonEnemies[3][floor(this._GenINFO[132])])
                                this._DL1.push(0)
                                this._DL1.push(randomInt(1, 10))
                                this._DL1[6] = max(25
                                  + 29 * this._GenINFO[144][0]
                                  + this._DL1[7], min(338
                                  - 29 * this._GenINFO[144][1]
                                  - this._DL1[7], this._DL1[6]))
                                attachImageToActor(
                                    this._DL1[4], this.actor,
                                    round(this._DL1[5]
                                      - CustomLists.SummonEnemies[1][floor(this._GenINFO[132])]),
                                    round(this._DL1[6]
                                      - CustomLists.SummonEnemies[2][floor(this._GenINFO[132])]), 1
                                )
                                GrowImgInstREAL(this._DL1[4], 1, 1, 1, "OriginBotCenter")
                                AdjustImgInst("width", this._DL1[4], -100)
                                this._GenINFO[121].push(this._DL1)
                                if this._GenINFO[146] == 11:
                                    if "Boss6" == CustomLists.SummonEnemies[0][floor(this._GenINFO[132])]:
                                        AdjustImgInst("width", this._DL1[4], 200)
                                        AdjustImgInst("height", this._DL1[4], 200)
                                    else:
                                        AdjustImgInst("width", this._DL1[4], -300)
                                        AdjustImgInst("height", this._DL1[4], 300)
                                if Summoning("EndlessModifierID", 6, 99) == 1
                                    and this._GenINFO[125] > 1:
                                    this._GenINFO[125] = round(max(1, this._GenINFO[125]
                                      - 1))
                                    this._DL3 = []
                                    this._DL3.push(5)
                                    this._DL3.push(1)
                                    this._DL3.push(addImgInst("Blank.png"))
                                    this._GenINFO[131].push(this._DL3)
                                    this._DN1 = round((912
                                      + -448 * max(0, 1 - (this._GenINFO[125] + 1)
                                      / this._GenINFO[126])))
                                    attachImageToActor(this._DL3[2], this.actor, floor(this._DN1), 325, 1)
    elif this._UIinventory14On[63] == 1:
        save.ExpType = 0
        this._GenINFO[114] = -1
        for r in range(7):
            this._DN1 = 63 + r
            if r == 5:
                this._DN1 = 79
            elif r == 6:
                this._DN1 = 80
            if this._DN1 in (63, 65, 999, 999, 999):
                if this._UIinventory14On[floor(this._DN1)] == 1:
                    removeImage(this._UIinventory14[floor(this._DN1)])
                    this._UIinventory14On[floor(this._DN1)] = 0
            else:
                for index3 in range(len(this._UIinventory14On[floor(this._DN1)])):
                    if this._UIinventory14On[floor(this._DN1)][index3] == 1:
                        removeImage(this._UIinventory14[floor(this._DN1)][index3])
                        this._UIinventory14On[floor(this._DN1)][index3] = 0
        if this._UIinventory14On[92] == 1:
            removeImage(this._UIinventory14[92])
            this._UIinventory14On[92] = 0
        if this._UIinventory14On[93] == 1:
            removeImage(this._UIinventory14[93])
            this._UIinventory14On[93] = 0
        for r in range(len(this._GenINFO[131])):
            if this._GenINFO[131][r][0] == 2:
                this._DRI = r
                for index4 in range(len(this._GenINFO[131][floor(this._DRI)][2])):
                    removeImage(this._GenINFO[131][floor(this._DRI)][2][index4])
            elif this._GenINFO[131][r][0] != 1:
                removeImage(this._GenINFO[131][r][2])
        this._GenINFO[131] = []
        this._TRIGGEREDtext = "c"
        this._customEvent_SummonStuff()
        for r in range(floor(this._GenINFO[116])):
            this._GenINFO[115][r][4] = 2
        this._GenINFO[114] = -1
        this._GenINFO[117] = Summoning("ManaStart", 0, 0)
        this._GenINFO[118] = 0
        this._GenINFO[119] = 0
        this._GenINFO[122] = 0
        this._GenINFO[123] = this._GenINFO[124]
        this._GenINFO[125] = this._GenINFO[126]
        this._GenINFO[127] = this._GenINFO[128]
        this._GenINFO[129] = 0
        this._GenINFO[130] = 0
    if this._UIinventory14On[69] == 0:
        if save.MenuType2 == 60:
            this._TRIGGEREDtext = "y"
            this._customEvent_SummonStuff()
            this._UIinventory14[69] = addImgInst("SumUpgBG.png")
            attachImageToActor(this._UIinventory14[69], this.actor, 12, 8, 1)
            this._UIinventory14On[69] = 1
            while len(this._UIinventory14[70]) < len(CustomLists.SummonUPG):
                this._UIinventory14[70].push(addImgInst("Blank.png"))
                this._UIinventory14On[70].push(0)
            while len(this._UIinventory14[71]) < len(CustomLists.SummonUPG):
                this._UIinventory14[71].push(addImgInst("Blank.png"))
                this._UIinventory14On[71].push(0)
            for index5 in range(8):
                this._UIinventory14[95].push(addImgInst("SummSt" + index5 + ".png"))
                this._UIinventory14On[95].push(0)
            this._TRIGGEREDtext = "eg"
            this._customEvent_SummonStuff()
    elif this._UIinventory14On[69] == 1:
        if save.MenuType2 != 60:
            this._TRIGGEREDtext = "f"
            this._customEvent_SummonStuff()
        else:
            for index6 in range(9):
                if save.Summon[2][index6] != this._GenINFO[138][index6]:
                    this._TRIGGEREDtext = "g"
                    this._customEvent_SummonStuff()
                    this._GenINFO[138][index6] = save.Summon[2][index6]
            if this._GenINFO[136] != this._GenINFO[137]:
                this._TRIGGEREDtext = "h"
                this._customEvent_SummonStuff()
                this._GenINFO[137] = this._GenINFO[136]
    if save.MenuType2 == 59 and this._GenINFO[114] == 0:
        this._GenINFO[119] += 2 * Summoning("ManaRegen", 0, 0)
        if save.QuestComplete.Sussy_Gene2 == 0:
            if this._GenINFO[117] >= 2500:
                save.QuestStatus.Sussy_Gene2[0] = 1
            if round(this._GenINFO[123]) == 1 and round(this._GenINFO[125]) == 1:
                save.QuestStatus.Sussy_Gene2[1] = 1
        for r in range(len(this._GenINFO[120])):
            this._DL1 = this._GenINFO[120][r]
            this._DL1[8] -= 0.01
            this._DL1[3] = min(Summoning("UnitSpd", this._DL1[0], 0), this._DL1[3]
              + 0.2)
            if this._DL1[0] == 3 and this._DL1[5] >= 150:
                this._DL1[3] = 0
            if this._DL1[0] == 6 and this._DL1[5] >= 275:
                this._DL1[3] = 0
            if this._DL1[0] == 2:
                this._DL1[10] += 1
            this._DL1[5] += this._DL1[3] / 10
        for r in range(len(this._GenINFO[121])):
            this._DL1 = this._GenINFO[121][r]
            this._DL1[3] = min(Summoning("EnemySpd", this._DL1[0], 0), this._DL1[3]
              + 0.2)
            this._DL1[5] += this._DL1[3] / -10
        this._GenINFO[122] -= 1
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Summoning`, `_customEvent_SummonStuff`, `_customEvent_SummonUnitq`, `addImgInst`, `get_x`, `get_y`, `push`  
**Reads:** `CustomLists`, `ExpType`, `MenuType2`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `Summon`  

### _event_12

**Tables:** `SummonUPG`, `SummonUPG[*][0]`, `SummonUPG[*][1]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 60:
        if IsXYmouseWithinBounds(880, 950, 0, 40) == 1:
            save.MenuType2 = 0
        else:
            this._DN1 = 0
            if this._UIinventory14On[73] == 1:
                this._customEvent_SummonUPGq()
                this._GenINFO[177] = 20
            if this._DN1 == 0:
                for index in range(len(CustomLists.SummonUPG)):
                    if this._UIinventory14On[70][index] == 1
                        and DistanceEqn(CustomLists.SummonUPG[index][0] + 21, CustomLists.SummonUPG[index][1] + 21, getMouseX(), getMouseY()) < 27:
                        if index == this._GenINFO[136]:
                            this._GenINFO[136] = -1
                        else:
                            this._GenINFO[136] = index
                            this._DN1 = 1
                if this._DN1 == 0:
                    this._GenINFO[136] = -1
    if save.MenuType2 == 59:
        if (this._GenINFO[114] < 2 or this._GenINFO[114] == 6)
            and IsXYmouseWithinBounds(880, 950, 0, 25) == 1:
            save.MenuType2 = 0
            this._GenINFO[114] = -1
        if this._GenINFO[114] < 1 and IsXYmouseWithinBounds(510, 610, 305, 350) == 1:
            if save.OptionsListAccount[321] == 0:
                save.OptionsListAccount[321] = 1
            else:
                save.OptionsListAccount[321] = 0
        if this._GenINFO[114] > 2:
            if this._GenINFO[114] >= 6:
                save.MenuType2 = if this._GenINFO[146] == 11 then 0 else 61
                this._GenINFO[114] = -1
            if this._GenINFO[114] < 2.8:
                this._GenINFO[114] += 0.1
                AdjustImgInst(
                    "width", this._UIinventory14[80][0], 100
                    * this._UIinventory14[80][0].get_scaleX() + 25
                    * pow(100 / (100 * this._UIinventory14[80][0].get_scaleX()), 2)
                )
                AdjustImgInst(
                    "height", this._UIinventory14[80][0], 100
                    * this._UIinventory14[80][0].get_scaleY() + 25
                    * pow(100 / (100 * this._UIinventory14[80][0].get_scaleY()), 2)
                )
                GrowImgInstREAL(this._UIinventory14[80][0], 100, 100, 0.4, "None")
                setYForImage(
                    this._UIinventory14[80][0],
                    this._UIinventory14[80][0].get_y()
                      / Engine.SCALE - 50 * pow(500 / max(500, this._GenINFO[148]), 1)
                )
                if this._GenINFO[146] == 9:
                    moveImageTo(this._UIinventory14[80][0], 416, 115, 0.4, Easing.quadIn)
                else:
                    moveImageTo(this._UIinventory14[80][0], 420, 125, 0.4, Easing.quadIn)
                this._GenINFO[148] += 500 * pow(500 / max(500, this._GenINFO[148]), 2)
                for r in range(3):
                    this._DL3 = []
                    this._DL3.push(3)
                    this._DL3.push(1)
                    this._DL3.push(getExternalImage("ParticleY.png").clone())
                    if this._GenINFO[146] == 9:
                        if randomInt(1, 2) == 2:
                            temp = 0
                            if null == temp:
                                temp = 0
                            r = 202
                            s = 228
                            o = 255
                            u = 227
                            h = 253
                            if null == h:
                                h = 0
                            if null == u:
                                u = 0
                            if null == o:
                                o = 0
                            imageSwapColor(this._DL3[2], s << 16 | r << 8 | temp, o << 16 | u << 8 | h)
                        else:
                            temp = 0
                            r = 202
                            s = 228
                            h = 255
                            u = 155
                            imageSwapColor(this._DL3[2], s << 16 | r << 8 | temp, 233 << 16 | u << 8 | h)
                    elif randomInt(1, 2) == 2:
                        temp = 0
                        r = 202
                        s = 228
                        h = 227
                        u = 253
                        imageSwapColor(this._DL3[2], s << 16 | r << 8 | temp, 255 << 16 | u << 8 | h)
                    else:
                        temp = 0
                        r = 202
                        s = 228
                        h = 155
                        u = 248
                        imageSwapColor(this._DL3[2], s << 16 | r << 8 | temp, 255 << 16 | u << 8 | h)
                    this._DL3[2] = new BitmapWrapper(new Bitmap(this._DL3[2]))
                    this._GenINFO[131].push(this._DL3)
                    this._DN1 = randomInt(0, 365)
                    attachImageToActor(
                        this._DL3[2], this.actor,
                        floor(474 + 25 * Math.sin(0.01745329251994278 * this._DN1)),
                        floor(162 + 25 * Math.cos(0.01745329251994278 * this._DN1)), 1
                    )
                    moveImageTo(
                        this._DL3[2], 474
                        + 90 * Math.sin(0.01745329251994278 * this._DN1), 162
                        + 90 * Math.cos(0.01745329251994278
                          * this._DN1), randomFloatBetween(0.7, 0.9), Easing.quadOut
                    )
                    GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                    this._DN1 = randomInt(4, 6)
                    GrowImgInstREAL(this._DL3[2], 100
                      * this._DN1, 100 * this._DN1, 0.01, "Normal Out")
                    fadeImageTo(this._DL3[2], 0, randomFloatBetween(0.6, 0.7), Easing.expoIn)
                if this._GenINFO[114] >= 2.8:
                    this._DN1 = Summoning("WinBonus", -1, 0)
                    this._GenINFO[114] = 4
                    runLater(900, this.actor) given t:
                        this._GenINFO[114] = 5
                        runLater(2500, this.actor):
                            this._GenINFO[114] = 6
                    removeImage(this._UIinventory14[80][0])
                    if this._GenINFO[146] == 9:
                        this._UIinventory14[80][0] = addImgInst("SumChestB1.png")
                        attachImageToActor(this._UIinventory14[80][0], this.actor, 416, 85, 1)
                    else:
                        this._UIinventory14[80][0] = addImgInst("SumChest1.png")
                        attachImageToActor(this._UIinventory14[80][0], this.actor, 420, 95, 1)
                    GrowImgInstREAL(this._UIinventory14[80][0], 1, 1, 1, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory14[80][0], 40)
                    AdjustImgInst("height", this._UIinventory14[80][0], 40)
                    setFilterForImage(
                        this._UIinventory14[80][0],
                        createBrightnessFilter(100)
                    )
                    GrowImgInstREAL(this._UIinventory14[80][0], 150, 150, 2.4, "Bounce Out")
                    runLater(1050, this.actor):
                        GrowImgInstREAL(this._UIinventory14[80][0], 100, 100, 0.8, "None")
                    runLater(100, this.actor) given i:
                        clearFiltersForImage(this._UIinventory14[80][0])
                        i = 0
                        while i < 15:
                            i += 1
                            this._DL3 = []
                            this._DL3.push(3)
                            this._DL3.push(1)
                            this._DL3.push(getExternalImage("ParticleY.png").clone())
                            if this._GenINFO[146] == 9:
                                if randomInt(1, 2) == 2:
                                    n = 228
                                    a = 202
                                    s = 0
                                    if null == s:
                                        s = 0
                                    if null == a:
                                        a = 0
                                    if null == n:
                                        n = 0
                                    r = 255
                                    temp = 227
                                    o = 253
                                    if null == o:
                                        o = 0
                                    if null == temp:
                                        temp = 0
                                    if null == r:
                                        r = 0
                                    imageSwapColor(this._DL3[2], n << 16 | a << 8 | s, r << 16 | temp << 8 | o)
                                else:
                                    s = 0
                                    a = 202
                                    n = 228
                                    o = 255
                                    temp = 155
                                    imageSwapColor(this._DL3[2], n << 16 | a << 8 | s, 233 << 16 | temp << 8 | o)
                            elif randomInt(1, 2) == 2:
                                s = 0
                                a = 202
                                n = 228
                                o = 227
                                temp = 253
                                imageSwapColor(this._DL3[2], n << 16 | a << 8 | s, 255 << 16 | temp << 8 | o)
                            else:
                                s = 0
                                a = 202
                                n = 228
                                o = 155
                                temp = 248
                                imageSwapColor(this._DL3[2], n << 16 | a << 8 | s, 255 << 16 | temp << 8 | o)
                            this._DL3[2] = new BitmapWrapper(new Bitmap(this._DL3[2]))
                            this._GenINFO[131].push(this._DL3)
                            this._DN1 = randomInt(110, 250)
                            this._DN2 = randomInt(90, 150)
                            this._DN3 = randomInt(20, 30)
                            attachImageToActor(
                                this._DL3[2], this.actor,
                                floor(474 + this._DN3
                                  * Math.sin(0.01745329251994278 * this._DN1)),
                                floor(162 + this._DN3
                                  * Math.cos(0.01745329251994278 * this._DN1)), 1
                            )
                            moveImageTo(
                                this._DL3[2], 474
                                + this._DN2 * Math.sin(0.01745329251994278
                                  * this._DN1), 162
                                + this._DN2 * Math.cos(0.01745329251994278
                                  * this._DN1), randomFloatBetween(1.2, 1.5), Easing.quadOut
                            )
                            GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                            this._DN1 = randomInt(4, 6)
                            GrowImgInstREAL(this._DL3[2], 100
                              * this._DN1, 100 * this._DN1, 0.01, "Normal Out")
                            fadeImageTo(this._DL3[2], 0, randomFloatBetween(1.1, 1.2), Easing.quadIn)
        if this._GenINFO[114] == -1 and IsXYmouseWithinBounds(365, 489, 16, 48) == 1:
            if save.Summon[3][0] > 0 or save.CurrentMap == 216:
                this._GenINFO[167][0] = 0
                this._GenINFO[167][1] = 0
                this._GenINFO[167][7] = 0
                this._GenINFO[167][8] = 0
                save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] = 0
                this._GenINFO[179] = 0
                this._GenINFO[114] = 0
                this._GenINFO[185] = 0
                if this._GenINFO[146] == 11:
                    this._GenINFO[127] = 10
                for index2 in range(floor(this._GenINFO[116])):
                    this._GenINFO[115][index2][4] = -1
                    this._TRIGGEREDtext = "a" + index2
                    this._customEvent_SummonStuff()
                if save.CurrentMap != 216:
                    save.Summon[3][0] = round(save.Summon[3][0] - 1)
                else:
                    save.PixelHelperActor[25].ActorEvents_670._GenINFO[190] = 1
                this._GenINFO[174] = save.OptionsListAccount[319]
                i = this._GenINFO
                s = save.KRbest
                i[180] = s[("SummzTrz" + Thingies("SumStoneType", 0, 0))]
                if this._UIinventory14On[92] == 1:
                    fadeImageTo(this._UIinventory14[92], 0, 0.3, Easing.linear)
                if this._UIinventory14On[93] == 1:
                    fadeImageTo(this._UIinventory14[93], 0, 0.3, Easing.linear)
            else:
                GemShop(2, 4, 5)
        if this._GenINFO[114] == 0:
            if IsXYmouseWithinBounds(20, 139, 441, 473) == 1:
                if Summoning("SummUpgBonus", 24, 0) >= 1
                    and this._GenINFO[117] >= Summoning("RerollCost", 0, 0):
                    this._GenINFO[164] = 0
                    this._GenINFO[117] -= Summoning("RerollCost", 0, 0)
                    this._GenINFO[130] += 1
                    for index3 in range(floor(this._GenINFO[116])):
                        this._GenINFO[115][index3][4] = 2
            elif IsXYmouseWithinBounds(0, 960, 20 + 29 * this._GenINFO[144][0], 344 - 29 * this._GenINFO[144][1]) == 1:
                this._customEvent_SummonUnitq()
            elif IsXYmouseWithinBounds(146, 832, 359, 472) == 1
                or getMouseY() > 55
                and getMouseY() < 350:
                if this._GenINFO[165] == 0:
                    runLater(4000, this.actor):
                        this._GenINFO[165] = 0
                this._GenINFO[165] = 1
            this._GenINFO[176] = 30
```

**Uses:** `AdjustImgInst`, `DistanceEqn`, `GemShop`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Summoning`, `Thingies`, `_customEvent_SummonStuff`, `_customEvent_SummonUPGq`, `_customEvent_SummonUnitq`, `addImgInst`, `clone`, `get_scaleX`, `get_scaleY`, `get_y`, `push`  
**Reads:** `CurrentMap`, `CustomLists`, `KRbest`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `Summon`  

### _event_13

**Inputs:** `graphics`, `i`, `s`

**Tables:** `SummonEnemies[10][*]`, `SummonEnemies[12][*]`, `SummonEnemies[1][*]`, `SummonEnemies[2][*]`, `SummonEnemies[4][*]`, `SummonEnemies[5][*]`, `SummonEnemies[6][*]`, `SummonEnemies[7][*]`, `SummonEnemies[9][*]`, `SummonUPG[*][0]`, `SummonUPG[*][10]`, `SummonUPG[*][11]`, `SummonUPG[*][1]`, `SummonUPG[*][2]`, `SummonUPG[*][3]`, `SummonUPG[*][8]`, `SummonUnits[*][0]`, `SummonUnits[*][2]`, `SummonUnits[*][3]`, `SummonUnits[0][0]`

```python
Summon_entry = save.Summon[0][floor(this._GenINFO[136])]
SummonUPG_entry3 = CustomLists.SummonUPG[floor(this._DRI)][1]
SummonUPG_entry2 = CustomLists.SummonUPG[floor(this._DRI)][0]
SummonUnits_entry = CustomLists.SummonUnits[floor(this._DL1[0])][0]
SummonUPG_entry = CustomLists.SummonUPG[floor(this._GenINFO[136])][8]
if this.wrapper.enabled:
    if save.MenuType2 == 60:
        _UIinventory14_value = this._UIinventory14[73].get_x() / Engine.SCALE
        graphics.setFont(getFont(95))
        for temp in range(len(this._UIinventory14On[70])):
            this._DRI = temp
            if this._UIinventory14On[70][floor(this._DRI)] == 1:
                setXForImage(
                    this._UIinventory14[70][floor(this._DRI)], 2
                    * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2
                )
                setYForImage(
                    this._UIinventory14[70][floor(this._DRI)], 2
                    * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9) + SummonUPG_entry3
                )
                setXForImage(
                    this._UIinventory14[71][floor(this._DRI)], 2
                    * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2
                )
                setYForImage(
                    this._UIinventory14[71][floor(this._DRI)], 2
                    * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9) + SummonUPG_entry3
                )
                this._DN2 = 1
                this._DN1 = 1
                if this._UIinventory14On[73] == 1
                    and round(2 * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9) + SummonUPG_entry3 - 9) > this._UIinventory14[73].get_y() / Engine.SCALE - 10
                    and round(2 * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9) + SummonUPG_entry3 - 9) < this._UIinventory14[73].get_y() / Engine.SCALE + 145:
                    if round(2 * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2 + 30) > _UIinventory14_value - 12
                        and round(2 * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2 + 30) < _UIinventory14_value + 332:
                        this._DN1 = 0
                    if round(2 * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2 + -8) > _UIinventory14_value - 12
                        and round(2 * Trigg("sin", 0.083 * this._DRI, 0.75) + SummonUPG_entry2 + -8) < _UIinventory14_value + 332:
                        this._DN2 = 0
                if this._GenINFO[136] == temp:
                    this._DN2 = 1
                    this._DN1 = 1
                if save.Summon[0][temp] == CustomLists.SummonUPG[temp][8]:
                    this._DN1 = 0
                if this._DN1 == 1:
                    this._DN3 = save.Summon[2][floor(CustomLists.SummonUPG[temp][2])]
                    this._DN4 = Summoning("UpgCost", temp, 0)
                    if this._DN4 < 1000:
                        this._DN4 = ceil(this._DN4)
                    if this._DN3 >= this._DN4:
                        graphics.drawString(
                            "₣",
                            round(2 * Trigg("sin", 0.083 * this._DRI, 0.75)
                              + SummonUPG_entry2 + 30),
                            round(2 * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9)
                              + SummonUPG_entry3 - 9)
                        )
                if this._DRI in save.Holes[28] and this._DN2 == 1:
                    graphics.drawString(
                        "纤",
                        round(2 * Trigg("sin", 0.083 * this._DRI, 0.75)
                          + SummonUPG_entry2 + -8),
                        round(2 * Trigg("cos", 0.2 + 0.083 * this._DRI, 0.9)
                          + SummonUPG_entry3 - 9)
                    )
        this._DT1 = "433,217;399,239;474,232;408,276;494,267;432,312;473,303;0,0;"
        if Spelunk("DoWeHaveLoreN1", 4, 0) == 1:
            this._DT1 = "434,210;392,220;472,229;378,258;492,264;397,290;468,295;429,305"
        for temp in range(8):
            if Summoning("SummRockUnlocked", temp, 0) == 1
                and this._UIinventory14On[95][temp] == 1:
                setXForImage(
                    this._UIinventory14[95][temp], 2
                    * Trigg("sin", 0.5 + 0.183 * temp, 0.75)
                      + str(this._DT1.split(";")[temp]).split(",")[0]
                )
                setYForImage(
                    this._UIinventory14[95][temp], 2
                    * Trigg("cos", 0.2 + 0.283 * temp, 0.9)
                      + str(this._DT1.split(";")[temp]).split(",")[1]
                )
        if Holes("Gambit_SummoningDoublersLeft", 0, 0) >= 1:
            graphics.drawString("纤", 27, 419)
            graphics.setFont(getFont(652))
            graphics.drawString(
                round(Holes("Gambit_SummoningDoublersLeft", 0, 0)) + "_LEFT", 53, 422
            )
        graphics.setFont(getFont(109))
        this._DT3 = save.UserInfo[0] + "'s_Army_of_Slime"
        graphics.drawString("グ", 910, 36)
        graphics.drawString(
            this._DT3,
            round(908 - graphics.font.getTextWidth(this._DT3) / Engine.SCALE), 39
        )
        this._DN1 = Summoning("UnitDMG", -1, 0)
        this._DN2 = Summoning("UnitHP", -1, 0)
        this._DT1 = str(NotateNumber(this._DN1, "Big"))
        if this._DN1 < 10000000:
            this._DT1 = str(CommaNotation(floor(this._DN1)))
        this._DT2 = str(NotateNumber(this._DN2, "Big"))
        if this._DN2 < 10000000:
            this._DT2 = str(CommaNotation(floor(this._DN2)))
        graphics.setFont(getFont(74))
        graphics.drawString(
            "`",
            round(round(986 - (getFont(109).getTextWidth(this._DT1)
              / Engine.SCALE + getFont(109).getTextWidth(this._DT2)
              / Engine.SCALE + 104))), 53
        )
        graphics.drawString(
            "~",
            round(
                round(
                    986
                    - (
                        getFont(109).getTextWidth(this._DT1) / Engine.SCALE
                        + getFont(109).getTextWidth(this._DT2) / Engine.SCALE + 104
                    )
                ) + 7
                + getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 3 + 16
            ), 53
        )
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DT1,
            round(
                round(
                    986
                    - (
                        getFont(109).getTextWidth(this._DT1) / Engine.SCALE
                        + getFont(109).getTextWidth(this._DT2) / Engine.SCALE + 104
                    )
                ) + 16
            ), 56
        )
        graphics.drawString(
            this._DT2,
            round(
                round(
                    986
                    - (
                        getFont(109).getTextWidth(this._DT1) / Engine.SCALE
                        + getFont(109).getTextWidth(this._DT2) / Engine.SCALE + 104
                    )
                ) + 23
                + getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 4 + 16
            ), 56
        )
        graphics.setFont(getFont(628))
        for temp in range(round(7 + Spelunk("DoWeHaveLoreN1", 4, 0))):
            if Summoning("SummRockUnlocked", temp, 0) == 1:
                graphics.setFont(getFont(628))
                this._DT1 = str(this._GenINFO[139]).charAt(temp)
                graphics.drawString(this._DT1, round(32 + 84 * temp), 36)
                graphics.setFont(fontorealz("SumCozt", temp))
                graphics.drawString(
                    str(NotateNumber(save.Summon[2][temp], "Big")).toUpperCase(), round(52
                      + 84 * temp), 39
                )
        if this._GenINFO[136] != -1 and this._UIinventory14On[73] == 1:
            if isMouseDown():
                this._GenINFO[177] -= 1
                if this._GenINFO[177] <= 0:
                    this._customEvent_SummonUPGq()
                    this._GenINFO[177] = 4
            this._DN1 = _UIinventory14_value
            this._DN2 = this._UIinventory14[73].get_y() / Engine.SCALE
            graphics.setFont(getFont(472))
            this._DT1 = str(CustomLists.SummonUPG[floor(this._GenINFO[136])][3])
            graphics.drawString(this._DT1, round(this._DN1 + 76), round(this._DN2 + 23))
            graphics.setFont(getFont(472))
            if SummonUPG_entry < 9000:
                this._DT1 = "Lv." + Summon_entry + "/" + SummonUPG_entry
            else:
                this._DT1 = "Lv." + Summon_entry
            if Summon_entry == SummonUPG_entry:
                graphics.setFont(getFont(324))
                this._DT1 = "MAX_LV"
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 283 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 23)
            )
            if Summon_entry != SummonUPG_entry:
                graphics.setFont(getFont(628))
                this._DT1 = str(this._GenINFO[139]).charAt(floor(CustomLists.SummonUPG[floor(this._GenINFO[136])][2]))
                graphics.drawString(this._DT1, round(this._DN1
                  + 72), round(this._DN2 + 43))
                this._DN3 = save.Summon[2][floor(CustomLists.SummonUPG[floor(this._GenINFO[136])][2])]
                this._DN4 = Summoning("UpgCost", this._GenINFO[136], 0)
                if this._DN4 < 1000:
                    this._DN4 = ceil(this._DN4)
                graphics.setFont(fontorealz("SumCozt", CustomLists.SummonUPG[floor(this._GenINFO[136])][2]))
                if this._DN3 < this._DN4:
                    graphics.setFont(getFont(585))
                    graphics.drawString("[", round(this._DN1
                      + 247), round(this._DN2
                      + 41))
                    graphics.setFont(getFont(74))
                this._DT1 = "COST;" + NotateNumber(this._DN4, "Big")
                graphics.drawString(this._DT1, round(this._DN1
                  + 92), round(this._DN2 + 46))
            else:
                graphics.setFont(getFont(585))
                graphics.drawString("[", round(this._DN1 + 247), round(this._DN2 + 41))
            if (Holes("GambitBonuses", 0, 0) > 0 or Holes("Gambit_SummoningDoublersLeft", 0, 0) > 0)
                and CustomLists.SummonUPG[floor(this._GenINFO[136])][10] == 1:
                graphics.setFont(getFont(628))
                if this._GenINFO[136] in save.Holes[28]:
                    graphics.drawString("糕", round(this._DN1
                      + 313), round(this._DN2
                      + 5))
                else:
                    graphics.drawString("紫", round(this._DN1
                      + 315), round(this._DN2
                      + 6))
                    if Holes("Gambit_SummoningDoublersLeft", 0, 0) <= 0:
                        graphics.drawString("糖", round(this._DN1
                          + 315), round(this._DN2
                          + 6))
            graphics.setFont(getFont(109))
            this._DL1 = []
            this._DL1.push(265)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DT1 = str(CustomLists.SummonUPG[floor(this._GenINFO[136])][11])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(CommaNotation(Summoning("SummUpgBonus", this._GenINFO[136], 0)))
            )
            this._DT1 = StringTools.replace(this._DT1, ">", str(round(100
              + Summoning("SummUpgBonus", this._GenINFO[136], 0))
              / 100))
            this._DT1 = StringTools.replace(
                this._DT1, "|",
                str(timeDisp2(save.TimeAway.ShopRestock + 86400 * save.Summon[3][3]))
            )
            if this._GenINFO[136] in (0, 11, 18, 27, 38, 46, 54, 73):
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    str(CommaNotation(Summoning("SummUpgBonus", this._GenINFO[136], 0)
                      * Summoning("SummVictories", "0 11 18 27 38 46 54 73".split(" ").indexOf(str(this._GenINFO[136])), 0)))
                )
            elif this._GenINFO[136] in (65, 66, 67, 30, 40, 52, 58, 80):
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    str(CommaNotation(Summoning("SummUpgBonus", this._GenINFO[136], 0)
                      * save.Lv0[18]))
                )
            elif this._GenINFO[136] == 49
                or this._GenINFO[136] == 57
                or this._GenINFO[136] == 72:
                this._DT1 = StringTools.replace(this._DT1, "}", str(round(10000
                  * (1 - 1 / (1 + Summoning("SummUpgBonus", this._GenINFO[136], 0) / 100)))
                  / 100))
            elif this._GenINFO[136] == 60 or this._GenINFO[136] == 61:
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    str(CommaNotation(round(Summoning("SummUpgBonus", this._GenINFO[136], 0)
                      * max(0, this._GenINFO[170]))))
                )
            elif this._GenINFO[136] == 62
                or this._GenINFO[136] == 63
                or this._GenINFO[136] == 64:
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    str(CommaNotation(round(Summoning("SummUpgBonus", this._GenINFO[136], 0)
                      * save.OptionsListAccount[319])))
                )
            elif this._GenINFO[136] == 68:
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    str(CommaNotation(Summoning("UnitDMG", -1, 0)
                      * (Summoning("SummUpgBonus", 68, 0) / 100)))
                )
            elif this._GenINFO[136] == 75:
                this._DT1 = StringTools.replace(this._DT1, "}", str(round(10000
                  * (1 - 1 / (1 + Summoning("SummUpgBonus", 75, 0) * max(0, this._GenINFO[170]) / 100)))
                  / 100))
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index]),
                    round(this._DN1 + 174 - graphics.font.getTextWidth(str(this._DL2[index]))
                      / Engine.SCALE / 2), round(this._DN2
                      + 103 + 17 * index - 8.5
                      * (len(this._DL2) - 1))
                )
    if save.MenuType2 == 59:
        if this._UIinventory14On[93] == 1:
            graphics.setFont(getFont(472))
            graphics.alpha = round(100 * this._UIinventory14[93].get_alpha()) / 100
            this._DN2 = this._UIinventory14[93].get_x() / Engine.SCALE
            this._DN3 = this._UIinventory14[93].get_y() / Engine.SCALE
            this._DL1 = str(CustomLists.SummonEnemies[12][floor(Summoning("EndlessModifierID", 0, 0))]).split("|")
            this._DT1 = this._DL1[0] + "_Card"
            graphics.drawString(
                this._DT1,
                round(this._DN2 + (120 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), round(this._DN3
                  + 11)
            )
            graphics.setFont(getFont(109))
            for index2 in range(round(len(this._DL1) - 1)):
                this._DT1 = str(this._DL1[round(1 + index2)])
                graphics.drawString(
                    this._DT1,
                    round(this._DN2 + (120 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(this._DN3
                      + 50 + 20 * index2 - 10
                      * round(len(this._DL1) - 2))
                )
            graphics.alpha = 1
        if this._GenINFO[143][9] > 15:
            graphics.alpha = if this._GenINFO[114] == 0 then 0.3 else if this._GenINFO[114] == -1 then 0.85 else 0
            graphics.setFont(getFont(675))
            graphics.drawString("옆", 384, 318)
            graphics.setFont(getFont(544))
            if save.OptionsListAccount[321] == 0:
                graphics.drawString("m", 536, 322)
            else:
                graphics.drawString("n", 562, 322)
            graphics.alpha = 1
        if this._GenINFO[114] == -1:
            graphics.setFont(getFont(628))
            if save.CurrentMap == 216:
                graphics.drawString("競", 346, 21)
            else:
                graphics.drawString("€", 346, 21)
            if save.CurrentMap == 216:
                this._DN2 = save.Holes[11][round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[188]
                  + 65)]
                this._DT2 = if this._DN2 < 60 then floor(10 * this._DN2)
                  / 10 + "sec" else floor(this._DN2 / 60)
                  + "min_" + floor(10 * (this._DN2 - 60 * floor(this._DN2 / 60)))
                  / 10 + "sec"
                graphics.setFont(FontyType("Gambit", save.PixelHelperActor[25].ActorEvents_670._GenINFO[188], 0))
                graphics.drawString("Best_Time:" + this._DT2, 516, 27)
            else:
                for index3 in range(floor(save.Summon[3][0])):
                    graphics.drawString("£", round(542 + 19 * index3), 25)
                if save.Summon[3][0] <= 0:
                    graphics.drawString("咩", 380, 24)
                    graphics.setFont(getFont(315))
                    this._DT2 = floor(save.TimeAway.ShopRestock
                      / 3600) + ("hr_" + ceil((save.TimeAway.ShopRestock
                      - 3600 * floor(save.TimeAway.ShopRestock / 3600))
                      / 60) + "min")
                    graphics.drawString(this._DT2, 537, 46)
        elif save.CurrentMap == 216:
            this._DN2 = save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
            if this._DN2 < 60:
                this._DT2 = floor(10 * this._DN2) / 10 + "_sec"
                if "." not in this._DT2:
                    this._DT2 = floor(10 * this._DN2) / 10 + ".0_sec"
            else:
                this._DT2 = floor(this._DN2 / 60)
                  + "_min_" + floor(10 * (this._DN2 - 60 * floor(this._DN2 / 60)))
                  / 10 + "_sec"
                if "." not in this._DT2:
                    this._DT2 = floor(this._DN2 / 60)
                      + "_min_" + floor(10 * (this._DN2 - 60 * floor(this._DN2 / 60)))
                      / 10 + ".0_sec"
            graphics.setFont(FontyType("Gambit", save.PixelHelperActor[25].ActorEvents_670._GenINFO[188], 0))
            graphics.drawString(
                this._DT2, 475
                - graphics.font.getTextWidth(this._DT2) / Engine.SCALE / 2, 27
            )
        if this._UIinventory14On[80][0] == 1:
            this._UIinventory14[80][0].set_rotation(Math.sin(0.01745329251994278
              * this._GenINFO[148]) * this._GenINFO[148]
              / 1000 * 17)
            this._GenINFO[148] = max(0, this._GenINFO[148] - 20)
        if this._GenINFO[114] >= 5:
            this._GenINFO[114] = min(6, this._GenINFO[114] + 0.008)
            graphics.setFont(getFont(472))
            this._DT2 = str(CustomLists.SummonEnemies[6][floor(CustomLists.SummonEnemies[5][floor(this._GenINFO[132])]
              - 1)])
            this._DT2 = StringTools.replace(
                this._DT2, "{",
                str(NotateNumber(3.5 * CustomLists.SummonEnemies[7][floor(this._GenINFO[132])], "Big"))
            )
            this._DT2 = StringTools.replace(
                this._DT2, "<",
                str(NotateNumber(1 + 3.5 * CustomLists.SummonEnemies[7][floor(this._GenINFO[132])]
                  / 100, "MultiplierInfo"))
            )
            this._DT2 = StringTools.replace(this._DT2, "#", "")
            if this._GenINFO[146] == 9:
                this._DT2 = str(CustomLists.SummonEnemies[6][floor(CustomLists.SummonEnemies[9][round(this._GenINFO[174]
                  - 40 * floor(this._GenINFO[174] / 40))]
                  - 1)])
                this._DT2 = StringTools.replace(
                    this._DT2, "{",
                    str(NotateNumber(CustomLists.SummonEnemies[10][round(this._GenINFO[174]
                      - 40 * floor(this._GenINFO[174] / 40))], "Big"))
                )
                this._DT2 = StringTools.replace(
                    this._DT2, "<",
                    str(NotateNumber(1 + CustomLists.SummonEnemies[10][round(this._GenINFO[174]
                      - 40 * floor(this._GenINFO[174] / 40))]
                      / 100, "MultiplierInfo"))
                )
                this._DT2 = StringTools.replace(this._DT2, "#", "")
                this._DT1 = "忙"
                while graphics.font.getTextWidth(this._DT1 + "忆") / Engine.SCALE < graphics.font.getTextWidth(this._DT2) / Engine.SCALE + 25:
                    this._DT1 += "忆"
                this._DT1 += "德"
            else:
                if this._GenINFO[146] == 11:
                    this._DT2 = max(2, 1 + Thingies("SumStoneTrialz", Thingies("SumStoneType", 0, 0), 0))
                      + ("x_bonus_from_all_" + "White Green Yellow Blue Purple Red Cyan".split(" ")[floor(Thingies("SumStoneType", 0, 0))]
                      + "_Summoning_Upgrades")
                this._DT1 = "青"
                while graphics.font.getTextWidth(this._DT1 + "雏") / Engine.SCALE < graphics.font.getTextWidth(this._DT2) / Engine.SCALE + 12:
                    this._DT1 += "雕"
                this._DT1 += "雏"
            this._DN1 = 30 * pow(max(0, this._GenINFO[114] - 5), 0.5)
            graphics.alpha = 100 * pow(max(0, this._GenINFO[114] - 5), 0.5) / 100
            graphics.drawString(
                this._DT1, 475
                - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2, 137 - (this._DN1 + 7)
            )
            graphics.drawString(
                this._DT2, 475
                - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2, 137 - this._DN1
            )
            graphics.alpha = 1
        graphics.setFont(getFont(109))
        graphics.drawString("グ", 35, 24)
        graphics.drawString(
            "___"
            + save.UserInfo[0] + "'s_Army_of_Slime", 35, 27
        )
        if not (Thingies("SumStoneType", 0, 0) != 1
            and Thingies("SumStoneType", 0, 0) != 6
            and this._GenINFO[146] != 1
            and this._GenINFO[146] != 6
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] != 4):
            graphics.setFont(getFont(137))
        if not (Thingies("SumStoneType", 0, 0) != 2
            and this._GenINFO[146] != 2
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] != 0):
            graphics.setFont(getFont(223))
        if not (Thingies("SumStoneType", 0, 0) != 3
            and this._GenINFO[146] != 3
            and save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] != 1):
            graphics.setFont(getFont(475))
        if Thingies("SumStoneType", 0, 0) == 4
            or this._GenINFO[146] == 4
            or save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 2:
            graphics.setFont(getFont(352))
        elif Thingies("SumStoneType", 0, 0) == 5
            or this._GenINFO[146] == 5
            or save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 3:
            graphics.setFont(getFont(315))
        elif this._GenINFO[146] == 9:
            graphics.setFont(getFont(475))
        this._DT1 = str(CustomLists.SummonEnemies[4][floor(this._GenINFO[132])])
        if Thingies("SumStoneType", 0, 0) >= 0
            and Thingies("SumStoneTrialz", Thingies("SumStoneType", 0, 0), 0) > 0:
            this._DT1 += "temp" + round(
                Thingies(
                    "SumStoneTrialz",
                    Thingies("SumStoneType", 0, 0), 0
                ) + 1
            )
        graphics.drawString(
            this._DT1,
            round(897 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 27
        )
        graphics.setFont(getFont(628))
        if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] >= 0:
            graphics.drawString(
                str(this._GenINFO[139]).charAt(floor(10
                  + save.PixelHelperActor[25].ActorEvents_670._GenINFO[188])), 900, 23
            )
        elif Thingies("SumStoneType", 0, 0) >= 0:
            graphics.drawString(
                str(this._GenINFO[139]).charAt(floor(Thingies("SumStoneType", 0, 0))), 900, 23
            )
        else:
            graphics.drawString(str(this._GenINFO[139]).charAt(floor(this._GenINFO[146])), 900, 23)
        this._DN1 = Summoning("UnitDMG", -1, 0)
        this._DN2 = Summoning("UnitHP", -1, 0)
        this._DT1 = str(NotateNumber(this._DN1, "Big"))
        if this._DN1 < 10000000:
            this._DT1 = str(CommaNotation(floor(this._DN1)))
        this._DT2 = str(NotateNumber(this._DN2, "Big"))
        if this._DN2 < 10000000:
            this._DT2 = str(CommaNotation(floor(this._DN2)))
        graphics.setFont(getFont(74))
        graphics.drawString("`", 38, 42)
        graphics.drawString(
            "~",
            round(
                getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 3 + 16 + 45
            ), 42
        )
        graphics.setFont(getFont(109))
        graphics.drawString(this._DT1, 54, 45)
        graphics.drawString(
            this._DT2,
            round(
                getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 4 + 16 + 61
            ), 45
        )
        this._DN1 = Summoning("EnemyHP", -1, 0)
        if this._GenINFO[146] == 11 and len(this._GenINFO[121]) > 0:
            this._DN1 = this._GenINFO[121][0][1]
        this._DN2 = Summoning("EnemyDMG", -1, 0)
        this._DT1 = str(NotateNumber(this._DN1, "Big"))
        if this._DN1 < 10000000:
            this._DT1 = str(CommaNotation(ceil(this._DN1)))
        this._DT2 = str(NotateNumber(this._DN2, "Big"))
        if this._DN2 < 10000000:
            this._DT2 = str(CommaNotation(ceil(this._DN2)))
        graphics.setFont(getFont(109))
        graphics.drawString(
            this._DT1,
            round(917 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 45
        )
        graphics.drawString(
            this._DT2,
            round(
                917
                - (
                    graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 28
                    + graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                )
            ), 45
        )
        graphics.setFont(getFont(74))
        graphics.drawString(
            "|",
            round(
                917
                - (
                    getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 17
                )
            ), 42
        )
        graphics.drawString(
            "=",
            round(
                917
                - (
                    getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 45
                    + getFont(109).getTextWidth(this._DT2) / Engine.SCALE
                )
            ), 42
        )
        if this._GenINFO[165] == 1:
            graphics.setFont(getFont(628))
            graphics.drawString(
                "诅", 37,
                round(241 + 8 * Trigg("sin", 0, 2))
            )
            graphics.drawString("评", 225, 312)
        graphics.setFont(getFont(628))
        this._DN2 = 366 + 75 * max(0, 1
          - this._GenINFO[117] / round(Summoning("MaxMana", 0, 0)))
        if this._DN2 < 439:
            graphics.drawString("P", 29, this._DN2)
        AdjustImgInst(
            "height", this._UIinventory14[65], 7500
            * max(0, 1 - this._GenINFO[117] / round(Summoning("MaxMana", 0, 0)))
        )
        graphics.setFont(getFont(336))
        graphics.drawString("œ", 38, 383)
        this._DT1 = "Œ" + CommaNotation(max(0, this._GenINFO[117]))
        graphics.drawString(
            this._DT1,
            round(85 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 396
        )
        if Summoning("SummUpgBonus", 24, 0) >= 1:
            graphics.setFont(getFont(472))
            this._DN1 = Summoning("RerollCost", 0, 0)
            this._DT1 = this._DN1 + "齐"
            graphics.drawString(
                this._DT1,
                round(139 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 452
            )
            if this._GenINFO[117] < Summoning("RerollCost", 0, 0):
                graphics.drawString("话", 28, 445)
        else:
            graphics.setFont(getFont(628))
            graphics.drawString("[", 29, 446)
        if this._GenINFO[114] == 0:
            if this._GenINFO[119] > 100:
                this._GenINFO[117] += floor(this._GenINFO[119] / 100)
                this._GenINFO[119] -= 100 * floor(this._GenINFO[119] / 100)
            if this._GenINFO[117] > Summoning("MaxMana", 0, 0):
                if Summoning("SummUpgBonus", 14, 0) >= 1:
                    this._GenINFO[118] += 1
                else:
                    this._GenINFO[117] = Summoning("MaxMana", 0, 0)
        this._GenINFO[162] = 0
        for temp in range(len(this._GenINFO[120])):
            if this._GenINFO[120][temp][0] == 3:
                this._GenINFO[162] += Summoning("SummUpgBonus", 17, 0)
        graphics.setFont(getFont(251))
        if this._GenINFO[162] > 0.5:
            graphics.drawString("+" + floor(this._GenINFO[162]) + "%", 31, 427)
        graphics.setFont(getFont(244))
        if this._GenINFO[163] > 0.5:
            this._DT1 = "+" + floor(this._GenINFO[163]) + "%"
            graphics.drawString(
                this._DT1,
                round(139 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 427
            )
        graphics.setFont(getFont(628))
        this._DN1 = 26 + 447 * max(0, 1 - this._GenINFO[123] / this._GenINFO[124])
        graphics.alpha = max(0, min(100, 10 * (461 - this._DN1))) / 100
        graphics.drawString("%", round(this._DN1), 346)
        this._DN1 = round(912 + -448
          * max(0, 1 - this._GenINFO[125] / this._GenINFO[126]))
        graphics.alpha = max(0, min(100, 10 * (this._DN1 - 475))) / 100
        graphics.drawString("^", this._DN1, 346)
        AdjustImgInst("width", this._UIinventory14[64][0], 44700
          * max(0, 1 - this._GenINFO[123] / this._GenINFO[124]))
        AdjustImgInst("width", this._UIinventory14[64][1], -44800
          * max(0, 1 - this._GenINFO[125] / this._GenINFO[126]))
        graphics.alpha = 1
        s = floor(this._GenINFO[116])
        for temp in range(s):
            SummonUnits_entry = CustomLists.SummonUnits[floor(this._GenINFO[115][temp][0])][3]
            if this._UIinventory14On[67][temp] == 1:
                graphics.setFont(getFont(336))
                this._DN1 = round(146 + 111 * temp) + 55
                this._DN2 = this._UIinventory14[67][temp].get_y() / Engine.SCALE + 86
                if this._DN2 < 468:
                    graphics.alpha = min(100
                      * this._UIinventory14[67][temp].get_alpha(), min(100, 6
                      * (18 - (this._DN2 - 450))))
                      / 100
                    this._DT1 = "Œ" + CommaNotation(ceil(this._GenINFO[115][temp][2]))
                    graphics.drawString(
                        this._DT1,
                        round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), min(452, this._DN2)
                    )
                if this._GenINFO[115][temp][1] >= 4:
                    graphics.alpha = 1
                    graphics.setFont(getFont(628))
                    this._DN2 = this._UIinventory14[67][temp].get_y() / Engine.SCALE - 3
                    if this._DN2 < 464:
                        graphics.drawString("父", round(this._DN1 + -10), this._DN2)
                if round(this._GenINFO[115][temp][6]) > 1.5:
                    if SummonUnits_entry == 0:
                        graphics.setFont(getFont(247))
                    elif SummonUnits_entry == 1:
                        graphics.setFont(getFont(248))
                    elif SummonUnits_entry == 2:
                        graphics.setFont(getFont(250))
                    elif SummonUnits_entry == 3:
                        graphics.setFont(getFont(249))
                    else:
                        graphics.setFont(getFont(253))
                    this._DN2 = this._UIinventory14[67][temp].get_y() / Engine.SCALE + 9
                    if this._DN2 < 468:
                        graphics.alpha = min(100
                          * this._UIinventory14[67][temp].get_alpha(), min(100, 6
                          * (18 - (this._DN2 - 450))))
                          / 100
                        this._DT1 = str(round(this._GenINFO[115][temp][6]))
                        graphics.drawString(
                            this._DT1,
                            round(this._DN1 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 - 37), min(452, this._DN2)
                        )
                graphics.alpha = 1
        if this._GenINFO[114] == 0:
            for temp in range(len(this._GenINFO[120])):
                this._DL1 = this._GenINFO[120][temp]
                setXForImage(this._DL1[4], this._DL1[5] - this._DL1[7])
                if (this._DL1[0] == 3 or this._DL1[0] == 6) and this._DL1[3] > 0:
                    if save.OptionsListAccount[321] == 0:
                        setYForImage(
                            this._DL1[4], this._DL1[6] - SummonUnits_entry / 2 + -1
                            * abs(4 * Trigg("sin", 0.1 * this._DL1[9], 6))
                        )
                elif save.OptionsListAccount[321] == 0:
                    AdjustImgInst(
                        "width", this._DL1[4], 100 + 10
                        * Trigg("sin", 0.1 * this._DL1[9], 4)
                    )
                    AdjustImgInst(
                        "height", this._DL1[4], 100 + 8
                        * Trigg("cos", 0.1 * this._DL1[9], 4)
                    )
                if this._DL1[0] == 2
                    and this._DL1[10] > 180 / (1 + Summoning("SummUpgBonus", 36, 0) / 100):
                    this._DL1[10] = 0
                    this._DN3 = this._DL1[5]
                    this._DN4 = this._DL1[6]
                    this._DL1 = []
                    this._DL1.push(0)
                    this._DL1.push(Summoning("UnitHP", this._DL1[0], 0))
                    this._DL1.push(Summoning("UnitDMG", this._DL1[0], 0))
                    this._DL1.push(Summoning("UnitSpd", this._DL1[0], 0))
                    this._DL1.push(addImgInst("SummMob" + this._DL1[0] + ".png"))
                    this._DL1.push(this._DN3 + randomInt(37, 37))
                    this._DL1.push(this._DN4 + randomInt(-10, 14))
                    this._DL1.push(CustomLists.SummonUnits[floor(this._DL1[0])][2])
                    this._DL1.push(0)
                    this._DL1.push(randomInt(1, 10))
                    this._DL1.push(0)
                    attachImageToActor(this._DL1[4], this.actor, floor(this._DL1[5]
                      - this._DL1[7]), floor(this._DL1[6]
                      - SummonUnits_entry / 2), 1)
                    GrowImgInstREAL(this._DL1[4], 1, 1, 1, "OriginBotCenter")
                    this._GenINFO[120].push(this._DL1)
            for temp in range(len(this._GenINFO[121])):
                this._DL1 = this._GenINFO[121][temp]
                setXForImage(
                    this._DL1[4],
                    round(this._DL1[5] - CustomLists.SummonEnemies[1][floor(this._GenINFO[132])])
                )
                if save.OptionsListAccount[321] == 0:
                    setYForImage(
                        this._DL1[4],
                        round(
                            this._DL1[6]
                            - CustomLists.SummonEnemies[2][floor(this._GenINFO[132])]
                              + -1
                            * abs(4 * Trigg("sin", 0.1 * this._DL1[9], 6))
                        )
                    )
            if this._GenINFO[122] <= 0:
                for temp in range(len(this._GenINFO[120])):
                    this._DL1 = this._GenINFO[120][temp]
                    if this._DL1[8] <= 0 and this._DL1[1] > 0.01:
                        this._DRI = temp
                        temp = 0
                        while temp < len(this._GenINFO[121]):
                            u = temp++
                            this._DL2 = this._GenINFO[121][u]
                            if this._DL2[1] > 0.01
                                and DistanceEqn(this._DL1[5], this._DL1[6], this._DL2[5], this._DL2[6]) < this._DL1[7] + this._DL2[7]:
                                if randomFloat() > Summoning("UnitDODGE", this._DL1[0], 0):
                                    this._DL1[1] -= this._DL2[2]
                                this._DL2[1] -= this._DL1[2]
                                if this._DL1[0] != 6:
                                    this._DL1[3] = -2 * min(7, Summoning("UnitSpd", this._DL1[0], 0))
                                    this._DL1[8] = 0.3
                                if this._GenINFO[146] == 5:
                                    this._DL2[3] = -1.1
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                elif this._GenINFO[146] == 6:
                                    this._DL2[3] = -0.6
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                elif this._GenINFO[146] == 7:
                                    this._DL2[3] = -0.3
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                elif this._GenINFO[146] == 9:
                                    this._DL2[3] = -0.8
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                elif this._GenINFO[146] == 10:
                                    this._DL2[3] = -1.1
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                elif this._GenINFO[146] != 11:
                                    this._DL2[3] = -2 * Summoning("EnemySpd", this._DL2[0], 0)
                                if this._DL1[0] == 6:
                                    this._DL2[3] = -2.1
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                                if save.OptionsListAccount[321] == 0:
                                    if this._DL1[1] > 0:
                                        this._DL3 = []
                                        this._DL3.push(0)
                                        this._DL3.push(1)
                                        this._DL3.push(addImgInst("SumKnock.png"))
                                        this._GenINFO[131].push(this._DL3)
                                        this._DN5 = Math.atan2(this._DL2[6]
                                          - this._DL1[6], this._DL2[5]
                                          - this._DL1[5])
                                        attachImageToActor(
                                            this._DL3[2], this.actor,
                                            floor(this._DL1[5]
                                              - 16 + this._DL1[7]
                                              * Math.cos(this._DN5)),
                                            floor(this._DL1[6]
                                              - 16 + this._DL1[7]
                                              * Math.sin(this._DN5)), 1
                                        )
                                        GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                                        GrowImgInstREAL(this._DL3[2], 0, 0, 0, "none")
                                        GrowImgInstREAL(this._DL3[2], 100, 100, 0.5, "Normal Out")
                                        fadeImageTo(this._DL3[2], 0, 0.5, Easing.quadOut)
                                    if this._DL1[2] > 0:
                                        this._DL3 = []
                                        this._DL3.push(2)
                                        this._DL3.push(5)
                                        this._DL3.push([])
                                        if this._DL1[2] > 1000000:
                                            for index4 in range(len((floor(this._DL1[2] / 1000000) + "M"))):
                                                this._DL3[2].push(addImgInst((floor(this._DL1[2] / 1000000)
                                                  + "M").charAt(index4)
                                                  + "_s.png"))
                                        else:
                                            for index5 in range(len(str(round(this._DL1[2])))):
                                                this._DL3[2].push(addImgInst(str(round(this._DL1[2])).charAt(index5)
                                                  + "_s.png"))
                                        this._GenINFO[131].push(this._DL3)
                                        this._DN5 = Math.atan2(this._DL2[6]
                                          - this._DL1[6], this._DL2[5]
                                          - this._DL1[5])
                                        this._DN3 = randomInt(-10, 10)
                                        for index6 in range(len(this._DL3[2])):
                                            attachImageToActor(
                                                this._DL3[2][index6], this.actor,
                                                round(7 * index6
                                                  - 3.5 * len(this._DL3[2])
                                                  + (this._DL1[5]
                                                  - 1 + this._DL1[7]
                                                  * Math.cos(this._DN5))),
                                                floor(this._DL1[6]
                                                  - 16 + this._DL1[7]
                                                  * Math.sin(this._DN5)), 1
                                            )
                                            fadeImageTo(this._DL3[2][index6], 0, 1.4, Easing.expoIn)
                                            moveImageBy(this._DL3[2][index6], 0, -17, 2.15, Easing.elasticOut)
                                break
                this._GenINFO[122] = 3
            i = 0
            s = len(this._GenINFO[120])
            while i < s:
                temp = i++
                this._DL1 = this._GenINFO[120][temp]
                if this._DL1[5] + this._DL1[7] > 865 and this._DL1[1] > 0.01:
                    if not (Summoning("EndlessModifierID", 6, 99) == 1
                        and this._GenINFO[125] > 1
                        or save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 2):
                        this._GenINFO[125] = round(max(0, this._GenINFO[125] - 1))
                        if Summoning("EndlessModifierID", 7, 99) == 1:
                            for index7 in range(len(this._GenINFO[120])):
                                if this._GenINFO[120][index7][5] > 480:
                                    this._GenINFO[120][index7][1] = 0
                        if Summoning("EndlessModifierID", 5, 99) == 1:
                            for index8 in range(len(this._GenINFO[120])):
                                if abs(this._DL1[6] - this._GenINFO[120][index8][6]) < 28:
                                    this._GenINFO[120][index8][1] -= 2
                                      * Summoning("EnemyDMG", 0, 0)
                                    if this._GenINFO[120][index8][0] != 6:
                                        this._GenINFO[120][index8][3] = -0.5
                                          * min(7, Summoning("UnitSpd", this._GenINFO[120][index8][0], 0))
                                        this._GenINFO[120][index8][8] = 0.3
                    if this._GenINFO[125] == 0 and save.CurrentMap != 216:
                        this._GenINFO[114] = 2
                        this._TRIGGEREDtext = "dx"
                        this._customEvent_SummonStuff()
                        this._DL3 = []
                        this._DL3.push(6)
                        this._DL3.push(15)
                        this._DL3.push(addImgInst("SumWin1.png"))
                        this._GenINFO[131].push(this._DL3)
                        attachImageToActor(this._DL3[2], this.actor, floor(this._DL1[5]
                          - 120), floor(this._DL1[6]
                          - 46), 1)
                        GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                        AdjustImgInst("width", this._DL3[2], 0)
                        AdjustImgInst("height", this._DL3[2], 0)
                        GrowImgInstREAL(this._DL3[2], 200, 200, 0.8, "Strong Out")
                        fadeImageTo(this._DL3[2], 0, 4, Easing.expoIn)
                        runLater(800, this.actor) given e:
                            graphics = 0
                            while graphics < len(this._GenINFO[131]):
                                i = e++
                                this._DL3 = this._GenINFO[131][i]
                                if this._DL3[0] == 6:
                                    GrowImgInstREAL(this._DL3[2], 100, 100, 0.5, "Strong In")
                        runLater(1300, this.actor) given e:
                            graphics = 0
                            i = len(this._GenINFO[131])
                            while graphics < i:
                                n = e++
                                this._DL3 = this._GenINFO[131][n]
                                if this._DL3[0] == 6:
                                    this._DN4 = this._DL3[2].get_x() / Engine.SCALE
                                    this._DN5 = this._DL3[2].get_y() / Engine.SCALE
                            graphics = 0
                            while graphics < 25:
                                graphics += 1
                                this._DL3 = []
                                this._DL3.push(3)
                                this._DL3.push(2)
                                this._DL3.push(getExternalImage("ParticleY.png").clone())
                                if randomInt(1, 2) == 2:
                                    s = 0
                                    if null == s:
                                        s = 0
                                    n = 202
                                    i = 228
                                    temp = 255
                                    o = 253
                                    m = 227
                                    if null == m:
                                        m = 0
                                    if null == o:
                                        o = 0
                                    if null == temp:
                                        temp = 0
                                    imageSwapColor(this._DL3[2], i << 16 | n << 8 | s, temp << 16 | o << 8 | m)
                                else:
                                    s = 0
                                    n = 202
                                    i = 228
                                    m = 155
                                    o = 248
                                    imageSwapColor(this._DL3[2], i << 16 | n << 8 | s, 255 << 16 | o << 8 | m)
                                this._DL3[2] = new BitmapWrapper(new Bitmap(this._DL3[2]))
                                this._GenINFO[131].push(this._DL3)
                                this._DN1 = randomInt(0, 365)
                                this._DN2 = randomFloatBetween(1, 1.4)
                                attachImageToActor(
                                    this._DL3[2], this.actor,
                                    floor(this._DN4 + 100
                                      * Math.sin(0.01745329251994278 * this._DN1)),
                                    floor(this._DN5 + 25
                                      * Math.cos(0.01745329251994278 * this._DN1)), 1
                                )
                                moveImageTo(
                                    this._DL3[2], this._DN4
                                    + 140 * this._DN2 * Math.sin(0.01745329251994278
                                      * this._DN1), this._DN5
                                    + 35 * this._DN2 * Math.cos(0.01745329251994278
                                      * this._DN1), randomFloatBetween(0.7, 0.9), Easing.quadOut
                                )
                                GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                                this._DN1 = randomInt(3, 5)
                                GrowImgInstREAL(this._DL3[2], 100
                                  * this._DN1, 100 * this._DN1, 0.01, "Normal Out")
                                fadeImageTo(this._DL3[2], 0, randomFloatBetween(0.9, 1.1), Easing.expoIn)
                    else:
                        this._DL1[1] = 0
                        if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] != 2:
                            if save.CurrentMap != 216:
                                this._DL3 = []
                                this._DL3.push(5)
                                this._DL3.push(1)
                                this._DL3.push(addImgInst("Blank.png"))
                                this._GenINFO[131].push(this._DL3)
                                this._DN1 = round(912
                                  + -448 * max(0, 1 - (this._GenINFO[125] + 1)
                                  / this._GenINFO[126]))
                                attachImageToActor(this._DL3[2], this.actor, floor(this._DN1), 325, 1)
                        else:
                            this._GenINFO[123] = round(max(0, this._GenINFO[123] - 1))
                            if this._GenINFO[123] == 0:
                                this._GenINFO[114] = 1
                                for index9 in range(floor(this._GenINFO[116])):
                                    this._GenINFO[115][index9][4] = 2
                                    this._TRIGGEREDtext = "a" + index9
                                    this._customEvent_SummonStuff()
                                this._TRIGGEREDtext = "d"
                                this._customEvent_SummonStuff()
                                save.PixelHelperActor[25].ActorEvents_670._GenINFO[190] = 0
                                if save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] > save.Holes[11][round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] + 65)]:
                                    save.Holes[11][round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[188]
                                      + 65)] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
                            else:
                                this._DL3 = []
                                this._DL3.push(4)
                                this._DL3.push(1)
                                this._DL3.push(addImgInst("Blank.png"))
                                this._GenINFO[131].push(this._DL3)
                                this._DN1 = 54 + 447
                                  * max(0, 1 - (this._GenINFO[123] + 1)
                                  / this._GenINFO[124])
                                attachImageToActor(this._DL3[2], this.actor, floor(this._DN1), 325, 1)
            i = 0
            s = len(this._GenINFO[121])
            while i < s:
                temp = i++
                this._DL1 = this._GenINFO[121][temp]
                if this._DL1[5] + -1 * this._DL1[7] < 85 and this._DL1[1] > 0.01:
                    this._GenINFO[123] = round(max(0, this._GenINFO[123] - 1))
                    if this._GenINFO[123] == 0:
                        this._GenINFO[114] = 1
                        o = floor(this._GenINFO[116])
                        for index10 in range(o):
                            this._GenINFO[115][index10][4] = 2
                            this._TRIGGEREDtext = "a" + index10
                            this._customEvent_SummonStuff()
                        this._TRIGGEREDtext = "d"
                        this._customEvent_SummonStuff()
                        save.PixelHelperActor[25].ActorEvents_670._GenINFO[190] = 0
                        if this._GenINFO[146] == 10:
                            if save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] > save.Holes[11][round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] + 65)]:
                                save.Holes[11][round(save.PixelHelperActor[25].ActorEvents_670._GenINFO[188]
                                  + 65)] = save.PixelHelperActor[25].ActorEvents_670._GenINFO[189]
                            if save.PixelHelperActor[25].ActorEvents_670._GenINFO[188] == 0
                                and save.PixelHelperActor[25].ActorEvents_670._GenINFO[189] > 299.9:
                                Reg_ach_add_status(374, 10)
                        this._DL3 = []
                        this._DL3.push(7)
                        this._DL3.push(7)
                        this._DL3.push(addImgInst("SumWin0.png"))
                        this._GenINFO[131].push(this._DL3)
                        attachImageToActor(this._DL3[2], this.actor, floor(this._DL1[5]
                          - 16), floor(this._DL1[6]
                          - 86), 1)
                        this._DL3[2].set_alpha(0)
                        GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                        GrowImgInstREAL(this._DL3[2], 100, 100, 0.5, "Normal Out")
                        fadeImageTo(this._DL3[2], 1, 0.5, Easing.quadOut)
                        moveImageTo(this._DL3[2], this._DL1[5]
                          - 16, this._DL1[6] - 16, 1, Easing.expoIn)
                        runLater(1000, this.actor) given e:
                            graphics = 0
                            i = len(this._GenINFO[131])
                            while graphics < i:
                                n = e++
                                this._DL3 = this._GenINFO[131][n]
                                if this._DL3[0] == 7:
                                    this._DN4 = this._DL3[2].get_x() / Engine.SCALE
                                    this._DN5 = 10 + (this._DL3[2].get_y()
                                      / Engine.SCALE)
                                    fadeImageTo(this._DL3[2], 1, 2, Easing.expoIn)
                            graphics = 0
                            while graphics < 18:
                                graphics += 1
                                this._DL3 = []
                                this._DL3.push(3)
                                this._DL3.push(2)
                                this._DL3.push(getExternalImage("ParticleY.png").clone())
                                if randomInt(1, 2) == 2:
                                    s = 0
                                    if null == s:
                                        s = 0
                                    n = 202
                                    i = 228
                                    temp = 190
                                    o = 182
                                    m = 170
                                    if null == m:
                                        m = 0
                                    if null == o:
                                        o = 0
                                    if null == temp:
                                        temp = 0
                                    imageSwapColor(this._DL3[2], i << 16 | n << 8 | s, temp << 16 | o << 8 | m)
                                else:
                                    s = 0
                                    n = 202
                                    i = 228
                                    m = 203
                                    o = 210
                                    imageSwapColor(this._DL3[2], i << 16 | n << 8 | s, 216 << 16 | o << 8 | m)
                                this._DL3[2] = new BitmapWrapper(new Bitmap(this._DL3[2]))
                                this._GenINFO[131].push(this._DL3)
                                this._DN1 = randomInt(270, 450)
                                this._DN2 = randomFloatBetween(1, 1.4)
                                attachImageToActor(
                                    this._DL3[2], this.actor,
                                    floor(this._DN4 + 50
                                      * Math.sin(0.01745329251994278 * this._DN1)),
                                    floor(this._DN5 + 10
                                      * Math.cos(0.01745329251994278 * this._DN1)), 1
                                )
                                moveImageTo(
                                    this._DL3[2], this._DN4
                                    + 140 * this._DN2 * Math.sin(0.01745329251994278
                                      * this._DN1), this._DN5
                                    + 20 * this._DN2 * Math.cos(0.01745329251994278
                                      * this._DN1), randomFloatBetween(0.7, 0.9), Easing.quadOut
                                )
                                GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCentered")
                                this._DN1 = randomInt(3, 5)
                                GrowImgInstREAL(this._DL3[2], 100
                                  * this._DN1, 100 * this._DN1, 0.01, "Normal Out")
                                fadeImageTo(this._DL3[2], 0, randomFloatBetween(0.9, 1.1), Easing.expoIn)
                        this._DL3 = []
                    else:
                        this._DL1[1] = 0
                        this._DL3 = []
                        this._DL3.push(4)
                        this._DL3.push(1)
                        this._DL3.push(addImgInst("Blank.png"))
                        this._GenINFO[131].push(this._DL3)
                        this._DN1 = 54 + 447 * max(0, 1
                          - (this._GenINFO[123] + 1)
                          / this._GenINFO[124])
                        attachImageToActor(this._DL3[2], this.actor, floor(this._DN1), 325, 1)
            this._DN2 = len(this._GenINFO[131])
            for temp in range(floor(this._DN2)):
                this._DN1 = this._DN2 - (temp + 1)
                this._DL1 = this._GenINFO[131][floor(this._DN1)]
                this._DL1[1] -= 0.01
                if this._DL1[0] == 1 and save.OptionsListAccount[321] == 0:
                    if this._DL1[1] > 0.4:
                        g = 59
                        o = 112
                        graphics.strokeColor = 255 << 16 | o << 8 | g
                    else:
                        d = 29
                        u = 68
                        graphics.strokeColor = 244 << 16 | u << 8 | d
                    graphics.strokeSize = floor(40 * pow(this._DL1[1], 3))
                    graphics.alpha = 100 * min(1, this._DL1[1] + 0.2) / 100
                    graphics.drawCircle(this._DL1[2], this._DL1[3], (1
                      - pow(this._DL1[1], 3))
                      * this._DL1[4])
                graphics.strokeSize = 0
                graphics.alpha = 1
                if not (this._DL1[0] != 4 and this._DL1[0] != 5):
                    graphics.setFont(getFont(628))
                    this._DT1 = if this._DL1[0] == 4 then "₹" else "₣"
                    graphics.alpha = 100 * pow(max(0, this._DL1[1]), 0.3) / 100
                    graphics.drawString(
                        this._DT1,
                        this._DL1[2].get_x() / Engine.SCALE - 20,
                        this._DL1[2].get_y() / Engine.SCALE
                          - 5 + 10 * pow(this._DL1[1], 2)
                    )
                    graphics.alpha = 1
                if this._DL1[1] <= 0:
                    if this._DL1[0] == 2:
                        for index11 in range(len(this._DL1[2])):
                            removeImage(this._DL1[2][index11])
                    elif this._DL1[0] != 1:
                        removeImage(this._DL1[2])
                    this._GenINFO[131].splice(floor(this._DN1), 1)
            this._DN2 = len(this._GenINFO[120])
            for temp in range(floor(this._DN2)):
                this._DN1 = this._DN2 - (temp + 1)
                this._DL1 = this._GenINFO[120][floor(this._DN1)]
                if this._DL1[1] <= 0.01:
                    if this._DL1[0] == 1:
                        this._DL3 = []
                        this._DL3.push(1)
                        this._DL3.push(1)
                        this._DL3.push(this._DL1[5])
                        this._DL3.push(this._DL1[6])
                        this._DL3.push(200)
                        this._GenINFO[131].push(this._DL3)
                        for index12 in range(len(this._GenINFO[121])):
                            this._DL2 = this._GenINFO[121][index12]
                            if this._DL2[1] > 0.01
                                and DistanceEqn(this._DL1[5], this._DL1[6], this._DL2[5], this._DL2[6]) < 200:
                                this._DL2[1] -= this._DL1[2]
                                if this._DL1[2] > 0
                                    and save.OptionsListAccount[321] == 0:
                                    this._DL3 = []
                                    this._DL3.push(2)
                                    this._DL3.push(5)
                                    this._DL3.push([])
                                    for index13 in range(len(str(round(this._DL1[2])))):
                                        this._DL3[2].push(addImgInst(str(round(this._DL1[2])).charAt(index13)
                                          + "_s.png"))
                                    this._GenINFO[131].push(this._DL3)
                                    this._DRI2 = index12
                                    for index14 in range(len(this._DL3[2])):
                                        attachImageToActor(this._DL3[2][index14], this.actor, round(7
                                          * index14 - 3.5 * len(this._DL3[2])
                                          + this._GenINFO[121][floor(this._DRI2)][5]), floor(this._GenINFO[121][floor(this._DRI2)][6]
                                          - (7 + this._GenINFO[121][floor(this._DRI2)][7])), 1)
                                        fadeImageTo(this._DL3[2][index14], 0, 1.4, Easing.expoIn)
                                        moveImageBy(this._DL3[2][index14], 0, -17, 2.15, Easing.elasticOut)
                                if save.CurrentMap != 216 and this._GenINFO[146] != 7:
                                    this._DL2[3] = -1.5
                                      * Summoning("EnemySpd", this._DL2[0], 0)
                    if save.OptionsListAccount[321] == 0:
                        this._DL3 = []
                        this._DL3.push(0)
                        this._DL3.push(18)
                        this._DL3.push(getExternalImage("SumSplat"
                          + round(randomInt(1, 2))
                          + ".png").clone())
                        this._GenINFO[131].push(this._DL3)
                        if this._DL1[0] == 1:
                            g = 223
                            o = 194
                            temp = 137
                            d = 57
                            u = 153
                            imageSwapColor(this._DL3[2], temp << 16 | o << 8 | g, 255 << 16 | u << 8 | d)
                        elif this._DL1[0] == 2:
                            o = 223
                            temp = 194
                            graphics = 137
                            u = 204
                            l = 127
                            imageSwapColor(this._DL3[2], graphics << 16 | temp << 8 | o, 167 << 16 | l << 8 | u)
                        elif this._DL1[0] == 3:
                            o = 223
                            temp = 194
                            graphics = 137
                            u = 132
                            l = 222
                            imageSwapColor(this._DL3[2], graphics << 16 | temp << 8 | o, 246 << 16 | l << 8 | u)
                        elif this._DL1[0] == 4:
                            o = 223
                            temp = 194
                            graphics = 137
                            u = 131
                            l = 233
                            imageSwapColor(this._DL3[2], graphics << 16 | temp << 8 | o, 156 << 16 | l << 8 | u)
                        elif this._DL1[0] == 5:
                            o = 223
                            temp = 194
                            graphics = 137
                            u = 255
                            l = 160
                            imageSwapColor(this._DL3[2], graphics << 16 | temp << 8 | o, 99 << 16 | l << 8 | u)
                        elif not (this._DL1[0] != 6 and this._DL1[0] != 7):
                            o = 223
                            temp = 194
                            graphics = 137
                            u = 206
                            l = 244
                            imageSwapColor(this._DL3[2], graphics << 16 | temp << 8 | o, 63 << 16 | l << 8 | u)
                        this._DL3[2] = new BitmapWrapper(new Bitmap(this._DL3[2]))
                        attachImageToActor(this._DL3[2], this.actor, floor(this._DL1[5]
                          - 29 - 159), floor(this._DL1[6]
                          - 16 - 64), 1)
                        GrowImgInstREAL(this._DL3[2], 0, 0, 0, "OriginCenterRight")
                        GrowImgInstREAL(this._DL3[2], 5, 5, 0, "none")
                        this._DN4 = SummonUnits_entry
                          / CustomLists.SummonUnits[0][0]
                          * 0.2
                        GrowImgInstREAL(this._DL3[2], this._DN4
                          * randomInt(100, 100), this._DN4
                          * randomInt(100, 100), 0.35, "Strong Out")
                        this._DL3[2].set_alpha(0.8)
                        setOrderForImage(
                            this._DL3[2],
                            getOrderForImage(this._UIinventory14[65]) - 1
                        )
                        fadeImageTo(this._DL3[2], 0, 9.5, Easing.expoIn)
                    removeImage(this._DL1[4])
                    if this._DL1[0] == 7:
                        this._DN3 = this._DL1[5]
                        this._DN4 = this._DL1[6]
                        for index15 in range(randomInt(2, 3)):
                            this._DL1 = []
                            this._DL1.push(randomInt(1, 6))
                            this._DL1.push(Summoning("UnitHP", this._DL1[0], 0))
                            this._DL1.push(Summoning("UnitDMG", this._DL1[0], 0))
                            this._DL1.push(Summoning("UnitSpd", this._DL1[0], 0))
                            this._DL1.push(addImgInst("SummMob"
                              + this._DL1[0] + ".png"))
                            this._DL1.push(this._DN3 + randomInt(-37, 37))
                            this._DL1.push(this._DN4 + randomInt(-20, 20))
                            this._DL1.push(CustomLists.SummonUnits[floor(this._DL1[0])][2])
                            this._DL1.push(0)
                            this._DL1.push(randomInt(1, 10))
                            this._DL1.push(0)
                            attachImageToActor(this._DL1[4], this.actor, floor(this._DL1[5]
                              - this._DL1[7]), floor(this._DL1[6]
                              - SummonUnits_entry / 2), 1)
                            GrowImgInstREAL(this._DL1[4], 1, 1, 1, "OriginBotCenter")
                            this._GenINFO[120].push(this._DL1)
                    this._GenINFO[120].splice(floor(this._DN1), 1)
            this._DN2 = len(this._GenINFO[121])
            for temp in range(floor(this._DN2)):
                this._DN1 = this._DN2 - (temp + 1)
                this._DL1 = this._GenINFO[121][floor(this._DN1)]
                if this._DL1[1] <= 0.01:
                    removeImage(this._DL1[4])
                    this._GenINFO[121].splice(floor(this._DN1), 1)
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `DistanceEqn`, `FontyType`, `GrowImgInstREAL`, `Holes`, `NotateNumber`, `Reg_ach_add_status`, `Spelunk`, `Summoning`, `Thingies`, `Trigg`, `_customEvent_SummonStuff`, `_customEvent_SummonUPGq`, `addImgInst`, `charAt`, `clone`, `drawCircle`, `drawString`, `fontorealz`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_rotation`, `splice`, `split`, `timeDisp2`, `toUpperCase`  
**Reads:** `CurrentMap`, `CustomLists`, `Holes`, `Lv0`, `MenuType2`, `OptionsListAccount`, `PixelHelperActor`, `Summon`, `TimeAway`, `UserInfo`  

### _event_2

**Tables:** `WeeklyACTION[*][3]`, `WeeklyACTION[*][4]`, `WeeklySHOP[*][*][1]`, `WeeklySHOP[0]`, `WeeklySHOP[1][*][1]`, `WeeklySHOP[1][*][2]`, `WeeklySHOP[1][*][4]`

```python
if this.wrapper.enabled
    and this._UIinventory14On[10] == 1
    and this._GenINFO[33] == 0
    and this._GenINFO[40] == 0:
    if IsXYmouseWithinBounds(326 + this._GenINFO[29], 397 + this._GenINFO[29], 131 + this._GenINFO[30], 160 + this._GenINFO[30]) == 1:
        save.BlockMovement = 1
        this._TRIGGEREDtext = "b"
        this._customEvent_weeklyStuffs()
    elif IsXYmouseWithinBounds(342 + this._GenINFO[29], 400 + this._GenINFO[29], 9 + this._GenINFO[30], 67 + this._GenINFO[30]) == 1:
        if this._GenINFO[31] == 0:
            if this._GenINFO[39] == 0:
                moveImageTo(this._UIinventory14[18], 701, 32, 0.55, Easing.quadOut)
                this._GenINFO[39] = 1
                this._GenINFO[40] = 1
                runLater(600, this.actor):
                    this._GenINFO[40] = 0
            else:
                this._TRIGGEREDtext = "d"
                this._customEvent_weeklyStuffs()
    elif IsXYmouseWithinBounds(322 + this._GenINFO[32], 353 + this._GenINFO[32], 19, 42) == 1
        and this._GenINFO[31] == 1:
        this._WeekX1 = 412
        this._WeekX2 = 34
        i = this.attributeTweens._WeekX1
        if null == i:
            (i = new TweenFloat()).doOnUpdate():
                this._WeekX1 = i.value
            this.attributeTweens._WeekX1 = i
        i.tween(this._WeekX1, 275, Easing.quadOut, 300)
        n = this.attributeTweens._WeekX2
        if null == n:
            (n = new TweenFloat()).doOnUpdate():
                this._WeekX2 = n.value
            this.attributeTweens._WeekX2 = n
        n.tween(this._WeekX2, 288, Easing.quadOut, 300)
        this._GenINFO[33] = 2
        this._GenINFO[31] = 0
        this._TRIGGEREDtext = "f"
        this._customEvent_weeklyStuffs()
    elif IsXYmouseWithinBounds(290 + this._GenINFO[32], 321 + this._GenINFO[32], 19, 42) == 1
        and this._GenINFO[31] == 1:
        if this._GenINFO[42] == 0:
            this._TRIGGEREDtext = "e"
            this._customEvent_weeklyStuffs()
            this._GenINFO[42] = 1
            this._GenINFO[47] = 0
        else:
            this._TRIGGEREDtext = "f"
            this._customEvent_weeklyStuffs()
            this._GenINFO[42] = 0
    elif IsXYmouseWithinBounds(8 + this._GenINFO[29], 65 + this._GenINFO[29], 8 + this._GenINFO[30], 65 + this._GenINFO[30]) == 1:
        if this._GenINFO[31] == 0:
            this._WeekX1 = 275
            this._WeekX2 = 288
            s = this.attributeTweens._WeekX1
            if null == s:
                (s = new TweenFloat()).doOnUpdate():
                    this._WeekX1 = s.value
                this.attributeTweens._WeekX1 = s
            s.tween(this._WeekX1, 412, Easing.quadOut, 550)
            r = this.attributeTweens._WeekX2
            if null == r:
                (r = new TweenFloat()).doOnUpdate():
                    this._WeekX2 = r.value
                this.attributeTweens._WeekX2 = r
            r.tween(this._WeekX2, 34, Easing.quadOut, 550)
            this._GenINFO[33] = 1
            this._GenINFO[31] = 1
            this._TRIGGEREDtext = "d"
        else:
            this._WeekX1 = 412
            this._WeekX2 = 34
            temp = this.attributeTweens._WeekX1
            if null == temp:
                (temp = new TweenFloat()).doOnUpdate():
                    this._WeekX1 = temp.value
                this.attributeTweens._WeekX1 = temp
            temp.tween(this._WeekX1, 275, Easing.quadOut, 300)
            o = this.attributeTweens._WeekX2
            if null == o:
                (o = new TweenFloat()).doOnUpdate():
                    this._WeekX2 = o.value
                this.attributeTweens._WeekX2 = o
            o.tween(this._WeekX2, 288, Easing.quadOut, 300)
            this._GenINFO[33] = 2
            this._GenINFO[31] = 0
            this._TRIGGEREDtext = "f"
        this._customEvent_weeklyStuffs()
    elif IsXYmouseWithinBounds(336 + this._GenINFO[29], 389 + this._GenINFO[29], 78, 124) == 1:
        for g in range(3):
            if not (CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 0
                and save.WeeklyBoss.f >= 1
                or CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 1
                and save.WeeklyBoss.h >= 1):
                break
            if g == 2 and this._GenINFO[28] < len(save.GetPlayersUsernames):
                save.OptionsListAccount[185] = round(save.OptionsListAccount[185] + 1)
                this._GenINFO[28] = save.OptionsListAccount[185]
                this._TRIGGEREDtext = "az"
                this._customEvent_weeklyStuffs()
                this._WeekPOW = 0
                g = [this.attributeTweens._WeekPOW]
                if null == g[0]:
                    g[0] = new TweenFloat()
                    g[0].doOnUpdate() with t = g:
                        this._WeekPOW = t[0].value
                    this.attributeTweens._WeekPOW = g[0]
                g[0].tween(this._WeekPOW, WeeklyBoss("POW", 0), Easing.quadOut, 1500)
    elif IsXYmouseWithinBounds(310 + this._GenINFO[29], 366 + this._GenINFO[29], 279, 451) == 1:
        if this._GenINFO[28] < len(save.GetPlayersUsernames):
            if save.GetPlayersUsernames.indexOf(save.UserInfo[0]) == save.OptionsListAccount[185]
                or not (WeeklyBoss("BossTask", 0) >= 10 and WeeklyBoss("BossTask", 0) <= 14 or WeeklyBoss("BossTask", 0) == 16 or WeeklyBoss("BossTask", 0) == 22):
                u = 0
                while u < 3:
                    g = u++
                    if not (CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 0 and save.WeeklyBoss.f >= 1 or CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 1 and save.WeeklyBoss.h >= 1)
                        and IsXYmouseWithinBounds(310 + this._GenINFO[29], 366 + this._GenINFO[29], 279 + 61 * g, 328 + 61 * g) == 1:
                        l = save.WeeklyBoss
                        l.f = round(max(0, save.WeeklyBoss.f - 1))
                        l = save.WeeklyBoss
                        u = round(max(0, save.WeeklyBoss.h - 1))
                        l.h = u
                        if CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 0:
                            if WeeklyBoss("Choice", g) == 11
                                and save.OptionsListAccount[187] < 5:
                                save.OptionsListAccount[186] = 0.7
                                  * WeeklyBoss("BossHPmax", 0)
                            this._DN1 = WeeklyBoss("ChoiceQTY", g)
                            if WeeklyBoss("Choice", g) == 15:
                                this._DN1 *= save.WeeklyBoss.l
                            if WeeklyBoss("Choice", g) == 19
                                and save.OptionsListAccount[186] >= 0.5 * WeeklyBoss("BossHPmax", 0):
                                this._DN1 *= 2
                            this._DN3 = WeeklyBoss("DEAL_DAMAGE", this._DN1)
                            if save.WeeklyBoss.d >= 1:
                                this._DN3 = WeeklyBoss(
                                    "DEAL_DAMAGE",
                                    save.WeeklyBoss.d
                                )
                            if WeeklyBoss("Choice", g) == 4:
                                l = save.WeeklyBoss
                                l.d = save.WeeklyBoss.d + this._DN1
                            if WeeklyBoss("Choice", g) == 6:
                                l = save.WeeklyBoss
                                l.k = save.WeeklyBoss.k + this._DN1
                            u = save.WeeklyBoss
                            if "a" in save.WeeklyBoss:
                                l = save.WeeklyBoss
                                if "a" in save.WeeklyBoss:
                                    deletel.a
                        elif CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 1
                            and save.WeeklyBoss.k >= 1:
                            this._DN3 = WeeklyBoss(
                                "DEAL_DAMAGE",
                                save.WeeklyBoss.k
                            )
                                * pow(3, min(1, save.WeeklyBoss.i))
                        this._DT1 = str(CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][3])
                        if WeeklyBoss("Choice", g) != 4
                            and WeeklyBoss("Choice", g) != 6:
                            if WeeklyBoss("Choice", g) == 7:
                                l = save.WeeklyBoss
                                l.f = save.WeeklyBoss.f + 1
                            elif WeeklyBoss("Choice", g) == 9:
                                u = save.WeeklyBoss
                                u.f = save.WeeklyBoss.f + 2
                            elif WeeklyBoss("Choice", g) == 10:
                                u = save.WeeklyBoss
                                u.h = save.WeeklyBoss.h + 1
                            elif WeeklyBoss("Choice", g) == 12:
                                save.WeeklyBoss.i = 1
                            elif WeeklyBoss("Choice", g) == 16:
                                l = save.WeeklyBoss
                                u = this._DT1
                                l[u] = save.WeeklyBoss[this._DT1]
                                  + WeeklyBoss("ChoiceQTY", g)
                                    * save.WeeklyBoss.m
                            elif "none" != this._DT1:
                                l = save.WeeklyBoss
                                u = this._DT1
                                l[u] = save.WeeklyBoss[this._DT1]
                                  + WeeklyBoss("ChoiceQTY", g)
                        if WeeklyBoss("Choice", g) == 14:
                            save.OptionsListAccount[188] = round(save.OptionsListAccount[188]
                              + 1)
                            save.DummyNumber5 = 0
                            save.DummyText3 = "Trophie"
                            createRecycledActor(
                                getActorType(358),
                                getMouseX() - 18,
                                getMouseY() - 18, 0
                            )
                        this._DN5 = 0
                        if WeeklyBoss("Choice", g) == 15 and save.WeeklyBoss.l >= 3:
                            save.OptionsListAccount[185] = round(save.OptionsListAccount[185]
                              - 2)
                            save.WeeklyBoss.l = 0
                            this._DN5 = 1
                        elif WeeklyBoss("Choice", g) == 16 and save.WeeklyBoss.m >= 3:
                            save.OptionsListAccount[185] = round(save.OptionsListAccount[185]
                              - 2)
                            save.WeeklyBoss.m = 0
                            this._DN5 = 1
                        elif WeeklyBoss("Choice", g) == 17 and save.WeeklyBoss.n >= 2:
                            save.OptionsListAccount[185] = -1
                            save.WeeklyBoss.n = -100
                            this._DN5 = 1
                        elif WeeklyBoss("Choice", g) == 20 and save.WeeklyBoss.p >= 9:
                            save.OptionsListAccount[185] = -1
                            save.WeeklyBoss.p = -100
                            this._DN5 = 1
                        elif WeeklyBoss("Choice", g) == 21 and save.WeeklyBoss.q >= 9:
                            save.OptionsListAccount[185] = -1
                            save.WeeklyBoss.q = -100
                            this._DN5 = 1
                        elif save.OptionsListAccount[185] == round(len(save.GetPlayersUsernames) - 1)
                            and save.WeeklyBoss.o > 0.5:
                            save.OptionsListAccount[185] = round(save.OptionsListAccount[185]
                              - 1)
                            u = save.WeeklyBoss
                            u.o = save.WeeklyBoss.o + -1
                            this._DN5 = 1
                        if save.OptionsListAccount[185] >= 0 and this._DN5 == 0:
                            if CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 0:
                                g = save.WeeklyBoss
                                g.l = save.WeeklyBoss.l + 1
                                g = save.WeeklyBoss
                                g.p = save.WeeklyBoss.p + 1
                            elif CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 1:
                                u = save.WeeklyBoss
                                u.m = save.WeeklyBoss.m + 1
                                u = save.WeeklyBoss
                                u.q = save.WeeklyBoss.q + 1
                                if WeeklyBoss("Choice", g) != 12:
                                    save.WeeklyBoss.i = 0
                            elif CustomLists.WeeklyACTION[floor(WeeklyBoss("Choice", g))][4] == 2:
                                g = save.WeeklyBoss
                                g.n = save.WeeklyBoss.n + 1
                        save.OptionsListAccount[185] = round(save.OptionsListAccount[185]
                          + 1)
                        if save.OptionsListAccount[185] < 0:
                            save.OptionsListAccount[185] = 0
                        this._GenINFO[28] = save.OptionsListAccount[185]
                        this._TRIGGEREDtext = "az"
                        this._customEvent_weeklyStuffs()
                        this._WeekPOW = 0
                        if not (save.GetPlayersUsernames.indexOf(save.UserInfo[0]) != save.OptionsListAccount[185]
                            and (WeeklyBoss("BossTask", 0) >= 10 and WeeklyBoss("BossTask", 0) <= 14 or WeeklyBoss("BossTask", 0) == 16 or WeeklyBoss("BossTask", 0) == 22)):
                            g = [this.attributeTweens._WeekPOW]
                            if null == g[0]:
                                g[0] = new TweenFloat()
                                g[0].doOnUpdate() with t = g:
                                    this._WeekPOW = t[0].value
                                this.attributeTweens._WeekPOW = g[0]
                            g[0].tween(this._WeekPOW, WeeklyBoss("POW", 0), Easing.quadOut, 1500)
                        break
                for g in range(5):
                    if save.OptionsListAccount[186] >= WeeklyBoss("BossHPmax", 0)
                        and save.OptionsListAccount[187] < 5:
                        save.OptionsListAccount[186] -= WeeklyBoss("BossHPmax", 0)
                        save.OptionsListAccount[187] = round(save.OptionsListAccount[187]
                          + 1)
                        this._WeekHP = 0
                        startShakingScreen(0.005, 0.35)
                        if null != this._GenINFO[35]:
                            this._GenINFO[35].setFilter([createBrightnessFilter(100)])
                            runLater(130, this.actor):
                                if null != this._GenINFO[35]:
                                    this._GenINFO[35].clearFilters()
                        this._DN2 = floor(
                            6
                            + (save.OptionsListAccount[187] + 1) / 3
                            + Dreamstuff("CloudBonus", 1)
                            + Dreamstuff("CloudBonus", 11)
                        )
                        if save.OptionsListAccount[189] < save.OptionsListAccount[187]:
                            save.OptionsListAccount[189] = round(save.OptionsListAccount[187])
                            save.OptionsListAccount[188] = round(save.OptionsListAccount[188]
                              + this._DN2)
                            if this._GenINFO[36] == 1:
                                g = 0
                                while g < floor(this._DN2):
                                    g += 1
                                    save.DummyNumber5 = 0
                                    save.DummyText3 = "Trophie"
                                    createRecycledActor(
                                        getActorType(358), this._GenINFO[29]
                                          + 170, 90, 0
                                    )
                        if save.OptionsListAccount[187] == 5:
                            this._DN1 = Dreamstuff("CloudProgressTOTAL,6", 1)
                            save.OptionsListAccount[186] = WeeklyBoss("BossHPmax", 0)
                            this._WeekHP = save.OptionsListAccount[186]
                b = this.attributeTweens._WeekHP
                if null == b:
                    (b = new TweenFloat()).doOnUpdate():
                        this._WeekHP = b.value
                    this.attributeTweens._WeekHP = b
                b.tween(
                    this._WeekHP,
                    save.OptionsListAccount[186], Easing.quadOut, 650
                )
        elif IsXYmouseWithinBounds(310 + this._GenINFO[29], 366 + this._GenINFO[29], 279, 328) == 1
            and save.OptionsListAccount[190] == 0:
            save.OptionsListAccount[190] = 1
            save.OptionsListAccount[185] = 0
            this._GenINFO[28] = save.OptionsListAccount[185]
            this._WeekHP = 0
            save.OptionsListAccount[186] = 0
            save.OptionsListAccount[187] = 0
            g = save.WeeklyBoss
            g = keys(g)
            d = len(g)
            p = 0
            while p < d:
                u = g[p++]
                if u in save.Number2Letter:
                    l = save.WeeklyBoss
                    u = str(u)
                    if u in save.WeeklyBoss:
                        deletel[u]
            this._TRIGGEREDtext = "az"
            this._customEvent_weeklyStuffs()
            this._WeekPOW = 0
            N = this.attributeTweens._WeekPOW
            if null == N:
                (N = new TweenFloat()).doOnUpdate():
                    this._WeekPOW = N.value
                this.attributeTweens._WeekPOW = N
            N.tween(
                this._WeekPOW,
                WeeklyBoss("POW", 0), Easing.quadOut, 1500
            )
    elif IsXYmouseWithinBounds(241 + this._GenINFO[32], 287 + this._GenINFO[32], 46, 372) == 1
        and this._GenINFO[42] == 0
        and this._GenINFO[31] == 1:
        u = 0
        while u < 4:
            g = u++
            if IsXYmouseWithinBounds(241 + this._GenINFO[32], 287 + this._GenINFO[32], 46 + 101 * g, 70 + 101 * g) == 1:
                if save.OptionsListAccount[188] >= CustomLists.WeeklySHOP[floor(g / 2)][floor(this._GenINFO[41][g])][1]:
                    if g < 2:
                        l = save.WeeklyBoss
                        u = "UI_" + save.Number2Letter[floor(this._GenINFO[41][g] + 1)]
                        u = l[u] == 1
                    else:
                        u = false
                    if not u:
                        if g < 2:
                            save.OptionsListAccount[188] = round(save.OptionsListAccount[188]
                              - CustomLists.WeeklySHOP[floor(g
                              / 2)][floor(this._GenINFO[41][g])][1])
                            l = save.WeeklyBoss
                            l[("UI_" + save.Number2Letter[floor(this._GenINFO[41][g]
                              + 1)])] = 1
                            this._GenINFO[47] = 1
                        elif "Blank" in save.InventoryOrder:
                            this._DN2 = this._GenINFO[41][g]
                            if CustomLists.WeeklySHOP[1][floor(this._DN2)][4] == 1:
                                l = Engine.engine
                                save.DummyText2 = str(GiveItem(str(CustomLists.WeeklySHOP[1][floor(this._DN2)][2]), 1))
                            elif this._DN2 == 1:
                                save.OptionsListAccount[105] = round(save.OptionsListAccount[105]
                                  + 25)
                            elif this._DN2 == 2:
                                g = Engine.engine
                                save.DummyText2 = str(GiveItem("TalentBook1", round("3655"
                                  + 4 * randomInt(1, 25))))
                            elif this._DN2 == 3:
                                g = Engine.engine
                                save.DummyText2 = str(GiveItem("TalentBook1", round("3657"
                                  + 4 * randomInt(1, 25))))
                            elif this._DN2 == 5:
                                g = Engine.engine
                                save.DummyText2 = str(GiveItem("FoodG"
                                  + this._GenINFO[43], 100))
                            elif this._DN2 == 6:
                                g = Engine.engine
                                save.DummyText2 = str(GiveItem("EquipmentStatues"
                                  + this._GenINFO[44], 1000))
                            save.OptionsListAccount[188] = round(save.OptionsListAccount[188]
                              - CustomLists.WeeklySHOP[1][floor(this._DN2)][1])
                        else:
                            save.PopupType = 142
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                getMouseY(), 0
                            )
                break
    elif IsXYmouseWithinBounds(52, 373, 155, 442) == 1 and this._GenINFO[42] == 1:
        u = 0
        while u < 3:
            g = u++
            if IsXYmouseWithinBounds(52, 373, 155 + 101 * g, 230 + 101 * g) == 1:
                this._DN1 = round(
                    16 * g
                    + floor((getMouseX() - 52) / 41)
                    + 8 * floor((getMouseY() - 155) / 43)
                )
                if this._DN1 >= 0
                    and this._DN1 <= len(CustomLists.WeeklySHOP[0])
                    and (l = save.WeeklyBoss, u = save.Number2Letter, l["UI_" + u[floor(this._DN1)]] == 1 or this._DN1 == 0):
                    l = save.WeeklyBoss
                    l[("set" + save.GetPlayersUsernames.indexOf(save.UserInfo[0]))] = this._DN1
                break
```

**Uses:** `Dreamstuff`, `GiveItem`, `IsXYmouseWithinBounds`, `WeeklyBoss`, `_customEvent_weeklyStuffs`, `clearFilters`, `doOnUpdate`, `indexOf`, `setFilter`, `tween`  
**Reads:** `BlockMovement`, `CustomLists`, `DummyNumber`, `DummyNumber5`, `DummyText2`, `DummyText3`, `GetPlayersUsernames`, `InventoryOrder`, `Number2Letter`, `OptionsListAccount`, `PopupType`, `UserInfo`, `WeeklyBoss`  

### _event_3

**Tables:** `DreamChallenge[*][1]`

```python
if this.wrapper.enabled and this._UIinventory14On[25] == 1:
    if IsXYmouseWithinBounds(71, 748, 295, 457) == 1:
        this._DN1 = round(
            5
            + floor((getMouseX() - 71) / 101)
            + 7 * floor((getMouseY() - 295) / 89)
        )
        if Dreamstuff("UpgUnlocked", 0) > round(this._DN1 - 5):
            this._GenINFO[48] = if this._DN1 == this._GenINFO[48] then -1 else this._DN1
    for index in range(5):
        if IsXYmouseWithinBounds(Dreamstuff("CloudX", index) + 15, Dreamstuff("CloudX", index) + 182, Dreamstuff("CloudY", index) + 16, Dreamstuff("CloudY", index) + 105) == 1
            and Dreamstuff("CloudsOwned", 0) > index:
            this._DN1 = index
            if this._DN1 == this._GenINFO[48]:
                this._GenINFO[48] = -1
            elif Dreamstuff("CloudsTask", index) != -1:
                this._GenINFO[48] = this._DN1
    if IsXYmouseWithinBounds(785, 933, 147, 191) == 1
        and RoyalG("ArmoryUpgBonus", 76, 0) >= 1
        and this._GenINFO[48] > 5.5:
        this._DRI = round(this._GenINFO[48] - 5)
        save.RoyalG[3][6] = round(this._GenINFO[48] - 5)
    if IsXYmouseWithinBounds(812, 907, 412, 455) == 1:
        if this._GenINFO[48] > 4.5:
            if Dreamstuff("IsBarFULL", 0) == 1
                and save.Dream[round(this._GenINFO[48] - 5 + 2)] < Dreamstuff("UpgMaxLV", round(this._GenINFO[48] - 5)):
                save.Dream[round(this._GenINFO[48] - 5 + 2)] += 1
                save.Dream[0] = 0
                this._TRIGGEREDtext = "ab"
                this._customEvent_dreamStuffs()
                if this._GenINFO[48] - 5 == 1:
                    if save.Dream[3] == 1:
                        CreateMonster("Marble", 2, 30)
                        CreateMonster("Marble", 2, 160)
                    if save.Dream[3] == 2:
                        CreateMonster("Tree11", 1, 150)
                    if save.Dream[3] == 3:
                        CreateMonster("FishSmall", 0, 660)
                        getLastCreatedActor().ActorEvents_1._MonsterType = "FishEquinox"
                    if save.Dream[3] == 4:
                        CreateMonster("Bug11", 2, 840)
        elif this._GenINFO[48] > -0.5
            and Dreamstuff("CloudsTask", this._GenINFO[48]) >= 0:
            e = save.WeeklyBoss
            if e[("d_" + Dreamstuff("CloudsTask", this._GenINFO[48]))] >= CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][1]:
                e = save.WeeklyBoss
                e[("d_" + Dreamstuff("CloudsTask", this._GenINFO[48]))] = -1
                if save.WeeklyBoss.d_4 == -1:
                    save.SkillLevelsMAX[656] = 200
                if save.WeeklyBoss.d_16 == -1:
                    save.AnvilCraftStatus[2][46] = 0
                this._GenINFO[48] = -1
                this._TRIGGEREDtext = "ab"
                this._customEvent_dreamStuffs()
```

**Uses:** `CreateMonster`, `Dreamstuff`, `IsXYmouseWithinBounds`, `RoyalG`, `_customEvent_dreamStuffs`  
**Reads:** `AnvilCraftStatus`, `CustomLists`, `Dream`, `RoyalG`, `SkillLevelsMAX`, `WeeklyBoss`  

### _event_4

**Inputs:** `graphics`, `t`, `i`

**Tables:** `DreamChallenge[*][0]`, `DreamChallenge[*][1]`, `DreamChallenge[*][2]`, `DreamUpg[*][0]`, `DreamUpg[*][1]`, `DreamUpg[*][3]`, `RANDOlist[95][*]`, `RANDOlist[96][*]`

```python
Dream_entry = save.Dream[round(2 + this._DRI)]
if this.wrapper.enabled and this._UIinventory14On[25] == 1:
    if save.MenuType2 != 53 or save.MenuType != 0 and save.MenuType != 6:
        save.BlockMovement = 1
        this._TRIGGEREDtext = "a"
        this._customEvent_dreamStuffs()
    this._GenINFO[51] += 1
    if this._GenINFO[51] > 7:
        this._GenINFO[51] = 0
        for index in range(len(this._GenINFO[49])):
            this._GenINFO[49][index] += Trigg("sin", index / 25, 1.1) / 5
            this._GenINFO[50][index] += Trigg("sin", (index + 15) / 25, 0.85) / 5
    for n in range(5):
        if this._UIinventory14On[20][n] == 1:
            setXForImage(
                this._UIinventory14[20][n],
                round(Dreamstuff("CloudX", n) + this._GenINFO[49][n] / 2)
            )
            setYForImage(
                this._UIinventory14[20][n],
                round(Dreamstuff("CloudY", n) + this._GenINFO[50][n] / 2)
            )
    for n in range(len(this._UIinventory14On[21])):
        if this._UIinventory14On[21][n] == 1:
            setXForImage(
                this._UIinventory14[21][n],
                round(CustomLists.RANDOlist[95][n] + -9 + this._GenINFO[49][n + 5])
            )
            setYForImage(
                this._UIinventory14[21][n],
                round(CustomLists.RANDOlist[96][n] + -9 + this._GenINFO[50][n + 5])
            )
    graphics.setFont(getFont(95))
    if Dreamstuff("IsBarFULL", 0) == 1:
        this._DT1 = "BAR_FULL"
    elif floor(10 * (save.Dream[0] - floor(save.Dream[0]))) / 10 != 0
        and save.Dream[0] < 10000:
        this._DT1 = CommaNotation(floor(save.Dream[0]))
          + ("." + floor(10 * (save.Dream[0] - floor(save.Dream[0]))))
          + "]" + CommaNotation(ceil(Dreamstuff("BarFillReq", 0)))
    else:
        this._DT1 = CommaNotation(floor(save.Dream[0]))
          + "]" + CommaNotation(ceil(Dreamstuff("BarFillReq", 0)))
    graphics.drawString(
        this._DT1,
        round(411 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 261
    )
    AdjustImgInst(
        "width", this._UIinventory14[23], 100
        * max(
            -686,
            min(
                0, -686
                * (
                    1
                    - save.Dream[0]
                    / Dreamstuff("BarFillReq", 0)
                )
            )
        )
    )
    graphics.setFont(getFont(221))
    for n in range(14): # walks save.Number2Letter[1..14]
        if Dreamstuff("UpgUnlocked", 0) > n:
            graphics.drawString(
                str(save.Number2Letter[n + 1]), round(71
                  + 101 * (n - 7 * floor(n / 7))), round(296
                  + 89 * floor(n / 7))
            )
    graphics.setFont(getFont(169))
    for n in range(5):
        this._DRI = n
        if Dreamstuff("CloudsOwned", 0) > n and this._UIinventory14On[20][n] == 1:
            if Dreamstuff("CloudsTask", n) == -1:
                this._DT1 = "There_are_no_more_dreams_to_achieve!_Come_back_later,_there_will_be_more..."
            else:
                this._DT1 = str(CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", n))][0])
            this._DL1 = []
            this._DL1.push(160)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(169)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index2 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index2]),
                    round(
                        Dreamstuff("CloudX", this._DRI)
                          + (102 + this._GenINFO[49][floor(this._DRI)] / 2)
                        - round(graphics.font.getTextWidth(str(this._DL2[index2]))
                          / Engine.SCALE / 2)
                    ),
                    round(this._UIinventory14[20][floor(this._DRI)].get_y()
                      / Engine.SCALE + (72 + 15 * index2)
                      - 8.5 * len(this._DL2))
                )
    graphics.setFont(getFont(221))
    if this._GenINFO[48] > 4.5:
        this._DRI = round(this._GenINFO[48] - 5)
        graphics.drawString("}", round(77
          + 101 * (this._DRI - 7 * floor(this._DRI / 7))
          - 20), round(364 + 89 * floor(this._DRI / 7)
          - 83))
    elif this._GenINFO[48] > -0.5:
        this._DRI = round(this._GenINFO[48])
        graphics.drawString(
            "{",
            round(Dreamstuff("CloudX", this._DRI)
              + this._GenINFO[49][floor(this._DRI)]
              / 2 - 7),
            round(this._UIinventory14[20][floor(this._DRI)].get_y() / Engine.SCALE - 6)
        )
    if RoyalG("ArmoryUpgBonus", 76, 0) >= 1:
        if save.RoyalG[3][6] >= 1:
            this._DRI = save.RoyalG[3][6]
            graphics.drawString("/", round(90
              + 101 * (this._DRI - 7 * floor(this._DRI / 7))
              - 20), round(377 + 89 * floor(this._DRI / 7)
              - 83))
        if this._GenINFO[48] > 5.5:
            graphics.drawString("?", 799, 155)
    graphics.setFont(getFont(221))
    if this._GenINFO[48] > 4.5:
        graphics.drawString("<", 812, 412)
        if Dreamstuff("IsBarFULL", 0) == 0
            or save.Dream[round(this._GenINFO[48] - 5 + 2)] >= Dreamstuff("UpgMaxLV", this._GenINFO[48] - 5):
            graphics.drawString("*", 814, 414)
    elif this._GenINFO[48] > -0.5:
        graphics.drawString(">", 812, 412)
        t = save.WeeklyBoss
        if t[("d_" + Dreamstuff("CloudsTask", this._GenINFO[48]))] < CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][1]:
            graphics.drawString("*", 814, 414)
    graphics.setFont(getFont(223))
    if this._GenINFO[48] < 0:
        if save.Dream[2] == 0:
            this._DT1 = "The_Equinox_@__@_The_bar_fills_at_a_rate_of_1_per_hour,_at_which_point_it_must_be_emptied_into_an_upgrade."
        elif Dreamstuff("BarFillRate", 0) > 1000:
            this._DT1 = "temp@___@__@___@_Select_a_cloud_or_upgrade_to_see_more_information._@___@_Your_fill_rate_is_currently_"
              + CommaNotation(Dreamstuff("BarFillRate", 0))
              + "/hr"
        else:
            this._DT1 = "temp@___@__@___@_Select_a_cloud_or_upgrade_to_see_more_information._@___@_Your_fill_rate_is_currently_"
              + round(100 * Dreamstuff("BarFillRate", 0))
              / 100 + "/hr"
        if save.Dream[2] != 0:
            if Dreamstuff("BarFillReq", 0) - save.Dream[0] >= 1:
                this._DT1 += "temp@___@_Time_to_next_full_bar:temp@temp" + TimerDisplay(
                    (
                        Dreamstuff("BarFillReq", 0)
                        - save.Dream[0]
                    )
                    / Dreamstuff("BarFillRate", 0) * 3600
                )
            else:
                this._DT1 += "temp@___@_Bar_is_full!temp@_Go_upgrade_something!"
    elif this._GenINFO[48] < 5:
        this._DT1 = "Dream_#" + round(Dreamstuff("CloudsTask", this._GenINFO[48]) + 1)
          + "temp@___@temp" + CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][0]
        if Dreamstuff("CloudsTask", this._GenINFO[48]) >= 36:
            this._DT1 = "Nightmare_坑" + round(Dreamstuff("CloudsTask", this._GenINFO[48]) + -35)
              + "temp@___@temp" + CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][0]
        n = this._DT1
        t = save.WeeklyBoss
        this._DT1 = n + "temp@___@_Progress:temp@temp"
          + t[("d_" + Dreamstuff("CloudsTask", this._GenINFO[48]))]
          + "/" + CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][1]
        this._DT1 += "temp@___@__Reward:temp@temp"
          + CustomLists.DreamChallenge[floor(Dreamstuff("CloudsTask", this._GenINFO[48]))][2]
    else:
        graphics.setFont(getFont(75))
        this._DRI = round(this._GenINFO[48] - 5)
        this._DT1 = CustomLists.DreamUpg[floor(this._DRI)][0]
          + ("temp@___@temp" + CustomLists.DreamUpg[floor(this._DRI)][1])
        if Dream_entry >= Dreamstuff("UpgMaxLV", this._DRI):
            this._DT1 += "temp@___@_MAX_LV"
        else:
            this._DT1 += "temp@___@_Lv._"
              + Dream_entry + "temp/temp"
              + Dreamstuff("UpgMaxLV", this._DRI)
        if "}" in this._DT1:
            this._DT1 = StringTools.replace(this._DT1, "}", str(Dream_entry
              * CustomLists.DreamUpg[floor(this._DRI)][3]))
    this._DL1 = []
    this._DL1.push(160)
    this._DL1.push(0)
    this._DL1.push("")
    this._Fonto = getFont(223)
    this._DL1.push(this._Fonto)
    this._DL2 = linesofText(this._DT1, this._DL1)
    for n in range(len(this._DL2)):
        if this._GenINFO[48] >= 0 and this._GenINFO[48] < 5:
            if Dreamstuff("CloudsTask", this._GenINFO[48]) >= 36 and n == 0:
                graphics.setFont(getFont(315))
            else:
                graphics.setFont(getFont(223))
        graphics.drawString(
            str(this._DL2[n]),
            round(862 - round(graphics.font.getTextWidth(str(this._DL2[n]))
              / Engine.SCALE / 2)), round(15
              + 15 * n + 189)
        )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `Dreamstuff`, `RoyalG`, `TimerDisplay`, `Trigg`, `_customEvent_dreamStuffs`, `drawString`, `getTextWidth`, `get_y`, `linesofText`, `push`, `setFont`  
**Reads:** `BlockMovement`, `CustomLists`, `Dream`, `MenuType`, `MenuType2`, `Number2Letter`, `RoyalG`, `WeeklyBoss`  

### _event_5

**Tables:** `DeathNoteMobs[*]`, `NinjaInfo[37][*]`, `SeedInfo[*][4]`

```python
if this.wrapper.enabled and save.CurrentMap == 250:
    if save.MenuType2 == 61 and this._UIinventory14On[77] == 1:
        if IsXYmouseWithinBounds(795, 855, 0, 33) == 1
            or IsXYmouseWithinBounds(222, 821, 0, 291) == 0:
            save.MenuType2 = 0
        elif IsXYmouseWithinBounds(221, 374, 5, 47) == 1:
            if this._GenINFO[146] == -1:
                this._GenINFO[147] = 1
                runLater(5000, this.actor):
                    this._GenINFO[147] = 0
            else:
                this._GenINFO[114] = -1
                save.MenuType2 = 59
                save.Summon[3][0] = min(3, round(save.Summon[3][0]))
                this._TRIGGEREDtext = "j"
                this._customEvent_SummonStuff()
        elif IsXYmouseWithinBounds(660, 800, 11, 46) == 1
            and Summoning("EndlessUnlocked", 0, 0) == 1:
            if this._GenINFO[146] == 9:
                this._GenINFO[114] = -1
                save.MenuType2 = 59
                save.Summon[3][0] = min(3, round(save.Summon[3][0]))
                this._TRIGGEREDtext = "j"
                this._customEvent_SummonStuff()
            else:
                this._GenINFO[146] = 9
        else:
            for index in range(len(this._UIinventory14On[78])):
                if this._UIinventory14On[78][index] == 1:
                    this._DN1 = this._UIinventory14[78][index].get_x() / Engine.SCALE
                    this._DN2 = this._UIinventory14[78][index].get_y() / Engine.SCALE
                    if IsXYmouseWithinBounds(this._DN1 - 15, this._DN1 + 45, this._DN2 - 10, this._DN2 + 45) == 1:
                        if this._GenINFO[146] == index:
                            this._GenINFO[114] = -1
                            save.MenuType2 = 59
                            save.Summon[3][0] = min(3, round(save.Summon[3][0]))
                            this._TRIGGEREDtext = "j"
                            this._customEvent_SummonStuff()
                        else:
                            this._DN4 = this._GenINFO[143][index]
                            this._DN5 = if index == 0 then 9 else if index == 7
                                then Thingies("W7sumfightsunlocked", 0, 0)
                                else len(CustomLists.DeathNoteMobs[index - 1])
                            if this._DN4 < this._DN5:
                                this._GenINFO[146] = index
                        this._GenINFO[147] = 0
                        break
                if index + 1 == len(this._UIinventory14On[78]):
                    this._GenINFO[146] = -1
    if save.MenuType2 == 54 and this._UIinventory14On[27] == 1:
        if getScreenX() > 465 and IsXYmouseWithinBounds(171, 930, 0, 432) == 1:
            this._DN1 = round(
                floor((getMouseX() - 165) / 85) + -9
                * floor((getMouseY() - 336) / 111)
            )
            if this._DN1 < len(save.FarmPlot) and this._DN1 >= 0:
                this._DL1 = save.FarmPlot[floor(this._DN1)]
                if this._DL1[0] == -1 and this._GenINFO[55] == 0:
                    if save.QuestComplete.Lafu_Shi1 == 0:
                        save.QuestStatus.Lafu_Shi1[0] = 1
                    this._DL1[0] = save.FarmUpg[0]
                    this._DL1[1] = 0
                    this._DL1[4] = 0
                    this._DL1[2] = 0
                    this._DL1[5] = 0
                    this._DL1[6] = 0
                    this._TRIGGEREDtext = "a" + this._DN1
                    this._customEvent_FarmingStuff()
                    save.Research[10][floor(this._DN1)] = 0
                elif this._DL1[0] != -1 and this._GenINFO[55] == 1:
                    this._DL1[0] = -1
                    this._DL1[1] = 0
                    this._DL1[4] = 0
                    this._DL1[2] = 0
                    this._DL1[3] = 0
                    this._DL1[5] = 0
                    this._DL1[6] = 0
                    this._TRIGGEREDtext = "a" + this._DN1
                    this._customEvent_FarmingStuff()
                    save.Research[10][floor(this._DN1)] = 0
                elif this._DL1[0] != -1 and this._GenINFO[55] == 5:
                    if save.FarmUpg[19] >= 1:
                        save.FarmUpg[19] = round(save.FarmUpg[19] - 1)
                        if save.FarmPlot[floor(this._DN1)][1] >= FarmingStuffs("GrowthReq", this._DN1, 0):
                            save.FarmPlot[floor(this._DN1)][6] += (10
                              + FarmingStuffs("GrowthReq", this._DN1, 0))
                        else:
                            save.FarmPlot[floor(this._DN1)][1] += (10
                              + FarmingStuffs("GrowthReq", this._DN1, 0))
                        if getbonus2(1, 205, -1) > 1.01:
                            for index2 in range(len(save.FarmPlot)):
                                if save.FarmPlot[index2][0] != -1
                                    and this._DN1 % 9 == index2 % 9:
                                    if save.FarmPlot[index2][1] >= FarmingStuffs("GrowthReq", index2, 0):
                                        save.FarmPlot[index2][6] += (10
                                          + FarmingStuffs("GrowthReq", index2, 0))
                                    else:
                                        save.FarmPlot[index2][1] += (10
                                          + FarmingStuffs("GrowthReq", index2, 0))
                        this._GenINFO[69] = 1
                        this._TRIGGEREDtext = "g"
                        this._customEvent_FarmingStuff()
                        this._DT3 = "WaterDropz"
                        this._TRIGGEREDtext = "c" + this._DN1
                        this._customEvent_FarmingStuff()
                        this._DT3 = "zzz"
                        this._GenINFO[168] += 1
                        if this._GenINFO[168] > 105:
                            Reg_ach_add_status(363, 10)
                elif this._DL1[0] != -1
                    and save.FarmPlot[floor(this._DN1)][1] >= FarmingStuffs("GrowthReq", this._DN1, 0)
                    and this._GenINFO[55] == 0:
                    s = save.FarmCrop
                    r = str(FarmingStuffs("CropType", this._DN1, 0))
                    i = save.FarmCrop
                    i = i[str(FarmingStuffs("CropType", this._DN1, 0))]
                      + save.FarmPlot[floor(this._DN1)][4]
                        * FarmingStuffs("OGmulti", this._DN1, 0)
                        * FarmingStuffs("CropsBonusValue", this._DN1, 0)
                    s[r] = i
                    this._TRIGGEREDtext = "j" + this._DN1
                    this._customEvent_FarmingStuff()
                    this._DL1[1] = 0
                    this._DL1[4] = 0
                    this._DL1[5] = 0
                    this._DL1[6] = 0
                    this._TRIGGEREDtext = "a" + this._DN1
                    this._customEvent_FarmingStuff()
                    this._TRIGGEREDtext = "c" + this._DN1
                    this._customEvent_FarmingStuff()
                    save.Research[10][floor(this._DN1)] = 0
                elif not (this._GenINFO[55] != 4 and this._GenINFO[54] != 3):
                    this._DL1[3] = if this._DL1[3] == 0 then 1 else 0
            if this._GenINFO[55] == 6:
                if IsXYmouseWithinBounds(170, 404, 56, 254) == 1:
                    this._DN1 = max(
                        0,
                        min(
                            19,
                            round(
                                floor((getMouseX() - 168) / 51) + 5
                                * floor((getMouseY() - 54) / 56)
                            )
                        )
                    )
                    if this._GenINFO[171] == this._DN1
                        or this._GenINFO[173] < CustomLists.NinjaInfo[37][floor(this._DN1)]:
                        this._GenINFO[171] = -1
                    else:
                        this._GenINFO[171] = this._DN1
                elif IsXYmouseWithinBounds(164, 229, 296, 326) != 1
                    or this._GenINFO[171] != -1
                    and this._GenINFO[171] != 20:
                    if IsXYmouseWithinBounds(247, 308, 296, 326) != 1
                        or this._GenINFO[171] != -1
                        and this._GenINFO[171] != 20:
                        if IsXYmouseWithinBounds(325, 410, 296, 326) != 1
                            or this._GenINFO[171] != -1
                            and this._GenINFO[171] != 20:
                            if IsXYmouseWithinBounds(444, 527, 294, 328) == 1
                                and this._GenINFO[171] >= 0
                                and this._GenINFO[171] < 19.1:
                                this._TRIGGEREDtext = "x"
                                this._customEvent_dreamStuffs()
                                this._GenINFO[178] = 20
                        elif this._GenINFO[171] == 20
                            and save.OptionsListAccount[307] == 0:
                            this._GenINFO[171] = -1
                            save.OptionsListAccount[307] = 1
                            for index3 in range(20):
                                save.FarmRank[2][index3] = 0
                            this._TRIGGEREDtext = "v"
                            this._customEvent_FarmingStuff()
                        else:
                            this._GenINFO[171] = 20
                    else:
                        this._GenINFO[171] = -1
                        this._GenINFO[172] = if this._GenINFO[172] == 0 then 1 else 0
                else:
                    this._GenINFO[171] = -1
                    if save.OptionsListAccount[306] == 0:
                        save.OptionsListAccount[306] = 1
                        this._TRIGGEREDtext = "s"
                    else:
                        save.OptionsListAccount[306] = 0
                        this._TRIGGEREDtext = "st"
                    this._customEvent_FarmingStuff()
        if this._GenINFO[54] == 0:
            if IsXYmouseWithinBounds(58, 136, 41, 89) == 1:
                this._GenINFO[54] = 1
            if IsXYmouseWithinBounds(15, 136, 102, 148) == 1:
                for index4 in range(36):
                    this._DN1 = index4
                    if this._DN1 < len(save.FarmPlot) and this._DN1 >= 0:
                        this._DL1 = save.FarmPlot[floor(this._DN1)]
                        if this._DL1[0] != -1
                            and save.FarmPlot[floor(this._DN1)][1] >= FarmingStuffs("GrowthReq", this._DN1, 0)
                            and this._GenINFO[55] == 0:
                            s = save.FarmCrop
                            r = str(FarmingStuffs("CropType", this._DN1, 0))
                            i = save.FarmCrop
                            i = i[str(FarmingStuffs("CropType", this._DN1, 0))]
                              + save.FarmPlot[floor(this._DN1)][4]
                                * FarmingStuffs("OGmulti", this._DN1, 0)
                                * FarmingStuffs("CropsBonusValue", this._DN1, 0)
                            s[r] = i
                            this._TRIGGEREDtext = "j" + this._DN1
                            this._customEvent_FarmingStuff()
                            this._DL1[1] = 0
                            this._DL1[4] = 0
                            this._DL1[5] = 0
                            this._DL1[6] = 0
                            this._TRIGGEREDtext = "a" + this._DN1
                            this._customEvent_FarmingStuff()
                            this._TRIGGEREDtext = "c" + this._DN1
                            this._customEvent_FarmingStuff()
                            save.Research[10][floor(this._DN1)] = 0
            if IsXYmouseWithinBounds(15, 136, 156, 204) == 1:
                this._GenINFO[54] = 2
            if IsXYmouseWithinBounds(15, 136, 206, 254) == 1:
                this._GenINFO[54] = 3
                this._TRIGGEREDtext = "r"
                this._customEvent_FarmingStuff()
            if IsXYmouseWithinBounds(37, 115, 269, 295) == 1:
                save.MenuType2 = 0
        elif this._GenINFO[54] == 1:
            for index5 in range(6):
                if IsXYmouseWithinBounds(round(9 + 64 * (index5 - 2 * floor(index5 / 2))), 64 * (index5 - 2 * floor(index5 / 2)) + 70, round(41 + 63 * floor(index5 / 2)), 63 * floor(index5 / 2) + 105) == 1:
                    if save.Lv0[16] >= CustomLists.SeedInfo[index5][4]:
                        save.FarmUpg[0] = index5
                        this._GenINFO[54] = 0
                    break
            if FarmingStuffs("MedalSeedsAvailable", 0, 0) >= 1
                and IsXYmouseWithinBounds(14, 73, 233, 292) == 1:
                save.FarmUpg[0] = 6
                this._GenINFO[54] = 0
            if IsXYmouseWithinBounds(37, 115, 269, 381) == 1:
                this._GenINFO[54] = 0
        elif this._GenINFO[54] == 2:
            t = 0
            while t < 6:
                n = t++
                if IsXYmouseWithinBounds(round(9 + 64 * (n - 2 * floor(n / 2))), 64 * (n - 2 * floor(n / 2)) + 70, round(41 + 63 * floor(n / 2)), 63 * floor(n / 2) + 105) == 1:
                    this._TRIGGEREDtext = "u"
                    this._customEvent_FarmingStuff()
                    for t in range(72):
                        if this._UIinventory14On[37][t] == 1:
                            removeImage(this._UIinventory14[37][t])
                            this._UIinventory14On[37][t] = 0
                    if n == 2:
                        for index6 in range(len(save.FarmPlot)):
                            if save.FarmPlot[index6][0] == -1:
                                save.FarmPlot[index6][0] = save.FarmUpg[0]
                                save.FarmPlot[index6][1] = 0
                                save.FarmPlot[index6][2] = 0
                                save.FarmPlot[index6][5] = 0
                                save.FarmPlot[index6][6] = 0
                                this._TRIGGEREDtext = "a" + index6
                                this._customEvent_FarmingStuff()
                                save.Research[10][index6] = 0
                        this._GenINFO[55] = 0
                    elif n == 1 and this._GenINFO[55] == 2:
                        n = 0
                        while n < 36:
                            this._DN1 = n++
                            if this._DN1 < len(save.FarmPlot) and this._DN1 >= 0:
                                this._DL1 = save.FarmPlot[floor(this._DN1)]
                                if this._DL1[0] != -1
                                    and save.FarmPlot[floor(this._DN1)][1] >= FarmingStuffs("GrowthReq", this._DN1, 0):
                                    s = save.FarmCrop
                                    r = str(FarmingStuffs("CropType", this._DN1, 0))
                                    i = save.FarmCrop
                                    i = i[str(FarmingStuffs("CropType", this._DN1, 0))]
                                      + save.FarmPlot[floor(this._DN1)][4]
                                        * FarmingStuffs("OGmulti", this._DN1, 0)
                                        * FarmingStuffs("CropsBonusValue", this._DN1, 0)
                                    s[r] = i
                                    this._TRIGGEREDtext = "j" + this._DN1
                                    this._customEvent_FarmingStuff()
                                    this._DL1[1] = 0
                                    this._DL1[4] = 0
                                    this._DL1[5] = 0
                                    this._DL1[6] = 0
                                    this._TRIGGEREDtext = "a" + this._DN1
                                    this._customEvent_FarmingStuff()
                                    this._TRIGGEREDtext = "c" + this._DN1
                                    this._customEvent_FarmingStuff()
                                    save.Research[10][floor(this._DN1)] = 0
                        for i in range(len(save.FarmPlot)):
                            if save.FarmPlot[i][0] != -1
                                and save.FarmPlot[i][1] < FarmingStuffs("GrowthReq", i, 0):
                                save.FarmPlot[i][0] = -1
                                save.FarmPlot[i][1] = 0
                                save.FarmPlot[i][3] = 0
                                save.FarmPlot[i][2] = 0
                                save.FarmPlot[i][5] = 0
                                save.FarmPlot[i][6] = 0
                                this._TRIGGEREDtext = "a" + i
                                this._customEvent_FarmingStuff()
                                save.Research[10][i] = 0
                        this._GenINFO[55] = 0
                    elif this._GenINFO[55] == round(n + 1):
                        for index7 in range(72):
                            if this._UIinventory14On[37][index7] == 1:
                                removeImage(this._UIinventory14[37][index7])
                                this._UIinventory14On[37][index7] = 0
                        this._GenINFO[55] = 0
                    elif n == 3:
                        this._TRIGGEREDtext = "r"
                        this._customEvent_FarmingStuff()
                        this._GenINFO[55] = round(n + 1)
                    elif n == 5:
                        if FarmingStuffs("BasketUpgQTY", 99, 5) == 1:
                            this._GenINFO[171] = -1
                            this._GenINFO[55] = round(n + 1)
                            this._TRIGGEREDtext = "uv"
                            this._customEvent_FarmingStuff()
                    else:
                        this._GenINFO[55] = round(n + 1)
                    break
            if IsXYmouseWithinBounds(37, 115, 265, 291) == 1:
                for index8 in range(72):
                    if this._UIinventory14On[37][index8] == 1:
                        removeImage(this._UIinventory14[37][index8])
                        this._UIinventory14On[37][index8] = 0
                this._TRIGGEREDtext = "u"
                this._customEvent_FarmingStuff()
                this._GenINFO[54] = 0
                this._GenINFO[55] = 0
            if this._GenINFO[55] == 4
                and save.OptionsListAccount[528] == 1
                and IsXYmouseWithinBounds(10, 138, 231, 264) == 1:
                for index9 in range(len(save.FarmPlot)):
                    this._DL1 = save.FarmPlot[index9]
                    this._DL1[3] = if this._DL1[3] == 0 then 1 else 0
        elif this._GenINFO[54] == 3:
            if IsXYmouseWithinBounds(37, 115, 259, 291) == 1:
                for index10 in range(72):
                    if this._UIinventory14On[37][index10] == 1:
                        removeImage(this._UIinventory14[37][index10])
                        this._UIinventory14On[37][index10] = 0
                this._GenINFO[54] = 0
                this._GenINFO[55] = 0
            elif FarmingStuffs("OGunlocked", 0, 0) == 1
                and IsXYmouseWithinBounds(112, 142, 35, 65) == 1:
                this._GenINFO[158] = if this._GenINFO[158] == 1 then 0 else 1
    if save.MenuType2 == 55 and this._UIinventory14On[30] == 1:
        if IsXYmouseWithinBounds(790, 858, 98, 153) == 1 and this._GenINFO[66] == 0:
            save.MenuType2 = 0
        for n in range(5):
            if this._GenINFO[59][n] < 360
                and not (n == 3 and Spelunk("DoWeHaveLoreN1", 3, 0) == 0 or n == 4 and ResearchStuff("FarmingStickersUnlocked", 0, 0) == 0)
                and IsXYmouseWithinBounds(90 + 82 * n, 90 + 82 * (n + 1), 99, 155) == 1:
                this._GenINFO[59][n] = 1080
                this._GenINFO[57] = n
                this._GenINFO[182] = 0
                this._TRIGGEREDtext = "d"
                this._customEvent_FarmingStuff()
        if this._GenINFO[57] == 3 and IsXYmouseWithinBounds(644, 790, 108, 155) == 1:
            for index11 in range(8):
                this._UIinventory14[32][index11].set_alpha(100
                  * this._GenINFO[182] / 100)
                this._UIinventory14[33][index11].set_alpha(100
                  * this._GenINFO[182] / 100)
                this._UIinventory14[34][index11].set_alpha(100
                  * this._GenINFO[182] / 100)
            this._GenINFO[182] = if this._GenINFO[182] == 0 then 1 else 0
        if this._GenINFO[57] == 4:
            if IsXYmouseWithinBounds(691, 790, 105, 150) == 1
                and FarmingStuffs("TotalStickers", 0, 0) >= 1:
                if this._GenINFO[189] == 0:
                    this._GenINFO[189] = 1
                    this._GenINFO[186] = -1
                    for index12 in range(floor(max(0, round(len(this._UIinventory14[36]) - 14)))):
                        if this._UIinventory14On[36][round(14 + index12)] == 1:
                            this._UIinventory14[36][round(14 + index12)].set_alpha(0)
                else:
                    this._GenINFO[189] = 0
                    for index13 in range(floor(max(0, round(len(this._UIinventory14[36]) - 14)))):
                        if this._UIinventory14On[36][round(14 + index13)] == 1:
                            this._UIinventory14[36][round(14 + index13)].set_alpha(1)
            if IsXYmouseWithinBounds(104, 855, 278, 462) == 1:
                this._DN1 = FarmingStuffs("StickersPerRow", 0, 0)
                this._DN2 = floor(
                    floor((getMouseX() - 104) / (714 / (this._DN1 - 1)))
                    + floor((getMouseY() - 278) / 42) * this._DN1
                )
                if this._DN2 < len(this._GenINFO[188])
                    and this._GenINFO[188][floor(this._DN2)] >= 0:
                    this._GenINFO[186] = this._GenINFO[188][floor(this._DN2)]
            elif this._GenINFO[186] == -1
                and IsXYmouseWithinBounds(116, 830, 162, 260) == 1:
                this._DN2 = floor(
                    (getMouseX() - 116)
                    / (650 / (FarmingStuffs("NumberOfBigStickers", 0, 0) - 1))
                )
                if save.Research[9][floor(this._DN2)] > 0:
                    this._GenINFO[186] = this._DN2
            else:
                this._DN2 = this._GenINFO[186]
                if IsXYmouseWithinBounds(90, 134, 160, 191) == 1:
                    for index14 in range(12):
                        if save.Research[9][floor(this._GenINFO[186] - (index14 + 1))] > 0:
                            this._GenINFO[186] = max(0, this._GenINFO[186]
                              - (index14 + 1))
                            break
                elif IsXYmouseWithinBounds(90, 134, 233, 264) == 1:
                    for index15 in range(12):
                        if save.Research[9][floor(this._GenINFO[186] + (index15 + 1))] > 0:
                            this._GenINFO[186] = min(round(len(save.Research[9])
                              - 1), this._GenINFO[186]
                              + (index15 + 1))
                            break
                if IsXYmouseWithinBounds(840, 865, 161, 190) == 1:
                    this._GenINFO[186] = -1
            if this._GenINFO[186] != this._GenINFO[187]:
                this._GenINFO[189] = 0
                this._GenINFO[187] = this._GenINFO[186]
                this._TRIGGEREDtext = "x"
                this._customEvent_FarmingStuff()
        if this._GenINFO[57] == 0 or this._GenINFO[57] == 1 or this._GenINFO[57] == 3:
            t = 0
            while t < 8:
                n = t++
                if IsXYmouseWithinBounds(202 + 196 * (n - 4 * floor(n / 4)), 278 + 196 * (n - 4 * floor(n / 4)), 262 + 155 * floor(n / 4), 300 + 155 * floor(n / 4)) == 1:
                    if this._GenINFO[57] != 3:
                        if FarmingStuffs("MarketUpgUnlocked", this._GenINFO[57], 0) > n:
                            if this._GenINFO[57] == 0:
                                t = save.FarmCrop
                                this._DN1 = t[str(FarmingStuffs("MarketCostType", 0, n))]
                            else:
                                this._DN1 = save.FarmUpg[1]
                            this._DN2 = FarmingStuffs("MarketCostQTY", this._GenINFO[57], n)
                            if this._DN1 >= this._DN2:
                                this._DN3 = round(2 + (n + 8 * this._GenINFO[57]))
                                if save.FarmUpg[floor(this._DN3)] < FarmingStuffs("MarketMaxLV", this._GenINFO[57], n):
                                    if this._GenINFO[57] == 0:
                                        t = save.FarmCrop
                                        t[str(FarmingStuffs("MarketCostType", 0, n))] = this._DN1
                                          - this._DN2
                                    else:
                                        save.FarmUpg[1] = this._DN1 - this._DN2
                                    save.FarmUpg[floor(this._DN3)] = round(save.FarmUpg[floor(this._DN3)]
                                      + 1)
                                    if n + 8 * this._GenINFO[57] == 0:
                                        if save.QuestComplete.Lafu_Shi2 == 0:
                                            save.QuestStatus.Lafu_Shi2[1] = 1
                                        this._TRIGGEREDtext = "b"
                                        this._customEvent_FarmingStuff()
                                        this._TRIGGEREDtext = "a"
                                          + round(len(save.FarmPlot) - 1)
                                        this._customEvent_FarmingStuff()
                                    this._TRIGGEREDtext = "hd"
                                    this._customEvent_FarmingStuff()
                        break
                    s = save.FarmCrop
                    r = str(FarmingStuffs("MarketCostType", 3, n))
                    if s[r] >= 1
                        and save.OptionsListAccount[416] < FarmingStuffs("ExoticPurchasesAllowed", 0, 0):
                        this._DN3 = round(20 + this._GenINFO[181][n])
                        s = save.FarmUpg
                        r = floor(this._DN3)
                        i = save.FarmCrop
                        s[r] = save.FarmUpg[floor(this._DN3)]
                          + FarmingStuffs("ExoticLVQTY", i[str(FarmingStuffs("MarketCostType", 3, n))], 0)
                        if save.OptionsListAccount[416] / FarmingStuffs("ExoticPurchasesAllowed", 0, 0) >= FarmingStuffs("PCTofExoticPurchasesFREE", 0, 0) / 100:
                            i = save.FarmCrop
                            i[str(FarmingStuffs("MarketCostType", 3, n))] = 0
                        if randomFloat() >= FarmingStuffs("ExoticBonusQTY", 39, 0) / 100:
                            save.OptionsListAccount[416] = round(save.OptionsListAccount[416]
                              + 1)
                        this._DN5 = FarmingStuffs("ExoticBonusQTY", -1, 0)
        if this._GenINFO[57] == 1:
            for index16 in range(8):
                if IsXYmouseWithinBounds(93 + 196 * (index16 - 4 * floor(index16 / 4)), 276 + 196 * (index16 - 4 * floor(index16 / 4)), 163 + 155 * floor(index16 / 4), 245 + 155 * floor(index16 / 4)) == 1
                    and index16 != 3
                    and index16 != 5
                    and FarmingStuffs("MarketUpgUnlocked", this._GenINFO[57], 0) > index16:
                    this._GenINFO[72] = if index16 == this._GenINFO[72] then -1 else index16
        this._GenINFO[66] = 0
    elif save.MenuType2 == 58 and IsXYmouseWithinBounds(10, 528, 10, 141) == 0:
        runLater(20, this.actor):
            save.MenuType2 = 0
    runLater(20, this.actor):
        this._GenINFO[109] = -1
        this._GenINFO[108] = 0
```

**Uses:** `FarmingStuffs`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `ResearchStuff`, `Spelunk`, `Summoning`, `Thingies`, `_customEvent_FarmingStuff`, `_customEvent_SummonStuff`, `_customEvent_dreamStuffs`, `get_x`, `get_y`, `getbonus2`, `set_alpha`  
**Reads:** `CurrentMap`, `CustomLists`, `FarmCrop`, `FarmPlot`, `FarmRank`, `FarmUpg`, `Lv0`, `MenuType2`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Research`, `Summon`  

### _event_6

**Inputs:** `graphics`, `i`, `n`

**Tables:** `DeathNoteMobs`, `DeathNoteMobs[*]`, `NinjaInfo[29]`, `NinjaInfo[29][*]`, `NinjaInfo[31][*]`, `NinjaInfo[34][*]`, `NinjaInfo[35][*]`, `NinjaInfo[37][*]`, `SeedInfo[*][0]`, `SeedInfo[*][1]`, `SeedInfo[*][4]`, `SummonEnemies[6][*]`

```python
FarmRank_entry = save.FarmRank[2][floor(this._GenINFO[171])]
if this.wrapper.enabled and save.CurrentMap == 250:
    for s in range(len(this._GenINFO[150])):
        setYForImage(
            this._GenINFO[150][s],
            floor(749 + 5 * Trigg("sin", -0.05 * s, 1))
        )
    this._DL1 = Utils.mapToList(this._GenINFO[152], "keys")
    for s in range(len(this._DL1)):
        if this._GenINFO[152][str(this._DL1[s])][1] == 0:
            AdjustImgInst(
                "width", this._GenINFO[152][str(this._DL1[s])][0],
                (100 + 10 * Trigg("sin", 0.71 * s, 4.2))
                  * this._GenINFO[152][str(this._DL1[s])][2]
            )
            AdjustImgInst(
                "height", this._GenINFO[152][str(this._DL1[s])][0], 100 + 8
                * Trigg("cos", 0.71 * s, 4.2)
            )
        else:
            AdjustImgInst(
                "width", this._GenINFO[152][str(this._DL1[s])][0],
                (100 + 10 * Trigg("sin", 0.71 * s, 4.2))
                  * this._GenINFO[152][str(this._DL1[s])][2]
            )
            AdjustImgInst(
                "height", this._GenINFO[152][str(this._DL1[s])][0], 100 + -10
                * Trigg("sin", 0.71 * s, 4.2)
            )
        this._DN1 = this._GenINFO[152][str(this._DL1[s])][3]
        if this._DN1 < 140 or this._DN1 > 560:
            this._GenINFO[152][str(this._DL1[s])][1] = -1
              * this._GenINFO[152][str(this._DL1[s])][1]
            this._GenINFO[152][str(this._DL1[s])][2] = -1
              * this._GenINFO[152][str(this._DL1[s])][2]
            if this._DN1 < 140:
                this._GenINFO[152][str(this._DL1[s])][3] = 143
            else:
                this._GenINFO[152][str(this._DL1[s])][3] = 557
        if "Z" not in str(this._DL1[s]):
            this._GenINFO[152][str(this._DL1[s])][3] = this._DN1
              + this._GenINFO[152][str(this._DL1[s])][1]
              / 6
                * (
                    Summoning(
                        "UnitSpd",
                        save.Number2Letter.indexOf(str(this._DL1[s]).charAt(0)), 0
                    ) / 5
                )
        else:
            this._GenINFO[152][str(this._DL1[s])][3] = this._DN1
              + this._GenINFO[152][str(this._DL1[s])][1]
              / 6
        setXForImage(this._GenINFO[152][str(this._DL1[s])][0], this._GenINFO[152][str(this._DL1[s])][3])
    this._GenINFO[154][0] -= 1
    if this._GenINFO[154][0] < 0:
        this._GenINFO[154][0] = 300
        for index in range(len(this._DL1)):
            if randomFloat() < 0.3:
                this._DN2 = this._GenINFO[152][str(this._DL1[index])][1]
                this._GenINFO[152][str(this._DL1[index])][1] = randomInt(-1, 1)
                if this._GenINFO[152][str(this._DL1[index])][1] != 0:
                    this._GenINFO[152][str(this._DL1[index])][2] = this._GenINFO[152][str(this._DL1[index])][1]
    for s in range(len(this._GenINFO[155])):
        this._GenINFO[155][s][1] += 1
        if this._GenINFO[155][s][1] > 220 and this._GenINFO[155][s][1] < 1000:
            this._GenINFO[155][s][1] = 1000
            fadeImageTo(this._GenINFO[155][s][0], 0, 2, Easing.expoIn)
    this._DRI2 = len(this._GenINFO[155])
    n = floor(this._DRI2)
    for s in range(n):
        this._DRI = this._DRI2 - (s + 1)
        if this._GenINFO[155][floor(this._DRI)][1] > 2000:
            removeImage(this._GenINFO[155][floor(this._DRI)][0])
            this._GenINFO[155].splice(floor(this._DRI), 1)
    if save.MenuType2 == 61:
        this._DN2 = this._GenINFO[143][9]
        this._DN1 = this._GenINFO[143][9]
        this._DT2 = ""
        while this._DN2 >= 100:
            this._DN2 -= 100
            this._DT2 += "}"
        while this._DN2 >= 25:
            this._DN2 -= 25
            this._DT2 += "'"
        while this._DN2 >= 5:
            this._DN2 -= 5
            this._DT2 += "?"
        while this._DN2 >= 1:
            this._DN2 -= 1
            this._DT2 += ","
        this._DT1 = this._DN1 + "_Total_Career_Wins_"
        graphics.setFont(getFont(628))
        graphics.drawString(
            this._DT2,
            round(
                522
                - (
                    graphics.font.getTextWidth(this._DT2) / Engine.SCALE + -1
                    * getFont(472).getTextWidth(this._DT1) / Engine.SCALE
                ) / 2
            ), 45
        )
        graphics.drawString(
            "",
            round(
                522
                - (
                    graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                    + getFont(472).getTextWidth(this._DT1) / Engine.SCALE
                ) / 2
            ), 52
        )
        graphics.setFont(getFont(472))
        graphics.drawString(
            this._DT1,
            round(
                522
                - (
                    getFont(628).getTextWidth(this._DT2) / Engine.SCALE
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                ) / 2
            ), 58
        )
        graphics.setFont(getFont(628))
        for s in range(len(this._UIinventory14[78])):
            graphics.alpha = 1
            if s != this._GenINFO[146]:
                graphics.alpha = 0.25
            this._DN1 = this._UIinventory14[78][s].get_x() / Engine.SCALE
            this._DN2 = this._UIinventory14[78][s].get_y() / Engine.SCALE
            graphics.drawString(str(this._GenINFO[145]).charAt(s), round(this._DN1
              + -16), round(this._DN2 + -10))
        graphics.alpha = 1
        this._DN1 = 0
        if Summoning("SummRockUnlocked", 0, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 1, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 2, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 3, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 4, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 5, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 6, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 7, 0) == 1:
            this._DN1 += 1
        if Summoning("SummRockUnlocked", 8, 0) == 1:
            this._DN1 += 1
        for s in range((len(CustomLists.DeathNoteMobs) + 1)):
            if Summoning("SummRockUnlocked", s, 0) == 1:
                this._DN2 = round(516 - 33.5
                  * min(7, this._DN1 - 1) + (11 + (67 - 9 * floor(this._DN1 / 9)) * s))
                this._DN3 = 103
                r = 0
                temp = 0
                o = 0
                if null == o:
                    o = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                graphics.strokeColor = r << 16 | temp << 8 | o
                o = 0
                temp = 0
                r = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                r = r << 16 | temp << 8 | o
                graphics.fillColor = if r < 0 then r + 16777216 else r
                graphics.fillRect(this._DN2, this._DN3 + 2, 5, -25)
                r = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[0])
                temp = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[1])
                o = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[2])
                if null == o:
                    o = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                graphics.strokeColor = r << 16 | temp << 8 | o
                r = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[0])
                temp = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[1])
                o = floor(str(str(this._GenINFO[142]).split(";")[s]).split(",")[2])
                if null == o:
                    o = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                r = r << 16 | temp << 8 | o
                graphics.fillColor = if r < 0 then r + 16777216 else r
                this._DN4 = this._GenINFO[143][s]
                this._DN5 = if s == 0 then 9 else if s == 7
                    then Thingies("W7sumfightsunlocked", 0, 0)
                    else len(CustomLists.DeathNoteMobs[s - 1])
                graphics.fillRect(this._DN2
                  + 1, this._DN3 + 1, 3, round(-23 * min(1, this._DN4 / this._DN5)))
                graphics.setFont(getFont(109))
                if this._DN4 == this._DN5:
                    graphics.setFont(getFont(223))
                this._DT1 = this._DN4 + ("/" + this._DN5)
                graphics.drawString(
                    this._DT1,
                    round(this._DN2 - (17 + graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(this._DN3
                      + 8)
                )
                graphics.setFont(getFont(628))
                graphics.drawString(",", round(this._DN2 + 3), round(this._DN3 - 7))
        graphics.setFont(getFont(109))
        for s in range(20):
            this._DN1 = Summoning("WinBonus", s, 0)
            if this._DN1 > 0:
                this._DT1 = StringTools.replace(
                    str(CustomLists.SummonEnemies[6][s]), "{",
                    str(NotateNumber(this._DN1, "Big"))
                )
                this._DT1 = StringTools.replace(this._DT1, "<", str(NotateNumber(1
                  + this._DN1 / 100, "MultiplierInfo")))
                this._DT1 = StringTools.replace(this._DT1, "#", "")
                graphics.drawString(
                    this._DT1,
                    round(221 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 94
                      + 137 * (s - 4 * floor(s / 4))), round(164
                      + 24 * floor(s / 4))
                )
        if this._UIinventory14On[78][0] == 1 and this._GenINFO[147] == 1:
            this._DN1 = this._UIinventory14[78][0].get_x() / Engine.SCALE
            graphics.setFont(getFont(628))
            graphics.drawString(
                "¥",
                round(this._DN1 + 5 * Trigg("sin", 0, 2) - 146),
                round(this._UIinventory14[78][0].get_y() / Engine.SCALE - -4)
            )
        if Summoning("EndlessUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(628))
            this._DT1 = "奔"
            if this._GenINFO[146] == 9:
                this._DT1 = "奖"
            graphics.drawString(this._DT1, 655, 14)
            graphics.setFont(getFont(109))
            this._DN4 = save.OptionsListAccount[319]
            this._DT1 = this._DN4 + "/热"
            graphics.drawString(this._DT1, 725, 24)
            graphics.setFont(getFont(628))
            graphics.drawString(
                ",",
                round(
                    728
                    + getFont(109).getTextWidth(this._DT1) / Engine.SCALE
                ), 9
            )
            graphics.setFont(getFont(109))
            for index2 in range(15):
                this._DN1 = Summoning("WinBonus", 20 + index2, 0)
                if this._DN1 > 0:
                    this._DT1 = StringTools.replace(
                        str(CustomLists.SummonEnemies[6][20 + index2]), "{",
                        str(NotateNumber(this._DN1, "Big"))
                    )
                    this._DT1 = StringTools.replace(this._DT1, "<", str(NotateNumber(1
                      + this._DN1 / 100, "MultiplierInfo")))
                    this._DT1 = StringTools.replace(this._DT1, "#", "")
                    graphics.drawString(
                        this._DT1,
                        round(221 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 94
                          + 137 * (index2 + 20 - 4
                          * floor((index2 + 20) / 4))), round(164
                          + 24 * floor((index2 + 20)
                          / 4))
                    )
    this._DL1 = str(this._GenINFO[133]).split(",")
    for s in range(8):
        if this._GenINFO[135][s] == 1:
            setYForImage(
                this._GenINFO[134][s],
                round(686 + this._DL1[2 * s
                  + 1] + 3 * Trigg("sin", 0.69 * s, 1 + 0.05 * s))
            )
    if save.MenuType2 == 54 and this._UIinventory14On[27] == 0:
        r = cache.DNSM
        if cache.DNSM.TotStickrz is set:
            i = cache.DNSM
            if cache.DNSM.TotStickrz is set:
                deletei.TotStickrz
        attachImageToActor(this._UIinventory14[27], this.actor, 2, 2, 1)
        this._UIinventory14On[27] = 1
        this._UIinventory14[27].set_alpha(0)
        fadeImageTo(this._UIinventory14[27], 1, 0.5, Easing.linear)
        this._TRIGGEREDtext = "w"
        this._customEvent_FarmingStuff()
        if save.OptionsListAccount[306] == 0:
            this._TRIGGEREDtext = "st"
            this._customEvent_FarmingStuff()
    elif save.MenuType2 != 54 and this._UIinventory14On[27] == 1:
        for index3 in range(len(this._UIinventory14On[37])):
            if this._UIinventory14On[37][index3] == 1:
                removeImage(this._UIinventory14[37][index3])
                this._UIinventory14On[37][index3] = 0
        this._TRIGGEREDtext = "su"
        this._customEvent_FarmingStuff()
        removeImage(this._UIinventory14[27])
        this._UIinventory14On[27] = 0
        this._GenINFO[54] = 0
        this._GenINFO[55] = 0
    if save.MenuType2 == 54:
        value = graphics.drawString(
            "d",
            round(74 - graphics.font.getTextWidth("d") / Engine.SCALE / 2), 271
        )
        graphics.alpha = 100 * this._UIinventory14[27].get_alpha() / 100
        graphics.setFont(getFont(101))
        if save.Lv0[16] < 4:
            graphics.drawString("V", 154, 3)
        graphics.setFont(getFont(628))
        if this._GenINFO[54] == 0:
            graphics.drawString("e", 12, 43)
            if save.FarmUpg[0] >= 0:
                graphics.drawString(
                    str(CustomLists.SeedInfo[floor(save.FarmUpg[0])][1]), 17, 49
                )
            graphics.drawString(
                "c",
                round(74 - graphics.font.getTextWidth("c") / Engine.SCALE / 2), 271
            )
        if this._GenINFO[54] == 1:
            for index4 in range(6):
                graphics.setFont(getFont(628))
                graphics.drawString("g", round(9
                  + 64 * (index4 - 2 * floor(index4 / 2))), round(41
                  + 63 * floor(index4 / 2)))
                if save.Lv0[16] >= CustomLists.SeedInfo[index4][4]:
                    graphics.drawString(
                        str(CustomLists.SeedInfo[index4][1]), round(26
                          + 64 * (index4 - 2 * floor(index4 / 2))), round(47
                          + 63 * floor(index4 / 2))
                    )
                    graphics.setFont(getFont(319))
                    this._DT1 = str(CustomLists.SeedInfo[index4][0])
                    graphics.drawString(
                        this._DT1,
                        round(43 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 64
                          * (index4 - 2 * floor(index4 / 2))), round(85
                          + 63 * floor(index4 / 2))
                    )
                else:
                    graphics.drawString("f", round(14
                      + 64 * (index4 - 2 * floor(index4 / 2))), round(46
                      + 63 * floor(index4 / 2)))
                    graphics.setFont(getFont(319))
                    this._DT1 = "LV@" + CustomLists.SeedInfo[index4][4]
                    graphics.drawString(
                        this._DT1,
                        round(42 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 64
                          * (index4 - 2 * floor(index4 / 2))), round(85
                          + 63 * floor(index4 / 2))
                    )
            graphics.setFont(getFont(628))
            graphics.drawString("t", 13, 234)
            value
            graphics.setFont(getFont(109))
            this._DT1 = "Plant_seeds_by"
            graphics.drawString(
                this._DT1,
                round(74 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 238
            )
            this._DT1 = "clicking_empty_land"
            graphics.drawString(
                this._DT1,
                round(74 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 253
            )
            if FarmingStuffs("MedalSeedsAvailable", 0, 0) >= 1:
                graphics.setFont(getFont(628))
                graphics.drawString("岸", 2, 231)
        if this._GenINFO[54] == 2:
            graphics.setFont(getFont(628))
            if this._GenINFO[55] == 4:
                i = 0
                while i < len(save.FarmPlot):
                    i += 1
            i = 0
            while i < 6:
                s = i++
                graphics.drawString("g", round(9
                  + 64 * (s - 2 * floor(s / 2))), round(41
                  + 63 * floor(s / 2)))
                if this._GenINFO[55] == s + 1 and s != 1:
                    graphics.drawString("i", round(12
                      + 64 * (s - 2 * floor(s / 2))), round(44
                      + 63 * floor(s / 2)))
            graphics.drawString("h", 17, 45)
            if FarmingStuffs("BasketUpgQTY", 99, 5) == 0:
                graphics.alpha = 0.8
                graphics.drawString("g", 73, 167)
                graphics.alpha = 1
            if this._GenINFO[55] == 2:
                graphics.drawString("j", 78, 72)
            graphics.drawString("t", 13, 234)
            value
            graphics.setFont(getFont(109))
            this._DT2 = ""
            this._DT1 = ""
            if this._GenINFO[55] == 1:
                this._DT1 = "Click_land_to"
                this._DT2 = "remove_seed"
            elif this._GenINFO[55] == 2:
                this._DT1 = "Confirm_removal"
                this._DT2 = "of_all_seeds?"
            elif this._GenINFO[55] == 4:
                this._DT1 = "Click_land_to"
                this._DT2 = "block_evolution"
            elif this._GenINFO[55] == 5:
                this._DT1 = "Click_to_grow!"
                this._DT2 = "You_have_" + floor(save.FarmUpg[19]) + "_left"
            elif this._GenINFO[55] == 6:
                this._DT1 = "_Total_Plot_Rank:"
                this._DT2 = str(this._GenINFO[173])
            elif this._GenINFO[55] == 0:
                this._DT1 = "Select_tool"
            graphics.drawString(
                this._DT1,
                round(74 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 238
            )
            graphics.drawString(
                this._DT2,
                round(74 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), 253
            )
            if this._GenINFO[55] == 4 and save.OptionsListAccount[528] == 1:
                graphics.setFont(getFont(628))
                graphics.drawString("筒", 10, 231)
            graphics.setFont(getFont(109))
        if this._GenINFO[55] == 6:
            for s in range(20):
                if save.FarmRank[2][s] > 99 or (s + 1) % 5 == 0:
                    graphics.setFont(getFont(324))
                elif save.FarmRank[2][s] > 24:
                    graphics.setFont(getFont(323))
                else:
                    graphics.setFont(getFont(322))
                this._DT1 = "LV@" + save.FarmRank[2][s]
                if this._GenINFO[173] < CustomLists.NinjaInfo[37][s]:
                    graphics.setFont(getFont(652))
                    graphics.drawString("散", round(170
                      + 51 * (s - 5 * floor(s / 5))), round(56
                      + 56 * floor(s / 5)))
                    graphics.setFont(getFont(33))
                    this._DT1 = str(CustomLists.NinjaInfo[37][s])
                graphics.drawString(
                    this._DT1,
                    round(-graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 51
                      * (s - 5 * floor(s / 5))
                      + 186), round(92 + 56 * floor(s / 5))
                )
            graphics.setFont(getFont(109))
            if this._GenINFO[171] == -1:
                graphics.drawString("Select_an_Upgrade_束", 223, 278)
            elif this._GenINFO[171] == 20:
                if save.OptionsListAccount[307] == 0:
                    this._DT1 = "Tap_again_to_reset_upgrades!"
                else:
                    this._DT1 = "Next_reset_in:"
                      + timeDisp2(round(save.TimeAway.ShopRestock
                      + 86400 * save.OptionsListAccount[39]))
                graphics.drawString(
                    this._DT1,
                    round(287 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 278
                )
            else:
                if isMouseDown()
                    and IsXYmouseWithinBounds(444, 527, 294, 328) == 1
                    and this._GenINFO[171] >= 0
                    and this._GenINFO[171] < 19.1:
                    this._GenINFO[178] -= 1
                    if this._GenINFO[178] <= 0:
                        this._TRIGGEREDtext = "x"
                        this._customEvent_dreamStuffs()
                        this._GenINFO[178] = 2
                if FarmRank_entry > 99 or (this._GenINFO[171] + 1) % 5 == 0:
                    graphics.setFont(getFont(324))
                elif FarmRank_entry > 24:
                    graphics.setFont(getFont(323))
                else:
                    graphics.setFont(getFont(322))
                this._DT1 = str(CustomLists.NinjaInfo[34][floor(this._GenINFO[171])])
                graphics.drawString(
                    this._DT1,
                    round(287 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 278
                )
                graphics.setFont(getFont(109))
                this._DT1 = str(CustomLists.NinjaInfo[35][floor(this._GenINFO[171])])
                this._DT1 = StringTools.replace(this._DT1, "{", str(round(100
                  * FarmingStuffs("LankRankUpgBonus", this._GenINFO[171], 0))
                  / 100))
                this._DL1 = []
                this._DL1.push(240)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index5 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index5]),
                        round(290 - round(graphics.font.getTextWidth(str(this._DL2[index5]))
                          / Engine.SCALE / 2)), round(294
                          + 18 * index5)
                    )
                this._DN2 = max(0, FarmingStuffs("LankRankPTSleft", 0, 0))
                graphics.setFont(getFont(652))
                graphics.drawString("杂", 416, 266)
                if this._DN2 < 1
                    or (this._GenINFO[171] + 1) % 5 == 0
                    and FarmRank_entry == round(FarmingStuffs("LandRank5thColumnMaxLV", 0, 0)):
                    graphics.drawString("期", 446, 295)
                graphics.setFont(getFont(324))
                this._DT1 = "RANK_PTS;" + round(this._DN2)
                if (this._GenINFO[171] + 1) % 5 == 0
                    and FarmRank_entry == round(FarmingStuffs("LandRank5thColumnMaxLV", 0, 0)):
                    this._DT1 = "MAX_LEVEL"
                graphics.drawString(
                    this._DT1,
                    round(486 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 282
                )
            if not (this._GenINFO[171] != -1 and this._GenINFO[171] != 20):
                graphics.setFont(getFont(652))
                graphics.drawString("杜", 163, 295)
                if save.OptionsListAccount[306] == 1:
                    graphics.drawString("纳", 162, 294)
                if this._GenINFO[172] == 1:
                    graphics.drawString("级", 245, 294)
                if this._GenINFO[171] == 20:
                    graphics.drawString("没", 323, 294)
        if this._UIinventory14On[89][0] == 1:
            for index6 in range(len(this._UIinventory14On[89])):
                FarmRank_entry = save.FarmRank[0][index6]
                if this._UIinventory14On[89][index6] == 1:
                    if this._UIinventory14On[90][index6] == 1:
                        AdjustImgInst(
                            "height", this._UIinventory14[90][index6], 100
                            * ceil(
                                12
                                * min(
                                    1, 1
                                    - save.FarmRank[1][index6]
                                    / FarmingStuffs("LankRankEXPreq", index6, 0)
                                )
                            )
                        )
                    this._DN3 = 0
                    if FarmRank_entry > 99:
                        this._Fonto = getFont(151)
                        this._DN3 = -1
                    elif FarmRank_entry > 74:
                        this._Fonto = getFont(319)
                    elif FarmRank_entry > 49:
                        this._Fonto = getFont(74)
                        this._DN3 = -1
                    elif FarmRank_entry > 24:
                        this._Fonto = getFont(564)
                    elif FarmRank_entry > 9:
                        this._Fonto = getFont(324)
                    elif FarmRank_entry > 4:
                        this._Fonto = getFont(323)
                    else:
                        this._Fonto = getFont(322)
                    setDrawingLayerToActorLayer(save.OriginPixelActor[6])
                    graphics.setFont(this._Fonto)
                    this._Fonto.set_letterSpacing(-1)
                    this._DT1 = "RANK_" + round(FarmRank_entry)
                    graphics.drawString(
                        this._DT1,
                        round(
                            this._GenINFO[53][0] - getScreenX()
                            + 210 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 86
                              * (index6 - 9 * floor(index6 / 9))
                        ),
                        round(this._GenINFO[53][1]
                          - getScreenY() + (414 + this._DN3 + -111 * floor(index6 / 9)))
                    )
                    this._Fonto.set_letterSpacing(0)
                    if this._GenINFO[172] == 1:
                        this._DT1 = NotateNumber(save.FarmRank[1][index6], "Big")
                          + ("/" + NotateNumber(FarmingStuffs("LankRankEXPreq", index6, 0), "Big"))
                        graphics.setFont(getFont(80))
                        graphics.drawString(
                            this._DT1,
                            round(
                                this._GenINFO[53][0] - getScreenX()
                                + 210 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2 + 86
                                  * (index6 - 9 * floor(index6 / 9))
                            ),
                            round(this._GenINFO[53][1]
                              - getScreenY() + (428 + -111 * floor(index6 / 9)))
                        )
                    setDrawingLayerToSceneLayer()
        if this._GenINFO[54] == 3 or this._GenINFO[55] == 4:
            graphics.setFont(getFont(628))
            if this._GenINFO[54] == 3:
                if this._GenINFO[158] == 1:
                    graphics.drawString("降", 14, 51)
                else:
                    graphics.drawString("o", 14, 55)
                value
                if FarmingStuffs("OGunlocked", 0, 0) == 1:
                    graphics.setFont(getFont(244))
                    graphics.drawString("`", 117, 40)
            i = 0
            while i < 36:
                s = i
                i += 1
                if s < len(save.FarmPlot):
                    if this._UIinventory14On[37][s] == 1:
                        graphics.setFont(getFont(109))
                        this._DN1 = (
                            FarmingStuffs("GrowthReq", s, 0)
                            - save.FarmPlot[s][1]
                        )
                            / FarmingStuffs("GrowthRate", s, 0)
                        this._DT1 = if this._DN1 < 60 then round(this._DN1)
                          + "s" else if this._DN1 < 3600 then ceil(this._DN1 / 60)
                          + "m" else if this._DN1 < 36000 then ceil(this._DN1 / 360)
                          / 10 + "hr" else ceil(this._DN1 / 3600)
                          + "hr"
                        if this._DN1 > 0:
                            graphics.drawString(this._DT1, round(174
                              + 86 * (s - 9 * floor(s / 9))), round(393
                              + -111 * floor(s / 9)))
                            graphics.setFont(getFont(555))
                            this._DN1 = min(100, 100
                              * FarmingStuffs("NextCropChance", s, 0))
                            this._DT1 = if this._DN1 >= 10 then round(this._DN1)
                              + "%" else round(10 * this._DN1)
                              / 10 + "%"
                            if save.FarmPlot[s][3] == 1:
                                this._DT1 = "NO"
                            graphics.drawString(
                                this._DT1,
                                round(244 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE + 86
                                  * (s - 9 * floor(s / 9))), round(392
                                  + -111 * floor(s / 9))
                            )
                        elif FarmingStuffs("OGunlocked", 0, 0) == 1:
                            graphics.setFont(getFont(352))
                            graphics.drawString("`", round(171
                              + 86 * (s - 9 * floor(s / 9))), round(351
                              + -111 * floor(s / 9)))
                            this._DT2 = str(round(save.FarmPlot[s][5]))
                            graphics.drawString(
                                this._DT2,
                                round(238 - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE + 86
                                  * (s - 9 * floor(s / 9))), round(351
                                  + -111 * floor(s / 9))
                            )
                            graphics.setFont(getFont(109))
                            this._DN1 = (
                                FarmingStuffs("GrowthReq", s, 0)
                                - save.FarmPlot[s][6]
                            )
                                / FarmingStuffs("GrowthRate", s, 0)
                            this._DT1 = if this._DN1 < 60 then round(this._DN1)
                              + "s" else if this._DN1 < 3600 then ceil(this._DN1 / 60)
                              + "m" else if this._DN1 < 36000 then ceil(this._DN1 / 360)
                              / 10 + "hr" else ceil(this._DN1 / 3600)
                              + "hr"
                            graphics.drawString(this._DT1, round(174
                              + 86 * (s - 9 * floor(s / 9))), round(393
                              + -111 * floor(s / 9)))
                            graphics.setFont(getFont(244))
                            this._DN1 = min(100, 100
                              * FarmingStuffs("NextOGchance", s, 0))
                            this._DT1 = if this._DN1 >= 10 then round(this._DN1)
                              + "%" else round(10 * this._DN1)
                              / 10 + "%"
                            graphics.drawString(
                                this._DT1,
                                round(244 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE + 86
                                  * (s - 9 * floor(s / 9))), round(392
                                  + -111 * floor(s / 9))
                            )
                        else:
                            graphics.setFont(getFont(137))
                            this._DT1 = "Ready"
                            graphics.drawString(
                                this._DT1,
                                round(206 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2 + 86
                                  * (s - 9 * floor(s / 9))), round(392
                                  + -111 * floor(s / 9))
                            )
                        graphics.setFont(getFont(628))
                        if save.FarmPlot[s][3] == 1:
                            graphics.drawString("n", round(214
                              + 86 * (s - 9 * floor(s / 9))), round(368
                              + -111 * floor(s / 9)))
                    elif not (this._GenINFO[55] != 4
                        and this._GenINFO[54] != 3
                        or save.FarmPlot[s][3] != 1):
                        graphics.drawString("m", round(196
                          + 86 * (s - 9 * floor(s / 9))), round(368
                          + -111 * floor(s / 9)))
    graphics.alpha = 1
    for s in range(len(this._UIinventory14[85])):
        this._DRI = s
        for index7 in range(len(this._UIinventory14[85][floor(this._DRI)])):
            setYForImage(
                this._UIinventory14[85][floor(this._DRI)][index7],
                round(2 * Trigg("sin", 0.9
                  * this._DRI, 1.5 + round(3.2 * this._DRI) % 5
                  * 0.07) + (this._GenINFO[53][1]
                  + -13 + (332 + -111 * floor(this._DRI / 9) + 3 * this._GenINFO[172])))
            )
    for s in range(len(this._UIinventory14[29])):
        this._DRI = s
        for index8 in range(len(this._UIinventory14[29][floor(this._DRI)])):
            if this._UIinventory14On[29][floor(this._DRI)][index8] == 1:
                this._UIinventory14[29][floor(this._DRI)][index8].set_rotation(28
                  * Trigg("sin", 0.1 + round(index8 + 3.2 * this._DRI) % 50, 1.5
                  + round(index8 + 3.2 * this._DRI) % 5
                  * 0.07))
    for s in range(len(this._UIinventory14[60])):
        if this._UIinventory14On[60][s] == 1:
            this._UIinventory14[60][s].set_rotation(25
              * Trigg("sin", 0.1 + round(3.2 * s) % 50, 1.15
              + round(3.2 * s) % 5 * 0.07))
    if save.MenuType2 == 58 and this._UIinventory14On[61] == 1:
        graphics.setFont(getFont(109))
        this._DT1 = round(len(save.FarmCrop)) + "_crops_found!"
        graphics.drawString(
            this._DT1,
            round(71 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 22
        )
        for index9 in range(10):
            this._DRI = index9
            if FarmingStuffs("CropSCbonus", index9, 0) > 0:
                graphics.setFont(getFont(109))
                this._DT1 = StringTools.replace(
                    str(CustomLists.NinjaInfo[31][index9]), "{",
                    str(NotateNumber(FarmingStuffs("CropSCbonus", index9, 0), "Big"))
                )
                if FarmingStuffs("CropSCbonus", index9, 0) > 100:
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(NotateNumber(FarmingStuffs("CropSCbonus", index9, 0), "Big"))
                    )
                elif index9 == 1 and FarmingStuffs("CropSCbonus", index9, 0) > 10:
                    this._DT1 = StringTools.replace(this._DT1, "}", str(floor(10
                      * FarmingStuffs("CropSCbonus", index9, 0))
                      / 10))
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(NotateNumber(FarmingStuffs("CropSCbonus", index9, 0), "MultiplierInfo"))
                    )
                    this._DT1 = StringTools.replace(this._DT1, "#", "")
                graphics.drawString(this._DT1, round(168
                  + 142 * (this._DRI - 4 * floor(this._DRI / 4))), round(22
                  + 19 * floor(this._DRI / 4)))
            else:
                graphics.setFont(getFont(628))
                graphics.drawString("]", round(136
                  + 142 * (this._DRI - 4 * floor(this._DRI / 4))), round(20
                  + 20 * floor(this._DRI / 4)))
    if this._GenINFO[112] > 0.5
        and (save.MenuType == 0 or save.MenuType == 6)
        and save.MenuType2 == 0:
        graphics.setFont(getFont(628))
        graphics.alpha = max(0, min(100, this._GenINFO[112])) / 100
        graphics.drawString("(", 334, 9)
        graphics.drawString("*", 334, 54)
        this._DL1 = []
        this._DN2 = 0
        for s in range(floor(len(CustomLists.NinjaInfo[29]) / 3)):
            NinjaInfo_entry = str(CustomLists.NinjaInfo[29][2 + 3 * s])
            if save.Ninja[104][s] > 0:
                r = save.ItemDefinitionsGET
                this._DN1 = r[NinjaInfo_entry].Amount
                    * cache.DNSM.GfoodBonusMULTI * 0.05
                    * getLOG(1 + 1000 * pow(10, save.Ninja[104][s]))
                    * (1 + getLOG(1 + 1000 * pow(10, save.Ninja[104][s])) / 2.14)
                r = this._DL1
                temp = str("行行蛮蛍蛍蛍".split("")[round(save.Ninja[104][s])])
                o = save.ItemDefinitionsGET
                o = str(o[NinjaInfo_entry].desc_line1)
                u = save.ItemDefinitionsGET
                r.push(temp + StringTools.replace(StringTools.replace(o
                  + "temp" + u[NinjaInfo_entry].desc_line2, "[", str(NotateNumber(this._DN1, "Small"))), "And_tastes", "Tastes"))
                if this._DN2 % 2 == 0:
                    graphics.drawString("*", 334, round(54
                      + 36 * (floor(this._DN2 / 2) + 1)))
                this._DN2 += 1
        if len(this._DL1) == 0:
            this._DL1.push("Drop_a_stack_of_exactly_10,000_Gold_Food_to_start")
            this._DL1.push("beanstacking!")
            graphics.drawString("*", 334, 90)
        graphics.setFont(getFont(223))
        for s in range(floor(len(this._DL1))):
            graphics.drawString(str(this._DL1[s]), 342, round(18 * s + 84))
        graphics.setFont(getFont(324))
        this._DN1 = StampBonus("BaseDamage")
        this._DT1 = "+" + NotateNumber(
            max(0, 100 * (cache.DNSM.GfoodBonusMULTI - 1)), "Small"
        ) + "%_Total_Golden_Food_Bonus"
        graphics.drawString(
            this._DT1,
            round(165 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 31)
              / 2 + 377), 47
        )
        graphics.drawString(
            "___________(all_sources)",
            round(165 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 31)
              / 2 + 371), 62
        )
        graphics.drawString(
            "&",
            round(165 - (graphics.font.getTextWidth(this._DT1) / Engine.SCALE + 31)
              / 2 + 344), 44
        )
        graphics.alpha = 1
    this._DRI = 0
    for s in range(len(this._GenINFO[56])):
        this._DL1 = this._GenINFO[56][floor(s - this._DRI)]
        if this._DL1[4] == 0:
            this._DL1[3] += 1
            setXForImage(this._DL1[0], round(this._GenINFO[53][0] + this._DL1[1]))
            setYForImage(this._DL1[0], round(this._GenINFO[53][1] + this._DL1[2]))
            this._DL1[1] += this._DL1[5]
            this._DL1[2] += this._DL1[6]
            this._DL1[6] += 0.011
            this._DL1[5] = 0.995 * this._DL1[5]
            this._DL1[0].set_alpha((100 - max(0, 2 * (this._DL1[3] - 100))) / 100)
            this._DL1[0].set_rotation(45 * Trigg("sin", this._DL1[7], 1.5))
            if this._DL1[3] > 160:
                removeImage(this._DL1[0])
                this._GenINFO[56].splice(floor(s - this._DRI), 1)
                this._DRI = round(this._DRI + 1)
    if save.MenuType2 == 55 and this._UIinventory14On[30] == 0:
        r = cache.DNSM
        if cache.DNSM.TotStickrz is set:
            i = cache.DNSM
            if cache.DNSM.TotStickrz is set:
                deletei.TotStickrz
        attachImageToActor(this._UIinventory14[30], this.actor, 30, 17, 1)
        this._UIinventory14On[30] = 1
        this._TRIGGEREDtext = "d"
        this._customEvent_FarmingStuff()
        this._TRIGGEREDtext = "h"
        this._customEvent_FarmingStuff()
    elif save.MenuType2 != 55 and this._UIinventory14On[30] == 1:
        removeImage(this._UIinventory14[30])
        this._UIinventory14On[30] = 0
        for index10 in range(6):
            this._DRI = index10
            for index11 in range(len(this._UIinventory14On[round(31 + this._DRI)])):
                if this._UIinventory14On[round(31 + this._DRI)][index11] == 1:
                    removeImage(this._UIinventory14[round(31 + this._DRI)][index11])
                    this._UIinventory14On[round(31 + this._DRI)][index11] = 0
    else:
        save.MenuType2
```

**Uses:** `AdjustImgInst`, `FarmingStuffs`, `IsXYmouseWithinBounds`, `NotateNumber`, `StampBonus`, `Summoning`, `Thingies`, `Trigg`, `_customEvent_FarmingStuff`, `_customEvent_dreamStuffs`, `charAt`, `drawString`, `fillRect`, `getLOG`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `set_rotation`, `splice`, `split`, `timeDisp2`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `FarmCrop`, `FarmPlot`, `FarmRank`, `FarmUpg`, `ItemDefinitionsGET`, `Lv0`, `MenuType`, `MenuType2`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `TimeAway`  

### _event_7

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MarketExoticInfo[*][0]`, `MarketExoticInfo[*][1]`, `MarketInfo[*][0]`, `MarketInfo[*][1]`, `MarketInfo[*][6]`, `Research[23][*]`, `Research[24][*]`, `SeedInfo[*][0]`, `SeedInfo[*][4]`

```python
if this.wrapper.enabled and save.MenuType2 == 55 and this._UIinventory14On[30] == 1:
    graphics.setFont(getFont(628))
    graphics.drawString("l", 795, 100)
    for i in range(5):
        if this._GenINFO[59][i] > 0 or this._UIinventory14[31][i].get_rotation() != 0:
            this._GenINFO[59][i] = max(0, this._GenINFO[59][i] - 9)
            this._UIinventory14[31][i].set_rotation(Math.sin(0.01745329251994278
              * this._GenINFO[59][i]) * this._GenINFO[59][i]
              / 1000 * 17)
    if this._GenINFO[57] == 0 or this._GenINFO[57] == 1 or this._GenINFO[57] == 3:
        if this._GenINFO[57] == 3:
            graphics.setFont(getFont(628))
            graphics.drawString("앰", 503, 104)
            graphics.drawString("앤", 646, 108)
            if this._GenINFO[182] == 1:
                graphics.drawString("k", 851, round(166 + this._GenINFO[60]))
                graphics.drawString("애", 645, 107)
            graphics.setFont(getFont(109))
            this._DT1 = "Purchases_Left:" + round(
                FarmingStuffs("ExoticPurchasesAllowed", 0, 0)
                - save.OptionsListAccount[416]
            )
            graphics.drawString(
                this._DT1,
                round(573 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 113
            )
            this._DT1 = str(timeDisp2(604800
              - (save.TimeAway.GlobalTime
              - 604800 * floor(save.TimeAway.GlobalTime / 604800))))
            graphics.drawString(
                this._DT1,
                round(573 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 137
            )
            this._DT1 = "Total_LV:" + CommaNotation(FarmingStuffs("ExoticBonusQTY", 99, 0))
            graphics.drawString(
                this._DT1,
                round(715 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 116
            )
            graphics.alpha = 1
            if this._GenINFO[182] == 1:
                this._DN2 = 149 - 90 * this._GenINFO[61]
                for index in range(60): # walks save.FarmUpg[20..79]
                    this._DN2 += 25
                    graphics.alpha = if this._DN2 < 167 then max(0, round(100
                      - 7 * (167 - this._DN2)))
                      / 100 else if this._DN2 > 448 then max(0, round(100
                      - 7 * (this._DN2 - 448)))
                      / 100 else 1
                    if save.FarmUpg[round(20 + index)] == 0:
                        this._DT1 = "???"
                    else:
                        this._DT1 = StringTools.replace(
                            "*"
                            + CustomLists.MarketExoticInfo[index][0] + "temp@(Lv."
                            + CommaNotation(ceil(save.FarmUpg[round(20 + index)]))
                              + ")temp@"
                            + CustomLists.MarketExoticInfo[index][1], "{", str(round(100
                              * FarmingStuffs("ExoticBonusQTY", index, 0))
                              / 100)
                        )
                        this._DT1 = StringTools.replace(this._DT1, "}", str(round(100
                          * (1 + FarmingStuffs("ExoticBonusQTY", index, 0) / 100))
                          / 100))
                        this._DT1 = StringTools.replace(this._DT1, "$", str(ceil(FarmingStuffs("ExoticBonusQTY", index, 0))))
                    graphics.drawString(this._DT1, 100, round(max(167, min(448, this._DN2))))
                graphics.alpha = 0
        for i in range(8):
            this._DRI = i
            graphics.setFont(getFont(259))
            this._DT1 = if this._GenINFO[57] == 3
                then str(CustomLists.MarketExoticInfo[floor(this._GenINFO[181][i])][0])
                else str(CustomLists.MarketInfo[round(this._DRI
                  + 8 * this._GenINFO[57])][0])
            if this._GenINFO[57] == 3:
                graphics.setFont(getFont(472))
                graphics.drawString(
                    this._DT1,
                    round(184 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 196
                      * (i - 4 * floor(i / 4))), round(166
                      + 155 * floor(i / 4))
                )
                graphics.setFont(getFont(80))
                this._DT1 = "汚" + save.FarmUpg[round(20 + this._GenINFO[181][i])]
                graphics.drawString(
                    this._DT1,
                    round(184 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 196
                      * (i - 4 * floor(i / 4))), round(179
                      + 155 * floor(i / 4))
                )
            elif FarmingStuffs("MarketUpgUnlocked", this._GenINFO[57], 0) > i:
                graphics.drawString(
                    this._DT1,
                    round(184 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 196
                      * (i - 4 * floor(i / 4))), round(168
                      + 155 * floor(i / 4))
                )
            graphics.setFont(getFont(472))
            if this._GenINFO[57] == 3:
                this._DT1 = StringTools.replace(
                    str(CustomLists.MarketExoticInfo[floor(this._GenINFO[181][i])][1]), "{",
                    str(round(100 * FarmingStuffs("ExoticBonusQTY", this._GenINFO[181][i], 0))
                      / 100)
                )
                this._DT1 = StringTools.replace(this._DT1, "}", str(round(100
                  * (1 + FarmingStuffs("ExoticBonusQTY", this._GenINFO[181][i], 0) / 100))
                  / 100))
                this._DT1 = StringTools.replace(this._DT1, "$", str(ceil(FarmingStuffs("ExoticBonusQTY", this._GenINFO[181][i], 0))))
            else:
                this._DT1 = StringTools.replace(
                    str(CustomLists.MarketInfo[round(this._DRI
                      + 8 * this._GenINFO[57])][1]), "{",
                    str(round(100 * FarmingStuffs("BasketUpgQTY", this._GenINFO[57], i))
                      / 100)
                )
                this._DT1 = StringTools.replace(this._DT1, "}", str(round(100
                  * FarmingStuffs("BasketUpgQTY", this._GenINFO[57], i))
                  / 100))
                if FarmingStuffs("MarketUpgUnlocked", this._GenINFO[57], 0) > i:
                    if this._GenINFO[57] == 1 and this._DRI != 3 and this._DRI != 5:
                        graphics.setFont(getFont(628))
                        if this._GenINFO[72] == this._DRI:
                            graphics.drawString("s", round(252
                              + 196 * (this._DRI - 4 * floor(this._DRI / 4))), round(226
                              + 155 * floor(this._DRI / 4)))
                            if this._DRI == 0:
                                this._DT1 = "OG_can_happen_each_growth_cycle_after_crops_appear"
                            else:
                                this._DN1 = FarmingStuffs("BasketUpgQTY", 99, this._DRI)
                                this._DT1 = if this._DN1 < 100
                                    then "You_have_" + this._GenINFO[71][round(floor(this._DRI
                                      / 2) + floor(this._DRI
                                      / 7))] + "_qualified_crops._@_Total_Bonus:temp"
                                      + NotateNumber(this._DN1, "Small")
                                      + "x"
                                    else "You_have_" + this._GenINFO[71][round(floor(this._DRI
                                      / 2) + floor(this._DRI
                                      / 7))] + "_qualified_crops._@_Total:temp"
                                      + NotateNumber(this._DN1, "Big")
                                      + "x"
                        else:
                            graphics.drawString("r", round(252
                              + 196 * (this._DRI - 4 * floor(this._DRI / 4))), round(226
                              + 155 * floor(this._DRI / 4)))
                else:
                    this._DT1 = "Find_" + round(
                        CustomLists.MarketInfo[round(this._DRI
                          + 8 * this._GenINFO[57])][6]
                        - FarmingStuffs("CropsFound", 0, 0)
                    ) + "_more_crop_types_to_unlock_this_basket"
            graphics.setFont(getFont(472))
            this._DL1 = []
            this._DL1.push(157)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(472)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for r in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[r]),
                    round(188 - round(graphics.font.getTextWidth(str(this._DL2[r]))
                      / Engine.SCALE / 2) + 196
                      * (this._DRI - 4 * floor(this._DRI / 4))), round(193
                      + 18 * r + 155 * floor(this._DRI
                      / 4))
                )
            if this._GenINFO[57] == 3:
                if this._GenINFO[182] == 0:
                    n = save.FarmCrop
                    this._DN1 = n[str(FarmingStuffs("MarketCostType", 3, i))]
                    graphics.setFont(getFont(74))
                    if this._DN1 >= 1:
                        graphics.setFont(getFont(151))
                    this._DT1 = str(NotateNumber(this._DN1, "Big"))
                    if this._DN1 >= 1
                        and not (save.OptionsListAccount[416] / FarmingStuffs("ExoticPurchasesAllowed", 0, 0) >= FarmingStuffs("PCTofExoticPurchasesFREE", 0, 0) / 100):
                        this._DT1 = "FREE"
                    if save.OptionsListAccount[416] >= FarmingStuffs("ExoticPurchasesAllowed", 0, 0):
                        graphics.setFont(getFont(74))
                        this._DT1 = str("THANKS _FOR_ALL YOUR PURCHASES COME BACK NEXT WEEK".split(" ")[i])
                    elif this._DN1 >= 1:
                        graphics.alpha = 100 * min(1, 3 * abs(Trigg("sin", 0, 1))) / 100
                        if Trigg("sin", 0, 1) > 0:
                            graphics.setFont(getFont(251))
                            n = save.FarmCrop
                            this._DT1 = "+" + FarmingStuffs(
                                "ExoticLVQTY",
                                n[str(FarmingStuffs("MarketCostType", 3, i))], 0
                            ) + "_LV"
                    graphics.drawString(this._DT1, round(120
                      + 196 * (i - 4 * floor(i / 4))), round(272
                      + 155 * floor(i / 4)))
                    graphics.alpha = 1
                    graphics.setFont(getFont(628))
                    this._DT1 = ">"
                    if this._DN1 >= 1
                        and save.OptionsListAccount[416] < FarmingStuffs("ExoticPurchasesAllowed", 0, 0):
                        this._DT1 = "<"
                    graphics.drawString(this._DT1, round(210
                      + 196 * (i - 4 * floor(i / 4))), round(265
                      + 155 * floor(i / 4)))
            elif FarmingStuffs("MarketUpgUnlocked", this._GenINFO[57], 0) > i:
                if this._GenINFO[57] == 0:
                    n = save.FarmCrop
                    this._DN1 = n[str(FarmingStuffs("MarketCostType", 0, i))]
                else:
                    this._DN1 = save.FarmUpg[1]
                this._DN2 = FarmingStuffs("MarketCostQTY", this._GenINFO[57], i)
                graphics.setFont(getFont(74))
                if this._DN1 >= this._DN2:
                    graphics.setFont(getFont(151))
                this._DT1 = NotateNumber(this._DN1, "Big")
                  + "]" + NotateNumber(this._DN2, "Big")
                if save.FarmUpg[round(2 + this._DRI + 8 * this._GenINFO[57])] >= FarmingStuffs("MarketMaxLV", this._GenINFO[57], i):
                    graphics.setFont(getFont(324))
                    this._DT1 = "MAXED_OUT"
                graphics.drawString(this._DT1, round(120
                  + 196 * (i - 4 * floor(i / 4))), round(272
                  + 155 * floor(i / 4)))
                graphics.setFont(getFont(628))
                this._DT1 = ">"
                if this._DN1 >= this._DN2:
                    this._DT1 = "<"
                if save.FarmUpg[round(2 + this._DRI + 8 * this._GenINFO[57])] >= FarmingStuffs("MarketMaxLV", this._GenINFO[57], i):
                    this._DT1 = "\\"
                graphics.drawString(this._DT1, round(210
                  + 196 * (i - 4 * floor(i / 4))), round(265
                  + 155 * floor(i / 4)))
        graphics.alpha = 1
    elif this._GenINFO[57] == 2:
        graphics.setFont(getFont(628))
        graphics.drawString("k", 851, round(166 + this._GenINFO[60]))
        graphics.setFont(getFont(33))
        getFont(33).set_letterSpacing(-1)
        for i in range(150):
            if this._UIinventory14On[35][i] == 1:
                this._DRI = this._GenINFO[64][floor(this._GenINFO[61])] + i
                n = save.FarmCrop
                if str(this._DRI) in save.FarmCrop:
                    this._DT1 = StringTools.replace(
                        StringTools.replace(
                            str(NotateNumber(save.FarmCrop[str(this._DRI)], "Big")), "E", "e"
                        ), "e", "蒲"
                    )
                    if "." in this._DT1
                        and "蒲" in this._DT1
                        and abs(this._DT1.indexOf("蒲") - this._DT1.indexOf(".")) > 2:
                        this._DT1 = this._DT1.substring(0, 3)
                          + this._DT1.substring(4, len(this._DT1))
                    graphics.alpha = 100 * this._UIinventory14[35][i].get_alpha() / 100
                    graphics.drawString(
                        this._DT1,
                        round(
                            41
                            + this._UIinventory14[35][i].get_x() / Engine.SCALE
                            - graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                        ),
                        round(this._UIinventory14[35][i].get_y() / Engine.SCALE + 34)
                    )
        getFont(33).set_letterSpacing(0)
        graphics.alpha = 1
        this._DN1 = 0
        this._DN2 = 100 - 90 * this._GenINFO[61]
        for i in range(len(this._GenINFO[65])):
            this._DN2 += 62
            if this._GenINFO[65][i] == 1:
                graphics.alpha = if this._DN2 < 162 then max(0, round(100
                  - 3.5 * (162 - this._DN2)))
                  / 100 else if this._DN2 > 438 then max(0, round(100
                  - 3.5 * (this._DN2 - 438)))
                  / 100 else 1
                if save.Lv0[16] >= CustomLists.SeedInfo[floor(this._DN1)][4]:
                    graphics.setFont(getFont(628))
                    graphics.drawString(str(this._DN1), 96, round(max(162, min(438, this._DN2))))
                    this._DT1 = CustomLists.SeedInfo[floor(this._DN1)][0]
                      + "_SEED_CROPS_非静"
                else:
                    this._DT1 = "???_非静"
                graphics.setFont(getFont(319))
                graphics.drawString(this._DT1, 135, round(max(162, min(438, this._DN2))
                  + 12))
                this._DN1 += 1
                this._DN2 += 45
    elif this._GenINFO[57] == 4:
        graphics.setFont(getFont(757))
        graphics.drawString("[", 503, 104)
        if FarmingStuffs("TotalStickers", 0, 0) >= 1:
            graphics.drawString(";", 691, 114)
            if this._GenINFO[189] == 1:
                graphics.drawString(":", 691, 114)
        graphics.setFont(getFont(109))
        this._DT1 = "Total_Stickers_Found:" + FarmingStuffs("TotalStickers", 0, 0)
        graphics.drawString(
            this._DT1,
            round(592 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2)), 112
        )
        if ResearchStuff("FarmingStickerDMG_unlocked", 0, 0) == 1:
            graphics.setFont(getFont(336))
            this._DT1 = "]" + StringTools.replace(str(NotateNumber(FarmingStuffs("StickerDMGmulti", 0, 0), "MultiplierInfo")), "#", "")
              + "x"
            graphics.drawString(
                this._DT1,
                round(592 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 127
            )
        if this._GenINFO[186] == -1:
            graphics.setFont(getFont(757))
            for i in range(len(save.Research[9])):
                if save.Research[9][i] > 0:
                    this._DT1 = str(round(save.Research[9][i]))
                    graphics.drawString(
                        this._DT1, 201 + 650
                        / (FarmingStuffs("NumberOfBigStickers", 0, 0) - 1) * i
                        - graphics.font.getTextWidth(this._DT1) / Engine.SCALE, 228
                    )
            if FarmingStuffs("TotalStickers", 0, 0) == 0 or this._GenINFO[189] == 1:
                graphics.setFont(getFont(336))
                this._DT1 = if this._GenINFO[189] == 1 then "ALREADY_FORGOT_WHAT_STICKERS_ARE?" else "NO_STICKERS?"
                graphics.drawString(
                    this._DT1,
                    round(478 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 275
                )
                graphics.setFont(getFont(109))
                this._DT1 = if this._GenINFO[189] == 1
                    then "Stickers_are_earned_by_harvesting_Megacrops!temp@_Every_time_a_crop_fully_grows_OR_has_an_Overgrowth,_it_has_a_small_chance_to_grow_a_Megacrop!_The_Overgrowth_thing_is_important,_as_the_chance_is_multiplied_by_the_OG_amount_@temp(For_Example,_a_64x_Overgrowth_has_64x_odds_of_growing_a_Megacrop_than_normal)temp@_Each_seed_type_has_its_own_Megacrop_and_accompanying_sticker_to_collect,_and_odds_are_not_influenced_by_the_evolution..._for_example,_growing_Apples_with_Basic_Seeds_has_the_same_odds_as_growing_Mangos_with_Basic_Seeds._@_The_more_of_a_specific_sticker_you_have,_the_higher_the_sticker's_bonus_will_be,_but_the_harder_it'll_be_to_get_more_of_that_specific_sticker."
                    else "Stickers_are_earned_by_harvesting_Megacrops!_Since_you_HAVE_NONE_(lol)_you_wouldn't_know_what_a_Megacrop_is,_so_lets_break_it_down..._@_Every_time_a_crop_fully_grows_OR_has_an_Overgrowth,_it_has_a_small_chance_to_grow_a_Megacrop!_The_Overgrowth_thing_is_important,_as_the_chance_is_multiplied_by_the_OG_amount_@temp(For_Example,_a_64x_Overgrowth_has_64x_odds_of_growing_a_Megacrop_than_normal)temp@_Each_seed_type_has_its_own_Megacrop_and_accompanying_sticker_to_collect,_and_odds_are_not_influenced_by_the_evolution._@_The_more_of_a_specific_sticker_you_have,_the_higher_the_sticker's_bonus_will_be!"
                this._DL1 = []
                this._DL1.push(700)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(472)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index2 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index2]),
                        round(478 - round(graphics.font.getTextWidth(str(this._DL2[index2]))
                          / Engine.SCALE / 2)), round(310
                          + 18 * index2)
                    )
            else:
                graphics.alpha = (80 + 20 * Trigg("sin", 0, 2)) / 100
                graphics.setFont(getFont(109))
                this._DT1 = "Select_a_sticker_type_to_see_more_info"
                graphics.drawString(
                    this._DT1,
                    round(478 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 461
                )
                graphics.alpha = 1
        else:
            graphics.setFont(getFont(757))
            graphics.drawString("]", 368, 168)
            graphics.drawString("{", 439, 198)
            graphics.drawString("}", 574, 197)
            graphics.drawString("\\", 848, 165)
            for i in range(7):
                this._DT1 = if this._GenINFO[186] == i then "<" else ">"
                graphics.drawString(this._DT1, round(102
                  + i % 2 * 10), round(190 + 6
                  * i))
            this._DT1 = "#"
            for i in range(12):
                if save.Research[9][floor(this._GenINFO[186] - (i + 1))] > 0:
                    this._DT1 = "@"
                    break
            graphics.drawString(this._DT1, 97, 165)
            this._DT1 = "$"
            for i in range(12):
                if save.Research[9][floor(this._GenINFO[186] + (i + 1))] > 0:
                    this._DT1 = "!"
                    break
            graphics.drawString(this._DT1, 97, 240)
            graphics.setFont(getFont(259))
            this._DT1 = str(CustomLists.Research[23][floor(this._GenINFO[186])]).toUpperCase()
            graphics.drawString(
                this._DT1,
                round(556 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 174
            )
            graphics.setFont(getFont(757))
            graphics.drawString(
                str(save.Research[9][floor(this._GenINFO[186])]), 487, 195
            )
            graphics.setFont(getFont(472))
            this._DN1 = 1 / FarmingStuffs("StickerOdds", this._GenINFO[186], 0)
            this._DT1 = if this._DN1 < 10000000
                then "1_in_" + CommaNotation(this._DN1)
                else "1_in_" + NotateNumber(this._DN1, "Big")
            graphics.drawString(
                this._DT1,
                round(623 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 210
            )
            graphics.setFont(getFont(223))
            this._DT1 = str(CustomLists.Research[24][floor(this._GenINFO[186])])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(CommaNotation(FarmingStuffs("StickerBonus", this._GenINFO[186], 0)))
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + FarmingStuffs("StickerBonus", this._GenINFO[186], 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            graphics.drawString(
                this._DT1,
                round(555 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 241
            )
            graphics.setFont(getFont(336))
            graphics.alpha = (60 + 40 * Trigg("sin", 0, 2)) / 100
            graphics.drawString(
                "褓",
                round(
                    555
                    - (
                        60
                        + getFont(223).getTextWidth(this._DT1) / Engine.SCALE / 2
                    )
                ), 212
            )
            graphics.alpha = 1
            graphics.drawString(
                "褓",
                round(
                    555
                    - (
                        60
                        + getFont(223).getTextWidth(this._DT1) / Engine.SCALE / 2
                    )
                ), 212
            )
```

**Uses:** `CommaNotation`, `FarmingStuffs`, `NotateNumber`, `ResearchStuff`, `Trigg`, `drawString`, `getTextWidth`, `get_alpha`, `get_rotation`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_letterSpacing`, `set_rotation`, `split`, `substring`, `timeDisp2`, `toUpperCase`  
**Reads:** `CustomLists`, `FarmCrop`, `FarmUpg`, `Lv0`, `MenuType2`, `OptionsListAccount`, `Research`, `TimeAway`  

### _event_9

**Tables:** `NinjaInfo[24][*]`, `NinjaUpg`, `NinjaUpg[*][10]`, `NinjaUpg[*][11]`, `NinjaUpg[*][9]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 56 and this._GenINFO[86] == 0:
        if this._GenINFO[80] == 0
            and this._GenINFO[92] == 0
            and this._GenINFO[74] != -1
            and IsXYmouseWithinBounds(99, 920, 0, 440) == 1:
            this._DN1 = round(
                3
                * save.Ninja[102][0]
                + (2 - min(2, floor(getMouseY() / 150)))
            )
            if Ninja("FloorsUnlocked", 0, 0) > this._DN1:
                save.Ninja[floor(this._GenINFO[74])][0] = this._DN1
                if this._DN1 == this._GenINFO[76]:
                    this._GenINFO[76] = -1
        if this._GenINFO[74] != -1:
            for index in range(len(save.GetPlayersUsernames)): # walks save.Ninja[0..len(save.GetPlayersUsernames) - 1]
                if index == this._GenINFO[74]
                    or save.OptionsListAccount[537] == 1
                    and this._GenINFO[74] == 0:
                    if save.OptionsListAccount[537] == 1
                        and this._GenINFO[74] == 0
                        and Ninja("ActionDisp", index, 0) != 2:
                        save.Ninja[index][0] = save.Ninja[0][0]
                    if save.Ninja[index][0] == this._GenINFO[76]
                        and index == this._GenINFO[74]:
                        this._GenINFO[73][index][0].setX(this._GenINFO[75])
                    if Ninja("NLbonuses", 16, 0) > 0
                        and save.Ninja[index][1] < 0
                        and save.Ninja[index][0] == 0:
                        if save.Ninja[102][8] > 0:
                            save.Ninja[102][8] -= 1
                            save.Ninja[index][1] = 0
                            if save.Ninja[102][8] > 0:
                                this._GenINFO[100][0] = "You're_all_fixed_up._I'll_help_"
                                  + save.Ninja[102][8]
                                  + "_more_times_today."
                            else:
                                this._GenINFO[100][0] = "That's_the_last_my_mop_can_handle_for_today."
                        else:
                            this._GenINFO[100][0] = "No_more_revives_until_tomorrow..."
                    if this._GenINFO[73][index][1] == 1:
                        this._GenINFO[73][index][0].setY(402
                          + -150 * round(save.Ninja[index][0]
                          - 3 * floor(save.Ninja[index][0] / 3)))
                        this._GenINFO[73][index][0].growTo(2, 2, 0.15, Easing.linear)
                        if save.Ninja[index][0] >= 3 * save.Ninja[102][0]
                            and save.Ninja[index][0] <= 3 * save.Ninja[102][0] + 2:
                            this._GenINFO[73][index][0].enableActorDrawing()
                            this._GenINFO[73][index][2].enableActorDrawing()
                        else:
                            this._GenINFO[73][index][0].disableActorDrawing()
                            this._GenINFO[73][index][2].disableActorDrawing()
                        this._GenINFO[73][index][0].ActorEvents_358._PersonalLIST[1] = 0
                        this._GenINFO[73][index][0].shout("_customEvent_NinjaMvmt")
            if save.OptionsListAccount[537] == 1 and this._GenINFO[74] == 0:
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
        if IsXYmouseWithinBounds(0, 60, 373, 423) == 1 and this._GenINFO[74] == -1:
            save.BlockMovement = 1
            save.MenuType2 = 0
            this._GenINFO[103] = 1
            runLater(500, this.actor):
                this._GenINFO[103] = 0
        this._DN5 = -1
        if this._GenINFO[74] == -1
            and round(len(this._UIinventory14[86]) / 2) > 0
            and IsXYmouseWithinBounds(161, 161 + 35 * round(len(this._UIinventory14[86]) / 2), 365, 417) == 1
            and save.Ninja[102][0] == 0:
            this._DN5 = floor((getMouseX() - 161) / 31)
            if this._DN5 == this._GenINFO[161]:
                this._DN5 = -1
        this._GenINFO[161] = this._DN5
        if IsXYmouseWithinBounds(74, 143, 396, 465) == 1
            and this._GenINFO[102] == 0
            and this._GenINFO[74] == -1
            and this._GenINFO[80] == 0
            and this._GenINFO[86] == 0
            and this._GenINFO[92] == 0:
            GrowImgInstREAL(this._UIinventory14[56], 140, 140, 1.7, "Bounce Out")
            this._Yloot = 0
            temp = this.attributeTweens._Yloot
            if null == temp:
                (temp = new TweenFloat()).doOnUpdate():
                    this._Yloot = temp.value
                this.attributeTweens._Yloot = temp
            temp.tween(this._Yloot, 10, Easing.linear, 1500)
            runLater(1800, this.actor):
                if this._UIinventory14On[56] == 1:
                    GrowImgInstREAL(this._UIinventory14[56], 0, 0, 0.39, "none")
            this._DN1 = min(4, 2 + len(this._GenINFO[101]) / 5)
            runLater(1000 * this._DN1, this.actor):
                n = this.attributeTweens._Yloot
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._Yloot = n.value
                    this.attributeTweens._Yloot = n
                n.tween(this._Yloot, 0, Easing.linear, 1500)
            runLater(1000 * (this._DN1 + 2), this.actor):
                if this._UIinventory14On[56] == 1:
                    removeImage(this._UIinventory14[56])
                    this._UIinventory14On[56] = 0
                this._GenINFO[102] = 0
                this._GenINFO[101] = []
            this._GenINFO[102] = 1
        if not (IsXYmouseWithinBounds(0, 67, 214, 260) != 1
            or this._GenINFO[74] != -1
            or save.Ninja[100][0] < 1.9):
            if this._GenINFO[92] == 1:
                this._GenINFO[92] = 0
                this._TRIGGEREDtext = "h"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
            if this._GenINFO[80] == 1:
                this._GenINFO[80] = 0
                this._TRIGGEREDtext = "c"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
            else:
                this._GenINFO[80] = 1
                this._TRIGGEREDtext = "de"
            this._customEvent_NinjaStuff()
        if not (IsXYmouseWithinBounds(0, 67, 159, 205) != 1
            or this._GenINFO[74] != -1
            or save.Ninja[100][0] < 0.08):
            if this._GenINFO[80] == 1:
                this._GenINFO[80] = 0
                this._TRIGGEREDtext = "c"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
            if this._GenINFO[92] == 1:
                this._GenINFO[92] = 0
                this._TRIGGEREDtext = "h"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
            else:
                this._GenINFO[92] = 1
                this._TRIGGEREDtext = "ji"
            this._customEvent_NinjaStuff()
        if not (IsXYmouseWithinBounds(931, 957, 2, 27) != 1
            or this._GenINFO[80] != 1
            and this._GenINFO[92] != 1):
            if this._GenINFO[80] == 1:
                this._GenINFO[80] = 0
                this._TRIGGEREDtext = "c"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
            elif this._GenINFO[92] == 1:
                this._GenINFO[92] = 0
                this._TRIGGEREDtext = "h"
                this._customEvent_NinjaStuff()
                this._TRIGGEREDtext = "b"
                this._customEvent_NinjaStuff()
        if IsXYmouseWithinBounds(77, 944, 3, 293) == 1
            and this._GenINFO[74] == -1
            and this._GenINFO[92] == 1:
            if IsXYmouseWithinBounds(200, 301, 80, 120) == 1 and this._GenINFO[93] >= 0:
                this._DN1 = save.Ninja[102][1]
                this._DN2 = Ninja("JadeUpgCost", this._GenINFO[93], 0)
                if this._DN1 >= this._DN2:
                    save.Ninja[102][1] = this._DN1 - this._DN2
                    save.Ninja[103][floor(this._GenINFO[93])] = round(save.Ninja[103][floor(this._GenINFO[93])]
                      + 1)
                    s = cache.DNSM.CalcTalentMAP
                    s[430] = cache.DNSM.CalcTalentMAP[430] + 1
                    if this._GenINFO[93] == 16:
                        save.Ninja[102][8] = Ninja("NLbonuses", 16, 0)
                    if this._GenINFO[93] == 14 and save.QuestComplete.Lafu_Shi3 == 0:
                        save.QuestStatus.Lafu_Shi3[1] = 1
                    if round(save.Ninja[103][floor(this._GenINFO[93])]) == 1:
                        this._TRIGGEREDtext = "i"
                        this._customEvent_NinjaStuff()
            else:
                i = 0
                while i < len(CustomLists.NinjaUpg):
                    r = i
                    i += 1
                    if r > 16:
                        if IsXYmouseWithinBounds(round(CustomLists.NinjaUpg[r][10]), round(CustomLists.NinjaUpg[r][10] + 45), round(CustomLists.NinjaUpg[r][11]), round(CustomLists.NinjaUpg[r][11] + 45)) == 1
                            and save.Spelunk[13][3] > round(r - 17):
                            this._GenINFO[93] = if r == this._GenINFO[93] then -1 else r
                    elif IsXYmouseWithinBounds(round(CustomLists.NinjaUpg[r][10]), round(CustomLists.NinjaUpg[r][10] + 74), round(CustomLists.NinjaUpg[r][11]), round(CustomLists.NinjaUpg[r][11] + 74)) == 1:
                        if r == 13
                            or save.Ninja[103][floor(CustomLists.NinjaUpg[r][9])] >= 1:
                            this._GenINFO[93] = if r == this._GenINFO[93] then -1 else r
                        break
        if IsXYmouseWithinBounds(0, 67, 5, 58) == 1
            and this._GenINFO[74] == -1
            and this._GenINFO[80] == 0
            and this._GenINFO[92] == 0
            and save.Ninja[102][0] < floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
            and save.Ninja[102][0] < 4:
            save.Ninja[102][0] = round(save.Ninja[102][0] + 1)
            this._TRIGGEREDtext = "b"
            this._customEvent_NinjaStuff()
        if IsXYmouseWithinBounds(0, 67, 61, 110) == 1
            and this._GenINFO[74] == -1
            and this._GenINFO[80] == 0
            and this._GenINFO[92] == 0
            and save.Ninja[102][0] > 0:
            save.Ninja[102][0] = round(save.Ninja[102][0] - 1)
            this._TRIGGEREDtext = "b"
            this._customEvent_NinjaStuff()
        this._DN1 = 2 - (
            Ninja("FloorsUnlocked", 0, 0) - 1 - 3
            * floor((Ninja("FloorsUnlocked", 0, 0) - 1) / 3)
        )
        if IsXYmouseWithinBounds(812, 944, 150 * this._DN1, 140 + 150 * this._DN1) == 1
            and Ninja("FloorsUnlocked", 0, 0) < 12
            and this._GenINFO[74] == -1
            and this._GenINFO[80] == 0:
            if Ninja("DoorMaxHP", Ninja("FloorsUnlocked", 0, 0) - 1, 0) - save.Ninja[100][floor(Ninja("FloorsUnlocked", 0, 0) - 1)] <= 0:
                if this._GenINFO[86] == 0:
                    this._GenINFO[86] = 1
                    if randomInt(1, 2) == 2:
                        GrowImgInstREAL(this._UIinventory14[41][0], 1, 1, 1, "OriginCentered")
                        spinImageBy(this._UIinventory14[41][0], 3600, 5, Easing.linear)
                        this._GenINFO[88][0] = 2 * pow(-1, randomInt(1, 2))
                        this._GenINFO[88][1] = -6
                        this._GenINFO[88][2] = this._UIinventory14[41][0].get_x()
                          / Engine.SCALE - 50
                        this._GenINFO[88][3] = this._UIinventory14[41][0].get_y()
                          / Engine.SCALE - 50
                        runLater(450, this.actor):
                            if this._UIinventory14On[41][0] == 1:
                                fadeImageTo(this._UIinventory14[41][0], 0, 0.6, Easing.linear)
                        for index2 in range(40):
                            runLater(30 * index2, this.actor):
                                if this._UIinventory14On[41][0] == 1:
                                    this._GenINFO[88][1] += 0.45
                                    this._GenINFO[88][2] += this._GenINFO[88][0]
                                    this._GenINFO[88][3] += this._GenINFO[88][1]
                                    setXForImage(this._UIinventory14[41][0], this._GenINFO[88][2])
                                    setYForImage(this._UIinventory14[41][0], this._GenINFO[88][3])
                    else:
                        GrowImgInstREAL(this._UIinventory14[41][0], 1, 1, 1, "OriginBotCenter")
                        GrowImgInstREAL(this._UIinventory14[41][0], 125, 83, 0.25, "Normal Out")
                        runLater(500, this.actor) given i:
                            if this._UIinventory14On[41][0] == 1:
                                GrowImgInstREAL(this._UIinventory14[41][0], 30, 200, 0.3, "Normal Out")
                                moveImageBy(this._UIinventory14[41][0], 0, -500, 1.45, Easing.expoOut)
                                runLater(300, this.actor):
                                    if this._UIinventory14On[41][0] == 1:
                                        fadeImageTo(this._UIinventory14[41][0], 0, 0.1, Easing.linear)
                    this._UIinventory14[41][1].set_alpha(0)
                    this._UIinventory14[41][2].set_alpha(0)
                    runLater(1500, this.actor):
                        this._GenINFO[86] = 0
                        this._GenINFO[87] = round(this._GenINFO[87] + 1)
                        if save.MenuType2 == 56:
                            this._TRIGGEREDtext = "b"
                            this._customEvent_NinjaStuff()
            elif Ninja("FloorsUnlocked", 0, 0) == 1:
                if save.Ninja[100][0] == 0:
                    save.Ninja[100][0] = 0.01
                    this._GenINFO[100][0] = "Don't_go_in_there,_it's_not_safe..."
                    runLater(4000, this.actor):
                        save.Ninja[100][0] = 0.02
                elif save.Ninja[100][0] == 0.02:
                    save.Ninja[100][0] = 0.03
                    this._GenINFO[100][0] = "No,_it's_too_dangerous!_You're_the_only_Ninja_Twin_of_your_family_who_wasn't_captured_by_the_hotel's..._'Guests'..."
                    runLater(4000, this.actor):
                        save.Ninja[100][0] = 0.04
                elif save.Ninja[100][0] == 0.04:
                    save.Ninja[100][0] = 0.05
                    this._GenINFO[100][0] = "You_really_want_to?_Fine,_at_least_level_up_your_Sneaking_first._Drag_your_Ninja_Twin_around_for_info."
                elif save.Ninja[100][0] == 0.07:
                    save.Ninja[100][0] = 0.08
                    save.Ninja[102][1] = 100
                    this._GenINFO[100][0] = "Last_thing,_upgrade_your_Knowledge_with_the_Jade_Coins_I_gave_you..._It's_uh,_the_button_on_the_left..."
        if this._GenINFO[80] == 1:
            this._GenINFO[97] = -1
            if IsXYmouseWithinBounds(818, 933, 220, 243) == 1
                and this._GenINFO[82] == -1:
                this._GenINFO[99] = if this._GenINFO[99] == 1 then 0 else 1
            if IsXYmouseWithinBounds(190, 240, 96, 203) == 1:
                this._DN1 = floor((getMouseY() - 96) / 22)
                if save.Ninja[102][round(this._DN1 + 3)] == 1:
                    save.Ninja[102][round(this._DN1 + 3)] = 0
                else:
                    save.Ninja[102][round(this._DN1 + 3)] = 1
            if this._GenINFO[82] == -1:
                if IsXYmouseWithinBounds(85, 130, 40, 75) == 1:
                    this._GenINFO[81] = 0
                    this._TRIGGEREDtext = "e"
                    this._customEvent_NinjaStuff()
                elif IsXYmouseWithinBounds(188, 233, 40, 75) == 1:
                    this._GenINFO[81] = 1
                    this._TRIGGEREDtext = "e"
                    this._customEvent_NinjaStuff()
            if this._GenINFO[82] != -1 and this._UIinventory14On[47] == 0:
                if IsXYmouseWithinBounds(319, 575, 19, 206) == 1:
                    this._DN1 = floor((getMouseX() - 319) / 66) + 8
                        * floor((getMouseY() - 19) / 66)
                    this._DN2 = 12 + (this._DN1 + 24 * this._GenINFO[81])
                elif IsXYmouseWithinBounds(673, 929, 19, 206) == 1:
                    this._DN1 = 4 + (
                        floor((getMouseX() - 673) / 66) + 8
                        * floor((getMouseY() - 19) / 66)
                    )
                    this._DN2 = 12 + (this._DN1 + 24 * this._GenINFO[81])
                elif IsXYmouseWithinBounds(90, 936, 249, 436) == 1:
                    this._DN1 = 24 + (
                        floor((getMouseX() - 90) / 66) + 13
                        * floor((getMouseY() - 249) / 66)
                    )
                    this._DN2 = 12 + (this._DN1 + 24)
                if this._GenINFO[99] == 1:
                    if this._DN2 >= 60
                        and "NjTrP" not in str(save.Ninja[floor(this._DN2)][0]):
                        save.Ninja[floor(this._DN2)][0] = "Blank"
                        save.Ninja[floor(this._DN2)][1] = 0
                        this._TRIGGEREDtext = "e"
                        this._customEvent_NinjaStuff()
                else:
                    if this._DN1 == this._GenINFO[98]:
                        this._GenINFO[97] = -1
                        this._GenINFO[98] = -1
                    elif "Blank" != save.Ninja[floor(this._DN2)][0]:
                        this._GenINFO[97] = this._DN1
                        this._GenINFO[98] = this._DN1
                    if str(save.Ninja[floor(this._DN2)][0]).startswith("NjTrP")
                        and this._GenINFO[160] == 3:
                        this._GenINFO[97] = -1
                        this._GenINFO[98] = -1
                        save.Ninja[107][floor(StringTools.replace(str(save.Ninja[floor(this._DN2)][0]), "NjTrP", ""))] = 1
                        save.Ninja[floor(this._DN2)][0] = "Blank"
                        save.Ninja[floor(this._DN2)][1] = 0
                        this._TRIGGEREDtext = "e"
                        this._customEvent_NinjaStuff()
                        while 0 < 6:
                            save.DummyPixelType = 10
                            save.DummyNumber = 210 + randomInt(-40, 40)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                    if str(save.Ninja[floor(this._DN2)][0]).startswith("NjGem")
                        and this._GenINFO[160] == 3:
                        this._GenINFO[97] = -1
                        this._GenINFO[98] = -1
                        save.OptionsListAccount[round(233
                          + StringTools.replace(str(save.Ninja[floor(this._DN2)][0]), "NjGem", ""))] = round(save.OptionsListAccount[round(233
                          + StringTools.replace(str(save.Ninja[floor(this._DN2)][0]), "NjGem", ""))]
                          + (save.Ninja[floor(this._DN2)][1]
                          + 1) * floor(1 + (randomFloat() + Ninja("NLbonuses", 22, 0) / 100)))
                        while 0 < 6:
                            save.DummyPixelType = 10
                            s = CustomMaps.NjEQ
                            r = save.Ninja
                            save.DummyNumber = s[str(r[floor(this._DN2)][0])][1]
                              + randomInt(-20, 20)
                            createRecycledActor(
                                getActorType(38),
                                getMouseX() - randomInt(-20, 20),
                                getMouseY() - randomInt(-25, 5), 0
                            )
                        save.Ninja[floor(this._DN2)][0] = "Blank"
                        save.Ninja[floor(this._DN2)][1] = 0
                        this._TRIGGEREDtext = "e"
                        this._customEvent_NinjaStuff()
                    if str(save.Ninja[floor(this._DN2)][0]).startswith("NjSym")
                        and this._GenINFO[160] == 3:
                        this._GenINFO[97] = -1
                        this._GenINFO[98] = -1
                        i = randomFloat()
                        o = Thingies(
                            "SneakSymbolChanceBase",
                            Thingies("ItemIDtoSymbolLVID", this._DN2, 0), 0
                        )
                        s = CustomMaps.NjEQ
                        r = save.Ninja
                        if i < o * s[str(r[floor(this._DN2)][0])][3]:
                            save.Spelunk[14][floor(Thingies("ItemIDtoSymbolLVID", this._DN2, 0))] = min(7, save.Spelunk[14][floor(Thingies("ItemIDtoSymbolLVID", this._DN2, 0))]
                              + 1)
                            while 0 < 6:
                                save.DummyPixelType = 10
                                s = CustomMaps.NjEQ
                                r = save.Ninja
                                save.DummyNumber = s[str(r[floor(this._DN2)][0])][1]
                                  + randomInt(-20, 20)
                                createRecycledActor(
                                    getActorType(38),
                                    getMouseX() - randomInt(-20, 20),
                                    getMouseY() - randomInt(-25, 5), 0
                                )
                        else:
                            save.PopupType = 113
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                max(100, getMouseY()), 0
                            )
                        save.Ninja[floor(this._DN2)][0] = "Blank"
                        save.Ninja[floor(this._DN2)][1] = 0
                        this._TRIGGEREDtext = "e"
                        this._customEvent_NinjaStuff()
            if this._GenINFO[82] != -1 and this._UIinventory14On[47] == 1:
                removeImage(this._UIinventory14[47])
                this._UIinventory14On[47] = 0
                this._DN1 = -1
                if IsXYmouseWithinBounds(319, 575, 19, 206) == 1:
                    this._DN1 = floor((getMouseX() - 319) / 66) + 8
                        * floor((getMouseY() - 19) / 66) + 24 * this._GenINFO[81]
                elif IsXYmouseWithinBounds(673, 929, 19, 206) == 1:
                    this._DN1 = 4 + (floor((getMouseX() - 673) / 66)
                      + 8 * floor((getMouseY() - 19) / 66))
                      + 24 * this._GenINFO[81]
                elif IsXYmouseWithinBounds(90, 936, 249, 436) == 1:
                    this._DN1 = 48 + (
                        floor((getMouseX() - 90) / 66) + 13
                        * floor((getMouseY() - 249) / 66)
                    )
                this._DN2 = 1
                if this._DN1 != -1:
                    if this._DN1 < 48:
                        o = min(2, this._DN1 - 4 * floor(this._DN1 / 4))
                        s = CustomMaps.NjEQ
                        if o != s[str(save.Ninja[round(12 + this._GenINFO[82])][0])][0]:
                            if Ninja("NLbonuses", 20, 0) > 0
                                and min(2, this._DN1 - 4 * floor(this._DN1 / 4)) == 2:
                                s = CustomMaps.NjEQ
                                o = s[str(save.Ninja[round(12
                                  + this._GenINFO[82])][0])][0] == 5
                            else:
                                o = false
                            i = not o
                        else:
                            i = false
                        if i:
                            this._DN2 = 0
                        if Ninja("PlayerUntied", round(floor(this._DN1 / 4)), 0) == 0:
                            this._DN2 = 0
                    if this._GenINFO[82] < 48
                        and "Blank" != save.Ninja[round(12 + this._DN1)][0]:
                        i = min(2, this._GenINFO[82] - 4 * floor(this._GenINFO[82] / 4))
                        s = CustomMaps.NjEQ
                        if i != s[str(save.Ninja[round(12 + this._DN1)][0])][0]:
                            this._DN2 = 0
                if (Ninja("EmporiumBonus", 3, 0) == 0 or "NjTr7" == save.Ninja[round(12 + this._GenINFO[82])][0] or "NjTr7" == save.Ninja[round(12 + this._DN1)][0])
                    and this._DN2 == 1:
                    s = CustomMaps.NjEQ
                    r = str(save.Ninja[round(12 + this._GenINFO[82])][0])
                    if s[r][0] == 2
                        and floor(this._DN1 / 2) != floor(this._GenINFO[82] / 2):
                        if this._GenINFO[82] < 48 and this._DN1 < 48:
                            if this._GenINFO[82] % 4 == 2:
                                this._DT1 = str(save.Ninja[round(12
                                  + this._GenINFO[82]
                                  + 1)][0])
                            else:
                                this._DT1 = str(save.Ninja[round(12
                                  + this._GenINFO[82]
                                  + -1)][0])
                            if "Blank" != this._DT1
                                and this._DT1 == save.Ninja[round(12 + this._DN1)][0]:
                                this._DN2 = 0
                        if this._DN1 < 48:
                            this._DT1 = if this._DN1 % 4 == 2
                                then str(save.Ninja[round(12 + this._DN1 + 1)][0])
                                else str(save.Ninja[round(12 + this._DN1 + -1)][0])
                            if "Blank" != this._DT1
                                and this._DT1 == save.Ninja[round(12 + this._GenINFO[82])][0]:
                                this._DN2 = 0
                        elif this._GenINFO[82] < 48:
                            if this._GenINFO[82] % 4 == 2:
                                this._DT1 = str(save.Ninja[round(12
                                  + this._GenINFO[82]
                                  + 1)][0])
                            else:
                                this._DT1 = str(save.Ninja[round(12
                                  + this._GenINFO[82]
                                  + -1)][0])
                            if "Blank" != this._DT1
                                and this._DT1 == save.Ninja[round(12 + this._DN1)][0]:
                                this._DN2 = 0
                        if "NjTr7" == save.Ninja[round(12 + this._GenINFO[82])][0]
                            and this._GenINFO[82] >= 48
                            and this._DN1 < 48
                            or this._DN1 >= 48
                            and this._GenINFO[82] < 48
                            and "NjTr7" == save.Ninja[floor(this._DN1 + 12)][0]:
                            for index3 in range(48):
                                if "NjTr7" == save.Ninja[round(12 + index3)][0]:
                                    this._DN2 = 0
                                    break
                        if this._DN2 == 0:
                            save.PopupType = 106
                            save.DummyNumber = 0
                            createRecycledActor(
                                getActorType(40),
                                getMouseX(),
                                max(100, getMouseY()), 0
                            )
                if this._DN1 != -1 and this._DN2 == 1:
                    if this._DN1 < 48:
                        s = CustomMaps.NjEQ
                        i = "Gold_" in str(s[str(save.Ninja[round(12
                          + this._GenINFO[82])][0])][2])
                    else:
                        i = false
                    if i:
                        this._DN2 = 0
                        save.PopupType = 176
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40),
                            getMouseX(),
                            max(100, getMouseY()), 0
                        )
                if this._DN1 != -1 and this._DN2 == 1:
                    this._GenINFO[84][0] = save.Ninja[round(12 + this._GenINFO[82])][0]
                    this._GenINFO[84][1] = save.Ninja[round(12 + this._GenINFO[82])][1]
                    save.Ninja[round(12 + this._GenINFO[82])][0] = save.Ninja[round(12
                      + this._DN1)][0]
                    save.Ninja[round(12 + this._GenINFO[82])][1] = save.Ninja[round(12
                      + this._DN1)][1]
                    save.Ninja[round(12 + this._DN1)][0] = this._GenINFO[84][0]
                    save.Ninja[round(12 + this._DN1)][1] = this._GenINFO[84][1]
                if save.QuestComplete.Lafu_Shi3 == 0 and "NjWep0" == save.Ninja[13][0]:
                    save.QuestStatus.Lafu_Shi3[2] = 1
                this._TRIGGEREDtext = "e"
                this._customEvent_NinjaStuff()
        this._GenINFO[74] = -1
        this._GenINFO[82] = -1
        this._GenINFO[160] = 0
        if this._FontOpac < 100:
            u = this.attributeTweens._FontOpac
            if null == u:
                (u = new TweenFloat()).doOnUpdate():
                    this._FontOpac = u.value
                this.attributeTweens._FontOpac = u
            u.tween(this._FontOpac, 100, Easing.linear, 200)
    if save.MenuType2 == 57 and this._GenINFO[108] == 0:
        if not (IsXYmouseWithinBounds(792, 837, 16, 44) != 1
            and IsXYmouseWithinBounds(166, 852, 2, 468) != 0):
            save.MenuType2 = 0
        for index4 in range(5):
            this._DRI = floor(index4 + this._GenINFO[105])
            if this._DRI < Ninja("AvailableEmporiumPurchases", 0, 0)
                and IsXYmouseWithinBounds(683, 793, 72 + 85 * index4, 117 + 85 * index4) == 1
                and str(save.Number2Letter[floor(CustomLists.NinjaInfo[24][floor(this._DRI)])]) not in str(save.Ninja[102][9])
                and this._DRI < Ninja("EmporiumOptions", 0, 0)
                and save.Ninja[102][1] >= Ninja("EmporiumCost", this._DRI, 0):
                if save.QuestComplete.Lafu_Shi4 == 0:
                    save.QuestStatus.Lafu_Shi4[0] = 1
                save.Ninja[102][1] -= Ninja("EmporiumCost", this._DRI, 0)
                this._GenINFO[111][index4] = 1080
                save.Ninja[102][9] += str(save.Number2Letter[floor(CustomLists.NinjaInfo[24][floor(this._DRI)])])
                this._DT3 = "DONTSPIN"
                this._TRIGGEREDtext = "mn"
                this._customEvent_NinjaStuff()
                this._DT3 = "non"
```

**Uses:** `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Ninja`, `Thingies`, `_customEvent_NinjaStuff`, `disableActorDrawing`, `doOnUpdate`, `enableActorDrawing`, `get_x`, `get_y`, `growTo`, `setX`, `setY`, `set_alpha`, `shout`, `tween`  
**Reads:** `BlockMovement`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber`, `DummyPixelType`, `GetPlayersUsernames`, `MenuType2`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `PopupType`, `QuestComplete`, `QuestStatus`, `Spelunk`  

### init

**Tables:** `JadeUpg`, `MapAFKtarget[*]`, `NinjaInfo[29]`, `NinjaInfo[3]`, `NinjaInfo[6][*]`, `NinjaInfo[7][*]`, `NinjaInfo[8][*]`, `NinjaUpg`, `RANDOlist[95]`, `SeedInfo`, `SeedInfo[*][2]`, `SeedInfo[*][3]`, `SeedInfo[0][5]`, `SummonEnemies[0]`, `WeeklyACTION`, `WeeklyBOSS[*][*]`, `WeeklyBOSS[*][6]`, `WeeklyBOSS[*][7]`, `WeeklySHOP[0]`, `WeeklySHOP[1]`

```python
WeeklySHOP_entry2 = len(CustomLists.WeeklySHOP[1])
WeeklySHOP_entry = len(CustomLists.WeeklySHOP[0])
SeedInfo_entry = CustomLists.SeedInfo[floor(this._DRI)][2]
this.actor.anchorToScreen()
save.PixelHelperActor[24] = this.actor
createRecycledActor(
    getActorType(670), 0, 0, 0
)
this._FontOpac = 100
if save.CurrentMap == 250:
    runPeriodically(500, this.actor):
        this._GenINFO[69] += 0.5
        this._GenINFO[70] += 0.5
        this._GenINFO[140] += 0.5
        if this._GenINFO[149] != this._GenINFO[143][9]:
            this._TRIGGEREDtext = "w"
            this._customEvent_SummonStuff()
    runLater(20, this.actor) given t:
        this._TRIGGEREDtext = "zwv"
        this._customEvent_SummonStuff()
        runPeriodically(100, this.actor):
            if this._GenINFO[154][1] == 0
                and save.ExpType == 18
                and save.Player[0].getX() < 540
                and save.Player[0].ActorEvents_20._PlayerNode == 2
                and save.Summon[3][1] >= 3600:
                this._GenINFO[154][2] = save.Summon[3][1]
                save.Summon[3][1] = 0
                this._GenINFO[154][1] = 1
                this._TRIGGEREDtext = "i"
                this._customEvent_SummonStuff()
    runLater(20, this.actor) given t:
        for i in range(36): # walks save.FarmPlot[0..35]
            if i < len(save.FarmPlot)
                and save.FarmPlot[i][0] == 6
                and save.FarmPlot[i][5] > 0
                and save.FarmPlot[i][1] < FarmingStuffs("GrowthReq", i, 0):
                save.FarmPlot[i][1] = FarmingStuffs("GrowthReq", i, 0) + 1
            this._TRIGGEREDtext = "a" + i
            this._customEvent_FarmingStuff()
        this._TRIGGEREDtext = "i"
        this._customEvent_FarmingStuff()
    runPeriodically(1000, this.actor) given t:
        for index in range(36):
            this._TRIGGEREDtext = "a" + index
            this._customEvent_FarmingStuff()
    runPeriodically(3000, this.actor):
        if save.QuestComplete.Lafu_Shi3 == 0:
            save.QuestStatus.Lafu_Shi3[0] = max(save.QuestStatus.Lafu_Shi3[0], save.Ninja[102][1])
elif save.Lv0[16] > 0:
    runPeriodically(15000, this.actor):
        this._GenINFO[69] += 15
        this._GenINFO[70] += 15
        this._GenINFO[140] += 15
runPeriodically(1000, this.actor):
    if save.Lv0[16] > 0:
        if this._GenINFO[69] > 0:
            this._TRIGGEREDtext = "g"
            this._customEvent_FarmingStuff()
        if this._GenINFO[70] > 0:
            save.Ninja[102][2] += this._GenINFO[70]
            this._GenINFO[70] = 0
        if this._GenINFO[140] > 0 and save.MenuType2 != 60:
            this._TRIGGEREDtext = "y"
            this._customEvent_SummonStuff()
    if save.RoyalG[2][30] > 0:
        save.RoyalG[3][0] += 1
for r in range(floor(max(1, min(10, ceil(save.CurrentMap / 17) - 8 * floor(save.CurrentMap / 170))))):
    this._DN1 = randomFloat()
    this._DN1 = randomInt(0, 2)
this._DPScounter = 0
this._GenINFO = []
this._GenINFO.push(0)
this._GenINFO.push(save.NONdummies[58])
if str(save.Number2Letter[floor(this._GenINFO[1])]) not in str(save.OptionsListAccount[169]):
    for index2 in range(6):
        if str(save.Number2Letter[index2]) in str(save.OptionsListAccount[169]):
            this._GenINFO[1] = index2
            break
this._DL1 = []
this._DL1.push(20)
this._DL1.push(40)
this._DL1.push(80)
this._DL1.push(300)
this._DL1.push(7 * pow(1.4, save.OptionsListAccount[163]))
this._DL1.push(135)
this._DL1.push(25 * pow(1.5, save.OptionsListAccount[164]))
this._DL1.push(450)
this._DL1.push(1500)
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(25 * pow(1.8, save.OptionsListAccount[166]))
this._DL1.push(10 * pow(1.6, save.OptionsListAccount[167]))
this._DL1.push(200)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DN3 = 0
if str(save.Number2Letter[0]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if str(save.Number2Letter[1]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if str(save.Number2Letter[2]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if str(save.Number2Letter[3]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if str(save.Number2Letter[4]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if str(save.Number2Letter[5]) in str(save.OptionsListAccount[169]):
    this._DN3 = round(this._DN3 + 1)
if this._DN3 == 0:
    this._DN2 = 0
elif this._DN3 == 1:
    this._DN2 = 8
elif this._DN3 == 2:
    this._DN2 = 32
elif this._DN3 == 3:
    this._DN2 = 80
elif this._DN3 == 4:
    this._DN2 = 200
elif this._DN3 == 5:
    this._DN2 = 500
this._DL1 = []
this._DL1.push(round(4 + this._DN2))
this._DL1.push(round(12 + this._DN2))
this._DL1.push(round(20 + this._DN2))
this._DL1.push(round(28 + this._DN2))
this._DL1.push(round(40 + this._DN2))
this._DL1.push(round(52 + this._DN2))
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push("Trade_garbage_that_washs_up_each_day_for_items")
this._DL1.push("Guaranteed_Random_Event_once_a_week")
this._DL1.push("Fight_daily_giant_crystal_mobs_that_drop_candy")
this._DL1.push("Catch_legendary_fish_for_crafting_World_6_equips")
this._DL1.push("Do_Weekly_Challenges_for_Shimmer_Upgrades")
this._DL1.push("Dump_your_time_candy_here_for..._nothing...?")
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push("TRASH")
this._DL1.push("RANDO")
this._DL1.push("CRYSTAL")
this._DL1.push("SEASALT")
this._DL1.push("SHIMMER")
this._DL1.push("FRACTAL")
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
if not ("zFishingD" != getCurrentSceneName() and "zFishingC" != getCurrentSceneName()):
    runLater(400, this.actor) given t:
        t = 0
        i = getActorsOfType(getActorType(358))
        while t < len(i):
            n = i[t]
            t += 1
            if not (null == n or n.dead or n.recycled or "Raft" != n.getAnimation()):
                this._GenINFO[10][0] = n.getX()
                this._GenINFO[10][1] = n.getY()
                this._GenINFO[10][2] = 1
    runPeriodically(500, this.actor):
        if not (isTransitioning() or this._GenINFO[9] != 1 or save.MenuType == 51):
            this._TRIGGEREDtext = "j"
            this._customEvent_IslandStuff()
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._DL1.push(999)
this._GenINFO.push(this._DL1)
this._TRIGGEREDtext = "o"
this._customEvent_IslandStuff()
this._DL1 = []
this._DL1.push("+{,Base_STR")
this._DL1.push("+{,Base_AGI")
this._DL1.push("+{,Base_WIS")
this._DL1.push("+{,Base_LUK")
this._DL1.push("+{%,Total_DMG")
this._DL1.push("+{%,Class_EXP")
this._DL1.push("+{%,Skill_Eff")
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push("Get_as_much_total_stats_as_possible,_STR_AGI_WIS_and_LUK_combined.")
this._DL1.push("Get_as_much_STR_stat_as_you_can.")
this._DL1.push("Get_as_much_AGI_stat_as_you_can.")
this._DL1.push("Get_as_much_WIS_stat_as_you_can.")
this._DL1.push("Get_as_much_LUK_stat_as_you_can.")
this._DL1.push("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_beginner")
this._DL1.push("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_warrior.")
this._DL1.push("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_archer.")
this._DL1.push("Get_the_highest_DPS_(number_of_digits)_you_can,_but_on_a_mage.")
this._DL1.push("Get_the_highest_Accuracy_stat_you_can.")
this._DL1.push("Get_the_highest_Defence_stat._Tank_mains,_it's_your_moment!")
this._DL1.push("Get_the_highest_Movement_Speed_you_can.")
this._DL1.push("Get_the_highest_Critical_Chance_%_you_can.")
this._DL1.push("Spawn_as_many_Giant_Mobs_this_week_as_you_can.")
this._DL1.push("Get_the_highest_Max_HP_as_possible.")
this._DL1.push("Get_the_highest_Max_MP_as_possible.")
this._DL1.push("Get_as_many_individual_hits_on_the_DPS_Dummy_as_you_can_within_the_timer.")
this._DL1.push("Get_as_much_Mining_Efficiency_(number_of_digits)_as_you_can.")
this._DL1.push("Get_as_much_Choppin_Efficiency_(number_of_digits)_as_you_can.")
this._DL1.push("Get_as_much_Fishing_Efficiency_(number_of_digits)_as_you_can.")
this._DL1.push("Get_as_much_Catching_Efficiency_(number_of_digits)_as_you_can.")
this._DL1.push("Claim_as_much_Guild_GP_this_week_as_you_can.")
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(50000)
this._DL1.push(15000)
this._DL1.push(15000)
this._DL1.push(15000)
this._DL1.push(15000)
this._DL1.push(14)
this._DL1.push(18)
this._DL1.push(18)
this._DL1.push(20)
this._DL1.push(5000000)
this._DL1.push(20000)
this._DL1.push(500)
this._DL1.push(250)
this._DL1.push(25)
this._DL1.push(1500000)
this._DL1.push(1500000)
this._DL1.push(240)
this._DL1.push(12)
this._DL1.push(11)
this._DL1.push(9)
this._DL1.push(10)
this._DL1.push(600)
this._GenINFO.push(this._DL1)
this._GenINFO.push(save.OptionsListAccount[183])
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.OptionsListAccount[182] == 1:
    this._GenINFO[23] = 1
this._DL1 = []
this._DL1.push("1_in_100000_chance_for_Trophy_per_hr_of_Nothing_AFK")
this._DL1.push("1.25x_Dungeon_Credits_and_Flurbos_gained")
this._DL1.push("-30%_Kitchen_Upgrade_Costs")
this._DL1.push("1.20x_Chance_to_find_Sailing_Artifacts")
this._DL1.push("Dirty_Shovel_digs_up_+25%_more_Gold_Nuggets")
this._DL1.push("+100_Star_Talent_Pts")
this._DL1.push("All_Ninja_Twins_get_+2%_Stealth_per_Sneaking_LV")
this._DL1.push("World_7_Bonus..._I_wonder_what_it_will_be...")
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(24)
this._DL1.push(200)
this._DL1.push(750)
this._DL1.push(2500)
this._DL1.push(10000)
this._DL1.push(20000)
this._DL1.push(40000)
this._DL1.push(60000)
this._GenINFO.push(this._DL1)
this._DL1 = []
for r in range(len(this._GenINFO[25])):
    if save.OptionsListAccount[184] >= this._GenINFO[25][r]:
        this._DL1.push(1)
    else:
        this._DL1.push(0)
this._GenINFO.push(this._DL1)
cache.DNSM.FracIsBn = this._DL1
this._GenINFO.push(0)
this._GenINFO.push(save.OptionsListAccount[185])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("0 11 24 37 50 61 0 7 11 11 7 0".split(" "))
this._GenINFO.push(null)
this._GenINFO.push(0)
this._WeekHP = 0
s = floor(
    save.TimeAway.GlobalTime / 604800
    + save.WeeklyBoss.testinglmao
)
save.DummyNumber = s
if save.OptionsListAccount[191] != save.DummyNumber:
    if save.OptionsListAccount[187] == 5:
        this._DN1 = Dreamstuff("CloudProgressTOTAL,6", 1)
    save.OptionsListAccount[185] = 0
    this._GenINFO[28] = save.OptionsListAccount[185]
    this._WeekHP = 0
    save.OptionsListAccount[186] = 0
    save.OptionsListAccount[187] = 0
    save.OptionsListAccount[189] = 0
    save.OptionsListAccount[190] = 0
    i = save.WeeklyBoss
    r = keys(i)
    temp = len(r)
    o = 0
    while o < temp:
        s = r[o++]
        if s in save.Number2Letter:
            i = save.WeeklyBoss
            s = str(s)
            if s in save.WeeklyBoss:
                deletei[s]
save.OptionsListAccount[191] = save.DummyNumber
FirebaseStorage.makeRandom(round(save.DummyNumber))
this._GenINFO.push(floor(1000 * FirebaseStorage.getRandom()))
this._DL1 = []
if "Tutorial" not in getCurrentSceneName():
    for index3 in range(15):
        FirebaseStorage.makeRandom(round(this._GenINFO[37] + 3 * index3))
        this._DN1 = max(0, min(2, floor(3 * FirebaseStorage.getRandom())))
        this._DL1.push(CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][floor(this._DN1
          + 1)])
this._GenINFO.push(this._DL1)
runLater(100, this.actor):
    if save.CurrentMap == 50 and Summoning("HighestLvPlayer", 0, 0) >= 60:
        save.DummyNumber5 = 0
        save.DummyText3 = "WeeklyTown"
        createRecycledActor(
            getActorType(358),
            round(
                690
                + CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][6]
            ),
            round(
                54
                + CustomLists.WeeklyBOSS[floor(WeeklyBoss("BossID", 0))][7]
            ), 1
        )
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
FirebaseStorage.makeRandom(round(this._GenINFO[37] + 36))
this._DL1.push(max(0, min(WeeklySHOP_entry
  - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry))))
FirebaseStorage.makeRandom(round(this._GenINFO[37] + 72))
this._DL1.push(max(0, min(WeeklySHOP_entry
  - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry))))
this._DN3 = 0
while this._DL1[0] == this._DL1[1]:
    this._DN3 += 1
    FirebaseStorage.makeRandom(round(this._GenINFO[37] + this._DN3))
    this._DL1[1] = max(0, min(WeeklySHOP_entry
      - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry)))
FirebaseStorage.makeRandom(round(this._GenINFO[37] + 10))
this._DL1.push(max(0, min(WeeklySHOP_entry2
  - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry2))))
FirebaseStorage.makeRandom(round(this._GenINFO[37] + 20))
this._DL1.push(max(0, min(WeeklySHOP_entry2
  - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry2))))
this._DN3 = 0
while this._DL1[2] == this._DL1[3]:
    this._DN3 += 71
    FirebaseStorage.makeRandom(round(this._GenINFO[37] + this._DN3))
    this._DL1[3] = max(0, min(WeeklySHOP_entry2
      - 1, floor(FirebaseStorage.getRandom() * WeeklySHOP_entry2)))
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
save.DummyNumber2 = 1
if save.KillsLeft2Advance[0][0] <= 0:
    save.DummyNumber2 = 2
if save.KillsLeft2Advance[50][0] <= 0:
    save.DummyNumber2 = 3
if save.KillsLeft2Advance[100][0] <= 0:
    save.DummyNumber2 = 4
if save.KillsLeft2Advance[150][0] <= 0:
    save.DummyNumber2 = 5
this._GenINFO.push(max(1, min(10, floor(this._GenINFO[37] / 1000 * (3 + 2 * save.DummyNumber2)))))
this._GenINFO.push(max(1, min(25, floor(this._GenINFO[37] / 1000 * (10 + 4 * save.DummyNumber2)))))
this._DL1 = []
this._GenINFO.push(this._DL1)
this._DL1 = []
if "Tutorial" not in getCurrentSceneName():
    for index4 in range(15):
        this._DL2 = []
        for index5 in range(3):
            this._DN3 += 1000
            FirebaseStorage.makeRandom(round(this._GenINFO[37] + this._DN3))
            this._DN1 = max(
                0,
                min(
                    len(CustomLists.WeeklyACTION) - 1,
                    floor(FirebaseStorage.getRandom() * len(CustomLists.WeeklyACTION))
                )
            )
            while this._DN1 in this._GenINFO[45]:
                this._DN3 += 1000
                FirebaseStorage.makeRandom(round(this._GenINFO[37] + this._DN3))
                this._DN1 = max(
                    0,
                    min(
                        len(CustomLists.WeeklyACTION) - 1,
                        floor(FirebaseStorage.getRandom()
                          * len(CustomLists.WeeklyACTION))
                    )
                )
            this._DL2.push(this._DN1)
            this._GenINFO[45].splice(0, 0, this._DN1)
            if len(this._GenINFO[45]) > 9:
                this._GenINFO[45].splice(9, 1)
        this._DL1.push(this._DL2)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
for r in range((len(CustomLists.RANDOlist[95]) + 5)):
    this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._DL1 = []
for r in range((len(CustomLists.RANDOlist[95]) + 5)):
    this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
runLater(800, this.actor):
    if save.CurrentMap == 120:
        this._TRIGGEREDtext = "c"
        this._customEvent_dreamStuffs()
this._DL1 = []
for r in range(len(save.FarmPlot)):
    this._DL1.push(-1)
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(470)
this._DL1.push(210)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(1)
this._DL1.push(2)
this._DL1.push(3)
this._DL1.push(4)
this._DL1.push(2)
this._DL1.push(0)
this._DL1.push(1)
this._DL1.push(5)
this._DL1.push(6)
this._DL1.push(7)
this._DL1.push(5)
this._DL1.push(6)
this._DL1.push(8)
this._DL1.push(9)
this._DL1.push(8)
this._DL1.push(10)
this._DL1.push(12)
this._DL1.push(14)
this._DL1.push(11)
this._DL1.push(13)
this._DL1.push(11)
this._DL1.push(10)
this._DL1.push(14)
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._DL2 = []
for r in range(len(CustomLists.SeedInfo)):
    this._DRI = r
    this._DL1.push(SeedInfo_entry)
    this._DL2.push(1)
    this._DN2 = CustomLists.SeedInfo[floor(this._DRI)][3] - SeedInfo_entry
    for r in range(floor(this._DN2 / 15)):
        this._DL1.push(round(SeedInfo_entry + 15 * (r + 1)))
        this._DL2.push(0)
this._DL1.push(999)
this._DL2.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO[63] = len(this._GenINFO[64]) + -4
this._GenINFO.push(save.NONdummies[0])
this._DL1 = []
this._DN1 = CustomLists.SeedInfo[0][5]
for r in range(len(CustomLists.SeedInfo)):
    this._DL1.push(this._DN1)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._TRIGGEREDtext = "h"
this._customEvent_FarmingStuff()
this._GenINFO.push(-1)
this._DL2 = []
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._GenINFO.push(this._DL2)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
runLater(50, this.actor) given t:
    for index6 in range(12):
        if Ninja("ActionDisp", index6, 0) == 2:
            this._GenINFO[77][index6] = CustomLists.NinjaInfo[6][index6]
        elif Ninja("ActionDisp", index6, 0) == 3:
            this._GenINFO[77][index6] = randomInt(800, 870)
        else:
            this._GenINFO[77][index6] = randomInt(100, 800)
this._GenINFO.push(this._DL1)
this._GenINFO.push(0)
this._DL2 = []
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._DL1 = []
this._DL1.push("none")
this._DL1.push(0)
this._DL1.push(0)
this._DL2.push(this._DL1)
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._DL2 = []
this._DL2.push("Blank")
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
s = len(CustomLists.NinjaInfo[3 = DoorMaxHP])
GlobalTime_value = floor(save.TimeAway.GlobalTime / 604800)
for r in range(s):
    if Ninja("DoorMaxHP", r, 0) - save.Ninja[100][r] <= 0:
        this._GenINFO[87] = min(12, r + 2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._DL2 = []
for r in range(12):
    this._DL2.push(0)
    this._DRI = r
    s = 0
    while s < 12:
        r = s
        s += 1
        if r < len(save.GetPlayersUsernames)
            and this._DRI == CustomLists.NinjaInfo[7][r]
            and save.Ninja[r][3] < CustomLists.NinjaInfo[8 = ActionDisp][r]:
            this._DL2[floor(this._DRI)] = CustomLists.NinjaInfo[6][r]
            break
this._GenINFO.push(this._DL2)
this._DL2 = []
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(save.Ninja[102][0])
this._DL2 = []
this._DL2.push("none")
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GhostY = 0
this._DL2 = []
this._DL2.push("")
this._DL2.push("")
this._DL2.push(this._GhostY)
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._DL2 = []
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(len(CustomLists.JadeUpg) + -5)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(3)
this._TRIGGEREDtext = "n"
this._customEvent_NinjaStuff()
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._GenINFO.push(this._DL2)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._DL1 = []
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._DL2 = []
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL2.push(0)
this._DL1.push(this._DL2)
this._GenINFO.push(this._DL1)
this._GenINFO.push(round(3 + (Summoning("SummUpgBonus", 25, 0)
  + Summoning("SummUpgBonus", 34, 0))))
this._GenINFO.push(Summoning("ManaStart", 0, 0))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(5)
this._GenINFO.push(5)
this._GenINFO.push(5)
this._GenINFO.push(5)
this._GenINFO.push(0)
this._GenINFO.push(600)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
if CustomLists.MapAFKtarget[floor(save.CurrentMap)] in CustomLists.SummonEnemies[0]:
    this._GenINFO.push(CustomLists.SummonEnemies[0].indexOf("Pet1") + randomInt(0, 8))
else:
    this._GenINFO.push(0)
if Spelunk("DoWeHaveLoreN1", 4, 0) == 1:
    this._GenINFO.push("110,13,181,75,74,69,-8,55,222,47,147,34,39,24,259,18")
else:
    this._GenINFO.push("138,13,217,75,99,69,17,55,264,47,179,34,58,24,302,18")
this._DL1 = []
this._DL1.push(addImgInst("SummC1.png"))
this._DL1.push(addImgInst("SummC2.png"))
this._DL1.push(addImgInst("SummC3.png"))
this._DL1.push(addImgInst("SummC4.png"))
this._DL1.push(addImgInst("SummC5.png"))
this._DL1.push(addImgInst("SummC6.png"))
this._DL1.push(addImgInst("SummC7.png"))
this._DL1.push(addImgInst("SummC8.png"))
this._GenINFO.push(this._DL1)
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._DL1 = []
this._DL1.push(save.Summon[2][0])
this._DL1.push(save.Summon[2][1])
this._DL1.push(save.Summon[2][2])
this._DL1.push(save.Summon[2][3])
this._DL1.push(save.Summon[2][4])
this._DL1.push(save.Summon[2][5])
this._DL1.push(save.Summon[2][6])
this._DL1.push(save.Summon[2][7])
this._DL1.push(save.Summon[2][8])
this._GenINFO.push(this._DL1)
this._GenINFO.push("!@#$&){构极板痛痕病疾疲疑")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("255,255,255;168,255,103;255,243,73;147,226,255;255,203,254;255,198,180;163,255,182;0,247,255")
this._DL1 = []
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._DL1.push(0)
this._GenINFO.push(this._DL1)
this._TRIGGEREDtext = "x"
this._customEvent_SummonStuff()
this._DL1 = []
this._DL1.push(randomInt(1, 4))
this._DL1.push(randomInt(1, 4))
this._GenINFO.push(this._DL1)
this._GenINFO.push("+~`.-=_脚")
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(new StringMap())
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO[154].push(0)
this._GenINFO[154].push(0)
this._GenINFO[154].push(0)
this._GenINFO[154].push(0)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
for r in range(36):
    this._GenINFO[159].push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO[167].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.CurrentMap == 250
    or save.CurrentMap == 216
    or Thingies("SumStoneType", 0, 0) != -1:
    this._DN1 = 0
    for index7 in range(len(save.Summon[0])):
        this._DN1 += save.Summon[0][index7]
    this._GenINFO[170] = floor(this._DN1 / 100)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(save.OptionsListAccount[319])
this._GenINFO.push(0)
this._GenINFO.push(25)
this._GenINFO.push(20)
this._GenINFO.push(20)
this._GenINFO.push(0)
i = this._GenINFO
r = save.KRbest
i.push(r[("SummzTrz" + Thingies("SumStoneType", 0, 0))])
this._GenINFO.push([])
for r in range(8):
    this._DRI = r
    this._DN4 = 0
    FirebaseStorage.makeRandom(round(100 * GlobalTime_value + this._DRI))
    this._DN5 = floor(max(0, min(59, 60 * FirebaseStorage.getRandom())))
    while this._DN5 in this._GenINFO[181]:
        this._DN4 += 1000
        FirebaseStorage.makeRandom(round(100
          * GlobalTime_value + (this._DRI + this._DN4)))
        this._DN5 = floor(max(0, min(59, 60 * FirebaseStorage.getRandom())))
    this._GenINFO[181].push(this._DN5)
if save.CurrentMap == 250:
    runPeriodically(1000, this.actor) given t:
        if GlobalTime_value != save.OptionsListAccount[481]:
            save.OptionsListAccount[481] = GlobalTime_value
            save.OptionsListAccount[416] = 0
            this._GenINFO[181] = []
            for index8 in range(8):
                this._DRI = index8
                this._DN4 = 0
                FirebaseStorage.makeRandom(round(100 * GlobalTime_value + this._DRI))
                this._DN5 = floor(max(0, min(59, 60 * FirebaseStorage.getRandom())))
                while this._DN5 in this._GenINFO[181]:
                    this._DN4 += 1000
                    FirebaseStorage.makeRandom(round(100
                      * GlobalTime_value + (this._DRI + this._DN4)))
                    this._DN5 = floor(max(0, min(59, 60 * FirebaseStorage.getRandom())))
                this._GenINFO[181].push(this._DN5)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(40)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.CurrentMap == 250:
    runLater(1000, this.actor) given e:
        if save.NPCdialogue.Lafu_Shi == 0:
            save.DummyText3 = "KillDialogueEarly"
            save.DummyNumber = 6
            e = Engine.engine
            save.DummyText2 = str(DialogueETC("Lafu_Shi", "Traveler!_Come_talk_to_me,_I'm_over_here_to_the_left!", 136, 674))
    runPeriodically(2000, this.actor):
        if save.QuestComplete.Lafu_Shi1 == 0 and save.FarmPlot[0][0] == 0:
            save.QuestStatus.Lafu_Shi1[0] = 1
        if save.QuestComplete.Lafu_Shi5 == 0 and this._GenINFO[143][0] >= 1:
            save.QuestStatus.Lafu_Shi5[1] = 1
        if save.QuestComplete.Lafu_Shi6 == 0 and this._GenINFO[143][0] >= 2:
            save.QuestStatus.Lafu_Shi6[1] = 1
        if "" != save.Ninja[102][9] and save.QuestComplete.Lafu_Shi4 == 0:
            save.QuestStatus.Lafu_Shi4[0] = 1
        if "" != save.Ninja[102][9] and save.QuestComplete.Lafu_Shi4 == 0:
            save.QuestStatus.Lafu_Shi4[0] = 1
        if "" != save.Ninja[102][9] and save.QuestComplete.Lafu_Shi4 == 0:
            save.QuestStatus.Lafu_Shi4[0] = 1
        if this._GenINFO[114] == 0:
            this._GenINFO[167][0] += 2
            if save.QuestComplete.Sussy_Gene1 == 0 and this._GenINFO[167][0] >= 120:
                save.QuestStatus.Sussy_Gene1[0] = 1
            this._GenINFO[167][8] += 2
            if save.QuestComplete.Sussy_Gene3 == 0 and this._GenINFO[167][0] >= 300:
                save.QuestStatus.Sussy_Gene3[2] = 1
if save.CurrentMap == 216:
    this._GenINFO[167][8] += 2
    if save.QuestComplete.Sussy_Gene3 == 0 and this._GenINFO[167][0] >= 300:
        save.QuestStatus.Sussy_Gene3[2] = 1
if not (save.CurrentMap != 250 and save.CurrentMap != 252):
    runPeriodically(2000, this.actor):
        if save.QuestComplete.Hoov1 == 0:
            save.QuestStatus.Hoov1[0] = save.Lv0[17]
        if save.QuestComplete.Hoov2 == 0:
            if Ninja("Stealth", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0) > 100000000:
                save.QuestStatus.Hoov2[0] = Ninja("Stealth", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
            else:
                save.QuestStatus.Hoov2[0] = round(Ninja("Stealth", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0))
        if save.QuestComplete.Hoov3 == 0:
            save.QuestStatus.Hoov3[0] = save.Lv0[17]
        if save.QuestComplete.Hoov4 == 0:
            save.QuestStatus.Hoov4[0] = save.Lv0[17]
this._UIinventory14 = []
this._UIinventory14On = []
this._UIinventory14.push(addImgInst("IslandTshop.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("IslandRshop.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandNote.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("IslandBottlebg.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("IslandSail0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandSail1.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandSail2.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandSail3.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandSail4.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("IslandSail5.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("DummyDPS.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("DummyDPSbar.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("ShimmS.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("ShimmT.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("RiftUI.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("WeekBG.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("WeekHPbg.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("WeekHPbar.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Weekpow.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("WeekShop.png"))
this._UIinventory14On.push(0)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("WeekInfo.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(round(WeeklySHOP_entry + 1)):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Dream_Cloud.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Dream_Cloud.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Dream_Cloud.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Dream_Cloud.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Dream_Cloud.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
i = 0
while i < len(CustomLists.RANDOlist[95]):
    r = i
    i += 1
    if r < 21:
        this._DL1.push(addImgInst("Dream_Dot" + r % 3 + ".png"))
    else:
        this._DL1.push(addImgInst("Dream_Dot2.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Dream_Bar.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Dream_Fill.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(14):
    this._DL1.push(addImgInst("Dream_Upg0.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Dream_Desc.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(14):
    this._DL1.push(addImgInst("PetTerritoryBar6.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("FarmCompBG.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(len(save.FarmPlot)):
    this._DL1.push(addImgInst("FarmPlant0.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for r in range(len(save.FarmPlot)):
    this._DL3 = []
    this._DL3.push(addImgInst("FarmCrop0.png"))
    this._DL1.push(this._DL3)
    this._DL3 = []
    this._DL3.push(0)
    this._DL2.push(this._DL3)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("FarmStBG.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
i = 0
while i < 5:
    r = i
    i += 1
    if r == 3
        and Spelunk("DoWeHaveLoreN1", 3, 0) == 0
        or r == 4
        and ResearchStuff("FarmingStickersUnlocked", 0, 0) == 0:
        this._DL1.push(addImgInst("Blank.png"))
    else:
        this._DL1.push(addImgInst("FarmStT" + r + ".png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStBk0.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("FarmStFood0.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("NjZ.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("NjZ.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("NjI.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(24):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for r in range(39):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("BodyTorso.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
for r in range(17):
    this._DL1.push(addImgInst("NjUpgB0.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for r in range(len(CustomLists.NinjaUpg)):
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for r in range(17):
    this._DL1.push(addImgInst("NjBl.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Njloot.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("NjJbg.png"))
this._UIinventory14On.push(0)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("NjUsold.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("NjUsold.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("NjUsold.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("NjUsold.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("NjUsold.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
if save.CurrentMap == 250:
    this._DL1.push(addImgInst("PeanutG_x1.png"))
    this._DL2.push(0)
    this._DL1.push(addImgInst("ButterBar_x1.png"))
    this._DL2.push(0)
    for index9 in range((floor(len(CustomLists.NinjaInfo[29]) / 3) - 2)):
        this._DL1.push(addImgInst("FoodG" + round(index9 + 1) + "_x1.png"))
        this._DL2.push(0)
else:
    this._DL1.push(addImgInst("Blank.png"))
    this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("DepotBG.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("SumHP.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("SumHP.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("SumMana.png"))
this._UIinventory14On.push(0)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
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
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("SumBGs.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("SumBGs.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("SumBGs.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("SumBGs.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14[81][0] = addImgInst("PortalLock.png")
r = CustomMaps.MapMulticharReq
if str(save.CurrentMap) in CustomMaps.MapMulticharReq:
    r = CustomMaps.MapMulticharReq
    if round(r[str(save.CurrentMap)] - Summoning("RegionLockMulticharProg", save.CurrentMap, 0)) > 0:
        runPeriodically(50, this.actor) given i:
            if Summoning("RegionLockMulticharProg", save.CurrentMap, 0) != this._GenINFO[156]
                and this._GenINFO[156] != -99:
                i = CustomMaps.MapMulticharReq
                i = i[str(save.CurrentMap)]
                  - Summoning("RegionLockMulticharProg", save.CurrentMap, 0)
                this._DN5 = round(i)
                if this._DN5 > 0:
                    if this._UIinventory14On[81][0] == 1:
                        removeImage(this._UIinventory14[81][0])
                        this._UIinventory14On[81][0] = 0
                    if this._UIinventory14On[81][1] == 1:
                        removeImage(this._UIinventory14[81][1])
                        this._UIinventory14On[81][1] = 0
                    attachImageToActor(
                        this._UIinventory14[81][0],
                        save.OriginPixelActor[0],
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0] + 1
                        ),
                        floor(
                            -72
                            + getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1]
                        ), 2
                    )
                    this._UIinventory14On[81][0] = 1
                    this._UIinventory14[81][1] = addImgInst(this._DN5 + "_w.png")
                    attachImageToActor(
                        this._UIinventory14[81][1],
                        save.OriginPixelActor[0],
                        floor(
                            getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
                              + 21 + 8
                        ),
                        floor(
                            -69
                            + getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1]
                        ), 2
                    )
                    this._UIinventory14On[81][1] = 1
                    this._GenINFO[156] = Summoning("RegionLockMulticharProg", save.CurrentMap, 0)
                else:
                    if this._DN5 <= 0:
                        i = CustomMaps.MapMulticharReq
                        i = i[str(save.CurrentMap)] - this._GenINFO[156] > 0
                    else:
                        i = false
                    if i:
                        this._GenINFO[156] = -99
                        fadeImageTo(this._UIinventory14[81][0], 0, 2, Easing.linear)
                        fadeImageTo(this._UIinventory14[81][1], 0, 2, Easing.linear)
        runPeriodically(10, this.actor):
            if this._UIinventory14On[81][0] == 1 and this._GenINFO[156] != -99:
                setYForImage(
                    this._UIinventory14[81][0],
                    round(
                        4
                        * Trigg("sin", 0, 1) - 4 - 72
                        + getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1]
                    )
                )
                setYForImage(
                    this._UIinventory14[81][1],
                    round(
                        4
                        * Trigg("sin", 0, 1) - 4 - 69
                        + getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][1]
                    )
                )
                this._UIinventory14[81][0].set_alpha(round(85
                  + 15 * Trigg("sin", 0, 0.3))
                  / 100)
                this._UIinventory14[81][1].set_alpha(round(85
                  + 15 * Trigg("sin", 0, 0.3))
                  / 100)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
for r in range(len(save.FarmPlot)):
    this._DL3 = []
    this._DL3.push(addImgInst("FarmCrop0.png"))
    this._DL1.push(this._DL3)
    this._DL3 = []
    this._DL3.push(0)
    this._DL2.push(this._DL3)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._UIinventory14.push(addImgInst("Blank.png"))
this._UIinventory14On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory14.push(this._DL1)
this._UIinventory14On.push(this._DL2)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Pressed)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Released)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_set)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_2)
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
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_LegitCode)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_6)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_7)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_8)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_9)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_10)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_11)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_12)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_13)
)
```

**Uses:** `DialogueETC`, `Dreamstuff`, `FarmingStuffs`, `Ninja`, `ResearchStuff`, `Spelunk`, `Summoning`, `Thingies`, `Trigg`, `WeeklyBoss`, `_customEvent_FarmingStuff`, `_customEvent_IslandStuff`, `_customEvent_NinjaStuff`, `_customEvent_SummonStuff`, `_customEvent_dreamStuffs`, `addImgInst`, `addListener`, `anchorToScreen`, `getAnimation`, `getX`, `getY`, `indexOf`, `push`, `set_alpha`, `splice`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyNumber`, `DummyNumber2`, `DummyNumber5`, `DummyText2`, `DummyText3`, `ExpType`, `FarmPlot`, `GetPlayersUsernames`, `KRbest`, `KillsLeft2Advance`, `Lv0`, `MenuType`, `MenuType2`, `NONdummies`, `NPCdialogue`, `Ninja`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `Player`, `QuestComplete`, `QuestStatus`, `RoyalG`, `SceneEvents_n`, `Summon`, `TimeAway`, `UserInfo`, `WeeklyBoss`  
