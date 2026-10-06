# ActorEvents_510

12 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_CookingThing](#_customevent_cookingthing)
- [_customEvent_PachiStuff](#_customevent_pachistuff)
- [_customEvent_PachiStuff3](#_customevent_pachistuff3)
- [_customEvent_scroll11](#_customevent_scroll11)
- [_event_](#_event_)
- [_event_3](#_event_3)
- [_event_5](#_event_5)
- [_event_AchievementDrawing](#_event_achievementdrawing)
- [_event_CookingMeals](#_event_cookingmeals)
- [_event_EZAccessClick](#_event_ezaccessclick)
- [_event_Release](#_event_release)
- [init](#init)

---

### _customEvent_CookingThing

**Tables:** `MealINFO`

```python
if "a" in this._TRIGGEREDtext:
    for index in range(22):
        this._DN = index + 37
        if this._DN in (39, 40, 46, 47, 48, 49, 50, 52, 56, 58):
            for index2 in range(len(this._UIinventory11On[floor(this._DN)])):
                if this._UIinventory11On[floor(this._DN)][index2] == 1:
                    removeImage(this._UIinventory11[floor(this._DN)][index2])
                    this._UIinventory11On[floor(this._DN)][index2] = 0
        elif this._UIinventory11On[floor(this._DN)] == 1:
            removeImage(this._UIinventory11[floor(this._DN)])
            this._UIinventory11On[floor(this._DN)] = 0
if "b" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[37], this.actor, floor(this._GenINFO[64][0]), floor(this._GenINFO[64][1]), 1)
    this._UIinventory11On[37] = 1
    attachImageToActor(this._UIinventory11[38], this.actor, floor(this._GenINFO[64][0]
      + 15), floor(this._GenINFO[64][1]
      + 60), 1)
    this._UIinventory11On[38] = 1
    e = 0
    while e < 20:
        t = e
        e += 1
        if t + 20 * this._GenINFO[66] < len(CustomLists.MealINFO):
            this._UIinventory11[39][t] = addImgInst("CookingPlate"
              + max(0, save.Meals[0][floor(t + 20 * this._GenINFO[66])] - 1)
              + ".png")
            attachImageToActor(this._UIinventory11[39][t], this.actor, floor(this._GenINFO[64][0]
              + (33 + 73 * (t - 5 * floor(t / 5)))), floor(this._GenINFO[64][1]
              + (56 + 63 * floor(t / 5))), 1)
            this._UIinventory11On[39][t] = 1
            this._UIinventory11[40][t] = addImgInst("CookingMB"
              + (t + 20 * this._GenINFO[66])
              + ".png")
            if save.Meals[0][floor(t + 20 * this._GenINFO[66])] < 1:
                this._UIinventory11[39][t].set_alpha(0)
                this._UIinventory11[40][t].set_alpha(0)
            attachImageToActor(this._UIinventory11[40][t], this.actor, floor(this._GenINFO[64][0]
              + (23 + 73 * (t - 5 * floor(t / 5)))), floor(this._GenINFO[64][1]
              + 63 * floor(t / 5)), 1)
            this._UIinventory11On[40][t] = 1
if "c" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[37], this.actor, floor(this._GenINFO[64][0]), floor(this._GenINFO[64][1]), 1)
    this._UIinventory11On[37] = 1
    attachImageToActor(this._UIinventory11[41], this.actor, floor(this._GenINFO[64][0]
      + 33), floor(this._GenINFO[64][1]
      + 13), 1)
    this._UIinventory11On[41] = 1
    attachImageToActor(this._UIinventory11[42], this.actor, floor(this._GenINFO[64][0]
      + 142), floor(this._GenINFO[64][1]
      + 111), 1)
    this._UIinventory11On[42] = 1
    AdjustImgInst(
        "width", this._UIinventory11[42], 207
        * ceil(
            100
            * min(
                1,
                max(
                    0,
                    save.Meals[1][floor(save.Cooking[floor(this._GenINFO[62])][1])]
                    / CookingR(
                        "CookingReqToCook",
                        save.Cooking[floor(this._GenINFO[62])][1], 0
                    )
                )
            )
        )
    )
    this._UIinventory11[43] = addImgInst("CookingPlate"
      + max(0, save.Meals[0][floor(save.Cooking[floor(this._GenINFO[62])][1])] - 1)
      + ".png")
    attachImageToActor(this._UIinventory11[43], this.actor, floor(this._GenINFO[64][0]
      + 66), floor(this._GenINFO[64][1]
      + 113), 1)
    this._UIinventory11On[43] = 1
    this._UIinventory11[44] = addImgInst("CookingMB"
      + save.Cooking[floor(this._GenINFO[62])][1]
      + ".png")
    attachImageToActor(this._UIinventory11[44], this.actor, floor(this._GenINFO[64][0]
      + 56), floor(this._GenINFO[64][1]
      + 57), 1)
    this._UIinventory11On[44] = 1
if "d" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[37], this.actor, floor(this._GenINFO[64][0]), floor(this._GenINFO[64][1]), 1)
    this._UIinventory11On[37] = 1
    attachImageToActor(this._UIinventory11[55], this.actor, floor(this._GenINFO[64][0]
      + 26), floor(this._GenINFO[64][1]
      + 13), 1)
    this._UIinventory11On[55] = 1
    for t in range(3):
        if save.Meals[3][floor(CookingR("CookingUpgSpiceCostType", this._GenINFO[62], t))] < 0:
            this._UIinventory11[56][t] = addImgInst("CookingSpiceNA.png")
        else:
            this._UIinventory11[56][t] = addImgInst("CookingSpice"
              + CookingR("CookingUpgSpiceCostType", this._GenINFO[62], t)
              + ".png")
        attachImageToActor(this._UIinventory11[56][t], this.actor, floor(this._GenINFO[64][0]
          + (42 + 127 * t)), floor(this._GenINFO[64][1]
          + 237), 1)
        this._UIinventory11On[56][t] = 1
    for t in range(6):
        attachImageToActor(this._UIinventory11[58][t], this.actor, floor(this._GenINFO[64][0]
          + (4 * floor((t + 1) / 2) + 123 * floor(t / 2) + 32)), floor(this._GenINFO[64][1]
          + 271), 1)
        this._DN = save.Cooking[floor(this._GenINFO[62])][6 + floor(t / 2)]
        this._DN = max(0, this._DN - 100
          * floor(this._DN / 100) - 50
          * (t - 2 * floor(t / 2)))
        if save.Cooking[floor(this._GenINFO[62])][6 + floor(t / 2)] > 100:
            AdjustImgInst("height", this._UIinventory11[58][t], -57
              * ceil(100 * min(1, max(0, this._DN / 50))))
        else:
            AdjustImgInst("height", this._UIinventory11[58][t], -69
              * ceil(100 * min(1, max(0, this._DN / 50))))
        this._UIinventory11On[58][t] = 1
if "e" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[37], this.actor, floor(this._GenINFO[64][0]), floor(this._GenINFO[64][1]), 1)
    this._UIinventory11On[37] = 1
    attachImageToActor(this._UIinventory11[45], this.actor, round(this._GenINFO[64][0]
      + -201), floor(this._GenINFO[64][1]
      + -5), 1)
    this._UIinventory11On[45] = 1
    attachImageToActor(this._UIinventory11[57], this.actor, round(this._GenINFO[64][0]
      + -201 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), floor(this._GenINFO[64][1]
      + -5), 1)
    this._UIinventory11On[57] = 1
    if save.Meals[3][20] >= 0:
        attachImageToActor(this._UIinventory11[46][0], this.actor, round(this._GenINFO[64][0]
          + -201 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), floor(this._GenINFO[64][1]
          + 177), 1)
        this._UIinventory11On[46][0] = 1
    if save.Meals[3][25] >= 0:
        attachImageToActor(this._UIinventory11[46][1], this.actor, round(this._GenINFO[64][0]
          + -201 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), floor(this._GenINFO[64][1]
          + 219), 1)
        this._UIinventory11On[46][1] = 1
    this._DL3 = []
    this._DL3.push(save.Cooking[floor(this._GenINFO[62])][2])
    this._DL3.push(save.Cooking[floor(this._GenINFO[62])][3])
    this._DL3.push(save.Cooking[floor(this._GenINFO[62])][4])
    this._DL3.push(save.Cooking[floor(this._GenINFO[62])][5])
    for t in range(30):
        if save.Meals[3][t] >= 0:
            attachImageToActor(this._UIinventory11[47][t], this.actor, round(this._GenINFO[64][0]
              + (38 * (t - 5 * floor(t / 5)) - 198)
              + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), floor(this._GenINFO[64][1]
              + (15 + 41 * floor(t / 5))), 1)
            if t in this._DL3:
                setFilterForImage(
                    this._UIinventory11[47][t],
                    createBrightnessFilter(-50)
                )
            else:
                clearFiltersForImage(this._UIinventory11[47][t])
            this._UIinventory11On[47][t] = 1
    for t in range(4):
        this._DN = save.Cooking[floor(this._GenINFO[62])][2 + t]
        this._UIinventory11[48][t] = if this._DN == -1
            then addImgInst("Blank.png")
            else addImgInst("CookingSpiceB" + this._DN + ".png")
        attachImageToActor(this._UIinventory11[48][t], this.actor, round(this._GenINFO[64][0]
          + (77 + 193 * (t - 2 * floor(t / 2)))), floor(this._GenINFO[64][1]
          + (27 + 93 * floor(t / 2))), 1)
        this._UIinventory11On[48][t] = 1
    this._DL2 = []
    this._DL2.push(CookingR("PossibleRecipes", 0, 0))
    this._DL2 = this._GenINFO[69]
    for t in range(len(this._DL2)):
        this._UIinventory11[49][t] = addImgInst("CookingPlate0.png")
        attachImageToActor(this._UIinventory11[49][t], this.actor, floor(this._GenINFO[64][0]
          + (13 + min(73, 340 / max(1, len(this._DL2))) * t)), floor(this._GenINFO[64][1]
          + 245), 1)
        this._UIinventory11On[49][t] = 1
        this._UIinventory11[50][t] = addImgInst("CookingMB" + this._DL2[t] + ".png")
        attachImageToActor(this._UIinventory11[50][t], this.actor, floor(this._GenINFO[64][0]
          + (3 + min(73, 340 / max(1, len(this._DL2))) * t)), floor(this._GenINFO[64][1]
          + 189), 1)
        this._UIinventory11On[50][t] = 1
        if save.Meals[0][floor(this._DL2[t])] <= 0:
            setFilterForImage(
                this._UIinventory11[49][t],
                createBrightnessFilter(-100)
            )
            setFilterForImage(
                this._UIinventory11[50][t],
                createBrightnessFilter(-100)
            )
if "f" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[37], this.actor, floor(this._GenINFO[64][0]), floor(this._GenINFO[64][1]), 1)
    this._UIinventory11On[37] = 1
    attachImageToActor(this._UIinventory11[51], this.actor, floor(this._GenINFO[64][0]
      + 15), floor(this._GenINFO[64][1]
      + 13), 1)
    this._UIinventory11On[51] = 1
    this._DN3 = 0
    if save.Cooking[floor(this._GenINFO[62])][2] >= 0:
        this._DN3 += 1
    if save.Cooking[floor(this._GenINFO[62])][3] >= 0:
        this._DN3 += 1
    if save.Cooking[floor(this._GenINFO[62])][4] >= 0:
        this._DN3 += 1
    if save.Cooking[floor(this._GenINFO[62])][5] >= 0:
        this._DN3 += 1
    this._DN5 = -1
    for t in range(4):
        this._DN = save.Cooking[floor(this._GenINFO[62])][2 + t]
        if this._DN < 0:
            this._UIinventory11[52][t] = addImgInst("Blank.png")
        else:
            this._DN5 += 1
            this._UIinventory11[52][t] = addImgInst("CookingSpice" + this._DN + ".png")
        attachImageToActor(this._UIinventory11[52][t], this.actor, floor(this._GenINFO[64][0]
          + (33 * this._DN5 - 16 * this._DN3 + 207)), floor(this._GenINFO[64][1]
          + 69), 1)
        this._UIinventory11On[52][t] = 1
    attachImageToActor(this._UIinventory11[53], this.actor, floor(this._GenINFO[64][0]
      + 102), floor(this._GenINFO[64][1]
      + 156), 1)
    this._UIinventory11On[53] = 1
    this._UIinventory11[54] = addImgInst("CookingF"
      + min(11, CookingR("CookingFireREQlv", this._GenINFO[62], 0))
      + ".png")
    attachImageToActor(this._UIinventory11[54], this.actor, floor(this._GenINFO[64][0]
      + 90), floor(this._GenINFO[64][1]
      + 148), 1)
    this._UIinventory11On[54] = 1
    if CookingR("CookingFireREQlv", this._GenINFO[62], 0) < 0.9:
        this._DN = save.Cooking[floor(this._GenINFO[62])][10]
            / (
                CookingR("CookingFireREQ", this._GenINFO[62], 0)
                * pow(
                    CookingR("CookingFireREQlvMULTI", 0, 0),
                    CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                )
            )
    else:
        this._DN2 = CookingR("CookingFireREQ", this._GenINFO[62], 0)
            * pow(
                CookingR("CookingFireREQlvMULTI", 0, 0),
                CookingR("CookingFireREQlv", this._GenINFO[62], 0) - 1
            )
        this._DN = (save.Cooking[floor(this._GenINFO[62])][10] - this._DN2)
            / (
                CookingR("CookingFireREQ", this._GenINFO[62], 0)
                * pow(
                    CookingR("CookingFireREQlvMULTI", 0, 0),
                    CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                ) - this._DN2
            )
    AdjustImgInst("width", this._UIinventory11[53], 207
      * ceil(100 * min(1, max(0, this._DN))))
    this._GenINFO[79][floor(this._GenINFO[62])] = CookingR("CookingFireREQlv", this._GenINFO[62], 0)
    if CookingR("CookingFireREQlv", this._GenINFO[62], 0) > 0.99:
        this._DL2 = []
        this._DL2.push(CookingR("PossibleRecipes", 0, 0))
        this._DL2 = this._GenINFO[69]
        for index3 in range(len(this._DL2)):
            this._UIinventory11[49][index3] = addImgInst("CookingPlate0.png")
            attachImageToActor(this._UIinventory11[49][index3], this.actor, floor(this._GenINFO[64][0]
              + (13 + min(73, 340 / max(1, len(this._DL2))) * index3)), floor(this._GenINFO[64][1]
              + 245), 1)
            this._UIinventory11On[49][index3] = 1
            this._UIinventory11[50][index3] = addImgInst("CookingMB"
              + this._DL2[index3] + ".png")
            attachImageToActor(this._UIinventory11[50][index3], this.actor, floor(this._GenINFO[64][0]
              + (3 + min(73, 340 / max(1, len(this._DL2))) * index3)), floor(this._GenINFO[64][1]
              + 189), 1)
            this._UIinventory11On[50][index3] = 1
            if save.Meals[0][floor(this._DL2[index3])] <= 0:
                setFilterForImage(
                    this._UIinventory11[49][index3],
                    createBrightnessFilter(-100)
                )
                setFilterForImage(
                    this._UIinventory11[50][index3],
                    createBrightnessFilter(-100)
                )
if "g" in this._TRIGGEREDtext:
    for t in range(50):
        if this._UIinventory11On[59][t] == 1:
            removeImage(this._UIinventory11[59][t])
            this._UIinventory11On[59][t] = 0
    for t in range(10):
        this._DN = 436 + 138 * (t - 5 * floor(t / 5))
        this._DN2 = 360 + 164 * floor(t / 5)
        this._DN3 = 9 - t
        if save.Cooking[floor(this._DN3)][0] == 2:
            this._UIinventory11[59][floor(5
              * this._DN3)] = addImgInst("CookingPlate"
              + max(0, save.Meals[0][floor(save.Cooking[floor(this._DN3)][1])] - 1)
              + ".png")
            attachImageToActor(
                this._UIinventory11[59][floor(5 * this._DN3)],
                save.OriginPixelActor[6], floor(this._DN
                  + 10 - 15), floor(this._DN2
                  + 56 - 86), 1
            )
            this._UIinventory11On[59][floor(5 * this._DN3)] = 1
            this._UIinventory11[59][floor(5
              * this._DN3 + 1)] = addImgInst("CookingMB"
              + save.Cooking[floor(this._DN3)][1]
              + ".png")
            attachImageToActor(
                this._UIinventory11[59][floor(5 * this._DN3 + 1)],
                save.OriginPixelActor[6], floor(this._DN - 15), floor(this._DN2 - 86), 1
            )
            this._UIinventory11On[59][floor(5 * this._DN3 + 1)] = 1
        elif save.Cooking[floor(this._DN3)][0] == 3:
            this._DN5 = 0
            this._DN4 = 0
            if save.Cooking[floor(this._DN3)][2] >= 0:
                this._DN4 += 1
            if save.Cooking[floor(this._DN3)][3] >= 0:
                this._DN4 += 1
            if save.Cooking[floor(this._DN3)][4] >= 0:
                this._DN4 += 1
            if save.Cooking[floor(this._DN3)][5] >= 0:
                this._DN4 += 1
            for index4 in range(4):
                if save.Cooking[floor(this._DN3)][2 + index4] >= 0:
                    if save.Cooking[floor(this._DN3)][2 + index4] >= 28:
                        save.Cooking[floor(this._DN3)][2 + index4] = -1
                    this._UIinventory11[59][floor(5
                      * this._DN3 + index4)] = addImgInst("CookingSpice"
                      + save.Cooking[floor(this._DN3)][2
                      + index4] + ".png")
                    attachImageToActor(
                        this._UIinventory11[59][floor(5 * this._DN3 + index4)],
                        save.OriginPixelActor[6], floor(this._DN
                          - 21 + (40 - 8 * this._DN4)
                          + 15 * this._DN5), floor(this._DN2
                          - 56), 1
                    )
                    this._UIinventory11On[59][floor(5 * this._DN3 + index4)] = 1
                    this._DN5 += 1
            this._UIinventory11[59][floor(5
              * this._DN3 + 4)] = addImgInst("CookingF"
              + min(11, CookingR("CookingFireREQlv", this._DN3, 0))
              + ".png")
            attachImageToActor(
                this._UIinventory11[59][floor(5 * this._DN3 + 4)],
                save.OriginPixelActor[6], floor(this._DN
                  - 21 + (40 - 8 * this._DN4 + 15 * this._DN5)), floor(this._DN2
                  + -44), 1
            )
            this._UIinventory11On[59][floor(5 * this._DN3 + 4)] = 1
    for t in range(50):
        this._GenINFO[71][t] = this._UIinventory11[59][t].get_y() / Engine.SCALE
    if this._UIinventory11On[77][0] == 0:
        for index5 in range(10):
            this._UIinventory11[77][index5] = addImgInst("UpgArrowG.png")
            this._UIinventory11On[77][index5] = 1
            attachImageToActor(
                this._UIinventory11[77][index5],
                save.OriginPixelActor[6], 504 + 138 * (index5 - 5 * floor(index5 / 5)),
                floor(385 + 164 * floor(index5 / 5)
                  + 0 * Trigg("sin", 0.7 * index5, 1)), 1
            )
            this._UIinventory11[77][index5].set_alpha(0)
if "h" in this._TRIGGEREDtext:
    for index6 in range(7):
        this._DN = index6 + 60
        if index6 == 5:
            this._DN = 76
        if index6 == 6:
            this._DN = 85
        if this._DN in (60, 64, 999, 999):
            if this._UIinventory11On[floor(this._DN)] == 1:
                removeImage(this._UIinventory11[floor(this._DN)])
                this._UIinventory11On[floor(this._DN)] = 0
        else:
            for index7 in range(len(this._UIinventory11On[floor(this._DN)])):
                if this._UIinventory11On[floor(this._DN)][index7] == 1:
                    removeImage(this._UIinventory11[floor(this._DN)][index7])
                    this._UIinventory11On[floor(this._DN)][index7] = 0
if "i" in this._TRIGGEREDtext:
    attachImageToActor(this._UIinventory11[60], this.actor, 201, 1, 1)
    this._UIinventory11On[60] = 1
    attachImageToActor(this._UIinventory11[64], this.actor, 716, floor(this._GenINFO[72]), 1)
    this._UIinventory11On[64] = 1
    if Summoning("RibbonShelfUnlocked", 0, 0) == 1:
        this._UIinventory11[76][34] = addImgInst("RibbonShelf.png")
        attachImageToActor(this._UIinventory11[76][34], this.actor, 0, 5, 1)
        this._UIinventory11On[76][34] = 1
        for index8 in range(14):
            this._UIinventory11[76][round(36 + index8)] = addImgInst("PongBall.png")
            GrowImgInstREAL(this._UIinventory11[76][round(36
              + index8)], 0, 0, 1, "OriginCentered")
            this._UIinventory11[76][round(36 + index8)].set_alpha(0)
            attachImageToActor(this._UIinventory11[76][round(36
              + index8)], this.actor, 0, 5, 1)
            this._UIinventory11On[76][round(36 + index8)] = 1
    if Summoning2("isMasteryUnlocked", 0, 0) == 1:
        this._UIinventory11[85][0] = addImgInst("CookingMasteryBG.png")
        attachImageToActor(this._UIinventory11[85][0], this.actor, 760, 0, 1)
        this._UIinventory11On[85][0] = 1
        this._UIinventory11[85][1] = addImgInst("CookingMasteryBar.png")
        attachImageToActor(this._UIinventory11[85][1], this.actor, 960, 61, 1)
        this._UIinventory11On[85][1] = 1
if "j" in this._TRIGGEREDtext:
    for t in range(3):
        this._DN = t + 61
        if this._DN in (60, 999, 999, 999):
            if this._UIinventory11On[floor(this._DN)] == 1:
                removeImage(this._UIinventory11[floor(this._DN)])
                this._UIinventory11On[floor(this._DN)] = 0
        else:
            for index9 in range(len(this._UIinventory11On[floor(this._DN)])):
                if this._UIinventory11On[floor(this._DN)][index9] == 1:
                    removeImage(this._UIinventory11[floor(this._DN)][index9])
                    this._UIinventory11On[floor(this._DN)][index9] = 0
    for t in range(6):
        if save.Meals[0][floor(this._GenINFO[74] + t)] > 0:
            this._UIinventory11[61][t] = addImgInst("CookingMB"
              + (this._GenINFO[74] + t) + ".png")
            this._UIinventory11[62][t] = addImgInst("CookingPlate"
              + max(0, save.Meals[0][floor(this._GenINFO[74] + t)] - 1)
              + ".png")
            this._UIinventory11[63][t] = addImgInst("CookingM"
              + (this._GenINFO[74] + t) + ".png")
        else:
            this._UIinventory11[61][t] = addImgInst("Blank.png")
            this._UIinventory11[62][t] = addImgInst("Blank.png")
            this._UIinventory11[63][t] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory11[61][t], this.actor, 236, round(50
          + 68 * t), 1)
        this._UIinventory11On[61][t] = 1
        attachImageToActor(this._UIinventory11[62][t], this.actor, 246, round(106
          + 68 * t), 1)
        this._UIinventory11On[62][t] = 1
        attachImageToActor(this._UIinventory11[63][t], this.actor, 589, round(88
          + 68 * t), 1)
        this._UIinventory11On[63][t] = 1
    if Summoning("RibbonShelfUnlocked", 0, 0) == 1:
        for t in range(34):
            if this._UIinventory11On[76][t] == 1:
                removeImage(this._UIinventory11[76][t])
                this._UIinventory11On[76][t] = 0
        for t in range(28): # walks save.Ribbon[0..27]
            if save.Ribbon[t] >= 1:
                this._UIinventory11[76][t] = addImgInst("Ribbon"
                  + round(save.Ribbon[t] - 1)
                  + ".png")
                GrowImgInstREAL(this._UIinventory11[76][t], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory11[76][t], this.actor, round(6
                  + 46 * (t - 4 * floor(t / 4))), round(44
                  + 44 * floor(t / 4)), 1)
                this._UIinventory11On[76][t] = 1
        for t in range(6):
            this._DN = save.Ribbon[round(28 + this._GenINFO[74] + t)]
            if this._DN >= 1:
                this._UIinventory11[76][round(t
                  + 28)] = addImgInst("Ribbon"
                  + round(this._DN - 1) + ".png")
                GrowImgInstREAL(this._UIinventory11[76][round(t
                  + 28)], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory11[76][round(t
                  + 28)], this.actor, 279, round(58
                  + 68 * t), 1)
                this._UIinventory11On[76][round(t + 28)] = 1
        if this._UIinventory11On[76][35] == 1:
            bringImageToFront(this._UIinventory11[76][35])
if "k" in this._TRIGGEREDtext:
    this._DN = 65
    for t in range(74):
        if this._UIinventory11On[floor(this._DN)][t] == 1:
            removeImage(this._UIinventory11[floor(this._DN)][t])
            this._UIinventory11On[floor(this._DN)][t] = 0
    for t in range(37):
        if save.Meals[0][1 + 2 * t] >= 1:
            attachImageToActor(
                this._UIinventory11[65][1 + 2 * t],
                save.OriginPixelActor[6], 1310 + 28 * t, 565, 1
            )
            this._UIinventory11On[65][1 + 2 * t] = 1
    for t in range(37):
        if save.Meals[0][2 * t] >= 1:
            attachImageToActor(
                this._UIinventory11[65][2 * t],
                save.OriginPixelActor[6], 1297 + 28 * t, 571, 1
            )
            this._UIinventory11On[65][2 * t] = 1
if "l" in this._TRIGGEREDtext:
    this._DN5 = 0
    this._DN4 = 0
    for index10 in range(len(save.Cooking)):
        if save.Cooking[index10][0] == 2:
            if save.Cooking[index10][1] == 13:
                this._DN4 += 1
            elif save.Cooking[index10][1] == 35:
                this._DN5 += 1
    if this._DN4 >= 5:
        Reg_ach_add_status(224, 10)
    if this._DN5 >= 8:
        Reg_ach_add_status(225, 10)
if "z" in this._TRIGGEREDtext:
    this._customEvent_Cooking2()
```

**Uses:** `AdjustImgInst`, `CookingR`, `GrowImgInstREAL`, `Reg_ach_add_status`, `Summoning`, `Summoning2`, `Trigg`, `_customEvent_Cooking2`, `addImgInst`, `get_y`, `push`, `set_alpha`  
**Reads:** `Cooking`, `CustomLists`, `Meals`, `OriginPixelActor`, `Ribbon`  

### _customEvent_PachiStuff

**Tables:** `RANDOlist[34][*]`, `RANDOlist[35][*]`

```python
if "Z" == this._TRIGGEREDtext
    and save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] < 100:
    if save.OptionsListAccount[75] >= DungeonCalc("ArcadeCost", this._GenINFO[52][floor(this._GenINFO[53])]):
        save.OptionsListAccount[75] = round(save.OptionsListAccount[75]
          - DungeonCalc("ArcadeCost", this._GenINFO[52][floor(this._GenINFO[53])]))
        save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] = 1
          + save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])]
        AdjustImgInst(
            "width", this._UIinventory11[24][floor(this._GenINFO[53])], 100
            * round(save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])]
              / 100 * 202)
        )
        this._GenINFO[161] = 2
        AdjustImgInst("width", this._UIinventory11[25][floor(this._GenINFO[53])], 75)
        AdjustImgInst("height", this._UIinventory11[25][floor(this._GenINFO[53])], 75)
        GrowImgInstREAL(this._UIinventory11[25][floor(this._GenINFO[53])], 100, 100, 1.3, "Bounce Out")
    this._GenINFO[27] = 1
if "c" in this._TRIGGEREDtext:
    this._GenINFO[50][7] = 1 + this._GenINFO[50][7]
    this._GenINFO[8] = 1
    if this._GenINFO[10] < 1:
        this._GenINFO[10] = 0.6
        this._GenINFO[121]
    runLater(90, this.actor):
        if save.MenuType2 == 35 and this._UIinventory11On[2] == 1:
            this._UIinventory11[12].push(addImgInst("PachiBall0.png"))
            attachImageToActor(this._UIinventory11[12][round(len(this._UIinventory11[12])
              - 1)], this.actor, 20, 365, 1)
            this._UIinventory11On[12].push(1)
            this._GenINFO[3].push(0)
            this._GenINFO[4].push(-10)
            this._DL2 = []
            this._DL2.push(this._GenINFO[19])
            this._DL2.push(0)
            this._GenINFO[5].push(this._DL2)
            this._GenINFO[15].push(20)
elif "d" in this._TRIGGEREDtext:
    this._UIinventory11[12].push(addImgInst("PachiBall0.png"))
    attachImageToActor(this._UIinventory11[12][round(len(this._UIinventory11[12])
      - 1)], this.actor, floor(225 + 132
      * this._TRIGGEREDtext.charAt(1)), 80, 1)
    this._UIinventory11On[12].push(1)
    this._GenINFO[3].push(0)
    this._GenINFO[4].push(0)
    this._DL2 = []
    this._DL2.push(7)
    this._DL2.push("1b")
    this._GenINFO[5].push(this._DL2)
    this._GenINFO[15].push(225 + 132 * this._TRIGGEREDtext.charAt(1))
else:
    if "a" in this._TRIGGEREDtext:
        t = cache.DNSM
        if cache.DNSM.Arcade_BallBonus is set:
            t = cache.DNSM
            if cache.DNSM.Arcade_BallBonus is set:
                deletet.Arcade_BallBonus
        this._GenINFO[3] = []
        this._GenINFO[4] = []
        this._GenINFO[5] = []
        this._UIinventory11[12] = []
        this._UIinventory11On[12] = []
        this._GenINFO[15] = []
        this._UIinventory11[14] = []
        this._UIinventory11On[14] = []
        this._UIinventory11[19] = []
        this._UIinventory11On[19] = []
        this._UIinventory11[20] = []
        this._UIinventory11On[20] = []
        attachImageToActor(this._UIinventory11[1][2], this.actor, 0, 0, 1)
        this._UIinventory11On[1][2] = 1
        attachImageToActor(this._UIinventory11[1][3], this.actor, 949, 0, 1)
        this._UIinventory11On[1][3] = 1
        attachImageToActor(this._UIinventory11[1][0], this.actor, 0, 0, 1)
        this._UIinventory11On[1][0] = 1
        attachImageToActor(this._UIinventory11[1][1], this.actor, 949, 0, 1)
        this._UIinventory11On[1][1] = 1
        attachImageToActor(this._UIinventory11[23], this.actor, 5, 490, 1)
        this._UIinventory11On[23] = 1
        attachImageToActor(this._UIinventory11[32], this.actor, 873, 4, 1)
        this._UIinventory11On[32] = 1
        for i in range(7):
            attachImageToActor(this._UIinventory11[33][i], this.actor, 960
              + 63 * i, 117 + i % 2 * 8, 1)
            this._UIinventory11On[33][i] = 1
        for i in range(30):
            attachImageToActor(this._UIinventory11[34][i], this.actor, 1453
              + 127 * (i - 2 * floor(i / 2)), 107
              + 21 * floor(i / 2), 1)
            this._UIinventory11On[34][i] = 1
        for i in range(30):
            attachImageToActor(this._UIinventory11[35][i], this.actor, 1483
              + 127 * (i - 2 * floor(i / 32)), 108
              + 21 * floor(i / 2), 1)
            this._UIinventory11On[35][i] = 1
        for i in range(8):
            attachImageToActor(this._UIinventory11[36][i], this.actor, 959
              + 228 * (i - 2 * floor(i / 2)), 197
              + 22 * floor(i / 2), 1)
            this._UIinventory11On[36][i] = 1
        for i in range(9):
            attachImageToActor(this._UIinventory11[24][i], this.actor, 81
              + 271 * (i - 3 * floor(i / 3)), 664
              + 105 * floor(i / 3), 1)
            this._UIinventory11On[24][i] = 1
        for i in range(9):
            this._UIinventory11[25][i] = addImgInst("PachiShopICON"
              + round(this._GenINFO[52][i])
              + ".png")
            GrowImgInstREAL(this._UIinventory11[25][i], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory11[25][i], this.actor, 49
              + 271 * (i - 3 * floor(i / 3)), 596
              + 105 * floor(i / 3), 1)
            this._UIinventory11On[25][i] = 1
        attachImageToActor(this._UIinventory11[3], this.actor, 10, 14, 1)
        this._UIinventory11On[3] = 1
        attachImageToActor(this._UIinventory11[2], this.actor, 10, 14, 1)
        this._UIinventory11On[2] = 1
        attachImageToActor(this._UIinventory11[4], this.actor, 14, 375, 1)
        this._UIinventory11On[4] = 1
        attachImageToActor(this._UIinventory11[7], this.actor, 0, 0, 1)
        this._UIinventory11On[7] = 1
        attachImageToActor(this._UIinventory11[8], this.actor, 891, 389, 1)
        this._UIinventory11On[8] = 1
        attachImageToActor(this._UIinventory11[10], this.actor, 669, 479, 1)
        this._UIinventory11On[10] = 1
        if save.OptionsListAccount[74] > 0:
            this._UIinventory11[11] = addImgInst("PachiButton1.png")
            this._GenINFO[18] = 1
        else:
            this._UIinventory11[11] = addImgInst("PachiButton2.png")
            this._GenINFO[18] = 0
        attachImageToActor(this._UIinventory11[11], this.actor, 824, 479, 1)
        this._UIinventory11On[11] = 1
        attachImageToActor(this._UIinventory11[31], this.actor, 910, 139, 1)
        this._UIinventory11On[31] = 1
        attachImageToActor(this._UIinventory11[5][0], this.actor, 319, 6, 1)
        this._UIinventory11On[5][0] = 1
        for i in range(19):
            attachImageToActor(
                this._UIinventory11[6][i], this.actor,
                floor(CustomLists.RANDOlist[34][2 * i]),
                floor(CustomLists.RANDOlist[34][1 + 2 * i]), 1
            )
            this._UIinventory11On[6][i] = 1
        for i in range(8):
            if Engine.SCALE == 2:
                attachImageToActor(
                    this._UIinventory11[9][i], this.actor,
                    floor(CustomLists.RANDOlist[35][2 * i] + 9),
                    floor(CustomLists.RANDOlist[35][1 + 2 * i] + 9), 1
                )
            else:
                attachImageToActor(
                    this._UIinventory11[9][i], this.actor,
                    floor(CustomLists.RANDOlist[35][2 * i]),
                    floor(CustomLists.RANDOlist[35][1 + 2 * i]), 1
                )
            this._UIinventory11On[9][i] = 1
        attachImageToActor(this._UIinventory11[13][0], this.actor, 215, 59, 1)
        this._UIinventory11On[13][0] = 1
        attachImageToActor(this._UIinventory11[13][1], this.actor, 347, 59, 1)
        this._UIinventory11On[13][1] = 1
        attachImageToActor(this._UIinventory11[13][2], this.actor, 479, 59, 1)
        this._UIinventory11On[13][2] = 1
        attachImageToActor(this._UIinventory11[13][3], this.actor, 611, 59, 1)
        this._UIinventory11On[13][3] = 1
    if "b" in this._TRIGGEREDtext:
        for index in range(31):
            this._DN = if index < 25 then index + 1 else index + 6
            if this._DN in (1, 5, 6, 9, 12, 13, 14, 19, 20, 21, 22, 24, 25, 33, 34, 35, 36, 999):
                for index2 in range(len(this._UIinventory11On[floor(this._DN)])):
                    if this._UIinventory11On[floor(this._DN)][index2] == 1:
                        removeImage(this._UIinventory11[floor(this._DN)][index2])
                        this._UIinventory11On[floor(this._DN)][index2] = 0
            elif this._UIinventory11On[floor(this._DN)] == 1:
                removeImage(this._UIinventory11[floor(this._DN)])
                this._UIinventory11On[floor(this._DN)] = 0
```

**Uses:** `AdjustImgInst`, `DungeonCalc`, `GrowImgInstREAL`, `addImgInst`, `charAt`, `push`  
**Reads:** `ArcadeUpg`, `CustomLists`, `DNSM`, `MenuType2`, `OptionsListAccount`  

### _customEvent_PachiStuff3

**Tables:** `ArcadeRewardPossibilities[*]`, `ArcadeRewardPossibilities[*][*][0]`, `RANDOlist[48][*]`

```python
if "a" in this._TRIGGEREDtext:
    if this._GenINFO[30] == 3:
        this._UIinventory11[20].push(addImgInst("PaRew"
          + StringTools.replace(this._TRIGGEREDtext, "a", "")
          + ".png"))
        attachImageToActor(this._UIinventory11[20][round(len(this._UIinventory11[20])
          - 1)], this.actor, floor(this._TRIGGEREDnum
          - 21), 443, 1)
        this._UIinventory11On[20].push(1)
    else:
        this._UIinventory11[14].push(addImgInst("PaRew"
          + StringTools.replace(this._TRIGGEREDtext, "a", "")
          + ".png"))
        attachImageToActor(this._UIinventory11[14][round(len(this._UIinventory11[14])
          - 1)], this.actor, floor(this._TRIGGEREDnum
          - 21), 443, 1)
        this._UIinventory11On[14].push(1)
elif "b" in this._TRIGGEREDtext:
    if "b1" == this._TRIGGEREDtext:
        setXForImage(this._UIinventory11[1][2], this._GenINFO[14])
        setXForImage(this._UIinventory11[1][3], this._GenINFO[14] + 949)
        fadeImageTo(this._UIinventory11[1][0], 0, 1.3, Easing.linear)
        fadeImageTo(this._UIinventory11[1][1], 0, 1.3, Easing.linear)
        for index in range(16):
            this._DN = index + 1
            if this._DN in (2, 3, 4, 5, 12, 13, 14):
                if this._DN in (1, 5, 6, 9, 12, 13, 14, 999):
                    for index2 in range(len(this._UIinventory11On[floor(this._DN)])):
                        if this._UIinventory11On[floor(this._DN)][index2] == 1:
                            moveImageBy(this._UIinventory11[floor(this._DN)][index2], -900, 0, 1.2, Easing.quadIn)
                elif this._UIinventory11On[floor(this._DN)] == 1:
                    moveImageBy(this._UIinventory11[floor(this._DN)], -900, 0, 1.2, Easing.quadIn)
    elif "b2" == this._TRIGGEREDtext:
        fadeImageTo(this._UIinventory11[1][0], 1, 1.3, Easing.linear)
        fadeImageTo(this._UIinventory11[1][1], 1, 1.3, Easing.linear)
        for index3 in range(16):
            this._DN = index3 + 1
            if this._DN in (2, 3, 4, 5, 12, 13, 14):
                if this._DN in (1, 5, 6, 9, 12, 13, 14, 999):
                    for index4 in range(len(this._UIinventory11On[floor(this._DN)])):
                        if this._UIinventory11On[floor(this._DN)][index4] == 1:
                            moveImageBy(this._UIinventory11[floor(this._DN)][index4], 900, 0, 1.2, Easing.quadIn)
                elif this._UIinventory11On[floor(this._DN)] == 1:
                    if this._DN == 2 or this._DN == 3:
                        moveImageTo(this._UIinventory11[floor(this._DN)], 10, 14, 1.2, Easing.quadIn)
                    elif this._DN == 4:
                        moveImageTo(this._UIinventory11[floor(this._DN)], 14, 370, 1.2, Easing.quadIn)
elif "c" in this._TRIGGEREDtext:
    if "c1" == this._TRIGGEREDtext:
        this._DN2 = 500
        attachImageToActor(this._UIinventory11[18], this.actor, 184, floor(50
          - this._DN2), 1)
        this._UIinventory11On[18] = 1
        attachImageToActor(this._UIinventory11[17], this.actor, 157, floor(3
          - this._DN2), 1)
        this._UIinventory11On[17] = 1
        attachImageToActor(this._UIinventory11[21][0], this.actor, 697, floor(62
          - this._DN2), 1)
        this._UIinventory11[21][0].set_alpha(0)
        this._UIinventory11On[21][0] = 1
        attachImageToActor(this._UIinventory11[21][1], this.actor, 697, floor(128
          - this._DN2), 1)
        this._UIinventory11[21][1].set_alpha(0)
        this._UIinventory11On[21][1] = 1
        attachImageToActor(this._UIinventory11[21][2], this.actor, 697, floor(194
          - this._DN2), 1)
        this._UIinventory11[21][2].set_alpha(0)
        this._UIinventory11On[21][2] = 1
        runLater(1000, this.actor) given i:
            runLater(100, this.actor):
                fadeImageTo(this._UIinventory11[21][0], 1, 0.5, Easing.linear)
            runLater(300.00000000000006, this.actor):
                fadeImageTo(this._UIinventory11[21][1], 1, 0.5, Easing.linear)
            runLater(500, this.actor):
                fadeImageTo(this._UIinventory11[21][2], 1, 0.5, Easing.linear)
        attachImageToActor(this._UIinventory11[22][0], this.actor, 193, floor(63
          - this._DN2), 1)
        this._UIinventory11On[22][0] = 1
        attachImageToActor(this._UIinventory11[22][1], this.actor, 193, floor(367
          - this._DN2), 1)
        this._UIinventory11On[22][1] = 1
        for index5 in range(6):
            this._DN = index5 + 17
            if this._DN in (19, 20, 21, 22, 999, 999):
                for index6 in range(len(this._UIinventory11On[floor(this._DN)])):
                    if this._UIinventory11On[floor(this._DN)][index6] == 1:
                        moveImageBy(this._UIinventory11[floor(this._DN)][index6], 0, 500, 0.7, Easing.quadOut)
            elif this._UIinventory11On[floor(this._DN)] == 1:
                moveImageBy(this._UIinventory11[floor(this._DN)], 0, 500, 0.7, Easing.quadOut)
    elif "c2" == this._TRIGGEREDtext:
        for index7 in range(6):
            this._DN = index7 + 17
            if this._DN in (19, 20, 21, 22, 999, 999):
                for index8 in range(len(this._UIinventory11On[floor(this._DN)])):
                    if this._UIinventory11On[floor(this._DN)][index8] == 1:
                        moveImageBy(this._UIinventory11[floor(this._DN)][index8], 0, -500, 1.3, Easing.linear)
            elif this._UIinventory11On[floor(this._DN)] == 1:
                moveImageBy(this._UIinventory11[floor(this._DN)], 0, -500, 1.3, Easing.linear)
    elif "c3" == this._TRIGGEREDtext:
        for index9 in range(6):
            this._DN = index9 + 17
            if this._DN in (19, 20, 21, 22, 999):
                for index10 in range(len(this._UIinventory11On[floor(this._DN)])):
                    if this._UIinventory11On[floor(this._DN)][index10] == 1:
                        removeImage(this._UIinventory11[floor(this._DN)][index10])
                        this._UIinventory11On[floor(this._DN)][index10] = 0
            elif this._UIinventory11On[floor(this._DN)] == 1:
                removeImage(this._UIinventory11[floor(this._DN)])
                this._UIinventory11On[floor(this._DN)] = 0
elif "d" in this._TRIGGEREDtext:
    this._UIinventory11[19].push(addImgInst("PachiBall1.png"))
    attachImageToActor(this._UIinventory11[19][round(len(this._UIinventory11[19])
      - 1)], this.actor, 207, 67, 1)
    this._UIinventory11On[19].push(1)
    this._GenINFO[35].push(this._GenINFO[43])
    this._GenINFO[36].push(this._GenINFO[44])
    this._DL2 = []
    this._DL2.push(this._GenINFO[45])
    this._DL2.push("1a")
    this._GenINFO[37].push(this._DL2)
    this._GenINFO[38].push(207)
elif "e" in this._TRIGGEREDtext:
    for n in range(7):
        clearFiltersForImage(this._UIinventory11[33][n])
        if n != this._GenINFO[60] and this._GenINFO[60] != -1:
            setFilterForImage(
                this._UIinventory11[33][n],
                createBrightnessFilter(-40)
            )
    this._DN = 36
    for n in range(8):
        if this._UIinventory11On[36][n] == 1:
            removeImage(this._UIinventory11[36][n])
            this._UIinventory11On[36][n] = 0
    if this._GenINFO[60] >= 0:
        for index11 in range(len(CustomLists.ArcadeRewardPossibilities[floor(this._GenINFO[60])])):
            this._UIinventory11[36][index11] = addImgInst("PaRew"
              + StringTools.replace(str(CustomLists.ArcadeRewardPossibilities[floor(this._GenINFO[60])][index11][0]), "a", "")
              + ".png")
            attachImageToActor(this._UIinventory11[36][index11], this.actor, 99
              + 228 * (index11 - 2 * floor(index11 / 2)), 197
              + 22 * floor(index11 / 2), 1)
            this._UIinventory11On[36][index11] = 1
elif "f" in this._TRIGGEREDtext:
    for n in range(30):
        if this._UIinventory11On[34][n] == 1:
            removeImage(this._UIinventory11[34][n])
            this._UIinventory11On[34][n] = 0
        if this._UIinventory11On[35][n] == 1:
            removeImage(this._UIinventory11[35][n])
            this._UIinventory11On[35][n] = 0
    for n in range(30):
        if this._GenINFO[61][n] >= 0:
            if this._GenINFO[61][n] < 8:
                this._UIinventory11[34][n] = addImgInst("PachiBucketRew0.png")
            elif this._GenINFO[61][n] < 16:
                this._UIinventory11[34][n] = addImgInst("PachiBucketRew1.png")
            elif this._GenINFO[61][n] < 24:
                this._UIinventory11[34][n] = addImgInst("PachiBucketRew2.png")
            elif this._GenINFO[61][n] < 32:
                this._UIinventory11[34][n] = addImgInst("PachiBucketRew3.png")
            else:
                this._UIinventory11[34][n] = addImgInst("PachiBucketRew4.png")
            attachImageToActor(this._UIinventory11[34][n], this.actor, 1453
              + 127 * (n - 2 * floor(n / 2)), 107
              + 21 * floor(n / 2), 1)
            this._UIinventory11On[34][n] = 1
    for n in range(30):
        if this._GenINFO[61][n] >= 0:
            this._UIinventory11[35][n] = addImgInst("PaRew"
              + StringTools.replace(str(CustomLists.RANDOlist[48][floor(this._GenINFO[61][n])]), "a", "")
              + ".png")
            attachImageToActor(this._UIinventory11[35][n], this.actor, 1483
              + 127 * (n - 2 * floor(n / 2)), 108
              + 21 * floor(n / 2), 1)
            this._UIinventory11On[35][n] = 1
    clearFiltersForImage(this._UIinventory11[33][0])
    clearFiltersForImage(this._UIinventory11[33][1])
    clearFiltersForImage(this._UIinventory11[33][2])
    clearFiltersForImage(this._UIinventory11[33][3])
    clearFiltersForImage(this._UIinventory11[33][4])
    clearFiltersForImage(this._UIinventory11[33][5])
    clearFiltersForImage(this._UIinventory11[33][6])
    for n in range(8):
        if this._UIinventory11On[36][n] == 1:
            removeImage(this._UIinventory11[36][n])
            this._UIinventory11On[36][n] = 0
    for n in range(8):
        this._UIinventory11[36][n] = addImgInst("Blank.png")
        attachImageToActor(this._UIinventory11[36][n], this.actor, 99
          + 228 * (n - 2 * floor(n / 2)), 197
          + 22 * floor(n / 2), 1)
        this._UIinventory11On[36][n] = 1
```

**Uses:** `addImgInst`, `push`, `set_alpha`  
**Reads:** `CustomLists`  

### _customEvent_scroll11

**Tables:** `MealINFO`

```python
if save.MenuType2 == 37 and this._UIinventory11On[60] == 1:
    this._GenINFO[72] = max(61, min(439, this._GenINFO[72]
      + 2 * (this._GenINFO[77] - save.NONdummies[0])
      * (378 / (len(CustomLists.MealINFO) - 6))))
    this._GenINFO[74] = floor((this._GenINFO[72] - 58)
      / (378 / (len(CustomLists.MealINFO) - 6)))
    setYForImage(this._UIinventory11[64], this._GenINFO[72])
this._GenINFO[77] = save.NONdummies[0]
```

**Reads:** `CustomLists`, `MenuType2`, `NONdummies`  

### _event_

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ArcadeRewardPossibilities[*]`, `ArcadeRewardPossibilities[*][*][1]`, `ArcadeRewardPossibilities[*][*][2]`, `ArcadeShopInfo[*]`, `ArcadeShopInfo[*][0]`, `ArcadeShopInfo[*][1]`, `ArcadeShopInfo[*][2]`, `ArcadeShopInfo[*][3]`, `ArcadeShopInfo[*][5]`

```python
ArcadeUpg_entry = save.ArcadeUpg[floor(this._DN3)]
if this.wrapper.enabled:
    if save.MenuType == 5 and FirebaseStorage.getServerVarLoad("AutoLoot") == 1:
        t = save.PlayerDATABASE
        if t[str(save.GetPlayersUsernames[0])].Lv0[0] > 9:
            graphics.setFont(getFont(544))
            graphics.drawString("l", 815, 155)
            if save.BundlesReceived.bun_i != 1:
                graphics.drawString("o", 888, 162)
            else:
                if save.OptionsListAccount[83] == 0:
                    this._DT1 = "n"
                else:
                    this._DT1 = "m"
                graphics.drawString(this._DT1, this._AutoLootXoff, 165)
    if save.CurrentMap == 0:
        if this._GenINFO[131] > -0.5:
            graphics.setFont(getFont(309))
            graphics.drawString('"', 419
              + 59 * this._GenINFO[131], 147
              + 3 * Trigg("sin", 0, 1))
        if this._GenINFO[130] == 5:
            graphics.setFont(getFont(315))
            graphics.drawString("Your_inventory__________________must_be", 587, 183)
            graphics.drawString("empty_to_claim", 587, 200)
        if this._GenINFO[130] >= 1:
            this._UIinventory11[74][0].set_rotation(17 * Trigg("sin", 1.5, 1.7))
    if save.MenuType2 == 35 and this._UIinventory11On[2] == 1:
        graphics.setFont(getFont(472))
        graphics.drawString("^", 14, 484)
        graphics.drawString(
            str(CommaNotation(save.OptionsListAccount[74])), 35, 486
        )
        graphics.drawString("&", 13, 511)
        graphics.drawString(
            str(CommaNotation(save.GemsOwned)), 35, 515
        )
        if this._GenINFO[30] == 0
            and (this._GenINFO[59] == 0 or this._UIinventory11[32].get_x() / Engine.SCALE > 836):
            graphics.setFont(getFont(472))
            graphics.drawString("]", 586, 4)
            if len(save.ArcUnclaim) != 0:
                this._DN = 0
                t = save.ArcUnclaim
                i = keys(t)
                n = len(i)
                s = 0
                while s < n:
                    r = t[i[s++]]
                    this._DN += r
                this._DT1 = "Unclaimed_rewards:temp" + this._DN
                graphics.drawString(this._DT1, 598, 11)
                graphics.drawString(
                    "=", 598
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE, 9
                )
                this._DN3 = len(save.ArcUnclaim)
                this._DN4 = 0
                for n in range(floor(save.InventorySlotsOwned)): # walks save.InventoryOrder[0..floor(save.InventorySlotsOwned) - 1]
                    if "Blank" == save.InventoryOrder[n]:
                        this._DN4 += 1
                if this._DN3 <= this._DN4:
                    graphics.drawString("#", 774, 11)
                graphics.setFont(getFont(75))
                if this._DN3 <= this._DN4:
                    graphics.drawString("You_have_enough_space", 606, 29)
                else:
                    graphics.drawString("Clear_"
                      + round(this._DN3 - this._DN4)
                      + "_inventory_space", 606, 29)
            else:
                GlobalTime_value = save.TimeAway.GlobalTime - save.TimeAway.Arcade
                this._DN = floor(
                    min(GlobalTime_value, DungeonStat("Arcade_MaxClaimTime"))
                    / max(DungeonStat("Arcade_SecPerBall"), 1800)
                )
                this._DT1 = "Balls_to_claim:temp" + this._DN
                graphics.drawString(this._DT1, 606, 11)
                graphics.drawString(
                    "^", 608
                    + graphics.font.getTextWidth(this._DT1) / Engine.SCALE, 9
                )
                this._DN2 = (this._DN + 1)
                  * max(DungeonStat("Arcade_SecPerBall"), 1800)
                  - GlobalTime_value
                if this._DN > 0:
                    graphics.drawString("#", 774, 11)
                graphics.setFont(getFont(75))
                if GlobalTime_value < DungeonStat("Arcade_MaxClaimTime"):
                    if this._DN2 > 3600:
                        graphics.drawString("Next_ball_in:"
                          + floor(this._DN2 / 3600)
                          + "hr_" + round(floor(this._DN2 / 60)
                          - 60 * floor(this._DN2 / 3600))
                          + "min", 606, 29)
                    else:
                        graphics.drawString("Next_ball_in:"
                          + floor(this._DN2 / 60)
                          + "min_" + round(this._DN2 - 60 * floor(this._DN2 / 60))
                          + "s", 606, 29)
                else:
                    graphics.drawString("Max_storage_time_reached", 606, 29)
        if this._GenINFO[30] == 0
            and (this._GenINFO[59] == 0 or this._UIinventory11[32].get_x() / Engine.SCALE > 180)
            and FirebaseStorage.getServerVarLoad("ArcGballPCT") > 10:
            graphics.setFont(getFont(652))
            graphics.drawString("逊", 6, 3)
            graphics.drawString(
                StringTools.replace(
                    str(NotateNumber(1 + FirebaseStorage.getServerVarLoad("ArcGballPCT")
                      / 100, "MultiplierInfo")), "#", "而"
                ) + "_GOLD_BALLS", 37, 15
            )
        if this._GenINFO[30] == 2:
            graphics.setFont(getFont(259))
            graphics.drawString(
                "CHOOSE_ONE",
                round(565 - graphics.font.getTextWidth("CHOOSE_ONE")
                  / Engine.SCALE / 2), 87
            )
            graphics.drawString(
                "{",
                round(568 + graphics.font.getTextWidth("CHOOSE_ONE")
                  / Engine.SCALE / 2), 85
            )
        elif this._GenINFO[30] == 3:
            graphics.setFont(getFont(259))
            this._DT1 = str(CommaNotation(this._GenINFO[47]))
            if this._GenINFO[47] > save.OptionsListAccount[222]:
                save.OptionsListAccount[222] = this._GenINFO[47]
            this._DN = 575 - (26 + graphics.font.getTextWidth(this._DT1) / Engine.SCALE)
              / 2
            graphics.drawString("@", round(this._DN), 86)
            graphics.drawString(this._DT1, round(this._DN + 26), 88)
        if this._GenINFO[51] != 0:
            this._DN2 = this._UIinventory11[23].get_y() / Engine.SCALE - 49 + 112
            if this._DN2 < 455:
                graphics.setFont(getFont(472))
                graphics.drawString(
                    str(CommaNotation(save.OptionsListAccount[75])), 91, round(this._DN2)
                )
                graphics.drawString(
                    str(CommaNotation(save.OptionsListAccount[324])), 39, round(this._DN2
                      + -36)
                )
            if this._DN2 < 123:
                graphics.setFont(getFont(322))
                graphics.drawString(
                    "Current_Shop_Rotation;"
                    + FirebaseStorage.getServerVarLoadString("ArcadeRotation")
                      + "temp", 70, round(this._DN2 + 341)
                )
                graphics.setFont(getFont(109))
                graphics.drawString(
                    "(You_keep_old_rotation_bonuses._New_rotations_come_in_each_update)", 70
                    + getFont(322).getTextWidth("Current_Shop_Rotation:"
                      + FirebaseStorage.getServerVarLoadString("ArcadeRotation")
                      + "temp") / Engine.SCALE, round(this._DN2
                      + 341)
                )
            for index in range(9):
                this._DN3 = this._GenINFO[52][index]
                this._DN = 119 + 271 * (index - 3 * floor(index / 3))
                this._DN2 = 159 + 105 * floor(index / 3)
                  + (this._UIinventory11[23].get_y() / Engine.SCALE - 49)
                this._DummyList = CustomLists.ArcadeShopInfo[floor(this._DN3)]
                if this._GenINFO[53] != -1:
                    graphics.setFont(getFont(496))
                    if this._GenINFO[53] == index:
                        graphics.drawString("q", this._DN + -85, round(this._DN2 + -17))
                    if save.OptionsListAccount[75] >= DungeonCalc("ArcadeCost", this._GenINFO[52][floor(this._GenINFO[53])])
                        and (not isMouseDown() or IsXYmouseWithinBounds(696, 811, 96, 135) != 1 or this._GenINFO[161] >= 1):
                        if save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] == 100:
                            this._DT1 = "肥"
                        else:
                            this._DT1 = "r"
                    else:
                        this._DT1 = "肖"
                    if save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] >= 101:
                        this._DT1 = "肢"
                        graphics.drawString(this._DT1, 695, 94)
                    else:
                        graphics.drawString(this._DT1, 696, 96)
                if this._DN2 < 455:
                    graphics.setFont(getFont(472))
                    this._DN4 = ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], ArcadeUpg_entry, 0, 0)
                    if ArcadeUpg_entry == 101:
                        this._DN4 = 2 * ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], 100, 0, 0)
                    if Companions(27 = Spirit Reindeer) == 1:
                        this._DN4 *= 2
                    graphics.drawString(
                        StringTools.replace(str(this._DummyList[0]), "{", str(NotateNumber(this._DN4, "Smaller"))), this._DN, round(this._DN2
                          + 1)
                    )
                    if this._DN2 + 17 < 455:
                        graphics.setFont(getFont(316))
                        if ArcadeUpg_entry < 101:
                            this._DN4 = ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], ArcadeUpg_entry
                              + 1, 0, 0)
                            if ArcadeUpg_entry == 100:
                                this._DN4 = 2 * ArbitraryCode5Inputs(str(this._DummyList[3]), this._DummyList[1], this._DummyList[2], ArcadeUpg_entry, 0, 0)
                            if Companions(27 = Spirit Reindeer) == 1:
                                this._DN4 *= 2
                            graphics.drawString(
                                "Next_Lv:"
                                + StringTools.replace(str(this._DummyList[5]), "{", str(NotateNumber(this._DN4, "Smaller"))), this._DN, this._DN2
                                  + 19
                            )
                        else:
                            graphics.drawString("temp", this._DN, this._DN2 + 17)
                        if this._DN2 + 43 < 455:
                            if ArcadeUpg_entry < 101:
                                graphics.setFont(getFont(472))
                                this._DT1 = "Cost:temp"
                                  + CommaNotation(DungeonCalc("ArcadeCost", this._DN3))
                                graphics.drawString(this._DT1, this._DN, this._DN2 + 43)
                                if ArcadeUpg_entry == 100:
                                    graphics.drawString(
                                        "期", this._DN
                                        + (4 + graphics.font.getTextWidth(this._DT1)
                                          / Engine.SCALE), this._DN2
                                          + 40
                                    )
                                else:
                                    graphics.drawString(
                                        "$", this._DN
                                        + (3 + graphics.font.getTextWidth(this._DT1)
                                          / Engine.SCALE), this._DN2
                                          + 41
                                    )
                            else:
                                graphics.setFont(getFont(472))
                                this._DT1 = "Super_Status_Achieved!"
                                graphics.drawString(this._DT1, round(this._DN
                                  + -3), this._DN2 + 43)
                            if this._DN2 + 62 < 455:
                                if ArcadeUpg_entry == 101:
                                    graphics.setFont(getFont(675))
                                    this._DT1 = "技"
                                    graphics.drawString(this._DT1, this._DN
                                      - 76, this._DN2 + 62)
                                else:
                                    graphics.setFont(getFont(33))
                                    if ArcadeUpg_entry < 100:
                                        this._DT1 = "LV." + ArcadeUpg_entry
                                    else:
                                        this._DT1 = "MAX"
                                    graphics.drawString(
                                        this._DT1, this._DN
                                        - (36 + graphics.font.getTextWidth(this._DT1)
                                          / Engine.SCALE), this._DN2
                                          + 62
                                    )
            this._GenINFO[161] = round(this._GenINFO[161] - 2)
        elif this._GenINFO[59] != 0:
            this._DN2 = this._UIinventory11[32].get_x() / Engine.SCALE
            if round(this._DN2 + 132) < 700:
                for index2 in range(3):
                    graphics.setFont(getFont(472))
                    this._DT1 = if index2 == 0
                        then "Max_Claim:temp" + round(
                            DungeonStat("Arcade_MaxClaimTime")
                            / max(1, DungeonStat("Arcade_SecPerBall"))
                        ) else if index2 == 1
                        then "Max_Time:temp" + str(timeDisp2(DungeonStat("Arcade_MaxClaimTime"))).split("temp")[0]
                          + "temp" + str(timeDisp2(DungeonStat("Arcade_MaxClaimTime"))).split("temp")[1]
                        else "Time/Ball:temp" + str(TimerDisplay(DungeonStat("Arcade_SecPerBall"))).split("temp")[0]
                          + "temp" + str(TimerDisplay(DungeonStat("Arcade_SecPerBall"))).split("temp")[1]
                    graphics.drawString(this._DT1, round(this._DN2
                      + 132), round(352 + 26 * index2))
            if this._GenINFO[60] != -1 and this._GenINFO[60] < 7:
                for index3 in range(len(CustomLists.ArcadeRewardPossibilities[floor(this._GenINFO[60])])):
                    if round(this._DN2 + (152 + 228 * (index3 - 2 * floor(index3 / 2)))) < 768:
                        graphics.setFont(getFont(492))
                        this._DT1 = "(" + CustomLists.ArcadeRewardPossibilities[floor(this._GenINFO[60])][index3][1]
                          + ")temp"
                        graphics.drawString(this._DT1, round(this._DN2
                          + (152 + 228 * (index3 - 2 * floor(index3 / 2)))), round(200
                          + 22 * floor(index3 / 2)))
                        graphics.setFont(getFont(472))
                        this._DT2 = '"' + CustomLists.ArcadeRewardPossibilities[floor(this._GenINFO[60])][index3][2]
                          + "%"
                        graphics.drawString(
                            this._DT2,
                            round(this._DN2 + (152
                              + getFont(492).getTextWidth(this._DT1)
                              / Engine.SCALE + 228 * (index3
                              - 2 * floor(index3 / 2)))), round(200
                              + 22 * floor(index3 / 2))
                        )
            elif this._GenINFO[60] == -1 and round(this._DN2 + 132) < 700:
                graphics.setFont(getFont(472))
                this._DT2 = "Select_a_Bucket_to_see"
                graphics.drawString(this._DT2, round(this._DN2 + 95), 200)
                this._DT2 = "what_rewards_it_gives"
                graphics.drawString(this._DT2, round(this._DN2 + 323), 200)
```

**Uses:** `ArbitraryCode5Inputs`, `CommaNotation`, `Companions`, `DungeonCalc`, `DungeonStat`, `IsXYmouseWithinBounds`, `NotateNumber`, `TimerDisplay`, `Trigg`, `drawString`, `getTextWidth`, `get_x`, `get_y`, `setFont`, `set_rotation`, `split`, `timeDisp2`  
**Reads:** `ArcUnclaim`, `ArcadeUpg`, `BundlesReceived`, `CurrentMap`, `CustomLists`, `GemsOwned`, `GetPlayersUsernames`, `InventoryOrder`, `InventorySlotsOwned`, `MenuType`, `MenuType2`, `OptionsListAccount`, `PlayerDATABASE`, `TimeAway`  

### _event_3

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MealINFO[*][0]`, `MealINFO[*][2]`, `MealINFO[*][3]`, `MealINFO[*][4]`, `MealINFO[*][5]`, `RandoListo2[9][*]`, `TournyStuff[0][*]`, `TournyStuff[1][*]`

```python
Meals_entry2 = save.Meals[0][floor(this._DN5)]
Ribbon_entry = save.Ribbon[floor(this._GenINFO[136])]
Cooking_entry3 = save.Cooking[floor(this._GenINFO[62])][1]
Cooking_entry2 = save.Cooking[floor(this._GenINFO[62])][10]
entry_entry = floor(Cooking_entry3)
Meals_entry = save.Meals[1][floor(Cooking_entry3)]
if this.wrapper.enabled:
    if save.CurrentMap == 150:
        for i in range(50):
            if this._UIinventory11On[59][i] == 1:
                setYForImage(
                    this._UIinventory11[59][i], this._GenINFO[71][i] + 4
                    * SinTime(1)
                )
        for i in range(10):
            this._DN4 = 9 - i
            this._DN3 = i
            if this._UIinventory11On[77][i] == 1:
                this._UIinventory11[77][i].set_alpha(0)
                for index in range(3):
                    if max(0, save.Meals[3][floor(CookingR("CookingUpgSpiceCostType", this._DN4, index))]) >= CookingR("CookingUpgSpiceCostQty", this._DN4, index):
                        this._UIinventory11[77][floor(this._DN3)].set_alpha(1)
                        break
    setDrawingLayerToSceneLayer()
    if this._GenINFO[62] != -1:
        graphics.translateToScreen()
        graphics.setFont(getFont(544))
        if save.Cooking[floor(this._GenINFO[62])][0] == 0:
            graphics.drawString(
                "p",
                round(this._GenINFO[64][0] - getScreenX()),
                round(this._GenINFO[64][1] - getScreenY())
            )
            if this._GenINFO[81] == 1:
                graphics.drawString(
                    "#",
                    round(this._GenINFO[64][0] + 48 - getScreenX()),
                    round(this._GenINFO[64][1] + -51 - getScreenY())
                )
            graphics.setFont(getFont(33))
            if save.Lv0[10] < round((5 + 5 * floor((this._GenINFO[62] + 97) / 100)) * (this._GenINFO[62] - floor((this._GenINFO[62] + 97) / 100))):
                graphics.setFont(getFont(74))
            if this._GenINFO[81] == 1:
                graphics.drawString(
                    "LV." + round((5 + 5 * floor((this._GenINFO[62] + 97) / 100))
                      * (this._GenINFO[62] - floor((this._GenINFO[62] + 97) / 100)))
                    + "+", round(this._GenINFO[64][0]
                      + 90 - getScreenX()), round(this._GenINFO[64][1]
                      - 41 - getScreenY())
                )
            graphics.setFont(getFont(33))
            i = organizeCoinTXT(CookingR("CookingNewKitchenCoinCost", this._GenINFO[62], 0))
            save.DummyList = i
            for i in range(len(save.DummyList[0])):
                graphics.setFont(getFont(33))
                if not ("á" == save.DummyList[0][i]
                    or "é" == save.DummyList[0][i]
                    or "í" == save.DummyList[0][i]
                    or "ó" == save.DummyList[0][i]):
                    save.DummyList
                graphics.drawString(
                    str(save.DummyList[0][i]),
                    round(
                        this._GenINFO[64][0] - getScreenX() + 27
                        + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                          * (len(save.DummyList[0]) - (i + 1))
                    ),
                    round(this._GenINFO[64][1] - getScreenY() - 23)
                )
                if save.Money < CookingR("CookingNewKitchenCoinCost", this._GenINFO[62], 0):
                    graphics.setFont(getFont(74))
                graphics.drawString(
                    str(save.DummyList[1][i]),
                    round(
                        this._GenINFO[64][0] - getScreenX() + 37
                        + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                          * (len(save.DummyList[0]) - (i + 1))
                    ),
                    round(this._GenINFO[64][1] - getScreenY() - 18 + 12)
                )
        elif this._GenINFO[63] == 0:
            if save.Meals[0][1] == 0
                and save.Meals[0][0] > 0
                and save.Cooking[0][0] == 1
                and save.Cooking[0][1] == 0:
                for index2 in range(5):
                    if save.Meals[0][index2 + 1] != 0:
                        break
                    if index2 == 4:
                        graphics.setFont(getFont(560))
                        graphics.drawString(
                            "X", this._GenINFO[64][0]
                            + (95 + 5 * SinTime(1.25)), this._GenINFO[64][1] + 32
                        )
            graphics.setFont(getFont(544))
            graphics.drawString("q", this._GenINFO[64][0]
              + 34, this._GenINFO[64][1]
              + -53)
            graphics.drawString("r", this._GenINFO[64][0]
              + 244, this._GenINFO[64][1]
              + -45)
            if this._GenINFO[66] > 0:
                graphics.drawString("<", this._GenINFO[64][0]
                  + 160, this._GenINFO[64][1]
                  + 263)
            if this._GenINFO[66] < 3:
                graphics.drawString(">", this._GenINFO[64][0]
                  + 247, this._GenINFO[64][1]
                  + 263)
            graphics.drawString(
                str(save.Number2Letter[floor(24
                  + this._GenINFO[66])]), this._GenINFO[64][0]
                  + 230, this._GenINFO[64][1]
                  + 263
            )
            for i in range(3):
                if max(0, save.Meals[3][floor(CookingR("CookingUpgSpiceCostType", this._GenINFO[62], i))]) >= CookingR("CookingUpgSpiceCostQty", this._GenINFO[62], i):
                    graphics.setFont(getFont(151))
                    graphics.drawString("<", this._GenINFO[64][0]
                      + 346, this._GenINFO[64][1]
                      + -50)
                    break
            graphics.setFont(getFont(544))
        elif this._GenINFO[63] == 1:
            graphics.drawString("s", this._GenINFO[64][0]
              + 69, this._GenINFO[64][1]
              + -36)
            graphics.drawString("r", this._GenINFO[64][0]
              + 244, this._GenINFO[64][1]
              + -45)
            for i in range(3):
                if max(0, save.Meals[3][floor(CookingR("CookingUpgSpiceCostType", this._GenINFO[62], i))]) >= CookingR("CookingUpgSpiceCostQty", this._GenINFO[62], i):
                    graphics.setFont(getFont(151))
                    graphics.drawString("<", this._GenINFO[64][0]
                      + 346, this._GenINFO[64][1]
                      + -50)
                    break
            graphics.setFont(getFont(544))
            if save.Cooking[1][0] != 0:
                graphics.drawString("|", this._GenINFO[64][0]
                  + 92, this._GenINFO[64][1]
                  + 226)
            graphics.setFont(getFont(472))
            graphics.drawString(
                str(CustomLists.MealINFO[entry_entry][0]), this._GenINFO[64][0]
                  + 142, this._GenINFO[64][1]
                  + 63
            )
            graphics.drawString(
                StringTools.replace(str(CustomLists.MealINFO[entry_entry][3]), "{", str(round(100
                  * save.Meals[0][entry_entry]
                  * CustomLists.MealINFO[entry_entry][2])
                  / 100)), this._GenINFO[64][0]
                  + 71, this._GenINFO[64][1]
                  + 147
            )
            graphics.setFont(getFont(75))
            graphics.drawString(
                "*"
                + NotateNumber(save.Meals[2][entry_entry], "Big")
                  + "_owned", this._GenINFO[64][0]
                  + 140, this._GenINFO[64][1]
                  + 81
            )
            this._DL2 = []
            this._Texxto = getFont(75)
            this._DL2.push(274)
            this._DL2.push(1)
            this._DL2.push("")
            this._DL2.push(this._Texxto)
            this._DL3 = linesofText(
                str(CustomLists.MealINFO[entry_entry][4]), this._DL2
            )
            graphics.alpha = 0.7
            for i in range(len(this._DL3)):
                graphics.drawString(str(this._DL3[i]), this._GenINFO[64][0]
                  + 70, this._GenINFO[64][1]
                  + (176 + 15 * i))
            graphics.alpha = 1
            graphics.setFont(getFont(80))
            if CookingR("CookingSPEED", this._GenINFO[62], 0) > 72000 * CookingR("CookingReqToCook", Cooking_entry3, 0):
                this._DT1 = "A/" + NotateNumber(
                    CookingR("CookingReqToCook", Cooking_entry3, 0), "Big"
                )
                if Cooking_entry3 == 23:
                    Reg_ach_add_status(227, 10)
            elif Meals_entry < 10:
                this._DT1 = round(10 * Meals_entry)
                    / 10 + (
                        "/"
                        + NotateNumber(
                            CookingR("CookingReqToCook", Cooking_entry3, 0), "Big"
                        )
                    )
            else:
                this._DT1 = NotateNumber(Meals_entry, "Big")
                  + ("/" + NotateNumber(CookingR("CookingReqToCook", Cooking_entry3, 0), "Big"))
            graphics.drawString(
                this._DT1,
                round(this._GenINFO[64][0]
                  + (243 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), this._GenINFO[64][1]
                  + 112
            )
        elif this._GenINFO[63] == 2:
            if isMouseDown():
                this._GenINFO[132] -= 1
                if this._GenINFO[132] <= 0:
                    this._GenINFO[132] = 4
                    this._TRIGGEREDtext = "q"
                    this._customEvent_Cooking2()
            graphics.drawString("v", this._GenINFO[64][0]
              + 146, this._GenINFO[64][1]
              + -36)
            graphics.setFont(getFont(472))
            graphics.drawString(
                NotateNumber(CookingR("CookingSPEED", this._GenINFO[62], 0), "Big")
                  + "/hr", this._GenINFO[64][0]
                  + 240, this._GenINFO[64][1]
                  + 84
            )
            graphics.drawString(
                NotateNumber(CookingR("CookingFIRE", this._GenINFO[62], 0), "Big")
                  + "/hr", this._GenINFO[64][0]
                  + 264, this._GenINFO[64][1]
                  + 114
            )
            graphics.drawString(
                round(100 * CookingR("CookingLUCK", this._GenINFO[62], 0))
                  / 100 + "x", this._GenINFO[64][0]
                  + 255, this._GenINFO[64][1]
                  + 144
            )
            for i in range(3):
                entry_entry = save.Cooking[floor(this._GenINFO[62])][6 + i]
                this._DN3 = max(
                    0,
                    save.Meals[3][floor(CookingR("CookingUpgSpiceCostType", this._GenINFO[62], i))]
                )
                this._DN4 = CookingR("CookingUpgSpiceCostQty", this._GenINFO[62], i)
                if this._DN3 < this._DN4:
                    graphics.setFont(getFont(74))
                else:
                    graphics.setFont(getFont(151))
                if this._DN3 < 100000 and this._DN4 < 100000:
                    this._DT1 = NotateNumber(floor(this._DN3), "Big")
                      + "]" + NotateNumber(ceil(this._DN4), "Big")
                    if floor(this._DN3) < ceil(this._DN4):
                        graphics.setFont(getFont(74))
                    else:
                        graphics.setFont(getFont(151))
                else:
                    this._DT1 = NotateNumber(this._DN3, "Big")
                      + "]" + NotateNumber(this._DN4, "Big")
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE < 62:
                    graphics.drawString(
                        this._DT1,
                        round(this._GenINFO[64][0]
                          + (104 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2) + 127
                          * i), this._GenINFO[64][1]
                          + 254
                    )
                else:
                    graphics.drawString(NotateNumber(this._DN3, "Big")
                      + "]", round(this._GenINFO[64][0]
                      + 78 + 127 * i), this._GenINFO[64][1]
                      + 243)
                    graphics.drawString(
                        str(NotateNumber(this._DN4, "Big")),
                        round(this._GenINFO[64][0]
                          + (128 - graphics.font.getTextWidth(str(NotateNumber(this._DN4, "Big")))
                          / Engine.SCALE) + 127 * i), this._GenINFO[64][1]
                          + 257
                    )
                graphics.setFont(getFont(544))
                this._DT1 = if this._DN3 >= this._DN4 then str(this._GenINFO[78][i
                  + 3]) else ")"
                graphics.drawString(this._DT1, round(this._GenINFO[64][0]
                  + 101 + 127 * i), this._GenINFO[64][1]
                  + 202)
                if entry_entry > 99.5:
                    if i == 0:
                        this._DT1 = "I"
                        if entry_entry > 299.5:
                            this._DT1 = "K"
                        elif entry_entry > 199.5:
                            this._DT1 = "J"
                    elif i == 1:
                        this._DT1 = "L"
                        if entry_entry > 299.5:
                            this._DT1 = "N"
                        elif entry_entry > 199.5:
                            this._DT1 = "M"
                    else:
                        this._DT1 = "O"
                        if entry_entry > 299.5:
                            this._DT1 = "Q"
                        elif entry_entry > 199.5:
                            this._DT1 = "P"
                    graphics.drawString(this._DT1, round(this._GenINFO[64][0]
                      + 28 + 127 * i), this._GenINFO[64][1]
                      + 200)
            for i in range(3):
                graphics.setFont(getFont(95))
                this._DT1 = str(this._GenINFO[78][i])
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[64][0]
                      + (70 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                      + 127 * i), this._GenINFO[64][1]
                      + 204
                )
                graphics.setFont(getFont(75))
                this._DT1 = "Lv." + save.Cooking[floor(this._GenINFO[62])][6 + floor(i)]
                graphics.drawString(
                    this._DT1,
                    round(this._GenINFO[64][0]
                      + (70 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                      + 127 * i), this._GenINFO[64][1]
                      + 220
                )
        elif this._GenINFO[63] == 3:
            if len(this._GenINFO[69]) == 0:
                graphics.drawString("W", this._GenINFO[64][0]
                  + 34, this._GenINFO[64][1]
                  + -53)
            else:
                graphics.drawString("w", this._GenINFO[64][0]
                  + 34, this._GenINFO[64][1]
                  + -53)
            graphics.drawString("u", this._GenINFO[64][0]
              + 253, this._GenINFO[64][1]
              + -36)
            graphics.setFont(getFont(75))
            this._DN4 = 0
            for index3 in range(len(this._GenINFO[69])):
                if save.Meals[0][floor(this._GenINFO[69][index3])] <= 0:
                    this._DN4 += 1
            if len(this._GenINFO[69]) == 0:
                graphics.drawString("Select_Spices_to_Start_Recipe_", this._GenINFO[64][0]
                  + 124, this._GenINFO[64][1]
                  + 265)
            else:
                graphics.drawString("Possible_New_Recipes:temp"
                  + this._DN4, this._GenINFO[64][0]
                  + 139, this._GenINFO[64][1]
                  + 265)
            if save.Meals[3][0] < 0:
                graphics.setFont(getFont(101))
                graphics.drawString("Z", 2, 2)
            graphics.setFont(getFont(75))
        elif this._GenINFO[63] == 4:
            if CookingR("CookingFireREQlv", this._GenINFO[62], 0) > 0.9:
                this._DT1 = "t"
            else:
                this._DT1 = "F"
            graphics.drawString(this._DT1, this._GenINFO[64][0]
              + 34, this._GenINFO[64][1]
              + -53)
            graphics.drawString("u", this._GenINFO[64][0]
              + 253, this._GenINFO[64][1]
              + -36)
            graphics.setFont(getFont(75))
            this._DN = (
                CookingR("CookingFireREQ", this._GenINFO[62], 0)
                * pow(
                    CookingR("CookingFireREQlvMULTI", 0, 0),
                    CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                ) - Cooking_entry2
            )
                / CookingR("CookingFIRE", this._GenINFO[62], 0) * 3600
            if CookingR("CookingFireREQlv", this._GenINFO[62], 0) < 0.95:
                this._DT1 = if this._DN < 86400
                    then "Recipe_Finished_in:" + TimerDisplay(this._DN)
                    else "Recipe_Finished_in:" + timeDisp2(this._DN)
            else:
                this._DT1 = if this._DN < 86400
                    then "Next_Fire_Level_in:" + TimerDisplay(this._DN)
                    else "Next_Fire_Level_in:" + timeDisp2(this._DN)
            graphics.drawString(
                this._DT1,
                round(this._GenINFO[64][0]
                  + (207 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), this._GenINFO[64][1]
                  + 129
            )
            this._DN4 = 0
            this._DN5 = 1
            for i in range(len(this._GenINFO[69])):
                if save.Meals[0][floor(this._GenINFO[69][len(this._GenINFO[69]) - (1 + i)])] <= 0:
                    this._DN4 += max(0, this._DN5
                      * CookingR("CookingNewRecipeOdds", len(this._GenINFO[69])
                      - (1 + i), this._GenINFO[62]))
                this._DN5 *= 1 - CookingR("CookingNewRecipeOdds", len(this._GenINFO[69])
                  - (1 + i), this._GenINFO[62])
            if this._DN4 > 0.93:
                this._DN5 = 1
                for index4 in range(len(this._GenINFO[69])):
                    if not (save.Meals[0][floor(this._GenINFO[69][len(this._GenINFO[69]) - (1 + index4)])] <= 0):
                        this._DN5 *= CookingR("CookingNewRecipeOdds", len(this._GenINFO[69])
                          - (1 + index4), this._GenINFO[62])
                        break
                    this._DN5 *= max(0, 1 - CookingR("CookingNewRecipeOdds", len(this._GenINFO[69])
                      - (1 + index4), this._GenINFO[62]))
            this._DN4 = min(1, max(0, this._DN4 - this._DN5))
            if CookingR("CookingFireREQlv", this._GenINFO[62], 0) < 1:
                this._DN4 = 0
            this._DT1 = if this._DN4 > 0.999 then "New_Recipe_Chance:_Utmost_Certainty" else if this._DN4 > 0.899 then "New_Recipe_Chance:_Almost_Certain" else if this._DN4 > 0.699 then "New_Recipe_Chance:_Very_Likely" else if this._DN4 > 0.399 then "New_Recipe_Chance:_Likely" else if this._DN4 > 0.199 then "New_Recipe_Chance:_Unlikely" else if this._DN4 > 0.049 then "New_Recipe_Chance:_Very_Unlikely" else if this._DN4 > 0.001 then "New_Recipe_Chance:_Nearly_Impossible" else "New_Recipe_Chance:_Currently_Impossible"
            if CookingR("CookingFireREQlv", this._GenINFO[62], 0) < 0.99:
                this._DT1 = "Fill_the_bar_to_fire_up_the_Kitchen"
            else:
                this._DT1 += "temp(" + round(1000 * this._DN4) / 10 + "%)"
                graphics.alpha = 0.5
                graphics.drawString(
                    "Fire_Level_increases_New_Recipe_Chance",
                    round(this._GenINFO[64][0]
                      + (207 - graphics.font.getTextWidth("Fire_Level_increases_New_Recipe_Chance")
                      / Engine.SCALE / 2)), this._GenINFO[64][1]
                      + 174
                )
            graphics.alpha = 0.7
            graphics.drawString(
                this._DT1,
                round(this._GenINFO[64][0]
                  + (207 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), this._GenINFO[64][1]
                  + 265
            )
            graphics.alpha = 1
            graphics.setFont(getFont(80))
            if Cooking_entry2 < 10:
                this._DT1 = floor(10 * Cooking_entry2)
                    / 10 + (
                        "/"
                        + NotateNumber(
                            CookingR("CookingFireREQ", this._GenINFO[62], 0)
                            * pow(
                                CookingR("CookingFireREQlvMULTI", 0, 0),
                                CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                            ), "Big"
                        )
                    )
            else:
                this._DT1 = NotateNumber(Cooking_entry2, "Big")
                  + ("/" + NotateNumber(CookingR("CookingFireREQ", this._GenINFO[62], 0)
                  * pow(CookingR("CookingFireREQlvMULTI", 0, 0), CookingR("CookingFireREQlv", this._GenINFO[62], 0)), "Big"))
            graphics.drawString(
                this._DT1,
                round(this._GenINFO[64][0]
                  + (206 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), this._GenINFO[64][1]
                  + 157
            )
    if save.MenuType2 == 37 and this._UIinventory11On[60] == 1:
        if Summoning2("isMasteryUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(777))
            this._DT = str(RomanNumeralDisp(round(min(999, save.CookMaster[1][0] + 1)), "衣_"))
            graphics.drawString(
                this._DT,
                round(863 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 35
            )
            getFont(777).set_letterSpacing(-1)
            this._DT = NotateNumber(save.CookMaster[1][1], "Big")
              + ("/" + NotateNumber(Summoning2("ExpReqCook", 0, 0), "Big"))
            graphics.drawString(
                this._DT,
                round(862 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 64
            )
            getFont(777).set_letterSpacing(0)
            AdjustImgInst(
                "width", this._UIinventory11[85][1], -100
                * floor(
                    192
                    * min(
                        1,
                        max(
                            0, 1
                            - save.CookMaster[1][1]
                            / Summoning2("ExpReqCook", 0, 0)
                        )
                    )
                )
            )
            getFont(779).set_letterSpacing(0)
            graphics.setFont(getFont(779))
            this._DT = round(Summoning2("PtsLeftCook_P", 0, 0)) + "橋"
            graphics.drawString(
                this._DT,
                round(863 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 93
            )
            for i in range(6):
                if save.CookMaster[1][0] >= Summoning2("RankREQcook", i, 0):
                    graphics.setFont(getFont(777))
                    this._DT = str(CustomLists.TournyStuff[0][i])
                    graphics.drawString(this._DT, 924, round(125 + 58 * i))
                    this._DT = str(CustomLists.TournyStuff[1][i])
                    graphics.drawString(this._DT, 770, round(139 + 58 * i))
                    graphics.setFont(getFont(259))
                    getFont(259).set_letterSpacing(-1)
                    graphics.drawString(
                        str(CustomLists.RandoListo2[9][i]), 785, round(119 + 58 * i)
                    )
                    this._DT = "接" + round(save.CookMaster[2][i])
                    graphics.drawString(
                        this._DT,
                        round(909 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE), round(119
                          + 58 * i)
                    )
                    getFont(259).set_letterSpacing(0)
                    graphics.setFont(getFont(352))
                    this._DL2 = []
                    this._Texxto = getFont(352)
                    this._DL2.push(124)
                    this._DL2.push(1)
                    this._DL2.push("")
                    this._DL2.push(this._Texxto)
                    this._DT = str("&/hr_@_EXP_boost_via_Ladle EXP_boost_via_account_Cooking_LV EXP_boost_via_Divorce_Cake_Level Boosts_your_daily_Ribbon_gains EXP_boost_via_total_Ribbon_Ranks EXP_boost_via_Mastery_Rank".split(" ")[i])
                    this._DT = StringTools.replace(
                        this._DT, "&",
                        str(NotateNumber(Summoning2("ExpRateCook", 0, 0), "Big"))
                    )
                    this._DL3 = linesofText(this._DT, this._DL2)
                    this._DN4 = i
                    for index5 in range(len(this._DL3)):
                        graphics.drawString(
                            str(this._DL3[index5]),
                            round(860 - graphics.font.getTextWidth(str(this._DL3[index5]))
                              / Engine.SCALE / 2), round(15
                              * index5 + 58 * this._DN4
                              + 139)
                        )
                else:
                    graphics.setFont(getFont(777))
                    graphics.drawString(
                        "衡",
                        round(863 - graphics.font.getTextWidth("衡")
                          / Engine.SCALE / 2), round(122
                          + 58 * i)
                    )
                    this._DT = str(RomanNumeralDisp(round(Summoning2("RankREQcook", i, 0)
                      + 1), "衣__"))
                    graphics.drawString(
                        this._DT,
                        round(863 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(141
                          + 58 * i)
                    )
            graphics.setFont(getFont(777))
            graphics.drawString("美", 274, 24)
            graphics.drawString("美", 598, 24)
            if save.CookMaster[1][2] == 0:
                graphics.drawString("缶", 274, 24)
            else:
                graphics.drawString("繰", 274, 24)
            if IsXYmouseWithinBounds(277, 358, 18, 58) == 1
                and save.CookMaster[1][2] == 0:
                if getMouseX() < 318:
                    graphics.drawString("筒", 286, 25)
                else:
                    graphics.drawString("筒", 318, 25)
            graphics.setFont(getFont(222))
            this._DT = round(Summoning2("PtsLeftCook_Y", 0, 0)) + "橋"
            graphics.drawString(
                this._DT,
                round(640 - graphics.font.getTextWidth(this._DT) / Engine.SCALE / 2), 31
            )
            if round(Summoning2("PtsLeftCook_P", 0, 0)) < 1:
                for index6 in range(6):
                    if save.CookMaster[1][0] >= Summoning2("RankREQcook", index6, 0):
                        graphics.setFont(getFont(777))
                        graphics.drawString("耐", 924, round(125 + 58 * index6))
        if Summoning("RibbonShelfUnlocked", 0, 0) == 1:
            graphics.setFont(getFont(650))
            graphics.drawString("肋", 22, 434)
            if this._GenINFO[135] == 1:
                graphics.drawString("肉", 22, 434)
            if this._GenINFO[136] == -1:
                graphics.drawString("肖", 9, 359)
            else:
                graphics.setFont(getFont(650))
                if this._GenINFO[136] == -1:
                    graphics.setFont(getFont(109))
                    this._DT = "Select_any_ribbon_to_see"
                    graphics.drawString(
                        this._DT,
                        round(95 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 377
                    )
                    this._DT = "the_bonus_it_provides"
                    graphics.drawString(
                        this._DT,
                        round(95 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), 393
                    )
                else:
                    graphics.setFont(getFont(109))
                    if Ribbon_entry == 0:
                        this._DT = "There_is_no_ribbon_here..."
                        graphics.drawString(
                            this._DT,
                            round(95 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), 360
                        )
                    else:
                        this._DT = "This_Rank_" + Ribbon_entry + "_Ribbon_multiplies"
                        graphics.drawString(
                            this._DT,
                            round(95 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), 360
                        )
                        this._DT = "a_meal's_bonus_by:"
                        graphics.drawString(
                            this._DT,
                            round(95 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), 376
                        )
                        graphics.setFont(getFont(319))
                        if Ribbon_entry >= 20:
                            graphics.setFont(getFont(564))
                        elif Ribbon_entry >= 15:
                            graphics.setFont(getFont(324))
                        elif Ribbon_entry >= 10:
                            graphics.setFont(getFont(323))
                        elif Ribbon_entry >= 5:
                            graphics.setFont(getFont(322))
                        this._DT = str(NotateNumber(Summoning("RibbonBonus", Ribbon_entry, 0), "MultiplierInfo"))
                        graphics.drawString(
                            this._DT,
                            round(95 - graphics.font.getTextWidth(this._DT)
                              / Engine.SCALE / 2), 400
                        )
            if this._GenINFO[135] == 1:
                for i in range(28): # walks save.Ribbon[0..27]
                    this._DN = round(save.Ribbon[i])
                    if this._DN >= 1:
                        graphics.setFont(fontorealz("RibbonTierz", this._DN))
                        fontorealz("RibbonTierz", this._DN).set_letterSpacing(-1)
                        graphics.drawString(
                            str(this._DN),
                            round(46 * round(i - 4 * floor(i / 4))
                              - graphics.font.getTextWidth(str(this._DN))
                              / Engine.SCALE + 45), round(67
                              + 44 * floor(i / 4))
                        )
                        fontorealz("RibbonTierz", this._DN).set_letterSpacing(0)
                for i in range(6):
                    this._DN = round(save.Ribbon[round(28 + (i + this._GenINFO[74]))])
                    if this._DN >= 1:
                        graphics.setFont(fontorealz("RibbonTierz", this._DN))
                        fontorealz("RibbonTierz", this._DN).set_letterSpacing(-1)
                        graphics.drawString(
                            str(this._DN),
                            round(0 * round(i - 4 * floor(i / 4))
                              - graphics.font.getTextWidth(str(this._DN))
                              / Engine.SCALE + 318), round(81
                              + 68 * floor(i))
                        )
                        fontorealz("RibbonTierz", this._DN).set_letterSpacing(0)
        for i in range(6):
            this._DN5 = round(this._GenINFO[74] + i)
            if Meals_entry2 > 0:
                if Summoning("RibbonShelfUnlocked", 0, 0) == 1:
                    if save.CookMaster[0][floor(this._DN5)] >= 1:
                        graphics.setFont(getFont(324))
                        this._DT1 = "钥_" + save.CookMaster[0][floor(this._DN5)]
                        graphics.drawString(
                            this._DT1,
                            round(568 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE), 75 + 68
                              * i
                        )
                        graphics.setFont(getFont(223))
                        this._DT1 = StringTools.replace(
                            NotateNumber(
                                Summoning2("BonusMultiCook", this._DN5, 0), "MultiplierInfo"
                            ) + "x", "#", ""
                        )
                        graphics.drawString(
                            this._DT1,
                            round(568 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE), 103 + 68
                              * i
                        )
                    graphics.setFont(getFont(777))
                    if Summoning2("PtsLeftCook_Y", 0, 0) >= 1
                        and (not isMouseDown() or IsXYmouseWithinBounds(664, 695, 63 + 68 * i, 102 + 68 * i) != 1):
                        graphics.drawString("者", 667, round(68 + 68 * i))
                    else:
                        graphics.drawString("音", 667, round(68 + 68 * i))
                graphics.setFont(getFont(472))
                this._DT1 = CustomLists.MealINFO[floor(this._DN5)][0]
                  + "temp(Lv." + Meals_entry2 + ")"
                graphics.drawString(this._DT1, 327, 74 + 68 * i)
                this._DN = CookingR("CookingMealBonusMultioo", 0, 0)
                    * Summoning2("BonusMultiCook", this._DN5, 0)
                    * Summoning(
                        "RibbonBonus",
                        save.Ribbon[round(28 + (this._GenINFO[74] + i))], 0
                    ) * Meals_entry2
                    * CustomLists.MealINFO[floor(this._DN5)][2]
                if "PxLine" == CustomLists.MealINFO[floor(this._DN5)][5]:
                    this._DN = Meals_entry2 * CustomLists.MealINFO[floor(this._DN5)][2]
                graphics.setFont(getFont(75))
                this._DT1 = if this._DN < 10000000
                    then StringTools.replace(
                        StringTools.replace(
                            str(CustomLists.MealINFO[floor(this._DN5)][3]), "{",
                            str(CommaNotation(this._DN))
                        ), "+", "{"
                    )
                    else StringTools.replace(
                        StringTools.replace(
                            str(CustomLists.MealINFO[floor(this._DN5)][3]), "{",
                            str(NotateNumber(this._DN, "Big"))
                        ), "+", "{"
                    )
                graphics.drawString(this._DT1, 327, 103 + 68 * i)
                this._DN = save.Meals[2][floor(this._DN5)]
                this._DN2 = CookingR("CookingMenuMealCosts", this._DN5, 0)
                if this._DN >= this._DN2:
                    graphics.setFont(getFont(316))
                else:
                    graphics.setFont(getFont(315))
                this._DT1 = if this._DN < 100000 and this._DN2 < 100000
                    then NotateNumber(floor(this._DN), "Big")
                      + ("/" + NotateNumber(ceil(this._DN2), "Big"))
                    else NotateNumber(this._DN, "TinyE")
                      + ("/" + NotateNumber(this._DN2, "TinyE"))
                if Meals_entry2 >= CookingR("CookingMealMaxLVlol", 0, 0):
                    graphics.setFont(getFont(223))
                    this._DT1 = "MAX_LEVEL"
                graphics.drawString(
                    this._DT1,
                    round(639 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 25) / 2
                      + 25), 107 + 68 * i
                )
                setXForImage(
                    this._UIinventory11[63][i],
                    round(639 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 25) / 2
                      - 11)
                )
                graphics.setFont(getFont(544))
                if this._DN >= this._DN2
                    and Meals_entry2 < CookingR("CookingMealMaxLVlol", 0, 0)
                    and (not isMouseDown() or IsXYmouseWithinBounds(round(598 - 18 * Summoning2("isMasteryUnlocked", 0, 0)), round(674 - 18 * Summoning2("isMasteryUnlocked", 0, 0)), 63 + 68 * i, 102 + 68 * i) != 1):
                    this._DT1 = "H"
                else:
                    this._DT1 = "G"
                graphics.drawString(
                    this._DT1,
                    round(606 - 18 * Summoning2("isMasteryUnlocked", 0, 0)), 68 + 68 * i
                )
        if Summoning2("isMasteryUnlocked", 0, 0) == 1:
            for index7 in range(6):
                if save.CookMaster[1][0] >= Summoning2("RankREQcook", index7, 0)
                    and IsXYmouseWithinBounds(762, 960, 116 + 58 * index7, 167 + 58 * index7) == 1:
                    graphics.setFont(getFont(777))
                    graphics.drawString("負", 768, round(108 + 58 * index7))
                    graphics.drawString("筒", 769, round(138 + 58 * index7))
                    graphics.drawString("섬", 434, round(70 + 39 * index7))
                    graphics.setFont(getFont(352))
                    this._DL2 = []
                    this._Texxto = getFont(352)
                    this._DL2.push(290)
                    this._DL2.push(1)
                    this._DL2.push("")
                    this._DL2.push(this._Texxto)
                    this._DT1 = str("Boosts_your_Cooking_Mastery_EXP_gains_by_+{%_per_POW_10_Ladles_you've_ever_used,_which_is_currently_$_ladles_used._@___@_Total_Bonus:+^%_EXP_gains_@___@_Based_on_all_your_upgrades,_your_total_Cooking_Mastery_EXP_rate_is_&/hr._It's_also_shown_there_on_the_right,_see_it? Boosts_your_Cooking_Mastery_EXP_gains_by_+{%_per_Cooking_LV_of_your_entire_Account_above_1000,_which_is_currently_LV_$._@___@_Keep_in_mind_each_of_these_upgrades_is_multiplicative._@___@_Total_Bonus:+^%_EXP_gains Boosts_your_Cooking_Mastery_EXP_gains_by_+{%_per_level_of_your_Divorce_Cake_meal_above_Lv.75._@_So_yea,_you_need_at_least_Lv_76_Divorce_Cake..._yours_is_Lv_$temp@__@___@_Total_Bonus:+^%_EXP_gains When_gaining_daily_ribbons,_there's_an_extra_+$%_chance_they_are_+1_rank_higher_than_they_otherwise_would've_been._@___@_As_normal_in_IdleOn,_150%_here_would_mean_you're_guaranteed_+1_Rank_and_have_a_50%_chance_at_+2_Ranks. Boosts_your_Cooking_Mastery_EXP_gains_by_+{%_per_total_Rank_of_all_your_Ribbons_across_all_meals,_which_is_currently_$._@___@_Total_Bonus:+^%_EXP_gains Boosts_your_Cooking_Mastery_EXP_gains_by_+{%_per_Cooking_Mastery_Rank_you_are._@___@_You're_currently_Rank_$temp@___@_Total_Bonus:+^%_Exp_gains".split(" ")[index7])
                    this._DT1 = StringTools.replace(this._DT1, "{", str(round(Summoning2("BonusAmountcook", index7, 0))))
                    this._DT1 = StringTools.replace(
                        this._DT1, "^",
                        str(CommaNotation(Summoning2("BonusAmountcook", index7, 99)))
                    )
                    if index7 == 0:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(save.CookMaster[1][3], "Big"))
                        )
                        this._DT1 = StringTools.replace(
                            this._DT1, "&",
                            str(NotateNumber(Summoning2("ExpRateCook", 0, 0), "Big"))
                        )
                    elif index7 == 1:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(round(cache.DNSM.CkMst_AcLvT)))
                    elif index7 == 2:
                        this._DT1 = StringTools.replace(this._DT1, "$", str(round(save.Meals[0][73])))
                    elif index7 == 3:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(Summoning2("BonusAmountcook", index7, 99), "Small"))
                        )
                    elif index7 == 4:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(cache.DNSM.CkMst_RbLvT, "Big"))
                        )
                    elif index7 == 5:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(save.CookMaster[1][0] + 1, "Big"))
                        )
                    this._DT1 = StringTools.replace(this._DT1, "+", "{")
                    this._DL3 = linesofText(this._DT1, this._DL2)
                    this._DN4 = index7
                    for index8 in range(len(this._DL3)):
                        graphics.drawString(
                            str(this._DL3[index8]),
                            round(596 - graphics.font.getTextWidth(str(this._DL3[index8]))
                              / Engine.SCALE / 2), round(15
                              * index8 + 39 * this._DN4
                              + 117)
                        )
                    graphics.setFont(getFont(259))
                    this._DT = CustomLists.RandoListo2[9][index7]
                      + ("__接" + round(save.CookMaster[2][index7]))
                    graphics.drawString(
                        this._DT,
                        round(596 - graphics.font.getTextWidth(this._DT)
                          / Engine.SCALE / 2), round(84
                          + round(39 * index7))
                    )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `CookingR`, `IsXYmouseWithinBounds`, `NotateNumber`, `Reg_ach_add_status`, `RomanNumeralDisp`, `SinTime`, `Summoning`, `Summoning2`, `TimerDisplay`, `_customEvent_Cooking2`, `drawString`, `fontorealz`, `getTextWidth`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`, `timeDisp2`, `translateToScreen`  
**Reads:** `CookMaster`, `Cooking`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyList`, `Lv0`, `Meals`, `MenuType2`, `Money`, `Number2Letter`, `Ribbon`  

### _event_5

**Tables:** `MealINFO`, `RANDOlist[63][*]`

```python
if this.wrapper.enabled:
    save.BlockMovement
    RunCodeOfType("AllowUI")
    save.OptionsList
    if save.BlockMovement == 0
        and "yes" == str(RunCodeOfType("AllowUI"))
        and save.OptionsList[18] == 0:
        if save.MenuType == 0 and save.MenuType2 == 37:
            if this._GenINFO[76] == 0:
                if IsXYmouseWithinBounds(705, 755, 8, 54) != 1
                    and IsXYmouseWithinBounds(202, 777, 0, 540) != 0
                    or Summoning("RibbonShelfUnlocked", 0, 0) == 1
                    and IsXYmouseWithinBounds(0, 202, 0, 540) == 1
                    or Summoning2("isMasteryUnlocked", 0, 0) == 1
                    and IsXYmouseWithinBounds(764, 960, 0, 540) == 1:
                    if IsXYmouseWithinBounds(245, 314, 54, 452) == 1:
                        this._DN = floor((getMouseY() - 54) / 68)
                        if this._GenINFO[134] != -1:
                            if round(save.Ribbon[floor(this._GenINFO[134])]) > save.Ribbon[round(28 + (this._DN + this._GenINFO[74]))]
                                and round(save.Ribbon[floor(this._GenINFO[134])]) < round(CookingR("RibbonsMaxLV", 0, 0) + 1):
                                save.Ribbon[round(28
                                  + (this._DN + this._GenINFO[74]))] = round(save.Ribbon[floor(this._GenINFO[134])])
                                save.Ribbon[floor(this._GenINFO[134])] = 0
                                this._TRIGGEREDtext = "r"
                                this._customEvent_Cooking2()
                            if round(save.Ribbon[floor(this._GenINFO[134])]) == save.Ribbon[round(28 + (this._DN + this._GenINFO[74]))]
                                and round(save.Ribbon[floor(this._GenINFO[134])]) < CookingR("RibbonsMaxLV", 0, 0):
                                if randomFloat() < Holes("GambitBonuses", 6, 0) / 100
                                    and save.Ribbon[floor(this._GenINFO[134])] < 20:
                                    save.Ribbon[round(28
                                      + (this._DN + this._GenINFO[74]))] = round(min(round(CookingR("RibbonsMaxLV", 0, 0)
                                      - 1), save.Ribbon[floor(this._GenINFO[134])]
                                      + 1))
                                save.Ribbon[round(28
                                  + (this._DN + this._GenINFO[74]))] = round(save.Ribbon[round(28
                                  + (this._DN + this._GenINFO[74]))]
                                  + 1)
                                save.Ribbon[floor(this._GenINFO[134])] = 0
                                this._TRIGGEREDtext = "r"
                                this._customEvent_Cooking2()
                            save.DummyNumber = TalentCalc(-6)
                            this._TRIGGEREDtext = "j"
                            this._customEvent_CookingThing()
                            SaveGamee()
                        if this._GenINFO[135] == 1:
                            this._GenINFO[136] = round(28
                              + (this._DN + this._GenINFO[74]))
                    elif IsXYmouseWithinBounds(5, 184, 43, 346) == 1:
                        this._DN = round(
                            floor((getMouseX() - 5) / 46) + 4
                            * floor((getMouseY() - 43) / 44)
                        )
                        if this._GenINFO[134] != -1:
                            if save.Ribbon[floor(this._GenINFO[134])] == save.Ribbon[floor(this._DN)]
                                and this._GenINFO[134] != this._DN
                                and round(save.Ribbon[floor(this._GenINFO[134])]) < CookingR("RibbonsMaxLV", 0, 0):
                                if randomFloat() < Holes("GambitBonuses", 6, 0) / 100
                                    and save.Ribbon[floor(this._DN)] < 20:
                                    save.Ribbon[floor(this._DN)] = round(min(round(CookingR("RibbonsMaxLV", 0, 0)
                                      - 1), save.Ribbon[floor(this._DN)]
                                      + 1))
                                save.Ribbon[floor(this._DN)] = round(save.Ribbon[floor(this._DN)]
                                  + 1)
                                save.Ribbon[floor(this._GenINFO[134])] = 0
                                this._TRIGGEREDtext = "r"
                                this._customEvent_Cooking2()
                                SaveGamee()
                            else:
                                this._DN3 = save.Ribbon[floor(this._DN)]
                                save.Ribbon[floor(this._DN)] = save.Ribbon[floor(this._GenINFO[134])]
                                save.Ribbon[floor(this._GenINFO[134])] = this._DN3
                            this._TRIGGEREDtext = "j"
                            this._customEvent_CookingThing()
                        if this._GenINFO[135] == 1:
                            this._GenINFO[136] = round(this._DN)
                    elif Summoning("RibbonShelfUnlocked", 0, 0) == 1
                        and IsXYmouseWithinBounds(13, 175, 427, 460) == 1:
                        if this._GenINFO[135] == 0:
                            this._GenINFO[135] = 1
                        else:
                            this._GenINFO[135] = 0
                            this._GenINFO[136] = -1
                    else:
                        if Summoning2("isMasteryUnlocked", 0, 0) == 1:
                            if IsXYmouseWithinBounds(277, 358, 18, 58) == 1
                                and save.CookMaster[1][2] == 0:
                                if getMouseX() < 318:
                                    for index in range(len(save.CookMaster[0])):
                                        save.CookMaster[0][index] = 0
                                else:
                                    for index2 in range(len(save.CookMaster[2])):
                                        save.CookMaster[2][index2] = 0
                                save.CookMaster[1][2] = 1
                            for t in range(6):
                                if Summoning2("PtsLeftCook_Y", 0, 0) >= 1
                                    and IsXYmouseWithinBounds(664, 695, 63 + 68 * t, 102 + 68 * t) == 1:
                                    this._DN5 = round(this._GenINFO[74] + t)
                                    save.CookMaster[0][floor(this._DN5)] = round(save.CookMaster[0][floor(this._DN5)]
                                      + 1)
                            for t in range(6):
                                if Summoning2("PtsLeftCook_P", 0, 0) >= 1
                                    and IsXYmouseWithinBounds(818, 960, 117 + 58 * t, 167 + 58 * t) == 1
                                    and save.CookMaster[1][0] >= Summoning2("RankREQcook", t, 0):
                                    save.CookMaster[2][t] = round(save.CookMaster[2][t]
                                      + 1)
                                    save.DummyNumber = TalentCalc(-6)
                        i = 0
                        while i < 6:
                            t = i++
                            if IsXYmouseWithinBounds(598 - 18 * Summoning2("isMasteryUnlocked", 0, 0), 674 - 18 * Summoning2("isMasteryUnlocked", 0, 0), 63 + 68 * t, 102 + 68 * t) == 1:
                                this._DN5 = round(this._GenINFO[74] + t)
                                if save.Meals[2][floor(this._DN5)] >= CookingR("CookingMenuMealCosts", this._DN5, 0)
                                    and save.Meals[0][floor(this._DN5)] < CookingR("CookingMealMaxLVlol", 0, 0):
                                    save.Meals[2][floor(this._DN5)] -= CookingR("CookingMenuMealCosts", this._DN5, 0)
                                    save.Meals[0][floor(this._DN5)] += 1
                                    save.OptionsListAccount[193 = Bosses killed for Food Lust] = 0
                                    this._TRIGGEREDtext = "j"
                                    this._customEvent_CookingThing()
                                    save.DummyNumber = TalentCalc(-6)
                                    if save.QuestComplete.Oinkin1 == 0:
                                        save.QuestStatus.Oinkin1[0] = 0
                                        for index3 in range(10):
                                            if save.Meals[0][index3] >= 2:
                                                save.QuestStatus.Oinkin1[0] += 1
                                    if save.Meals[0][floor(this._DN5)] >= 22:
                                        Reg_ach_add_status(233, 2)
                                    elif save.Meals[0][floor(this._DN5)] >= 16:
                                        Reg_ach_add_status(232, 2)
                                    elif save.Meals[0][floor(this._DN5)] >= 11:
                                        Reg_ach_add_status(231, 2)
                                    if this._DN5 == CustomLists.RANDOlist[63][floor(save.Tasks[1][3][1])]:
                                        TaskProgress(
                                            3, 1, "total",
                                            save.Meals[0][floor(this._DN5)]
                                        )
                                break
                else:
                    save.MenuType2 = 0
            if this._UIinventory11On[76][35] == 1:
                removeImage(this._UIinventory11[76][35])
                this._UIinventory11On[76][35] = 0
            if this._GenINFO[134] != -1:
                this._GenINFO[136] = -1
            this._GenINFO[134] = -1
            this._GenINFO[76] = 0
        if save.CurrentMap == 150
            and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
            and (save.MenuType2 == 0 or save.MenuType2 == 36):
            if this._GenINFO[62] == -1:
                for index4 in range(10):
                    if IsXYmouseWithinBounds(407 + 138 * (index4 - 5 * floor(index4 / 5)) - getScreenX(), 513 + 138 * (index4 - 5 * floor(index4 / 5)) - getScreenX(), 345 + 164 * floor(index4 / 5) - getScreenY(), 410 + 164 * floor(index4 / 5) - getScreenY()) == 1:
                        UnlockHint(3, 1)
                        save.BlockMovement = 1
                        this._GenINFO[62] = 9 - index4
                        if save.Cooking[floor(this._GenINFO[62])][0] == 0:
                            this._GenINFO[63] = -1
                        elif save.Cooking[floor(this._GenINFO[62])][0] == 1:
                            this._GenINFO[63] = 0
                        elif save.Cooking[floor(this._GenINFO[62])][0] == 2:
                            this._GenINFO[63] = 1
                        elif save.Cooking[floor(this._GenINFO[62])][0] == 3:
                            this._GenINFO[63] = 4
                        else:
                            this._GenINFO[63] = 0
            else:
                save.BlockMovement = 1
                if save.Cooking[floor(this._GenINFO[62])][0] == 0:
                    if IsXYmouseWithinBounds(this._GenINFO[64][0] - getScreenX(), this._GenINFO[64][0] - getScreenX() + 175, this._GenINFO[64][1] - getScreenY(), this._GenINFO[64][1] - getScreenY() + 52) == 1
                        and save.Money >= CookingR("CookingNewKitchenCoinCost", this._GenINFO[62], 0)
                        and (this._GenINFO[81] == 0 or save.Lv0[10] >= round((5 + 5 * floor((this._GenINFO[62] + 97) / 100)) * (this._GenINFO[62] - floor((this._GenINFO[62] + 97) / 100)))):
                        save.Money -= CookingR("CookingNewKitchenCoinCost", this._GenINFO[62], 0)
                        save.Cooking[floor(this._GenINFO[62])][0] = 1
                    this._GenINFO[62] = -1
                elif this._GenINFO[63] == 3
                    and IsXYmouseWithinBounds(round(this._GenINFO[64][0] + -201 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), 196 + round(this._GenINFO[64][0] + -210 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), this._GenINFO[64][1] + -5, this._GenINFO[64][1] + -5 + 275) == 1
                    or IsXYmouseWithinBounds(this._GenINFO[64][0], this._GenINFO[64][0] + 437, this._GenINFO[64][1] + -65, this._GenINFO[64][1] + 300) == 1:
                    if this._GenINFO[63] == 0:
                        if IsXYmouseWithinBounds(this._GenINFO[64][0] + 34, this._GenINFO[64][0] + 182, this._GenINFO[64][1] + -53, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 3
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 244, this._GenINFO[64][0] + 370, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 2
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 29, this._GenINFO[64][0] + 393, this._GenINFO[64][1] + 16, this._GenINFO[64][1] + 247) == 1:
                            if floor((getMouseX() - (this._GenINFO[64][0] + 29)) / 73) + 5 * floor((getMouseY() - (this._GenINFO[64][1] + 16)) / 60) + 20 * this._GenINFO[66] < len(CustomLists.MealINFO)
                                and save.Meals[0][floor(floor((getMouseX() - (this._GenINFO[64][0] + 29)) / 73) + 5 * floor((getMouseY() - (this._GenINFO[64][1] + 16)) / 60) + 20 * this._GenINFO[66])] > 0:
                                this._GenINFO[63] = 1
                                save.Cooking[floor(this._GenINFO[62])][0] = 2
                                save.Cooking[floor(this._GenINFO[62])][1] = floor((getMouseX()
                                  - (this._GenINFO[64][0] + 29))
                                  / 73) + 5
                                    * floor((getMouseY() - (this._GenINFO[64][1] + 16))
                                      / 60) + 20 * this._GenINFO[66]
                                this._TRIGGEREDtext = "gl"
                                this._customEvent_CookingThing()
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 153, this._GenINFO[64][0] + 275, this._GenINFO[64][1] + 250, this._GenINFO[64][1] + 284) == 1:
                            if getMouseX() < this._GenINFO[64][0] + 210:
                                this._GenINFO[66] = max(0, this._GenINFO[66] - 1)
                            else:
                                this._GenINFO[66] = min(3, this._GenINFO[66] + 1)
                    elif this._GenINFO[63] == 1:
                        if IsXYmouseWithinBounds(this._GenINFO[64][0] + 70, this._GenINFO[64][0] + 195, this._GenINFO[64][1] + -45, this._GenINFO[64][1]) == 1:
                            this._GenINFO[63] = 0
                            this._TRIGGEREDtext = "g"
                            this._customEvent_CookingThing()
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 244, this._GenINFO[64][0] + 370, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 2
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 100, this._GenINFO[64][0] + 315, this._GenINFO[64][1] + 230, this._GenINFO[64][1] + 275) == 1:
                            for index5 in range(len(save.Cooking)):
                                if save.Cooking[index5][0] == 1
                                    or save.Cooking[index5][0] == 2:
                                    save.Cooking[index5][0] = 2
                                    save.Cooking[index5][1] = save.Cooking[floor(this._GenINFO[62])][1]
                            this._TRIGGEREDtext = "gl"
                            this._customEvent_CookingThing()
                    elif this._GenINFO[63] == 2:
                        if IsXYmouseWithinBounds(this._GenINFO[64][0] + 148, this._GenINFO[64][0] + 258, this._GenINFO[64][1] + -45, this._GenINFO[64][1]) == 1:
                            this._GenINFO[63] = 0
                        else:
                            this._TRIGGEREDtext = "q"
                            this._customEvent_Cooking2()
                            this._GenINFO[132] = 20
                    elif this._GenINFO[63] == 3:
                        if IsXYmouseWithinBounds(this._GenINFO[64][0] + 34, this._GenINFO[64][0] + 182, this._GenINFO[64][1] + -53, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 4
                            save.Cooking[floor(this._GenINFO[62])][0] = 3
                            save.Cooking[floor(this._GenINFO[62])][10] = 0
                            this._TRIGGEREDtext = "g"
                            this._customEvent_CookingThing()
                            if save.QuestComplete.Gobo4 == 0:
                                save.QuestStatus.Gobo4[0] += 1
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 244, this._GenINFO[64][0] + 370, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 0
                            save.Cooking[floor(this._GenINFO[62])][0] = 1
                            save.Cooking[floor(this._GenINFO[62])][10] = 0
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 370, this._GenINFO[64][0] + 430, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            save.MenuType2 = 0
                        elif IsXYmouseWithinBounds(round(this._GenINFO[64][0] + -201 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), 196 + round(this._GenINFO[64][0] + -210 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))), this._GenINFO[64][1] + -5, this._GenINFO[64][1] + -5 + 275) == 1:
                            this._DN = max(
                                0,
                                min(
                                    round(len(save.Meals[3]) - 1),
                                    floor((getMouseX()
                                      - round(this._GenINFO[64][0]
                                      + -199 + 628 * max(0, 1 - floor(this._GenINFO[64][0] / 280))))
                                      / 38) + 5
                                    * floor((getMouseY() - (this._GenINFO[64][1] + 13))
                                      / 41)
                                )
                            )
                            if save.Meals[3][floor(this._DN)] >= 0:
                                for index6 in range(4):
                                    if save.Cooking[floor(this._GenINFO[62])][2 + index6] == -1
                                        and save.Cooking[floor(this._GenINFO[62])][2] != this._DN
                                        and save.Cooking[floor(this._GenINFO[62])][3] != this._DN
                                        and save.Cooking[floor(this._GenINFO[62])][4] != this._DN
                                        and save.Cooking[floor(this._GenINFO[62])][5] != this._DN:
                                        save.Cooking[floor(this._GenINFO[62])][2
                                          + index6] = this._DN
                                        this._TRIGGEREDtext = "ae"
                                        this._customEvent_CookingThing()
                                        break
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 21, this._GenINFO[64][0] + 394, this._GenINFO[64][1] + 17, this._GenINFO[64][1] + 204) == 1:
                            this._DN = floor((getMouseX() - (this._GenINFO[64][0] + 21))
                              / 187) + 2
                                * floor((getMouseY() - (this._GenINFO[64][1] + 17))
                                  / 94)
                            save.Cooking[floor(this._GenINFO[62])][floor(2
                              + this._DN)] = -1
                            this._TRIGGEREDtext = "ae"
                            this._customEvent_CookingThing()
                    elif this._GenINFO[63] == 4:
                        if IsXYmouseWithinBounds(this._GenINFO[64][0] + 34, this._GenINFO[64][0] + 182, this._GenINFO[64][1] + -53, this._GenINFO[64][1] + 3) == 1:
                            this._TRIGGEREDtext = "z"
                            this._customEvent_CookingThing()
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 244, this._GenINFO[64][0] + 355, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            this._GenINFO[63] = 0
                            save.Cooking[floor(this._GenINFO[62])][0] = 1
                            save.Cooking[floor(this._GenINFO[62])][10] = 0
                            this._TRIGGEREDtext = "g"
                            this._customEvent_CookingThing()
                        elif IsXYmouseWithinBounds(this._GenINFO[64][0] + 370, this._GenINFO[64][0] + 430, this._GenINFO[64][1] + -45, this._GenINFO[64][1] + 3) == 1:
                            save.MenuType2 = 0
                else:
                    this._GenINFO[62] = -1
```

**Uses:** `CookingR`, `Holes`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `RunCodeOfType`, `SaveGamee`, `Summoning`, `Summoning2`, `TalentCalc`, `TaskProgress`, `UnlockHint`, `_customEvent_Cooking2`, `_customEvent_CookingThing`  
**Reads:** `AttackSelected`, `BlockMovement`, `CookMaster`, `Cooking`, `CurrentMap`, `CustomLists`, `DummyNumber`, `Lv0`, `Meals`, `MenuType`, `MenuType2`, `Money`, `OptionsList`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `Ribbon`, `Tasks`  

### _event_AchievementDrawing

**Inputs:** `graphics`, `i`, `n`

**Tables:** `RegAchieves[*][0]`

```python
if this.wrapper.enabled and this._GenINFO[1] != -1:
    if this._GenINFO[1] != this._GenINFO[2]:
        this._AchieveY = -80
        if this._UIinventory11On[0] == 1:
            removeImage(this._UIinventory11[0])
        this._UIinventory11[0] = addImgInst("TaskAch"
          + save.Number2Letter[round(floor(this._GenINFO[1] / 70) + 27)]
          + round(this._GenINFO[1] - 70 * floor(this._GenINFO[1] / 70) + 1)
          + ".png")
        attachImageToActor(
            this._UIinventory11[0],
            save.PixelHelperActor[24], 738, round(this._AchieveY + 24), 1
        )
        this._UIinventory11On[0] = 1
        this._GenINFO[2] = this._GenINFO[1]
        r = this.attributeTweens._AchieveY
        if null == r:
            (r = new TweenFloat()).doOnUpdate():
                this._AchieveY = r.value
            this.attributeTweens._AchieveY = r
        r.tween(this._AchieveY, 0, Easing.quadOut, 1250)
        runLater(4750, this.actor):
            i = this.attributeTweens._AchieveY
            if null == i:
                (i = new TweenFloat()).doOnUpdate():
                    this._AchieveY = i.value
                this.attributeTweens._AchieveY = i
            i.tween(this._AchieveY, -100, Easing.quadOut, 1250)
        runLater(6020, this.actor):
            this._GenINFO[1] = -1
            this._GenINFO[0].splice(0, 1)
    setDrawingLayerToActorLayer(save.PixelHelperActor[23])
    graphics.setFont(getFont(496))
    if floor(this._GenINFO[1] / 70) == 5:
        graphics.drawString("m", 721, round(this._AchieveY + 10))
    else:
        graphics.drawString(
            str(save.Number2Letter[round(floor(this._GenINFO[1] / 70)
              + 27)]), 721, round(this._AchieveY
              + 10)
        )
    graphics.setFont(getFont(472))
    this._DT1 = str(CustomLists.RegAchieves[floor(this._GenINFO[1])][0])
    graphics.drawString(
        this._DT1,
        round(860 - graphics.font.getTextWidth(this._DT1)
          / Engine.SCALE / 2), round(this._AchieveY
          + 39)
    )
    setYForImage(this._UIinventory11[0], round(this._AchieveY + 24))
```

**Uses:** `addImgInst`, `doOnUpdate`, `drawString`, `getTextWidth`, `setFont`, `splice`, `tween`  
**Reads:** `CustomLists`, `Number2Letter`, `PixelHelperActor`  

### _event_CookingMeals

**Inputs:** `e`

**Tables:** `MealINFO`, `RANDOlist[63][*]`

```python
if this.wrapper.enabled:
    if save.NONdummies[0] != this._GenINFO[77]:
        this._customEvent_scroll11()
    if save.MenuType2 == 37 and this._UIinventory11On[60] == 0:
        this._TRIGGEREDtext = "ij"
        this._customEvent_CookingThing()
        if save.Tasks[1][3][1] < 10:
            TaskProgress(
                3, 1, "total",
                save.Meals[0][floor(CustomLists.RANDOlist[63][floor(save.Tasks[1][3][1])])]
            )
        e = cache.DNSM
        if cache.DNSM.CkMst_AcLvT is set:
            deletee.CkMst_AcLvT
        e = cache.DNSM
        if cache.DNSM.CkMst_RbLvT is set:
            deletee.CkMst_RbLvT
    elif save.MenuType2 == 37 and this._UIinventory11On[60] == 1:
        if this._GenINFO[76] == 1 and IsXYmouseWithinBounds(503, 868, 56, 466) == 1:
            this._GenINFO[72] = max(61, min(439, getMouseY() - 12))
            this._GenINFO[74] = floor((this._GenINFO[72] - 58)
              / (378 / (len(CustomLists.MealINFO) - 6)))
            setYForImage(this._UIinventory11[64], this._GenINFO[72])
        if this._GenINFO[74] != this._GenINFO[75]:
            this._GenINFO[75] = this._GenINFO[74]
            this._TRIGGEREDtext = "j"
            this._customEvent_CookingThing()
        if this._UIinventory11On[76][35] == 1:
            setXForImage(
                this._UIinventory11[76][35],
                getMouseX() - 19
            )
            setYForImage(
                this._UIinventory11[76][35],
                getMouseY() - 20
            )
        if this._GenINFO[134] == -1 and Summoning("RibbonShelfUnlocked", 0, 0) == 1:
            this._DN2 = -1
            this._GenINFO[136] = -1
            if IsXYmouseWithinBounds(5, 184, 43, 346) == 1:
                this._DN = round(
                    floor((getMouseX() - 5) / 46) + 4
                    * floor((getMouseY() - 43) / 44)
                )
                this._DN2 = this._DN
                if save.Ribbon[floor(this._DN)] >= 1:
                    this._GenINFO[136] = this._DN
            if IsXYmouseWithinBounds(245, 314, 54, 452) == 1:
                this._DN = floor((getMouseY() - 54) / 68)
                this._DN2 = round(28 + this._DN)
                this._DN = round(28 + (this._DN + this._GenINFO[74]))
                if save.Ribbon[floor(this._DN)] >= 1:
                    this._GenINFO[136] = this._DN
            if this._GenINFO[162] != this._DN2:
                if this._GenINFO[162] != -1
                    and this._UIinventory11On[76][floor(this._GenINFO[162])] == 1:
                    GrowImgInstREAL(this._UIinventory11[76][floor(this._GenINFO[162])], 100, 100, 0.15, "none")
                this._GenINFO[162] = this._DN2
                if this._DN2 != -1 and this._UIinventory11On[76][floor(this._DN2)] == 1:
                    GrowImgInstREAL(this._UIinventory11[76][floor(this._DN2)], 123, 123, 0.15, "none")
    elif save.MenuType2 != 37 and this._UIinventory11On[60] == 1:
        this._TRIGGEREDtext = "h"
        this._customEvent_CookingThing()
    if save.CurrentMap == 150:
        if save.MenuType2 != 36 and this._UIinventory11On[37] == 1:
            this._GenINFO[62] = -1
        if this._GenINFO[62] != this._GenINFO[65]:
            this._GenINFO[65] = this._GenINFO[62]
            this._GenINFO[68] = this._GenINFO[63]
            if this._GenINFO[62] == -1:
                save.MenuType2 = 0
                this._TRIGGEREDtext = "a"
                this._customEvent_CookingThing()
            else:
                this._DN = 487 + 138 * (9
                  - this._GenINFO[62] - 5 * floor((9 - this._GenINFO[62]) / 5))
                  - getScreenX()
                this._DN2 = 380 + 164 * floor((9 - this._GenINFO[62]) / 5)
                  - getScreenY()
                if save.Cooking[floor(this._GenINFO[62])][0] == 0:
                    this._GenINFO[64][0] = round(min(779, max(10, this._DN + -117))
                      + getScreenX())
                    this._GenINFO[64][1] = round(min(413, max(100, this._DN2 - 62))
                      + getScreenY())
                else:
                    save.MenuType2 = 36
                    this._GenINFO[64][0] = if this._DN < 480 then min(530, max(10, round(this._DN
                      + 60))) else min(530, max(10, round(this._DN
                      + -503)))
                    this._GenINFO[64][1] = min(170, max(65, round(this._DN2 + -150)))
                    if save.Meals[3][0] < 0:
                        this._GenINFO[64][0] = 475
                        this._GenINFO[64][1] = 125
                    this._TRIGGEREDtext = if this._GenINFO[63] == 0 then "ab" else if this._GenINFO[63] == 1 then "ac" else if this._GenINFO[63] == 2 then "ad" else if this._GenINFO[63] == 3 then "ae" else if this._GenINFO[63] == 4 then "af" else "ab"
                    this._customEvent_CookingThing()
        elif this._GenINFO[63] != this._GenINFO[68]:
            this._GenINFO[68] = this._GenINFO[63]
            this._TRIGGEREDtext = if this._GenINFO[63] == 0 then "ab" else if this._GenINFO[63] == 1 then "ac" else if this._GenINFO[63] == 2 then "ad" else if this._GenINFO[63] == 3 then "ae" else if this._GenINFO[63] == 4 then "af" else "ab"
            this._customEvent_CookingThing()
        elif this._GenINFO[66] != this._GenINFO[67]:
            this._GenINFO[67] = this._GenINFO[66]
            this._TRIGGEREDtext = "ab"
            this._customEvent_CookingThing()
    if this._GenINFO[70] > 5 or this._GenINFO[62] != -1 and this._GenINFO[70] > 0:
        for index in range(10): # walks save.Cooking[0..9]
            if save.Cooking[index][0] == 2 and save.Cooking[index][1] >= 0:
                save.Meals[1][floor(save.Cooking[index][1])] += CookingR("CookingSPEED", index, 0)
                  / 3600 * this._GenINFO[70]
                if save.Meals[1][floor(save.Cooking[index][1])] >= CookingR("CookingReqToCook", save.Cooking[index][1], 0):
                    if save.Meals[1][floor(save.Cooking[index][1])] / CookingR("CookingReqToCook", save.Cooking[index][1], 0) < 100000:
                        save.Meals[2][floor(save.Cooking[index][1])] += save.Meals[1][floor(save.Cooking[index][1])]
                            / CookingR(
                                "CookingReqToCook",
                                save.Cooking[index][1], 0
                            )
                        save.Meals[1][floor(save.Cooking[index][1])] -= floor(save.Meals[1][floor(save.Cooking[index][1])]
                          / CookingR("CookingReqToCook", save.Cooking[index][1], 0))
                            * CookingR(
                                "CookingReqToCook",
                                save.Cooking[index][1], 0
                            )
                    else:
                        save.Meals[2][floor(save.Cooking[index][1])] += save.Meals[1][floor(save.Cooking[index][1])]
                            / CookingR(
                                "CookingReqToCook",
                                save.Cooking[index][1], 0
                            )
                        save.Meals[1][floor(save.Cooking[index][1])] -= save.Meals[1][floor(save.Cooking[index][1])]
                            / CookingR(
                                "CookingReqToCook",
                                save.Cooking[index][1], 0
                            )
                            * CookingR(
                                "CookingReqToCook",
                                save.Cooking[index][1], 0
                            )
                if this._UIinventory11On[42] == 1 and this._GenINFO[62] != -1:
                    if CookingR("CookingSPEED", this._GenINFO[62], 0) > 72000 * CookingR("CookingReqToCook", save.Cooking[floor(this._GenINFO[62])][1], 0):
                        AdjustImgInst("width", this._UIinventory11[42], 20700)
                    else:
                        AdjustImgInst(
                            "width", this._UIinventory11[42], 207
                            * ceil(
                                100
                                * min(
                                    1,
                                    max(
                                        0,
                                        save.Meals[1][floor(save.Cooking[floor(this._GenINFO[62])][1])]
                                        / CookingR(
                                            "CookingReqToCook",
                                            save.Cooking[floor(this._GenINFO[62])][1], 0
                                        )
                                    )
                                )
                            )
                        )
            elif save.Cooking[index][0] == 3:
                save.Cooking[index][10] += CookingR("CookingFIRE", index, 0)
                  / 3600 * this._GenINFO[70]
                if this._UIinventory11On[53] == 1:
                    if CookingR("CookingFireREQlv", this._GenINFO[62], 0) < 0.9:
                        this._DN = save.Cooking[floor(this._GenINFO[62])][10]
                            / (
                                CookingR("CookingFireREQ", this._GenINFO[62], 0)
                                * pow(
                                    CookingR("CookingFireREQlvMULTI", 0, 0),
                                    CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                                )
                            )
                    else:
                        this._DN2 = CookingR("CookingFireREQ", this._GenINFO[62], 0)
                            * pow(
                                CookingR("CookingFireREQlvMULTI", 0, 0),
                                CookingR("CookingFireREQlv", this._GenINFO[62], 0) - 1
                            )
                        this._DN = (save.Cooking[floor(this._GenINFO[62])][10]
                          - this._DN2)
                            / (
                                CookingR("CookingFireREQ", this._GenINFO[62], 0)
                                * pow(
                                    CookingR("CookingFireREQlvMULTI", 0, 0),
                                    CookingR("CookingFireREQlv", this._GenINFO[62], 0)
                                ) - this._DN2
                            )
                    AdjustImgInst("width", this._UIinventory11[53], 207
                      * ceil(100 * min(1, max(0, this._DN))))
                    if CookingR("CookingFireREQlv", this._GenINFO[62], 0) != this._GenINFO[79][floor(this._GenINFO[62])]:
                        this._TRIGGEREDtext = "af"
                        this._customEvent_CookingThing()
                if save.CurrentMap == 150 and this._GenINFO[70] > 300:
                    this._TRIGGEREDtext = "g"
                    this._customEvent_CookingThing()
        this._GenINFO[70] = 0
```

**Uses:** `AdjustImgInst`, `CookingR`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `Summoning`, `TaskProgress`, `_customEvent_CookingThing`, `_customEvent_scroll11`  
**Reads:** `Cooking`, `CurrentMap`, `CustomLists`, `DNSM`, `Meals`, `MenuType2`, `NONdummies`, `Ribbon`, `Tasks`  

### _event_EZAccessClick

**Tables:** `ShopNames`, `ShopNames[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    if save.MenuType == 5
        and IsXYmouseWithinBounds(885, 960, 155, 189) == 1
        and FirebaseStorage.getServerVarLoad("AutoLoot") == 1:
        i = save.PlayerDATABASE
        if i[str(save.GetPlayersUsernames[0])].Lv0[0] > 9:
            if save.BundlesReceived.bun_i == 1:
                if save.OptionsListAccount[83] == 0:
                    save.OptionsListAccount[83] = 1
                    r = this.attributeTweens._AutoLootXoff
                    if null == r:
                        (r = new TweenFloat()).doOnUpdate():
                            this._AutoLootXoff = r.value
                        this.attributeTweens._AutoLootXoff = r
                    r.tween(this._AutoLootXoff, 902, Easing.expoOut, 500)
                else:
                    save.OptionsListAccount[83] = 0
                    temp = this.attributeTweens._AutoLootXoff
                    if null == temp:
                        (temp = new TweenFloat()).doOnUpdate():
                            this._AutoLootXoff = temp.value
                        this.attributeTweens._AutoLootXoff = temp
                    temp.tween(this._AutoLootXoff, 931, Easing.expoOut, 500)
            else:
                save.MTXpreSelect[3] = "bun_i"
                GemShop(3, -1, -1)
    runLater(100, this.actor) given t:
        if save.OptionsList[12] == 2
            and save.NONdummies[37] == 1
            and save.MenuType == 3
            and this._UIinventory11On[26] == 1:
            if IsXYmouseWithinBounds(319, 381, 150, 195) == 1:
                if this._GenINFO[58][0][0] == 1:
                    save.DummyNumber = 0
                    t = save.PlayerDATABASE
                    t = keys(t)
                    i = len(t)
                    s = 0
                    while s < i:
                        r = t[s++]
                        if save.PlayerDATABASE[str(r)].NPCdialogue.Dog_Bone > 5:
                            r = Engine.engine
                            save.DummyNumber += 1
                    if save.DummyNumber > 0 and save.OptionsListAccount[16] > 0:
                        for index in range(floor(min(save.OptionsListAccount[16], 3))):
                            r = save.DummyNumber
                            temp = min(save.OptionsListAccount[16], 3)
                            o = save.OtherPlayers
                            o = o[UserInfo_entry].getXCenter() - 16
                            m = save.OtherPlayers
                            DropSomething("Key1", r, 0, index, temp, 2, 0, o, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                        save.OptionsListAccount[16] = 0
                if this._GenINFO[58][0][1] == 1:
                    save.DummyNumber = 0
                    t = save.PlayerDATABASE
                    t = keys(t)
                    i = len(t)
                    s = 0
                    while s < i:
                        r = t[s++]
                        if save.PlayerDATABASE[str(r)].NPCdialogue.Djonnut > 5:
                            r = Engine.engine
                            save.DummyNumber += 1
                    if save.DummyNumber > 0 and save.OptionsListAccount[31] > 0:
                        for index2 in range(floor(min(save.OptionsListAccount[31], 3))):
                            r = save.DummyNumber
                            temp = min(save.OptionsListAccount[31], 3)
                            o = save.OtherPlayers
                            o = o[UserInfo_entry].getXCenter() - 16
                            m = save.OtherPlayers
                            DropSomething("Key2", r, 0, index2, temp, 2, 0, o, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                        save.OptionsListAccount[31] = 0
                if this._GenINFO[58][0][2] == 1:
                    save.DummyNumber = 0
                    t = save.PlayerDATABASE
                    t = keys(t)
                    i = len(t)
                    s = 0
                    while s < i:
                        r = t[s++]
                        if save.PlayerDATABASE[str(r)].NPCdialogue.Bellows > 8.5:
                            r = Engine.engine
                            save.DummyNumber += 1
                    if save.DummyNumber > 0 and save.OptionsListAccount[80] > 0:
                        for index3 in range(floor(min(save.OptionsListAccount[80], 3))):
                            r = save.DummyNumber
                            temp = min(save.OptionsListAccount[80], 3)
                            o = save.OtherPlayers
                            o = o[UserInfo_entry].getXCenter() - 16
                            m = save.OtherPlayers
                            DropSomething("Key3", r, 0, index3, temp, 2, 0, o, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                        save.OptionsListAccount[80] = 0
            elif IsXYmouseWithinBounds(319, 381, 203, 245) == 1:
                if this._GenINFO[58][1][0] == 1 and save.OptionsListAccount[15] > 0:
                    for index4 in range(floor(min(save.OptionsListAccount[15], 3))):
                        r = min(save.OptionsListAccount[15], 3)
                        o = save.OtherPlayers
                        temp = o[UserInfo_entry].getXCenter() - 16
                        m = save.OtherPlayers
                        DropSomething("TixCol", 1, 0, index4, r, 2, 0, temp, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                    save.OptionsListAccount[15] = 0
                if this._GenINFO[58][1][1] == 1 and save.OptionsListAccount[35] > 0:
                    for index5 in range(floor(min(save.OptionsListAccount[35], 3))):
                        r = min(save.OptionsListAccount[35], 3)
                        o = save.OtherPlayers
                        temp = o[UserInfo_entry].getXCenter() - 16
                        m = save.OtherPlayers
                        DropSomething("TixCol", 1, 0, index5, r, 0, 0, temp, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                    save.OptionsListAccount[35] = 0
                if this._GenINFO[58][1][2] == 1 and save.OptionsListAccount[56] > 0:
                    for index6 in range(floor(min(save.OptionsListAccount[56], 3))):
                        r = min(save.OptionsListAccount[56], 3)
                        o = save.OtherPlayers
                        temp = o[UserInfo_entry].getXCenter() - 16
                        m = save.OtherPlayers
                        DropSomething("TixCol", 1, 0, index6, r, 0, 0, temp, m[UserInfo_entry].ActorEvents_20._PlayerNode)
                    save.OptionsListAccount[56] = 0
            elif IsXYmouseWithinBounds(210, 379, 380, 451) == 1:
                r = floor((getMouseX() - 210) / 42) + 4
                    * floor((getMouseY() - 379) / 40)
                this._DN = min(7, r)
                if this._GenINFO[58][2][floor(this._DN)] == 1:
                    save.MenuType = 1
                    save.MenuType2 = 4
                    save.MenuType2TabSelected = this._DN
                    r = CustomLists.ShopNames
                    save.PixelHelperActor[0].ActorEvents_29._ShopNames = r[floor(save.MenuType2TabSelected)]
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[19] = save.MenuType2TabSelected
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[7] = 154
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[8] = 0
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[9] = -1
                    temp = []
                    r = Engine.engine
                    save.DummyList = temp
                    t = 0
                    while t < 43:
                        t += 1
                        save.DummyList.push(1)
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[10] = save.DummyList
                    t = 0
                    i = getActorsOfType(getActorType(38))
                    while t < len(i):
                        s = i[t]
                        t += 1
                        if not (null == s or s.dead or s.recycled):
                            recycleActor(s)
                    save.DummyList = []
                    save.MenuType2TabSelected = 0
            clearFiltersForImage(this._UIinventory11[27][0])
            clearFiltersForImage(this._UIinventory11[27][1])
            if not (save.OptionsListAccount[16] > 0
                and this._GenINFO[58][0][0] == 1
                or save.OptionsListAccount[31] > 0
                and this._GenINFO[58][0][1] == 1):
                setFilterForImage(
                    this._UIinventory11[27][0],
                    createBrightnessFilter(-60)
                )
            if not (save.OptionsListAccount[15] > 0
                and this._GenINFO[58][1][0] == 1
                or save.OptionsListAccount[35] > 0
                and this._GenINFO[58][1][1] == 1
                or save.OptionsListAccount[56] > 0
                and this._GenINFO[58][1][2] == 1):
                setFilterForImage(
                    this._UIinventory11[27][1],
                    createBrightnessFilter(-60)
                )
```

**Uses:** `DropSomething`, `GemShop`, `IsXYmouseWithinBounds`, `doOnUpdate`, `getXCenter`, `push`, `tween`  
**Reads:** `BundlesReceived`, `CustomLists`, `DummyList`, `DummyNumber`, `GetPlayersUsernames`, `MTXpreSelect`, `MenuType`, `MenuType2`, `MenuType2TabSelected`, `NONdummies`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `UserInfo`  

### _event_Release

**Tables:** `RANDOlist[34][*]`, `RANDOlist[35][*]`

```python
if this.wrapper.enabled and "Tutorial" not in getCurrentSceneName():
    if not (save.MenuType != 0
        and save.MenuType != 6
        or save.MenuType2 != 0
        or save.OptionsList[21] != 1):
        if IsXYmouseWithinBounds(0, this._GenINFO[87] + 2, 446, 475) == 1:
            if save.OptionsList[21] == 1 and save.OptionsListAccount[12] == -1:
                save.OptionsListAccount[12] = 1
            else:
                save.OptionsListAccount[12] = -1
    if save.MenuType != 0 and save.MenuType != 6 or save.MenuType2 != 0:
        if save.MenuType == 1
            and save.MenuType2 == 0
            and IsXYmouseWithinBounds(469, 567, 29, 68) == 1:
            this._DummyList = FirebaseStorage.getPartyMembers()
            if len(this._DummyList) == 0 and (save.Lv0[0] > 7 or save.CurrentMap == 39):
                FirebaseStorage.createParty()
                if save.QuestStatus.Toadstall1[0] == 0:
                    save.QuestStatus.Toadstall1[0] = 1
            else:
                FirebaseStorage.leaveCurrentParty()
    elif this._GenINFO[54] == 0:
        runLater(50, this.actor):
            if IsXYmouseWithinBounds(this._GenINFO[87], this._GenINFO[87] + 60, 426, 459) == 1
                and save.NONdummies[32] == 0:
                save.PixelHelperActor[9].ActorEvents_498._GenINFO[65] = "N"
                save.NONdummies[32] = 1
                this._GenINFO[54] = 1
                s = this.attributeTweens._PartyYoffset
                if null == s:
                    (s = new TweenFloat()).doOnUpdate():
                        this._PartyYoffset = s.value
                    this.attributeTweens._PartyYoffset = s
                s.tween(this._PartyYoffset, 19, Easing.quadOut, 500)
            elif IsXYmouseWithinBounds(this._GenINFO[87], this._GenINFO[87] + 64, 450, 500) == 1
                and save.NONdummies[32] == 1:
                save.NONdummies[32] = 0
                this._GenINFO[54] = 1
                r = this.attributeTweens._PartyYoffset
                if null == r:
                    (r = new TweenFloat()).doOnUpdate():
                        this._PartyYoffset = r.value
                    this.attributeTweens._PartyYoffset = r
                r.tween(this._PartyYoffset, 0, Easing.quadOut, 500)
            runLater(600, this.actor):
                this._GenINFO[54] = 0
    if save.MenuType2 == 35 and this._UIinventory11On[2] == 1:
        this._GenINFO[11] = 0
        if IsXYmouseWithinBounds(819, 946, 479, 543) == 1:
            if this._GenINFO[30] == 0
                and this._GenINFO[29] < 1
                and this._GenINFO[51] == 0
                and this._GenINFO[59] == 0
                and save.OptionsListAccount[74] > 0:
                save.OptionsListAccount[74] = round(save.OptionsListAccount[74] - 1)
                this._TRIGGEREDtext = "c"
                this._customEvent_PachiStuff()
                PlaySound("spring")
        elif IsXYmouseWithinBounds(761, 846, 3, 43) == 1:
            if len(save.ArcUnclaim) != 0:
                i = save.ArcUnclaim
                i = keys(i)
                s = len(i)
                r = 0
                while r < s:
                    temp = i[r++]
                    givReward(
                        str(temp),
                        save.ArcUnclaim[str(temp)], "arcadeClaim"
                    )
            else:
                this._DN = floor(
                    min(
                        save.TimeAway.GlobalTime
                        - save.TimeAway.Arcade,
                        DungeonStat("Arcade_MaxClaimTime")
                    )
                    / max(DungeonStat("Arcade_SecPerBall"), 1800)
                )
                this._DN = min(this._DN, 200)
                if this._DN > 0:
                    save.OptionsListAccount[74] = round(save.OptionsListAccount[74]
                      + this._DN)
                    i = save.TimeAway
                    i.Arcade = save.TimeAway.GlobalTime
        elif IsXYmouseWithinBounds(91, 139, 467, 515) == 1:
            if len(this._UIinventory11[12]) == 0 and this._GenINFO[30] == 0:
                GemShop(1, 4, 1)
            else:
                this._GenINFO[27] = 1
        elif IsXYmouseWithinBounds(696, 811, 96, 135) == 1
            and this._GenINFO[51] == 1
            and this._GenINFO[53] >= 0:
            if save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] < 100:
                this._TRIGGEREDtext = "Z"
                this._customEvent_PachiStuff()
            elif save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] == 100
                and save.OptionsListAccount[324] >= DungeonCalc("ArcadeCost", this._GenINFO[52][floor(this._GenINFO[53])]):
                save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                  - DungeonCalc("ArcadeCost", this._GenINFO[52][floor(this._GenINFO[53])]))
                save.ArcadeUpg[floor(this._GenINFO[52][floor(this._GenINFO[53])])] = 101
        elif IsXYmouseWithinBounds(38, 835, 145, 443) == 1 and this._GenINFO[51] == 1:
            this._DN = floor((getMouseX() - 38) / 271) + 3
                * floor((getMouseY() - 145) / 105)
            this._GenINFO[53] = if this._GenINFO[53] == this._DN then -1 else this._DN
        elif this._GenINFO[59] != 0
            or this._GenINFO[29] != 0
            and this._GenINFO[29] != -1
            or this._GenINFO[30] != 0
            or not (IsXYmouseWithinBounds(669, 786, 479, 533) == 1 and this._GenINFO[51] != 2 or IsXYmouseWithinBounds(822, 855, 55, 88) == 1 and this._GenINFO[51] == 1):
            if this._GenINFO[51] != 0
                or this._GenINFO[29] != 0
                and this._GenINFO[29] != -1
                or this._GenINFO[30] != 0
                or not (IsXYmouseWithinBounds(906, 960, 135, 170) == 1 and this._GenINFO[59] != 2 or IsXYmouseWithinBounds(838, 882, 8, 52) == 1 and this._GenINFO[59] == 1):
                if this._GenINFO[59] == 1
                    and IsXYmouseWithinBounds(98, 533, 111, 175) == 1:
                    this._DN = floor((getMouseX() - 98) / 63)
                    this._GenINFO[60] = if this._GenINFO[60] == this._DN then -1 else this._DN
                    this._TRIGGEREDtext = "e"
                    this._customEvent_PachiStuff3()
                elif IsXYmouseWithinBounds(this._GenINFO[28] - 13, this._GenINFO[28] + 37, 406, 450) == 1
                    and this._GenINFO[28] != -1
                    and this._GenINFO[51] == 0:
                    if this._GenINFO[29] == 0.5:
                        this._GenINFO[29] = 1
                        this._GenINFO[7] = 1
                        if this._UIinventory11On[15] == 1:
                            removeImage(this._UIinventory11[15])
                        this._UIinventory11[15] = addImgInst("PachiDiceB.png")
                        attachImageToActor(
                            this._UIinventory11[15], this.actor, floor(this._GenINFO[28]),
                            floor(420 + 4 * SinTime(1)), 1
                        )
                        this._UIinventory11On[15] = 1
                        this._GenINFO[46] = 0
                        this._GenINFO[47] = 0
                    elif this._GenINFO[29] == 1:
                        this._GenINFO[29] = 2
                        moveImageBy(this._UIinventory11[16], 0, -10, 0.5, Easing.linear)
                        runLater(400, this.actor):
                            moveImageBy(this._UIinventory11[16], 0, 10, 0.5, Easing.backIn)
                        runLater(1300, this.actor):
                            fadeImageTo(this._UIinventory11[15], 0, 0.6, Easing.linear)
                            fadeImageTo(this._UIinventory11[16], 0, 0.6, Easing.linear)
                        runLater(2000, this.actor) given t:
                            this._GenINFO[28] = -1
                            if this._UIinventory11On[15] == 1:
                                removeImage(this._UIinventory11[15])
                                this._UIinventory11On[15] = 0
                            if this._UIinventory11On[16] == 1:
                                removeImage(this._UIinventory11[16])
                                this._UIinventory11On[16] = 0
                            this._UIinventory11[15].set_alpha(1)
                            this._UIinventory11[16].set_alpha(1)
                            this._GenINFO[29] = 0
                            if this._GenINFO[32] == 6:
                                this._GenINFO[30] = 1
                                this._TRIGGEREDtext = "b1"
                                this._customEvent_PachiStuff3()
                                runLater(1500, this.actor) given t:
                                    this._TRIGGEREDtext = "c1"
                                    this._customEvent_PachiStuff3()
                                    runLater(2000, this.actor):
                                        this._GenINFO[30] = 2
                                PlaySound("Comp_NewPet2")
                            else:
                                this._GenINFO[7] = 0
                elif IsXYmouseWithinBounds(697, 814, 62, 249) == 1
                    and this._GenINFO[30] == 2:
                    for index in range(3):
                        this._DN = index
                        if IsXYmouseWithinBounds(697, 814, 62 + 66 * index, 116 + 66 * index) == 1:
                            this._GenINFO[30] = 3
                            if this._DN == 0:
                                fadeImageTo(this._UIinventory11[21][0], 0, 0.8, Easing.linear)
                            else:
                                fadeImageTo(this._UIinventory11[21][0], 0, 0.2, Easing.linear)
                            if this._DN == 1:
                                fadeImageTo(this._UIinventory11[21][1], 0, 0.8, Easing.linear)
                            else:
                                fadeImageTo(this._UIinventory11[21][1], 0, 0.2, Easing.linear)
                            if this._DN == 2:
                                fadeImageTo(this._UIinventory11[21][2], 0, 0.8, Easing.linear)
                            else:
                                fadeImageTo(this._UIinventory11[21][2], 0, 0.2, Easing.linear)
                            this._GenINFO[49] = index - 1
                            this._GenINFO[46] += (25 - 5 * index)
                            break
                elif IsXYmouseWithinBounds(918, 960, 0, 40) == 1:
                    if len(this._UIinventory11[12]) == 0 and this._GenINFO[30] == 0:
                        save.MenuType2 = 0
                    else:
                        this._GenINFO[27] = 1
                else:
                    for index2 in range(19):
                        this._DN2 = CustomLists.RANDOlist[34][2 * index2] - 4
                        this._DN3 = CustomLists.RANDOlist[34][1 + 2 * index2] - 4
                        if IsXYmouseWithinBounds(this._DN2, this._DN2 + 28, this._DN3, this._DN3 + 28) == 1:
                            if randomInt(1, 250) == 1:
                                this._GenINFO[13][index2] = 5
                            elif randomInt(1, 25) == 1:
                                this._GenINFO[13][index2] = 6
                            else:
                                this._GenINFO[13][index2] = randomInt(0, 4)
                            removeImage(this._UIinventory11[6][index2])
                            this._UIinventory11[6][index2] = addImgInst("PachiL"
                              + this._GenINFO[13][index2]
                              + ".png")
                            attachImageToActor(
                                this._UIinventory11[6][index2], this.actor,
                                floor(CustomLists.RANDOlist[34][2 * index2]),
                                floor(CustomLists.RANDOlist[34][1 + 2 * index2]), 1
                            )
                            break
                        if index2 == 18:
                            for index3 in range(8):
                                this._DN2 = CustomLists.RANDOlist[35][2 * index3]
                                this._DN3 = CustomLists.RANDOlist[35][1 + 2 * index3]
                                if IsXYmouseWithinBounds(this._DN2, this._DN2 + 36, this._DN3, this._DN3 + 36) == 1:
                                    spinImageBy(this._UIinventory11[9][index3], 1800, 5, Easing.expoOut)
                                    break
            else:
                if this._GenINFO[59] == 0:
                    this._GenINFO[7] = 1
                    this._TRIGGEREDtext = "f"
                    this._customEvent_PachiStuff3()
                    bringImageToFront(this._UIinventory11[32])
                    bringImageToFront(this._UIinventory11[33][0])
                    bringImageToFront(this._UIinventory11[33][1])
                    bringImageToFront(this._UIinventory11[33][2])
                    bringImageToFront(this._UIinventory11[33][3])
                    bringImageToFront(this._UIinventory11[33][4])
                    bringImageToFront(this._UIinventory11[33][5])
                    bringImageToFront(this._UIinventory11[33][6])
                    for r in range(30):
                        bringImageToFront(this._UIinventory11[34][r])
                    for r in range(30):
                        bringImageToFront(this._UIinventory11[35][r])
                    bringImageToFront(this._UIinventory11[36][0])
                    bringImageToFront(this._UIinventory11[36][1])
                    bringImageToFront(this._UIinventory11[36][2])
                    bringImageToFront(this._UIinventory11[36][3])
                    bringImageToFront(this._UIinventory11[36][4])
                    bringImageToFront(this._UIinventory11[36][5])
                    bringImageToFront(this._UIinventory11[36][6])
                    bringImageToFront(this._UIinventory11[36][7])
                    for r in range(len(this._UIinventory11[12])):
                        setOrderForImage(
                            this._UIinventory11[14][r],
                            getOrderForImage(this._UIinventory11[32]) - 1
                        )
                    for r in range(len(this._UIinventory11[14])):
                        setOrderForImage(
                            this._UIinventory11[14][r],
                            getOrderForImage(this._UIinventory11[32]) - 1
                        )
                    for r in range(6):
                        this._DN = r + 7
                        if this._DN == 12:
                            this._DN = 6
                        if this._DN in (6, 9, 12, 13, 14, 999):
                            for index4 in range(len(this._UIinventory11On[floor(this._DN)])):
                                if this._UIinventory11On[floor(this._DN)][index4] == 1:
                                    bringImageToFront(this._UIinventory11[floor(this._DN)][index4])
                        elif this._UIinventory11On[floor(this._DN)] == 1:
                            bringImageToFront(this._UIinventory11[floor(this._DN)])
                    bringImageToFront(this._UIinventory11[31])
                    moveImageTo(this._UIinventory11[32], 13, 4, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][0], 104, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][1], 167, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][2], 230, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][3], 293, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][4], 356, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][5], 419, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][6], 482, 117, 1, Easing.quadOut)
                    for r in range(30):
                        if this._UIinventory11On[34][r] == 1:
                            moveImageTo(this._UIinventory11[34][r], 593
                              + 127 * (r - 2 * floor(r / 2)), 107
                              + 21 * floor(r / 2), 1, Easing.quadOut)
                    for r in range(30):
                        if this._UIinventory11On[35][r] == 1:
                            moveImageTo(this._UIinventory11[35][r], 623
                              + 127 * (r - 2 * floor(r / 2)), 108
                              + 21 * floor(r / 2), 1, Easing.quadOut)
                    for r in range(8):
                        moveImageTo(this._UIinventory11[36][r], 99
                          + 228 * (r - 2 * floor(r / 2)), 197
                          + 22 * floor(r / 3), 1, Easing.quadOut)
                    runLater(1000, this.actor):
                        this._GenINFO[59] = 1
                else:
                    moveImageTo(this._UIinventory11[32], 873, 4, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][0], 960, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][1], 1023, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][2], 1086, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][3], 1149, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][4], 1212, 117, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][5], 1275, 125, 1, Easing.quadOut)
                    moveImageTo(this._UIinventory11[33][6], 1338, 117, 1, Easing.quadOut)
                    for r in range(30):
                        moveImageTo(this._UIinventory11[34][r], 1453
                          + 127 * (r - 2 * floor(r / 2)), 107
                          + 21 * floor(r / 2), 1, Easing.quadOut)
                    for r in range(30):
                        moveImageTo(this._UIinventory11[35][r], 1483
                          + 127 * (r - 2 * floor(r / 2)), 108
                          + 21 * floor(r / 2), 1, Easing.quadOut)
                    for r in range(8):
                        fadeImageTo(this._UIinventory11[36][r], 0, 0.4, Easing.linear)
                        moveImageTo(this._UIinventory11[36][r], 959
                          + 228 * (r - 2 * floor(r / 2)), 197
                          + 22 * floor(r / 2), 1, Easing.quadOut)
                    runLater(1250, this.actor):
                        this._GenINFO[59] = 0
                        this._GenINFO[7] = 0
                this._GenINFO[59] = 2
                this._GenINFO[60] = -1
        else:
            if this._GenINFO[51] == 0:
                this._GenINFO[7] = 1
                bringImageToFront(this._UIinventory11[23])
                bringImageToFront(this._UIinventory11[24][0])
                bringImageToFront(this._UIinventory11[24][1])
                bringImageToFront(this._UIinventory11[24][2])
                bringImageToFront(this._UIinventory11[24][3])
                bringImageToFront(this._UIinventory11[24][4])
                bringImageToFront(this._UIinventory11[24][5])
                bringImageToFront(this._UIinventory11[24][6])
                bringImageToFront(this._UIinventory11[24][7])
                bringImageToFront(this._UIinventory11[24][8])
                bringImageToFront(this._UIinventory11[25][0])
                bringImageToFront(this._UIinventory11[25][1])
                bringImageToFront(this._UIinventory11[25][2])
                bringImageToFront(this._UIinventory11[25][3])
                bringImageToFront(this._UIinventory11[25][4])
                bringImageToFront(this._UIinventory11[25][5])
                bringImageToFront(this._UIinventory11[25][6])
                bringImageToFront(this._UIinventory11[25][7])
                bringImageToFront(this._UIinventory11[25][8])
                for r in range(len(this._UIinventory11[12])):
                    setOrderForImage(
                        this._UIinventory11[14][r],
                        getOrderForImage(this._UIinventory11[23]) - 1
                    )
                for r in range(len(this._UIinventory11[14])):
                    setOrderForImage(
                        this._UIinventory11[14][r],
                        getOrderForImage(this._UIinventory11[23]) - 1
                    )
                for r in range(6):
                    this._DN = r + 7
                    if this._DN == 12:
                        this._DN = 6
                    if this._DN in (6, 9, 12, 13, 14, 999):
                        for index5 in range(len(this._UIinventory11On[floor(this._DN)])):
                            if this._UIinventory11On[floor(this._DN)][index5] == 1:
                                bringImageToFront(this._UIinventory11[floor(this._DN)][index5])
                    elif this._UIinventory11On[floor(this._DN)] == 1:
                        bringImageToFront(this._UIinventory11[floor(this._DN)])
                bringImageToFront(this._UIinventory11[31])
                moveImageTo(this._UIinventory11[23], 5, 49, 1, Easing.quadOut)
                for r in range(9):
                    AdjustImgInst(
                        "width", this._UIinventory11[24][r], 100
                        * round(min(100, save.ArcadeUpg[floor(this._GenINFO[52][r])])
                          / 100 * 202)
                    )
                    moveImageTo(this._UIinventory11[24][r], 81
                      + 271 * (r - 3 * floor(r / 3)), 223
                      + 105 * floor(r / 3), 1, Easing.quadOut)
                for r in range(9):
                    moveImageTo(this._UIinventory11[25][r], 47
                      + 271 * (r - 3 * floor(r / 3)), 155
                      + 105 * floor(r / 3), 1, Easing.quadOut)
                runLater(1000, this.actor):
                    this._GenINFO[51] = 1
            else:
                moveImageTo(this._UIinventory11[23], 5, 490, 1, Easing.quadOut)
                for r in range(9):
                    AdjustImgInst(
                        "width", this._UIinventory11[24][r], 100
                        * round(min(100, save.ArcadeUpg[floor(this._GenINFO[52][r])])
                          / 100 * 202)
                    )
                    moveImageTo(this._UIinventory11[24][r], 81
                      + 271 * (r - 3 * floor(r / 3)), 664
                      + 105 * floor(r / 3), 1, Easing.quadOut)
                for r in range(9):
                    moveImageTo(this._UIinventory11[25][r], 47
                      + 271 * (r - 3 * floor(r / 3)), 596
                      + 105 * floor(r / 3), 1, Easing.quadOut)
                runLater(1250, this.actor):
                    this._GenINFO[51] = 0
                    this._GenINFO[7] = 0
            this._GenINFO[51] = 2
            this._GenINFO[53] = -1
```

**Uses:** `AdjustImgInst`, `DungeonCalc`, `DungeonStat`, `GemShop`, `IsXYmouseWithinBounds`, `PlaySound`, `SinTime`, `_customEvent_PachiStuff`, `_customEvent_PachiStuff3`, `addImgInst`, `doOnUpdate`, `givReward`, `set_alpha`, `tween`  
**Reads:** `ArcUnclaim`, `ArcadeUpg`, `CurrentMap`, `CustomLists`, `Lv0`, `MenuType`, `MenuType2`, `NONdummies`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`, `QuestStatus`, `TimeAway`  

### init

**Tables:** `ArcadeShopInfo[*][6]`

```python
this.actor.anchorToScreen()
save.PixelHelperActor[21] = this.actor
createRecycledActor(
    getActorType(548), 0, 0, 0
)
runLater(20, this.actor):
    if save.CurrentMap == 150:
        this._TRIGGEREDtext = "gk"
        this._customEvent_CookingThing()
this._AchieveY = -100
this._GenINFO = []
if save.NONdummies[32] == 1:
    this._PartyYoffset = 19
else:
    this._PartyYoffset = 0
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(389)
this._GenINFO.push([])
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO[13].push(randomInt(1, 4))
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(6.8)
this._GenINFO.push(10.2)
this._GenINFO.push(0.427)
this._GenINFO.push(-1.26)
this._GenINFO.push(0.11)
this._GenINFO.push([])
this._GenINFO[24].push(0)
this._GenINFO[24].push(1)
this._GenINFO[24].push(2)
this._GenINFO[24].push(3)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[34].push(0)
this._GenINFO[34].push(1)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(10.2)
this._GenINFO.push(0.71)
this._GenINFO.push(-1.2)
this._GenINFO.push(0.105)
this._GenINFO.push(0.73)
this._GenINFO.push(-0.01)
this._GenINFO.push(5.5)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO[50].push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[52].push(0)
this._GenINFO[52].push(1)
this._GenINFO[52].push(2)
this._GenINFO[52].push(3)
this._GenINFO[52].push(4)
this._GenINFO[52].push(5)
this._GenINFO[52].push(6)
this._GenINFO[52].push(7)
this._GenINFO[52].push(9)
this._GenINFO[52] = FirebaseStorage.getServerVarLoadList("ArcadeBonuses")
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._DummyList = FirebaseStorage.getPartyMembers()
t = 0
i = this._DummyList
while t < len(i):
    s = i[t]
    t += 1
    this._GenINFO[57].push(s[0])
this._GenINFO.push([])
this._GenINFO[58].push([])
this._DN = 0
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58].push([])
this._DN = 1
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58].push([])
this._DN = 2
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
this._GenINFO[58][floor(this._DN)].push(0)
if save.AchieveReg[34 = Platinum 200G] == -1:
    this._GenINFO[58][0][0] = 1
if save.AchieveReg[118 = Skill Master] == -1:
    this._GenINFO[58][0][1] = 1
if save.AchieveReg[173 = Top Cogs] == -1:
    this._GenINFO[58][0][2] = 1
if save.AchieveReg[42 = Half a Mill-log] == -1:
    this._GenINFO[58][1][0] = 1
    this._GenINFO[58][2][0] = 1
    this._GenINFO[58][2][1] = 1
if save.AchieveReg[102 = Super Cereal] == -1:
    this._GenINFO[58][1][1] = 1
    this._GenINFO[58][2][2] = 1
    this._GenINFO[58][2][3] = 1
if save.AchieveReg[183 = Cool Score!] == -1:
    this._GenINFO[58][1][2] = 1
    this._GenINFO[58][2][4] = 1
if save.AchieveReg[231 = Good Plate] == -1:
    this._GenINFO[58][2][5] = 1
if save.AchieveReg[299 = Bonsai Bonanza] == -1:
    this._GenINFO[58][2][6] = 1
if save.AchieveReg[358 = Doctor Repellant] == -1:
    this._GenINFO[58][2][7] = 1
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
for s in range(30):
    this._GenINFO[61].push(-1)
this._AutoLootXoff = 902
if save.OptionsListAccount[83] == 0:
    this._AutoLootXoff = 931
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO[64].push(0)
this._GenINFO[64].push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
if save.CurrentMap == 150:
    runPeriodically(100, this.actor):
        this._GenINFO[70] += 0.1
else:
    runPeriodically(5000, this.actor):
        this._GenINFO[70] += 5
this._GenINFO.push([])
for s in range(50):
    this._GenINFO[71].push(0)
this._GenINFO.push(61)
this._GenINFO.push(61)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[78].push("SPEED")
this._GenINFO[78].push("FIRE")
this._GenINFO[78].push("LUCK")
this._GenINFO[78].push("(")
this._GenINFO[78].push("*")
this._GenINFO[78].push("&")
this._GenINFO.push([])
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO[79].push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[85].push(0)
this._GenINFO[85].push(40)
this._GenINFO[85].push(120)
this._GenINFO[85].push(300)
this._GenINFO.push(keychainn(0, "d"))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(650)
this._GenINFO.push(300)
this._GenINFO.push(100)
this._GenINFO.push(300)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(650)
this._GenINFO.push(300)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("0,2,-7,-10,-11,-12,-11,-10,-8,-5")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("@,Ï,Æ,ü,é,ä,ë")
this._GenINFO.push("temp,1hr_Candy,2hr_Candy,4hr_Candy,12hr_Candy,24hr_Candy,_Baller_Trophy")
this._GenINFO.push("Blank,Timecandy1,Timecandy2,Timecandy3,Timecandy4,Timecandy5,Trophy21")
this._GenINFO.push(0)
this._GenINFO.push(0)
getCurrentSceneName().indexOf("Tutorial")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[124].push(0)
this._GenINFO[124].push(0)
this._GenINFO[124].push(0)
this._GenINFO[124].push(0)
this._GenINFO[124].push(0)
this._GenINFO.push([])
this._GenINFO[125].push(0)
this._GenINFO[125].push(0)
this._GenINFO[125].push(0)
this._GenINFO[125].push(0)
this._GenINFO[125].push(0)
save.DummyNumber = 0
if "GrasslandaTown" == getCurrentSceneName():
    for s in range(len(save.GetPlayersUsernames)):
        r = save.PlayerDATABASE
        temp = str(save.GetPlayersUsernames[s])
        if r[temp].Lv0[0] > save.DummyNumber:
            r = Engine.engine
            temp = save.PlayerDATABASE
            s = str(save.GetPlayersUsernames[s])
            save.DummyNumber = temp[s].Lv0[0]
    if save.OptionsListAccount[247] == 0 and save.DummyNumber >= 7:
        this._GenINFO[125][0] = 1
    if save.OptionsListAccount[248] == 0 and save.DummyNumber >= 14:
        this._GenINFO[125][1] = 1
    if save.OptionsListAccount[249] == 0 and save.DummyNumber >= 18:
        this._GenINFO[125][2] = 1
    if save.OptionsListAccount[250] == 0 and save.DummyNumber >= 22:
        this._GenINFO[125][3] = 1
    if save.OptionsListAccount[251] == 0 and save.DummyNumber >= 28:
        this._GenINFO[125][4] = 1
if "GrasslandaTown" == getCurrentSceneName():
    this._DT = "299,415,37,165,588,344,45,344,45,45"
    this._GenINFO.push(this._DT.split(","))
    this._DT = "243,312,18,68,481,192,86,189,84,82"
    this._GenINFO.push(this._DT.split(","))
    runLater(50, this.actor) given t:
        for i in range(5):
            if this._GenINFO[125][i] == 1:
                GrowImgInstREAL(this._UIinventory11[72][i], 1, 1, 1, "OriginCentered")
                attachImageToActor(
                    this._UIinventory11[72][i],
                    save.OriginPixelActor[4], floor(this._GenINFO[126][i]),
                    floor(this._GenINFO[126][i + 5] + Trigg("sin", 0.19 * i, 0.7)), 1
                )
                this._UIinventory11On[72][i] = 1
                attachImageToActor(
                    this._UIinventory11[73][i],
                    save.OriginPixelActor[4], floor(this._GenINFO[127][i]), floor(this._GenINFO[127][i
                      + 5]), 1
                )
                this._UIinventory11On[73][i] = 1
                attachImageToActor(
                    this._UIinventory11[75][i],
                    save.OriginPixelActor[4], round(this._GenINFO[127][i]
                      + 152), round(111 + this._GenINFO[127][i
                      + 5]), 1
                )
                this._UIinventory11On[75][i] = 1
                this._UIinventory11[73][i].set_alpha(0)
                this._UIinventory11[75][i].set_alpha(0)
        runPeriodically(30, this.actor) given t:
            for index in range(5):
                if this._UIinventory11On[72][index] == 1:
                    this._UIinventory11[72][index].set_rotation(Trigg("sin", 0, 6)
                      * max(0, this._GenINFO[129]))
                    setYForImage(
                        this._UIinventory11[72][index], this._GenINFO[126][index
                          + 5] + 3
                        * Trigg("sin", 0.19 * index, 0.7)
                    )
                    this._GenINFO[129] -= 0.12
                    if this._GenINFO[129] < -12 and abs(Trigg("sin", 0, 6)) < 0.05:
                        this._GenINFO[129] = 23
else:
    this._GenINFO.push(0)
    this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[128].push(250)
this._GenINFO[128].push(1000)
this._GenINFO[128].push(1500)
this._GenINFO[128].push(2000)
this._GenINFO[128].push(5000)
this._GenINFO.push(0)
if save.CurrentMap == 0
    and FirebaseStorage.isElectron() == 1
    and save.Lv0[0] > 2
    and randomFloat() < 0.3
    and save.OptionsListAccount[252] != 1
    and "WeeklyDealz" == FirebaseStorage.getServerVarLoadString("EventActive"):
    this._GenINFO.push(1)
    this._GenINFO.push(-1)
    runLater(50, this.actor):
        this._UIinventory11[74][0] = addImgInst("BoxWoah.png")
        this._UIinventory11[74][1] = addImgInst("BoxWoah2.png")
        this._UIinventory11[74][2] = addImgInst("BoxWoah3.png")
        GrowImgInstREAL(this._UIinventory11[74][0], 1, 1, 1, "OriginCentered")
        attachImageToActor(
            this._UIinventory11[74][0],
            save.OriginPixelActor[4], 865, 5, 1
        )
        this._UIinventory11On[74][0] = 1
        attachImageToActor(
            this._UIinventory11[74][1],
            save.OriginPixelActor[4], 580, 4, 1
        )
        this._UIinventory11On[74][1] = 1
        attachImageToActor(
            this._UIinventory11[74][2],
            save.OriginPixelActor[4], 385, 108, 1
        )
        this._UIinventory11On[74][2] = 1
        this._UIinventory11[74][1].set_alpha(0)
        this._UIinventory11[74][2].set_alpha(0)
else:
    this._GenINFO.push(0)
    this._GenINFO.push(-1)
this._GenINFO.push(20)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("161 220 272 312 364 423".split(" "))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
if save.CurrentMap == 150:
    runPeriodically(50, this.actor):
        this._GenINFO[163] += 0.05
        save.CookMaster[1][1] += Summoning2("ExpRateCook", 0, 0)
          * (this._GenINFO[163] / 3600)
        if save.CookMaster[1][1] >= Summoning2("ExpReqCook", 0, 0):
            save.CookMaster[1][1] -= Summoning2("ExpReqCook", 0, 0)
            save.CookMaster[1][0] = round(save.CookMaster[1][0] + 1)
        this._GenINFO[163] = 0
else:
    runPeriodically(1000, this.actor):
        this._GenINFO[163] += 1
        save.CookMaster[1][1] += Summoning2("ExpRateCook", 0, 0)
          * (this._GenINFO[163] / 3600)
        if save.CookMaster[1][1] >= Summoning2("ExpReqCook", 0, 0):
            save.CookMaster[1][1] -= Summoning2("ExpReqCook", 0, 0)
            save.CookMaster[1][0] = round(save.CookMaster[1][0] + 1)
        this._GenINFO[163] = 0
this._UIinventory11 = []
this._UIinventory11On = []
this._UIinventory11.push(addImgInst("TaskAchA1.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiBG.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBG.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBG2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBG2.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiBoard.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiGlass.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiSpring0.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiTitle.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiFlip.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiFlip.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(19):
    this._DL2.push(addImgInst("PachiL" + this._GenINFO[13][s] + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiHUD.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiLever.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
for s in range(8):
    this._DL2.push(addImgInst("PachiBop" + round(s - 3 * floor(s / 3)) + ".png"))
    GrowImgInstREAL(this._DL2[s], 1, 1, 1, "OriginCentered")
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiButton0.png"))
this._UIinventory11On.push(0)
if save.OptionsListAccount[74] > 0:
    this._UIinventory11.push(addImgInst("PachiButton1.png"))
    this._GenINFO[18] = 1
else:
    this._UIinventory11.push(addImgInst("PachiButton2.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiP" + save.Number2Letter[1] + "1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiP" + save.Number2Letter[2] + "2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiP" + save.Number2Letter[3] + "3.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiP" + save.Number2Letter[4] + "4.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiDice.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiBonusTitle.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiBoardB0.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiBonusB0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBonusB1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBonusB2.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiPe0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiPe1.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiShopBG.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
for s in range(9):
    if CustomLists.ArcadeShopInfo[floor(this._GenINFO[52][s])][6] == -1:
        this._DL2.push(addImgInst("PachiUpgBar"
          + round(min(49, this._GenINFO[52][s]))
          + ".png"))
    else:
        this._DL2.push(addImgInst("PachiUpgBar"
          + round(CustomLists.ArcadeShopInfo[floor(this._GenINFO[52][s])][6])
          + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(9):
    this._DL2.push(addImgInst("PachiShopICON" + round(this._GenINFO[52][s]) + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("EZaccessbg.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Claim.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Claim.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Claim.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Claim.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Claim.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(8):
    this._DL2.push(addImgInst("ShopEZ" + min(round(s), 7) + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(8):
    this._DL2.push(addImgInst("Key" + min(round(s + 1), 3) + "_x1.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(8):
    this._DL2.push(addImgInst("TixEZ" + min(round(s), 2) + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("PachiButton3.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("PachiBG3.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("PachiBucket0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket3.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket4.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket5.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("PachiBucket6.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(30):
    this._DL2.push(addImgInst("Blank.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(30):
    this._DL2.push(addImgInst("Blank.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("CookingBg.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingSh.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
for s in range(20):
    this._DL2.push(addImgInst("CookingPlate0.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(20):
    this._DL2.push(addImgInst("CookingMB" + s + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("CookingBgB.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingUpgBar.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingPlate0.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingMB0.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingBgC.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingBgCb.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(30):
    this._DL2.push(addImgInst("CookingSpice" + s + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingSpiceB0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingSpiceB0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingSpiceB0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingSpiceB0.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(20):
    this._DL2.push(addImgInst("CookingPlate0.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(20):
    this._DL2.push(addImgInst("CookingMB0.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("CookingBgD.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("CookingUpgBar.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingF0.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("CookingBgE.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("CookingBgCa.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingUpgBarB1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingUpgBarB1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingUpgBarB2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingUpgBarB2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingUpgBarB3.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingUpgBarB3.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(50):
    this._DL2.push(addImgInst("Blank.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("MenuBg.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingMB0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingMB1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingMB2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingMB3.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingMB4.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingMB5.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingPlate0.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("CookingM0.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingM1.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingM2.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingM3.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingM4.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("CookingM5.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("MenuScrollC.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
for s in range(74):
    this._DL2.push(addImgInst("CookingM" + s + ".png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("HoopP.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("HoopK.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("HoopB.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("HoopsBG.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("HoopsBG.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("TutBuyZ.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyZ.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyZ.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyZ.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyZ.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
if "GrasslandaTown" == getCurrentSceneName():
    this._DL2.push(addImgInst("TutBuy0.png"))
else:
    this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
if "GrasslandaTown" == getCurrentSceneName():
    this._DL2.push(addImgInst("TutBuy1.png"))
else:
    this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
if "GrasslandaTown" == getCurrentSceneName():
    this._DL2.push(addImgInst("TutBuy2.png"))
else:
    this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
if "GrasslandaTown" == getCurrentSceneName():
    this._DL2.push(addImgInst("TutBuy3.png"))
else:
    this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
if "GrasslandaTown" == getCurrentSceneName():
    this._DL2.push(addImgInst("TutBuy4.png"))
else:
    this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("TutBuyCant.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyCant.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyCant.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyCant.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("TutBuyCant.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
for s in range(50):
    this._DL2.push(addImgInst("Blank.png"))
    this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this._UIinventory11.push(addImgInst("HoopP.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("HoopK.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("HoopB.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._UIinventory11.push(addImgInst("Blank.png"))
this._UIinventory11On.push(0)
this._DL2 = []
this._DL3 = []
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._DL2.push(addImgInst("Blank.png"))
this._DL3.push(0)
this._UIinventory11.push(this._DL2)
this._UIinventory11On.push(this._DL3)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_EZaccessboard)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_EZAccessClick)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Pachi)
)
runPeriodically(
    30000,
    v(this, this._event_cloudsave), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Press)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Release)
)
runPeriodically(
    1000,
    v(this, this._event_2), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_AchievementDrawing)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Party)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_CookingMeals)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_3)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_4)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_5)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_KeychainClaimBox)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Keyhoopsdarts)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Hoops)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Darts)
)
```

**Uses:** `GrowImgInstREAL`, `Summoning2`, `Trigg`, `_customEvent_CookingThing`, `addImgInst`, `addListener`, `anchorToScreen`, `indexOf`, `keychainn`, `push`, `set_alpha`, `set_rotation`, `split`, `v`  
**Reads:** `AchieveReg`, `CookMaster`, `CurrentMap`, `CustomLists`, `DummyNumber`, `GetPlayersUsernames`, `Lv0`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `PlayerDATABASE`  
